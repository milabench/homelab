#!/usr/bin/env python
"""Export a milabench homelab run folder into a lean, consolidated copy for this repository.

    python report/export_run.py $MILABENCH_BASE/runs/<run> runs/<name>

The copy holds what report.py and report_html.py read, and nothing else, so the report rebuilds from the
repository alone. What changes on the way:

  *.data          one attempt per file: a rerun appends to its file, the export keeps the last attempt whole and
                  carries forward only the summaries of earlier attempts the last one did not redo (an accuracy
                  task it did not rerun; a pass summary when it has none), which is what report.py reports anyway.
                  Server logs keep every attempt: a pass not rerun ran against an earlier one (report.py matches
                  each pass with the server that was up when it started).
                  stdout / stderr ("line" events) are dropped, except the lines the report parses: errors (the
                  last 3 copies of each), vLLM's memory accounting and throughput lines, QualityBench's command.
                  GPU samples (gpudata, 4 per second) are kept one per second: memory and temperature the second's
                  peak, power and load its mean, power_peak its peak power; torchmem samples (not read) are dropped.
  *.gpu.tsv       those GPU samples, out of the .data file (a table is a quarter of the size of the events)
  nodemon/        GPU and memory samples only (cpu, pcie, ecc are not read), the columns the report reads
  report/stack.json  the software of each deployment: engine version, torch, CUDA / HIP, kernel, milabench
  *.qualitybench  state.json, *.thinking-on.json, timing/lcb.jsonl, the LiveCodeBench grades (question id and
                  first verdict), and run.log's "done in" lines
  terminalbench   the job's and each trial's result.json, trials.jsonl
  *.outputs       media as the report publishes them (images: 512 px JPEG, audio: 96 kbps MP3, video > 3 MB:
                  480p H.264), json files with their keys renamed to match
  gallery         older ComfyUI benches kept no outputs: their samples, found in ComfyUI's output folder, are
                  written to <bench>.outputs/ like the others
  inputs/         what the report read from the milabench checkout: the ComfyUI workflows of the run, the image
                  edits (benchserve data/edits), the shared image prompts
  report/         plan.json, gguf_sizes.json, kv_capacity.json, the quarantine at export time, disk_gb.json (model
                  sizes, so a rebuild needs no Hugging Face cache)

Scrubbed (the repository is public): the user's home folder becomes ~, LAN IP addresses <lan-ip>.

Left out: *.stderr (a copy of the lines), superseded-* / attic-* / archive folders (replaced attempts), the
per-sample outputs of the accuracy suites (BFCL, RULER, VQA, OCR predictions, SWE-bench trajectories).
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import time
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import report as rp  # noqa: E402
import report_html as rh  # noqa: E402

MILABENCH_SRC = os.environ.get("MILABENCH_SRC", "/opt/work/benchdevenv/milabench-inference")
MILABENCH_BASE = os.environ.get("MILABENCH_BASE", "/opt/milabench")

# finetune_summary: the fine-tuning bench prints its summary too, and its give() event does not always reach the file
KEEP_LINE = re.compile(r"Error|error:|FAILED|Traceback|Segfault|generation throughput|QUALITY:|version \d+\.\d+|^finetune_summary: \{")
FOLLOW = re.compile(r"Segfault encountered|ImportError")  # server_error reads the lines after these
LINE_COPIES = 3
SUMMARIES = ("pass_summary", "agent_summary", "finetune_summary")
# GPU samples, one per second, beside each .data file (<file>.gpu.tsv): report.py reads them like gpudata events
GPU_COLUMNS = ("time", "task", "gpu", "mem_used_mib", "mem_total_mib", "load", "temperature", "power", "power_peak")
# nodemon: the columns the report reads (and the SM clock and temperature, to see throttling)
NODEMON_COLUMNS = {"gpu": ("time_ms", "gpu", "power_w", "energy_j", "temp_c", "sm_clock_mhz"),
                   "mem": ("time_ms", "mem_used_gib", "mem_total_gib")}


def read(path: str) -> list[dict]:
    out = []
    with open(path, errors="replace") as f:
        for line in f:
            try:
                out.append(json.loads(line.replace("\0", "")))
            except ValueError:
                continue
    return out


def attempts(events: list[dict]) -> list[list[dict]]:
    """A rerun appends config, meta, start, ..., end to the file: one list per attempt."""
    parts = []
    for e in events:
        if e.get("event") == "config" or not parts:
            parts.append([])
        parts[-1].append(e)
    return parts


def eval_key(ev: dict) -> tuple:
    return (ev.get("suite"), ev.get("task"), ev.get("tier"), ev.get("thinking"), str(ev.get("results") or ""))


def lean_lines(events: list[dict]) -> list[dict]:
    """Drop stdout / stderr, but for the lines the report parses (the last few copies of each)."""
    keep = set()
    follow = 0
    for i, e in enumerate(events):
        if e.get("event") != "line":
            keep.add(i)
            continue
        text = e.get("data") if isinstance(e.get("data"), str) else ""
        if follow > 0:
            keep.add(i)
            follow -= 1
        if KEEP_LINE.search(text) or any(p.search(text) for p in rp.VLLM_PATTERNS.values()):
            keep.add(i)
            if FOLLOW.search(text):
                follow = 8
    # the same error line thousands of times (a worker crashing per item): its last copies only
    seen = Counter()
    for i in sorted(keep, reverse=True):
        e = events[i]
        if e.get("event") == "line":
            text = e.get("data")
            seen[text] += 1
            if seen[text] > LINE_COPIES:
                keep.discard(i)
    return [e for i, e in enumerate(events) if i in keep]


def per_second(events: list[dict]) -> list[dict]:
    """gpudata samples, one per second and task: peaks of memory and temperature, means of power and load, and
    the peak power (power_peak: report.py's power_peak_w)."""
    out, buckets = [], {}
    for e in events:
        d = e.get("data")
        if e.get("event") == "data" and isinstance(d, dict) and "torchmem" in d and len(d) <= 3:
            continue
        if not (e.get("event") == "data" and isinstance(d, dict) and isinstance(d.get("gpudata"), dict)
                and isinstance(d.get("time"), (int, float)) and set(d) <= {"task", "time", "gpudata"}):
            out.append(e)
            continue
        key = (d.get("task"), int(d["time"]))
        if key not in buckets:
            buckets[key] = {"event": e["event"], "data": {"task": d.get("task"), "time": d["time"], "gpudata": {}},
                            "pipe": e.get("pipe", "data"), "_n": {}}
            out.append(buckets[key])
        b = buckets[key]
        for gid, g in d["gpudata"].items():
            n = b["_n"].get(gid, 0)
            cur = b["data"]["gpudata"].setdefault(gid, {})
            for k, v in g.items():
                if k == "memory" and isinstance(v, list) and v and v[0] is not None:
                    old = cur.get("memory")
                    cur["memory"] = v if not old or old[0] is None or v[0] > old[0] else old
                elif k == "temperature" and isinstance(v, (int, float)):
                    cur[k] = max(cur.get(k, v), v)
                elif k in ("power", "load") and isinstance(v, (int, float)):
                    cur[k] = round((cur.get(k, 0) * n + v) / (n + 1), 3)
                    if k == "power":
                        cur["power_peak"] = max(cur.get("power_peak", v), v)
                else:
                    cur.setdefault(k, v)
            b["_n"][gid] = n + 1
    for b in buckets.values():
        del b["_n"]
    return out


def split_gpu(events: list[dict]) -> tuple[list[dict], list[list]]:
    """The GPU sample events out of the stream, as GPU_COLUMNS rows: they are most of a .data file's bytes."""
    keep, rows = [], []
    for e in events:
        d = e.get("data")
        if (e.get("event") == "data" and isinstance(d, dict) and isinstance(d.get("gpudata"), dict)
                and set(d) <= {"task", "time", "gpudata"}):
            for gid, g in d["gpudata"].items():
                mem = g.get("memory") if isinstance(g.get("memory"), list) else [None, None]
                rows.append([d.get("time"), d.get("task") or "", gid, mem[0], mem[1] if len(mem) > 1 else None,
                             g.get("load"), g.get("temperature"), g.get("power"), g.get("power_peak", g.get("power"))])
        else:
            keep.append(e)
    return keep, rows


def write_gpu(rows: list[list], dest: str, like: str) -> None:
    with open(dest, "w") as f:
        f.write("\t".join(GPU_COLUMNS) + "\n")
        for r in rows:
            f.write("\t".join("" if v is None else str(v) for v in r) + "\n")
    shutil.copystat(like, dest)


def gpu_path(data_path: str) -> str:
    return data_path[:-len(".data")] + ".gpu.tsv"


def prune_tsv(src: str, dest: str, keep: tuple) -> None:
    """A nodemon file with only the `keep` columns (the ones it has)."""
    with open(src, errors="replace") as f:
        lines = f.read().split("\n")
    head = lines[0].split("\t")
    idx = [head.index(c) for c in keep if c in head]
    out = []
    for line in lines:
        if not line:
            continue
        cells = line.split("\t")
        out.append("\t".join(cells[i] if i < len(cells) else "" for i in idx))
    tmp = dest + ".tmp"
    with open(tmp, "w") as f:
        f.write("\n".join(out) + "\n")
    shutil.copystat(src, tmp)
    os.replace(tmp, dest)


VLLM_VERSION = re.compile(r"(?:vLLM API server )?version (\d+\.\d+\.\d+[\w.+-]*)")


def stack(folder: str) -> dict:
    """The software each deployment ran with, from the run's own events: its engine and engine version (vLLM's
    banner), torch and CUDA / HIP, the kernel, and the milabench commit. Plus the run's most common values."""
    per = {}
    for path in sorted(glob.glob(os.path.join(folder, "*.data"))):
        name = os.path.basename(path)
        entry = name.split(".")[0]
        e = per.setdefault(entry, {})
        with open(path, errors="replace") as f:
            for line in f:
                if '"event":"meta"' in line or '"event": "meta"' in line:
                    d = (json.loads(line).get("data") or {})
                    pt, mb, os_ = d.get("pytorch") or {}, d.get("milabench") or {}, d.get("os") or {}
                    for k, v in (("torch", pt.get("torch")), ("cuda", pt.get("cuda")), ("hip", pt.get("hip")),
                                 ("kernel", os_.get("release")), ("milabench", mb.get("tag"))):
                        if v:
                            e.setdefault(k, v)
                elif ".server." in name and "version" in line and (m := VLLM_VERSION.search(line)):
                    e.setdefault("vllm", m[1])
    run = {}
    for key in ("vllm", "torch", "cuda", "hip", "kernel", "milabench"):
        seen = Counter(e[key] for e in per.values() if e.get(key))
        if seen:
            run[key] = seen.most_common(1)[0][0]
    return {"run": run, "deployments": {k: v for k, v in sorted(per.items()) if v}}


def slim(dest: str, stack_from: str | None = None) -> dict:
    """An export made before the GPU samples moved out of the .data files: convert it in place."""
    st = Counter()
    for path in sorted(glob.glob(os.path.join(dest, "*.data"))):
        events = read(path)
        keep, rows = split_gpu(events)
        if rows:
            st["in_bytes"] += os.path.getsize(path)
            write_gpu(rows, gpu_path(path), path)
            tmp = path + ".tmp"
            write_events(keep, tmp, path)
            os.replace(tmp, path)
            st["out_bytes"] += os.path.getsize(path) + os.path.getsize(gpu_path(path))
            st["files"] += 1
    for kind, cols in NODEMON_COLUMNS.items():
        for path in glob.glob(os.path.join(dest, "nodemon", "*", "nodes", f"*.{kind}.tsv")):
            prune_tsv(path, path, cols)
            st["nodemon"] += 1
    json.dump(stack(stack_from or dest), open(os.path.join(dest, "report", "stack.json"), "w"), indent=1)
    return st


def consolidate(events: list[dict]) -> tuple[list[dict], int]:
    parts = attempts(events)
    if len(parts) <= 1:
        return events, len(parts)
    last = parts[-1]
    data = [e.get("data") for e in last if e.get("event") == "data" and isinstance(e.get("data"), dict)]
    have_evals = {eval_key(d["eval_summary"]) for d in data if isinstance(d.get("eval_summary"), dict)}
    have = {k for k in SUMMARIES if any(k in d for d in data)}
    carried, seen = [], set()
    for part in reversed(parts[:-1]):  # newest earlier attempt first: the one report.py's merge would keep
        for e in reversed(part):
            d = e.get("data")
            if e.get("event") != "data" or not isinstance(d, dict):
                continue
            ev = d.get("eval_summary")
            if isinstance(ev, dict) and eval_key(ev) not in have_evals and eval_key(ev) not in seen:
                seen.add(eval_key(ev))
                carried.append(e)
            for k in SUMMARIES:
                if k in d and k not in have:
                    have.add(k)
                    carried.append(e)
    carried.sort(key=lambda e: (e.get("data") or {}).get("time") or 0)
    # earlier summaries go right after the last attempt's start, before its own (report.py: the last one wins)
    at = next((i + 1 for i, e in enumerate(last) if e.get("event") == "start"), len(last))
    return last[:at] + carried + last[at:], len(parts)


def write_events(events: list[dict], dest: str, like: str) -> None:
    with open(dest, "w") as f:
        for e in events:
            f.write(json.dumps(e, separators=(",", ":")) + "\n")
    shutil.copystat(like, dest)  # report.py reads a file touched in the last 15 min as still running


def copy(src: str, dest: str) -> None:
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copy2(src, dest)


def export_data(src: str, dest: str) -> dict:
    stats = Counter()
    for path in sorted(glob.glob(os.path.join(src, "*.data"))):
        events = read(path)
        cfg = next((e.get("data") for e in events if e.get("event") == "config"), None) or {}
        if "server" in (cfg.get("tag") or []):  # a server restarted for a rerun: each attempt served passes kept
            merged, n = events, 1
        else:
            merged, n = consolidate(events)
        lean, gpu = split_gpu(per_second(lean_lines(merged)))
        stats["files"] += 1
        stats["multi"] += n > 1
        stats["in_bytes"] += os.path.getsize(path)
        out = os.path.join(dest, os.path.basename(path))
        write_events(lean, out, path)
        if gpu:
            write_gpu(gpu, gpu_path(out), path)
            stats["out_bytes"] += os.path.getsize(gpu_path(out))
        stats["out_bytes"] += os.path.getsize(out)
    return stats


def export_nodemon(src: str, dest: str) -> int:
    n = 0
    for path in glob.glob(os.path.join(src, "nodemon", "*", "nodes", "*.tsv")):
        kind = path.rsplit(".", 2)[-2]
        if kind in NODEMON_COLUMNS:
            out = os.path.join(dest, os.path.relpath(path, src))
            os.makedirs(os.path.dirname(out), exist_ok=True)
            prune_tsv(path, out, NODEMON_COLUMNS[kind])
            n += 1
    return n


def export_qualitybench(src: str, dest: str) -> int:
    n = 0
    for qbdir in glob.glob(os.path.join(src, "*.qualitybench")):
        rel = os.path.relpath(qbdir, src)
        for f in glob.glob(os.path.join(qbdir, "*.thinking-on.json")):
            copy(f, os.path.join(dest, rel, os.path.basename(f)))
        for qb in glob.glob(os.path.join(qbdir, "*.qb")):
            out = os.path.join(dest, os.path.relpath(qb, src))
            for name in ("state.json", os.path.join("timing", "lcb.jsonl")):
                if os.path.exists(os.path.join(qb, name)):
                    copy(os.path.join(qb, name), os.path.join(out, name))
            graded = os.path.join(qb, "lcb", "custom_codegeneration_output_eval_all.json")
            if os.path.exists(graded):
                try:
                    slim = [{"question_id": e["question_id"], "graded_list": (e.get("graded_list") or [])[:1]}
                            for e in json.load(open(graded))]
                    os.makedirs(os.path.join(out, "lcb"), exist_ok=True)
                    json.dump(slim, open(os.path.join(out, "lcb", os.path.basename(graded)), "w"))
                except (ValueError, KeyError) as exc:
                    print(f"  skip {graded}: {exc}")
            log = os.path.join(qb, "run.log")
            if os.path.exists(log):
                # the first line (its clock vs the client's start: the timezone) and each task's start, score, end
                lines = [l for i, l in enumerate(open(log, errors="replace"))
                         if re.match(r"\[[\d-]+ [\d:]+\] (qualitybench |\S+: (start|done in|\d+/\d+ correct))", l)]
                os.makedirs(out, exist_ok=True)
                with open(os.path.join(out, "run.log"), "w") as f:
                    f.writelines(lines)
            n += 1
    return n


def export_terminalbench(src: str, dest: str) -> int:
    n = 0
    # terminalbench.yaml's homelab-tb2-<model> and, since the one-entry-per-deployment configs, the model entry's
    # own terminalbench pass (homelab-vllm-<model>.terminalbench.terminalbench): the same job layout
    for folder in glob.glob(os.path.join(src, "homelab-*.terminalbench.terminalbench")):
        bench = os.path.basename(folder).split(".")[0]
        if bench.endswith("-tbsmoke"):
            continue
        rel = os.path.relpath(folder, src)
        if os.path.exists(os.path.join(folder, "trials.jsonl")):
            copy(os.path.join(folder, "trials.jsonl"), os.path.join(dest, rel, "trials.jsonl"))
        job = os.path.join(folder, bench + ".terminalbench")
        for f in [os.path.join(job, "result.json")] + glob.glob(os.path.join(job, "*", "result.json")):
            if os.path.exists(f):
                copy(f, os.path.join(dest, os.path.relpath(f, src)))
                n += 1
    return n


def export_swebench(src: str, dest: str) -> int:
    """Each finished SWE-bench pass's per-task results (<bench>.swebench.swebench/instances.jsonl), with each
    task's agent time from its trajectory: the first and last model reply's timestamps (start, end, agent_s). The
    trajectories themselves (the whole conversation, MBs) stay behind."""
    n = 0
    for folder in glob.glob(os.path.join(src, "homelab-*.swebench.swebench")):
        listing = os.path.join(folder, "instances.jsonl")
        if not os.path.exists(listing):  # still running: instances.jsonl is written at the end
            continue
        out = []
        for line in open(listing):
            try:
                inst = json.loads(line)
            except ValueError:
                continue
            iid = inst.get("instance_id")
            stamps = []
            for traj in glob.glob(os.path.join(folder, "trajectories", str(iid), "*.traj.json")):
                try:
                    msgs = json.load(open(traj)).get("messages") or []
                except (OSError, ValueError):
                    continue
                stamps += [m["extra"]["timestamp"] for m in msgs
                           if isinstance(m.get("extra"), dict) and isinstance(m["extra"].get("timestamp"), (int, float))]
            if stamps:
                inst.update(start=min(stamps), end=max(stamps), agent_s=round(max(stamps) - min(stamps), 1))
            out.append(inst)
        target = os.path.join(dest, os.path.relpath(folder, src), "instances.jsonl")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w") as f:
            f.writelines(json.dumps(i, separators=(",", ":")) + "\n" for i in out)
        n += 1
    return n


def publish_media(src_file: str, dest_dir: str) -> str:
    """The file as the report publishes it (report_html._publish_sample), into dest_dir: its new name."""
    tmp = os.path.join(dest_dir, ".publish")
    _, rel = rh._publish_sample(src_file, tmp, "x")
    name = os.path.basename(rel)
    os.replace(os.path.join(tmp, rel), os.path.join(dest_dir, name))
    shutil.rmtree(tmp, ignore_errors=True)
    return name


def export_outputs(src: str, dest: str, rows: list[dict]) -> Counter:
    stats = Counter()
    for folder in sorted(glob.glob(os.path.join(src, "*.outputs"))):
        out = os.path.join(dest, os.path.basename(folder))
        os.makedirs(out, exist_ok=True)
        renamed = {}
        for f in sorted(os.listdir(folder)):
            path = os.path.join(folder, f)
            if os.path.splitext(f)[1].lower() in rh.GEN_KINDS:
                renamed[f] = publish_media(path, out)
                stats["media"] += 1
        for f in sorted(os.listdir(folder)):
            if f.endswith(".json"):  # prompts.json / texts.json: keyed by output file name
                try:
                    data = json.load(open(os.path.join(folder, f)))
                except ValueError:
                    continue
                if isinstance(data, dict):
                    data = {renamed.get(k, k): v for k, v in data.items()}
                json.dump(data, open(os.path.join(out, f), "w"), indent=1)
    # benches that kept no outputs (older ComfyUI runs): their samples from ComfyUI's output folder
    for r in rows:
        bench = r["bench"]
        if os.path.isdir(os.path.join(src, f"{bench}.outputs")) or "." in bench:
            continue
        found = rh._samples(src, r, 8)
        if not found:
            continue
        out = os.path.join(dest, f"{bench}.outputs")
        os.makedirs(out, exist_ok=True)
        for f in found:
            publish_media(f, out)
            stats["gallery"] += 1
    return stats


def export_inputs(src: str, dest: str) -> None:
    workflows = set()
    for path in glob.glob(os.path.join(src, "*.data")):
        wf = rh._bench_argv(src, os.path.basename(path).split(".")[0]).get("--workflow")
        if wf:
            workflows.add(wf)
    for wf in sorted(workflows):
        f = os.path.join(MILABENCH_SRC, "benchmarks", "comfyui", wf)
        if os.path.exists(f):
            copy(f, os.path.join(dest, "inputs", "comfyui", wf))
    edits = os.path.join(MILABENCH_SRC, "benchmate", "benchmate", "benchserve", "data", "edits")
    if os.path.isdir(edits):
        shutil.copytree(edits, os.path.join(dest, "inputs", "edits"), dirs_exist_ok=True)
    sys.path.insert(0, os.path.join(MILABENCH_SRC, "benchmate"))
    try:
        from benchmate.prompts import IMAGE_PROMPTS
        json.dump(list(IMAGE_PROMPTS), open(os.path.join(dest, "inputs", "image_prompts.json"), "w"), indent=1)
    except ImportError as exc:
        print(f"  no image prompts: {exc}")


def provenance(dest: str) -> dict:
    """The milabench commit each benchmark ran with (the code changed during the run): commit -> benches."""
    out = {}
    for path in sorted(glob.glob(os.path.join(dest, "*.data"))):
        with open(path, errors="replace") as f:
            for line in f:
                if '"event":"meta"' not in line:
                    continue
                mb = (json.loads(line).get("data") or {}).get("milabench") or {}
                if mb.get("commit"):
                    e = out.setdefault(mb["commit"], {"tag": mb.get("tag"), "branch": mb.get("branch"),
                                                      "date": mb.get("date"), "benches": []})
                    bench = os.path.basename(path).split(".0.")[0]
                    if bench not in e["benches"]:
                        e["benches"].append(bench)
                break
    json.dump(dict(sorted(out.items(), key=lambda kv: kv[1]["date"] or "")), open(os.path.join(dest, "report", "provenance.json"), "w"), indent=1)
    return out


def export_report_state(src: str, dest: str, rows: list[dict]) -> None:
    os.makedirs(os.path.join(dest, "report"), exist_ok=True)
    for name in ("plan.json", "gguf_sizes.json", "kv_capacity.json"):
        if os.path.exists(os.path.join(src, "report", name)):
            copy(os.path.join(src, "report", name), os.path.join(dest, "report", name))
    if os.path.exists(os.path.join(src, "kv_capacity.json")):
        copy(os.path.join(src, "kv_capacity.json"), os.path.join(dest, "kv_capacity.json"))
    if os.path.exists(os.path.join(src, "memguard.log")):
        copy(os.path.join(src, "memguard.log"), os.path.join(dest, "memguard.log"))
    # the logs' local time stamps: this machine's time zone at the run's start (report.py use_clock)
    start = min((r["start"] for r in rows if r.get("start")), default=time.time())
    json.dump({"utc_offset_s": time.localtime(start).tm_gmtoff, "zone": time.strftime("%Z", time.localtime(start))},
              open(os.path.join(dest, "report", "clock.json"), "w"))
    q = os.path.join(MILABENCH_BASE, "homelab-quarantine.json")
    if os.path.exists(q):
        copy(q, os.path.join(dest, "report", "quarantine.json"))
    # model sizes: the run's report has them for models since deleted from the cache; the cache for the rest
    sizes = {}
    for r in rows:
        if len(r.get("models") or []) == 1 and r.get("disk_gb"):
            sizes[r["models"][0]] = r["disk_gb"]
    for r in rows:
        for m in r.get("models") or []:
            if m not in sizes and (gb := rp.disk_gb(m)):
                sizes[m] = round(gb, 2)
    json.dump(dict(sorted(sizes.items())), open(os.path.join(dest, "report", "disk_gb.json"), "w"), indent=1)


HOME = os.path.expanduser("~")
LAN_IP = re.compile(r"\b(?:10|192\.168|172\.(?:1[6-9]|2\d|3[01]))(?:\.\d{1,3}){2,3}\b")


def scrub(dest: str) -> int:
    """The repository is public: the user's home folder becomes ~ and LAN addresses <lan-ip>, in every text file."""
    n = 0
    for root, _, names in os.walk(dest):
        for name in names:
            if not name.endswith((".data", ".log", ".json", ".jsonl", ".tsv")):
                continue
            path = os.path.join(root, name)
            text = open(path, errors="surrogateescape").read()
            clean = LAN_IP.sub("<lan-ip>", text.replace(HOME, "~"))
            if clean != text:
                st = os.stat(path)
                with open(path, "w", errors="surrogateescape") as f:
                    f.write(clean)
                os.utime(path, (st.st_atime, st.st_mtime))  # report.py reads recent files as running
                n += 1
    return n


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("src", help="the run folder ($MILABENCH_BASE/runs/<run>); with --slim, the export to convert")
    parser.add_argument("dest", nargs="?", help="the export (runs/<machine>/<run> in this repository)")
    parser.add_argument("--force", action="store_true", help="replace dest")
    parser.add_argument("--slim", action="store_true",
                        help="convert an older export in place: GPU samples to <file>.gpu.tsv, nodemon pruned, stack.json")
    parser.add_argument("--stack-from", help="with --slim: read the software versions from this milabench run folder")
    args = parser.parse_args(argv)
    if args.slim:
        st = slim(os.path.abspath(args.src), args.stack_from)
        print(f"slimmed: {st['files']} data files {st['in_bytes'] / 1e6:.0f} MB -> {st['out_bytes'] / 1e6:.0f} MB, "
              f"{st['nodemon']} nodemon files pruned, report/stack.json written")
        return
    if not args.dest:
        parser.error("dest is required")
    src, dest = os.path.abspath(args.src), os.path.abspath(args.dest)
    if os.path.exists(dest):
        if not args.force:
            sys.exit(f"{dest} exists (--force replaces it)")
        shutil.rmtree(dest)
    os.makedirs(dest)
    rows = json.load(open(os.path.join(src, "report", "report.json")))

    s = export_data(src, dest)
    print(f"data: {s['files']} files ({s['multi']} with reruns consolidated), "
          f"{s['in_bytes'] / 1e6:.0f} MB -> {s['out_bytes'] / 1e6:.1f} MB")
    print(f"nodemon: {export_nodemon(src, dest)} files")
    print(f"qualitybench: {export_qualitybench(src, dest)} runs")
    print(f"terminalbench: {export_terminalbench(src, dest)} result files")
    print(f"swebench: {export_swebench(src, dest)} runs with per-task times")
    m = export_outputs(src, dest, rows)
    print(f"outputs: {m['media']} media files, {m['gallery']} gallery samples from ComfyUI's output folder")
    export_inputs(src, dest)
    export_report_state(src, dest, rows)
    print(f"scrubbed: {scrub(dest)} files (home folder, LAN addresses)")
    print(f"provenance: {len(provenance(dest))} milabench commits")
    json.dump(stack(src), open(os.path.join(dest, "report", "stack.json"), "w"), indent=1)  # versions: the raw logs have them
    import migrate_layout  # a run made with the old configs: into the current layout, the one the report reads
    notes = migrate_layout.migrate(dest, apply=True)
    print(f"layout: {notes[-1]}")
    size = subprocess.run(["du", "-sh", dest], capture_output=True, text=True).stdout.split()[0]
    print(f"-> {dest} ({size})")


if __name__ == "__main__":
    main()
