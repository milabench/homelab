"""The machines (hardware/<id>/hardware.toml) and their runs (runs/<id>/<run>/), and a machine's current view: for
each benchmark, its result from the newest run that measured it.

A run is one campaign on one machine: a batch of new models, or the same models on a new version of the stack. The
pages show a machine's current view; older results stay in their runs (LLM › Serving Stacks compares them).

The view is a folder of links to the winning files of each run, with the runs' report state merged, so report.py
and report_html.py read it like a single run.
"""

from __future__ import annotations

import glob
import json
import os
import tempfile
import tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HARDWARE = os.path.join(ROOT, "hardware")
RUNS = os.path.join(ROOT, "runs")


def load_machines(hardware: str = HARDWARE, runs: str = RUNS) -> list[dict]:
    """Every hardware/<id>/hardware.toml, with "runs": its run folders that have a report, oldest first."""
    out = []
    for path in sorted(glob.glob(os.path.join(hardware, "*", "hardware.toml"))):
        with open(path, "rb") as f:
            m = tomllib.load(f)
        m["id"] = os.path.basename(os.path.dirname(path))
        m.setdefault("short", m["id"])
        m["runs"] = machine_runs(os.path.join(runs, m["id"]))
        out.append(m)
    out.sort(key=lambda m: (not m["runs"], m["id"]))
    return out


def machine_runs(folder: str) -> list[str]:
    """The runs of a machine, oldest first (by their first result)."""
    found = []
    for d in glob.glob(os.path.join(folder, "*", "report", "report.json")):
        run = os.path.dirname(os.path.dirname(d))
        rows = json.load(open(d))
        found.append((min((r["start"] for r in rows if r.get("start")), default=0), run))
    return [run for _, run in sorted(found)]


def split(bench: str) -> str:
    return bench.split(".")[0]


def owner(name: str, benches: list[str], entries: list[str]) -> tuple[str, str] | None:
    """Which benchmark (or deployment, for its server logs) a run folder's file belongs to: the longest match."""
    hit = max((b for b in benches if name == b or name.startswith(b + ".")), key=len, default=None)
    if hit:
        return "bench", hit
    hit = max((e for e in entries if name == e or name.startswith(e + ".")), key=len, default=None)
    return ("entry", hit) if hit else None


SHARED = {"nodemon", "report", "inputs", "memguard.log", "kv_capacity.json"}

# Quality is the model's, not the machine's: a score measured on one machine stands for every machine. The passes
# that only score (no throughput of their own), and the entries that only run them (llama.cpp's -quality, -bfcl).
QUALITY_PASSES = {"quality", "vqa", "ruler", "needle", "bfcl-ext", "bfcl-lat", "swebench", "terminalbench"}
QUALITY_ENTRIES = ("-quality", "-bfcl")
# what a quality row measures of its machine (time, energy, memory): dropped from another machine's row
MACHINE_KEYS = ("work_s", "duration_s", "swebench.agent_hours", "swebench.solved_per_hour", "power_", "energy",
                "temp_", "mem_", "node_mem", "disk_gb")


def is_quality(r: dict) -> bool:
    """A row that scores the model: a scoring pass, or an entry that only runs those"""
    entry, _, pass_ = r["bench"].partition(".")
    return pass_ in QUALITY_PASSES or (not pass_ and entry.endswith(QUALITY_ENTRIES))


def scores_only(r: dict, machine: str) -> dict:
    return {k: v for k, v in r.items() if not k.startswith(MACHINE_KEYS)} | {"machine": machine}


def build_view(runs: list[str], dest: str | None = None, machine: str | None = None,
               quality_from: list[tuple[str, str]] = ()) -> tuple[str, list[dict]]:
    """The current view of a machine's runs in `dest` (a new temporary folder by default): its path and its rows.
    Each benchmark's row and files come from the newest run that has it; a deployment's server logs from the newest
    run that has one of its benchmarks. Monitoring sessions, inputs and report state are merged.

    `quality_from`: (machine, run) of the other machines. A quality row (is_quality) finished on one of them that is
    newer than the machine's own, or that the machine does not have, joins the view with its files, its scores only
    (scores_only). Every row says its machine ("machine")."""
    if dest is None:
        dest = os.path.join(tempfile.mkdtemp(prefix="homelab-view-"), os.path.basename(runs[-1]))
    os.makedirs(os.path.join(dest, "report"), exist_ok=True)
    rows_of = {run: json.load(open(os.path.join(run, "report", "report.json"))) for run in runs}
    bench_run, entry_run = {}, {}
    for run in runs:  # oldest first: a newer run overrides
        for r in rows_of[run]:
            bench_run[r["bench"]] = run
            entry_run[split(r["bench"])] = run
    rows = [r for run in runs for r in rows_of[run] if bench_run[r["bench"]] == run]
    if machine:
        rows = [dict(r, machine=machine) for r in rows]
    # quality from the other machines: the newest finished score of each quality row, whichever machine ran it
    own = {r["bench"]: r for r in rows if is_quality(r)}
    pooled = {}
    for other, run in quality_from:
        for r in json.load(open(os.path.join(run, "report", "report.json"))):
            if not is_quality(r) or r.get("status") != "ok":
                continue
            mine = own.get(r["bench"])
            if mine and mine.get("status") == "ok" and (mine.get("start") or 0) >= (r.get("start") or 0):
                continue  # the machine's own score is as new
            if r["bench"] in pooled and (pooled[r["bench"]][2].get("start") or 0) >= (r.get("start") or 0):
                continue
            pooled[r["bench"]] = (other, run, r)
    if pooled:
        rows = [r for r in rows if r["bench"] not in pooled] + [scores_only(r, o) for o, _, r in pooled.values()]

    for run in runs:
        benches = [r["bench"] for r in rows_of[run]]
        entries = sorted({split(b) for b in benches})
        for name in os.listdir(run):
            if name in SHARED or name.endswith(".log"):
                continue
            who = owner(name, benches, entries)
            if who is None:
                win = run == runs[-1] or not any(os.path.exists(os.path.join(r, name)) for r in runs[runs.index(run) + 1:])
            elif who[0] == "bench":
                win = bench_run.get(who[1]) == run
            else:
                win = entry_run.get(who[1]) == run
            if win:
                link(os.path.join(run, name), os.path.join(dest, name))
        for session in glob.glob(os.path.join(run, "nodemon", "*")):  # every monitoring session of every run
            target = os.path.join(dest, "nodemon", os.path.basename(session))
            if os.path.exists(target):
                target += "-" + os.path.basename(run)
            link(session, target)
        for path in glob.glob(os.path.join(run, "inputs", "**", "*"), recursive=True):
            if os.path.isfile(path):  # the newest run's copy of each input
                target = os.path.join(dest, os.path.relpath(path, run))
                if os.path.lexists(target):
                    os.remove(target)
                link(path, target)
        if os.path.exists(os.path.join(run, "kv_capacity.json")):
            merge_json(os.path.join(run, "kv_capacity.json"), os.path.join(dest, "kv_capacity.json"))
        for name in ("quarantine.json", "gguf_sizes.json", "kv_capacity.json", "disk_gb.json", "provenance.json"):
            if os.path.exists(os.path.join(run, "report", name)):
                merge_json(os.path.join(run, "report", name), os.path.join(dest, "report", name))
        for name in ("plan.json", "clock.json"):  # the newest run's
            if os.path.exists(os.path.join(run, "report", name)):
                if os.path.lexists(os.path.join(dest, "report", name)):
                    os.remove(os.path.join(dest, "report", name))
                link(os.path.join(run, "report", name), os.path.join(dest, "report", name))
    for bench, (_, run, _) in pooled.items():  # a pooled row's own files (its .data, its client logs)
        for name in os.listdir(run):
            if name == bench or name.startswith(bench + "."):
                link(os.path.join(run, name), os.path.join(dest, name))
    with open(os.path.join(dest, "memguard.log"), "w") as out:
        for run in runs:
            if os.path.exists(os.path.join(run, "memguard.log")):
                out.write(open(os.path.join(run, "memguard.log")).read())
    json.dump(rows, open(os.path.join(dest, "report", "report.json"), "w"))
    return dest, rows


def link(src: str, dest: str) -> None:
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if os.path.lexists(dest):
        os.remove(dest)
    os.symlink(os.path.abspath(src), dest)


def merge_json(src: str, dest: str) -> None:
    """dest ← dest updated with src (dicts; a newer run's entries win)."""
    old = json.load(open(dest)) if os.path.exists(dest) else {}
    new = json.load(open(src))
    if isinstance(old, dict) and isinstance(new, dict):
        old.update(new)
        new = old
    json.dump(new, open(dest, "w"), indent=1)


def stack_label(run: str) -> str:
    """The run's software in a few words, from report/stack.json: the engine and torch versions."""
    path = os.path.join(run, "report", "stack.json")
    if not os.path.exists(path):
        return os.path.basename(run)
    s = json.load(open(path)).get("run", {})
    bits = [f"vLLM {s['vllm']}" if s.get("vllm") else "", f"torch {s['torch']}" if s.get("torch") else ""]
    return " · ".join(b for b in bits if b) or os.path.basename(run)


if __name__ == "__main__":  # make runs
    for m in load_machines():
        print(f"{m['id']} ({m['name']}, {m.get('status', '?')}): {len(m['runs'])} run(s)")
        for r in m["runs"]:
            print(f"  {os.path.relpath(r, ROOT)}  {stack_label(r)}")
