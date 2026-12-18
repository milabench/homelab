#!/usr/bin/env python
"""Homelab run report: one row per benchmark (and per client pass) of a run, for the weekly / monthly report.

    python scripts/homelab/report.py $MILABENCH_BASE/runs/<run> [--out DIR]

Writes ``<out>/report.json`` (every row, every field), ``report.csv`` and ``report.md`` (the summary tables).
Per row:

  model, engine, disk_gb       models it serves / loads (server argv, client --model, ComfyUI --model) and
                               their size in the Hugging Face cache (HF_HUB_CACHE)
  status                       ok / failed (return code) / killed (memguard: out of memory)
  throughput                   serving passes: output / total tok/s, request/s, TTFT / TPOT / ITL p50 and p99
                               (pass_summary); others: their rate metric (img/s, items/s)
  accuracy                     QualityBench / lm-eval tasks (eval_summary), SWE-bench agent (agent_summary)
  memory                       peak used memory over the bench (milabench's GPU samples; on unified memory
                               this is the machine's memory), vLLM's weights / KV cache / max context from the
                               server log (torch allocator), the node's peak (nodemon)
  power                        mean / peak GPU power, peak temperature, energy (NVML energy counter from
                               nodemon when present, else power integrated over the samples), tokens per joule
Stdlib only.
"""

from __future__ import annotations

import ast
import argparse
import csv
import glob
import json
import os
import re
import statistics
import time
from collections import defaultdict

# --- reading ----------------------------------------------------------------------------------------


def events(path):
    with open(path, errors="replace") as f:
        for line in f:
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue


def model_ids(cfg: dict) -> list[str]:
    """HF repos a bench loads: positional server model, --model / --model-path, drafters, ComfyUI files."""
    ids = []

    def add(value):
        if isinstance(value, str) and re.fullmatch(r"[\w.-]+/[\w.-]+", value) and value not in ids:
            ids.append(value)

    for section in ("server", "client"):
        argv = (cfg.get(section) or {}).get("argv") or {}
        for key, value in argv.items():
            if value is True and "/" in key and not key.startswith("-"):
                add(key)
            elif key in ("--model", "--model-path", "--tokenizer", "--repo", "--speculative-draft-model-path"):
                add(value)
            elif key == "--speculative-config":
                try:
                    add(json.loads(value).get("model"))
                except (json.JSONDecodeError, AttributeError, TypeError):  # TypeError: set to null to turn it off
                    pass
    # single-pack benches: --model is an HF id, or ComfyUI's dest:repo:file (one or a list)
    model = (cfg.get("argv") or {}).get("--model")
    for spec in [model] if isinstance(model, str) else model or []:
        add(spec.split(":")[1] if isinstance(spec, str) and spec.count(":") >= 2 else spec)
    return ids


QUANT_TAGS = {"fp8": "FP8", "nvfp4": "NVFP4", "mxfp4": "MXFP4", "awq": "AWQ 4-bit", "w8a8": "INT8 W8A8",
              "bf16": "BF16", "gguf": "GGUF"}


def flavor(cfg: dict) -> str:
    """What kind of benchmark an entry is, by the name of the pack it used to have: its definition folder, except
    for benchmarks/serving (its client kind, requirements set and passes: omni, omni_edit, tts, decision, docparse,
    vlm, retrieval, or serving) and ComfyUI's --edits (comfyui_edit). Runs from before the merge carry the old
    folders: the same names."""
    definition = os.path.basename(str(cfg.get("definition", "")).rstrip("/"))
    argv = cfg.get("argv") or {}
    if definition == "comfyui":
        return "comfyui_edit" if argv.get("--edits") else "comfyui"
    if definition != "serving":
        return definition
    client = cfg.get("client") or {}
    client_argv = client.get("argv") or {}
    passes = client.get("passes") or []
    if client.get("kind") == "images":
        return "omni_edit" if client_argv.get("--task") == "edit" else "omni"
    if client.get("kind") == "speech":
        return "tts"
    if cfg.get("requirements") == "decision" or (cfg.get("server") or {}).get("backend") == "systemone":
        return "decision"
    keys = {key for spec in passes for key in spec}
    datasets = {(spec.get("argv") or {}).get("--dataset-name") for spec in passes} | {client_argv.get("--dataset-name")}
    if "docparse" in keys:
        return "docparse"
    if "retrieval" in keys or client_argv.get("--backend") in ("openai-embeddings", "vllm-rerank"):
        return "retrieval"
    if "vqa" in keys or "custom_image" in datasets:
        return "vlm"
    return "serving"


def describe(cfg: dict) -> dict:
    """What a benchmark runs, in words: engine, precision, workload, and what its rate counts."""
    definition = flavor(cfg)
    tags = set(cfg.get("tags") or [])
    argv = cfg.get("argv") or {}
    server = (cfg.get("server") or {}).get("argv") or {}
    client = (cfg.get("client") or {}).get("argv") or {}
    out = {}
    if definition == "serving":
        backend = (cfg.get("server") or {}).get("backend", "vllm")
        # SGLang entries run the server from a container command (sglang.launch_server), without `backend: sglang`
        if "sglang" in tags or any("sglang" in str(c) for c in (cfg.get("server") or {}).get("command") or []):
            backend = "sglang"
        out["engine"] = {"vllm": "vLLM", "sglang": "SGLang", "atom": "ATOM"}.get(backend, "vLLM")
        # no quant tag (the SGLang entries): the quantization named in the checkpoint, e.g. gemma-4-31B-it-NVFP4
        model = str(server.get("--model-path") or server.get("--model") or client.get("--model") or "").lower()
        named = [v for k, v in QUANT_TAGS.items() if k not in ("gguf",) and re.search(rf"(^|[-_/]){k}($|[-_])", model)]
        precision = ([QUANT_TAGS[t] for t in sorted(tags) if t in QUANT_TAGS] or named[:1]
                     or [str(server.get("--dtype", "BF16")).upper()])
        if server.get("--quantization") == "fp8":
            precision = ["FP8 (quantized at load)"]
        spec = server.get("--speculative-config")
        out["precision"] = ", ".join(precision)
        out["workload"] = ("real-text prompts" if client.get("--real-text") else "random prompts") + \
            (f", speculative decoding ({json.loads(spec).get('method') or 'draft model'})" if spec else "") + \
            f", context {server.get('--max-model-len') or server.get('--context-length') or '?'}"
        out["metric"] = "output tokens/s, all streams"
    elif definition == "llamacpp":
        out["engine"] = f"llama.cpp ({server.get('--backend', '?')})"
        out["precision"] = "GGUF " + os.path.basename(str(server.get("--file", ""))).split("-00001")[0].rsplit("-", 1)[-1].replace(".gguf", "")
        out["workload"] = "QualityBench" if server.get("--mode") == "quality" else f"{server.get('--parallel', '?')} slots, real-text prompts"
        out["metric"] = "output tokens/s, all streams"
    elif definition == "inference":
        mode = argv.get("--mode")
        out["engine"] = "HF transformers generate()" if mode == "chat" else f"HF transformers ({mode})"
        out["precision"] = {"chat": "BF16", "whisper": "FP16", "flux": "BF16"}.get(mode, "?")
        out["workload"] = f"{argv.get('--dataset', '?')}, batch {str(argv.get('--batch_size', '?')).replace('auto_batch', 'auto ')}"
        out["metric"] = {"chat": "tokens/s, prompt + generated", "whisper": "audio samples/s"}.get(mode, "items/s")
    elif definition == "comfyui":
        out["engine"] = "ComfyUI"
        out["workload"] = os.path.basename(str(argv.get("--workflow", ""))).replace(".json", "")
        out["metric"] = "generations/s (images, clips or songs)"
    elif definition == "omni":
        out["engine"] = "vLLM-Omni"
        out["precision"] = "FP8 (quantized at load)" if server.get("--quantization") == "fp8" else "BF16"
        out["workload"] = f"{client.get('--task', '?')}, {client.get('--width', '?')}x{client.get('--height', '?')}, {client.get('--steps', '?')} steps"
        out["metric"] = "generations/s"
    elif definition == "unsloth":
        out["engine"] = "unsloth (LoRA fine-tune)"
        out["metric"] = "items/s"
    elif definition == "llm-finetune":
        qlora = argv.get("--load_in_4bit") or "qlora" in tags
        out["engine"] = "unsloth + TRL (" + ("QLoRA, 4-bit base" if qlora else "LoRA") + ")"
        out["workload"] = f"sequences of {argv.get('--seq_length', '?')} tokens, LoRA rank {argv.get('--lora_r', '?')}"
        out["metric"] = "training tokens/s"
    elif definition in ("kohya", "aitoolkit", "simpletuner"):
        out["engine"] = {"kohya": "kohya sd-scripts", "aitoolkit": "ai-toolkit", "simpletuner": "SimpleTuner"}[definition] + " (LoRA)"
        out["precision"] = str(argv.get("--mixed_precision", "?")).upper()
        out["workload"] = f"{argv.get('--steps', '?')} steps, batch {argv.get('--batch_size', '?')}, {argv.get('--resolution', '?')} px"
        out["metric"] = "images/s"
    elif definition in ("retrieval", "docparse", "vlm"):
        out["engine"] = "vLLM" + (" (pooling)" if definition == "retrieval" else "")
        precision = [QUANT_TAGS[t] for t in sorted(tags) if t in QUANT_TAGS]
        if server.get("--quantization") == "fp8":
            precision = ["FP8 (quantized at load)"]
        if precision:
            out["precision"] = ", ".join(precision)
    elif definition == "docparse_pipeline":
        out["engine"] = "classic OCR pipeline (no LLM)"
    elif definition == "tts":
        out["engine"] = "vLLM-Omni"
        out["metric"] = "seconds of audio per second"
    elif definition == "comfyui_edit":
        out["engine"] = "ComfyUI"
        out["workload"] = "image editing, " + os.path.basename(str(argv.get("--workflow", ""))).replace(".json", "")
        out["metric"] = "edits/s"
    elif definition == "omni_edit":
        out["engine"] = "vLLM-Omni"
        out["workload"] = "image editing"
        out["metric"] = "edits/s"
    # one deployment over several GPUs: vLLM tensor parallel (weights split) / data parallel (copies), llama.cpp's
    # layer split over the GPUs its --device lists
    tp, dp = int(server.get("--tensor-parallel-size", 1)), int(server.get("--data-parallel-size", 1))
    if tp * dp > 1:
        out.update(gpus=tp * dp, tensor_parallel=tp)
    elif len(devices := str(server.get("--device", "")).split(",")) > 1:
        out["gpus"] = len(devices)
    return out


def hf_cache() -> str:
    return os.environ.get("HF_HUB_CACHE") or os.path.join(os.environ.get("HF_HOME", os.path.expanduser("~/.cache/huggingface")), "hub")


_disk_cache = {}
_disk_known = {}  # <run>/report/disk_gb.json (export_run.py): sizes of models no longer in the cache


def disk_gb(repo: str) -> float | None:
    if repo in _disk_cache:
        return _disk_cache[repo]
    folder = os.path.join(hf_cache(), "models--" + repo.replace("/", "--"), "blobs")
    size = None
    if os.path.isdir(folder):
        size = sum(os.path.getsize(os.path.join(folder, f)) for f in os.listdir(folder)) / 1e9
    if not size:
        size = _disk_known.get(repo)
    _disk_cache[repo] = size
    return size


# vLLM's own accounting of the memory it reserved (torch allocator, per engine core)
VLLM_PATTERNS = {
    # SGLang's count too: "Load weight end. elapsed=174.59 s, ..., mem usage=56.84 GB" (its GB are GiB)
    "weights_gib": re.compile(r"(?:Model loading took |Load weight end\..*?mem usage=)([\d.]+) Gi?B"),
    "kv_cache_gib": re.compile(r"(?:Available KV cache memory: |reserved )([\d.]+) Gi?B(?: memory for KV Cache)?"),
    "kv_cache_tokens": re.compile(r"GPU KV cache size: ([\d,]+) tokens"),
    "max_concurrency_x": re.compile(r"Maximum concurrency for [\d,]+ tokens per request: ([\d.]+)x"),
    "cuda_graph_gib": re.compile(r"Graph capturing finished in .* took ([\d.]+) Gi?B"),
}


def server_memory(path: str) -> list[tuple[float, dict]]:
    """vLLM's memory accounting per server start (a rerun restarts the server and appends to its file):
    (start time, the first value of each pattern in that attempt)."""
    out = []
    for e in events(path):
        if e.get("event") == "start":
            out.append(((e.get("data") or {}).get("time") or 0, {}))
            continue
        if e.get("event") != "line" or not isinstance(e.get("data"), str) or not out:
            continue
        for key, pattern in VLLM_PATTERNS.items():
            if key not in out[-1][1] and (m := pattern.search(e["data"])):
                out[-1][1][key] = float(m.group(1).replace(",", ""))
    return out


def memory_at(attempts: list[tuple[float, dict]], t) -> dict:
    """The accounting of the server that was up at t: the last one started before it."""
    before = [mem for start, mem in attempts if t and start <= t]
    return before[-1] if before else (attempts[0][1] if attempts else {})


def nodemon_rows(run_dir: str, kind: str) -> list[dict]:
    rows = []
    for path in glob.glob(os.path.join(run_dir, "nodemon", "*", "nodes", f"*.{kind}.tsv")):
        with open(path) as f:
            for row in csv.DictReader(f, delimiter="\t"):
                # a crash leaves a half-written last line (NUL bytes): skip what does not parse
                if str(row.get("time_ms", "")).isdigit():
                    rows.append(row)
    rows.sort(key=lambda r: int(r["time_ms"]))
    return rows


# the work window: GPU energy while the benchmark worked, not while its model loaded or its answers were graded
VLLM_STATS = re.compile(r"(?:INFO|WARNING) (\d\d)-(\d\d) (\d\d):(\d\d):(\d\d) .*?Avg prompt throughput: ([\d.]+) tokens/s, "
                        r"Avg generation throughput: ([\d.]+) tokens/s(?:, Running: (\d+) reqs)?(?:, Waiting: (\d+) reqs)?")
QB_LINE = re.compile(r"^\[(\d{4})-(\d\d)-(\d\d) (\d\d):(\d\d):(\d\d)\] (?:qualitybench |(\S+): (start|\d+/\d+ correct))")
STATS_EVERY = 10.0  # vLLM logs its stats every 10 s while it has work


def _naive(y, mo, d, hh, mm, ss) -> float:
    """A log's local time stamp (vLLM, QualityBench) as epoch s, in the run machine's time zone (use_clock)."""
    return time.mktime((int(y), int(mo), int(d), int(hh), int(mm), int(ss), 0, 0, -1))


def use_clock(run_dir: str) -> None:
    """The logs' time stamps are the run machine's local time: an exported run says which (report/clock.json),
    so the report reads them right on any machine. Without it: this machine's time zone."""
    try:
        offset = json.load(open(os.path.join(run_dir, "report", "clock.json")))["utc_offset_s"]
    except (OSError, ValueError, KeyError):
        return
    os.environ["TZ"] = f"UTC{-offset // 3600:+d}" if offset % 3600 == 0 else f"UTC{-offset / 3600:+.2f}"
    time.tzset()


def merge(intervals):
    out = []
    for a, b in sorted(intervals):
        if out and a <= out[-1][1] + 1:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [tuple(x) for x in out]


_busy_cache = {}


def server_busy(path: str, lo: float, hi: float) -> list[tuple[float, float]]:
    """The intervals the vLLM server had work, within lo..hi (epoch s), from its stats lines (every 10 s while it
    works): a line with throughput covers the 10 s before it; one with requests running or waiting, the time to the
    next line (a long prefill can hold the engine for longer than 10 s between two lines)."""
    if path not in _busy_cache:
        anchor = year = None
        stats = []  # (t, did work in the last interval, has requests now)
        for e in events(path):
            kind, data = e.get("event"), e.get("data")
            if kind == "start" and anchor is None:
                anchor = data.get("time")
                year = time.gmtime(anchor).tm_year if anchor else None
            if kind != "line" or not isinstance(data, str) or anchor is None:
                continue
            m = VLLM_STATS.search(data)
            if m:
                mo, d, hh, mm, ss, prompt, gen, running, waiting = m.groups()
                stats.append((_naive(year, mo, d, hh, mm, ss), float(prompt) > 0 or float(gen) > 0,
                              int(running or 0) > 0 or int(waiting or 0) > 0))
        busy = []
        for i, (t, worked, pending) in enumerate(stats):
            if worked:
                busy.append((t - STATS_EVERY, t))
            if pending:
                busy.append((t, stats[i + 1][0] if i + 1 < len(stats) else t + STATS_EVERY))
        _busy_cache[path] = merge(busy)
    return merge([(max(a, lo), min(b, hi)) for a, b in _busy_cache[path] if min(b, hi) > max(a, lo)])


def qualitybench_tasks(folder: str, lo: float, hi: float) -> list[tuple[float, float]]:
    """QualityBench's tasks (run.log), each from its start to the log's next line (its score, or the next task when
    it failed), within lo..hi (epoch s). The grading of the replies is in it: the log has no line between."""
    out = []
    for log in glob.glob(os.path.join(folder, "*.qb", "run.log")):
        stamps = []
        for line in open(log, errors="replace"):
            m = QB_LINE.match(line)
            if not m:
                continue
            stamps.append((_naive(*m.groups()[:6]), m.group(8) == "start"))
        for (t, start), (t_next, _) in zip(stamps, stamps[1:]):
            if start and min(t_next, hi) > max(t, lo):
                out.append((max(t, lo), min(t_next, hi)))
    return merge(out)


class Energy:
    """The NVML energy counter (nodemon, 1 per second), interpolated: joules between any two instants."""

    def __init__(self, gpu_rows):
        import bisect
        self._bisect = bisect
        pts = [(int(r["time_ms"]) / 1000, num(r.get("energy_j"))) for r in gpu_rows]
        pts = [(t, e) for t, e in pts if e is not None]
        self.t = [t for t, _ in pts]
        self.e = [e for _, e in pts]

    def at(self, t: float):
        i = self._bisect.bisect_left(self.t, t)
        if i == 0 or i >= len(self.t) or self.t[i] - self.t[i - 1] > 5:
            return None  # outside the samples, or a gap (the monitor down)
        (t0, e0), (t1, e1) = (self.t[i - 1], self.e[i - 1]), (self.t[i], self.e[i])
        return e0 + (e1 - e0) * (t - t0) / (t1 - t0) if t1 > t0 else e0

    def over(self, intervals) -> float | None:
        total, seen = 0.0, False
        for a, b in intervals:
            ea, eb = self.at(a), self.at(b)
            if ea is not None and eb is not None and eb >= ea:
                total += eb - ea
                seen = True
        return total if seen else None


_times = {}


def window(rows, start, end):
    """The samples between start and end (epoch s); rows sorted by time (nodemon_rows): a binary search."""
    import bisect
    key = id(rows)
    if key not in _times or len(_times[key][1]) != len(rows):
        _times[key] = (rows, [int(r["time_ms"]) for r in rows])  # rows kept: id() stays theirs
    times = _times[key][1]
    return rows[bisect.bisect_left(times, start * 1000):bisect.bisect_right(times, end * 1000)]


def num(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


# --- one bench / pass ---------------------------------------------------------------------------------


TTS_KEYS = ("rtf_x", "ttfa_s", "ttft_s", "audio_seconds", "gen_seconds", "step_audio_x_realtime", "wer", "wer_words")
EVAL_KEYS = ("suite", "task", "thinking", "mode", "tier", "samples", "correct", "errors", "scores", "ci95", "timing",
             "latency", "concurrency", "bm25", "index_docs_per_s", "rerank_pairs_per_s", "corpus_docs", "scorer_error")
FT_KEYS = ("model", "qlora", "seq_length", "tokens_per_step", "lora_r", "trainable_params_m", "steps", "tokens",
           "seconds", "train_tokens_per_s", "step_time_s_p50", "step_time_s_p90", "weights_gib",
           "torch_peak_allocated_gib", "torch_peak_reserved_gib", "system_mem_peak_gib", "loss_start", "loss_end",
           "loss_drop", "loss_ok", "energy_j", "kwh_per_1m_tokens", "tokens_per_joule", "joules_per_token")


def gpu_samples(path: str) -> list[tuple]:
    """<file>.gpu.tsv beside an exported .data file: its GPU samples, as the gpudata events gave them."""
    tsv = path[:-len(".data")] + ".gpu.tsv"
    if not os.path.exists(tsv):
        return []
    out = []
    with open(tsv) as f:
        head = f.readline().rstrip("\n").split("\t")
        for line in f:
            c = dict(zip(head, line.rstrip("\n").split("\t")))
            val = lambda k: float(c[k]) if c.get(k) not in (None, "") else None
            g = {"memory": [val("mem_used_mib"), val("mem_total_mib")], "load": val("load"),
                 "temperature": val("temperature"), "power": val("power"), "power_peak": val("power_peak")}
            out.append((val("time"), {k: v for k, v in g.items() if v is not None or k == "memory"}))
    return out


def read_bench(path: str, gpu_rows, mem_rows, energy: Energy | None = None) -> dict | None:
    cfg = meta = None
    start = end = None
    rc = None
    rates, samples = [], []
    errors = []
    passes, evals, agents = [], [], []
    tts, steps, finetune = defaultdict(list), {}, None
    items = []
    samples.extend(gpu_samples(path))  # an export keeps them beside the events (export_run.py)
    for e in events(path):
        kind, data = e.get("event"), e.get("data")
        if kind == "config":
            cfg = data
        elif kind == "meta":
            meta = data
        elif kind == "start":
            start = data.get("time")
        elif kind == "end":
            end, rc = data.get("time"), data.get("return_code")
        elif kind == "line" and isinstance(data, str) and data.startswith("finetune_summary: {"):
            # the summary as the bench printed it (a Python dict): used when its give() event is missing
            if finetune is None:
                try:
                    got = ast.literal_eval(data[len("finetune_summary: "):].strip())
                    finetune = got if isinstance(got, dict) else None
                except (ValueError, SyntaxError):
                    pass
        elif kind == "line" and isinstance(data, str) and re.search(r"(Error|error:|FAILED|Traceback)", data):
            errors.append(data.strip())
        elif kind == "data" and isinstance(data, dict):
            if "gpudata" in data:
                for gpu in data["gpudata"].values():
                    samples.append((data.get("time"), gpu))
            if "pass_summary" in data:
                passes.append(data["pass_summary"])
            if "eval_summary" in data:
                evals.append(data["eval_summary"])
            if "agent_summary" in data:
                agents.append(data["agent_summary"])
            if isinstance(data.get("finetune_summary"), dict):
                finetune = data["finetune_summary"]
            for key in TTS_KEYS:  # text-to-speech: one event per request, one per step, the WER at the end
                if isinstance(data.get(key), (int, float)):
                    tts[key].append(data[key])
            for key in ("steps_per_second", "samples_per_second", "num_steps"):  # diffusion fine-tuning
                if isinstance(data.get(key), (int, float)):
                    steps[key] = data[key]
            for key in ("rate", "img_per_s"):
                if key in data and isinstance(data[key], (int, float)) and data.get("task", "train") == "train":
                    rates.append((key, data[key], data.get("units")))
                    if isinstance(data.get("time"), (int, float)):  # the item window: first item's start to last's end
                        items.append((data["time"] - (data.get("elapsed") or 0), data["time"]))
    if cfg is None:
        return None
    tags = cfg.get("tag") or []
    if "server" in tags:
        return None  # the server's own file: read for its log only

    row = {
        "bench": cfg.get("name"), "file": os.path.basename(path), "tags": sorted(set(cfg.get("tags", []))),
        "group": cfg.get("group"), "engine": (cfg.get("server") or {}).get("backend") or cfg.get("group"),
        "models": model_ids(cfg),
        "gpu": next(iter(((meta or {}).get("accelerators") or {}).get("gpus", {}).values()), {}).get("product"),
        "start": start, "end": end, "duration_s": (end - start) if start and end else None,
        "return_code": rc, "status": "ok" if rc == 0 else ("missing-end" if rc is None else "failed"),
    }
    if rc is None and time.time() - os.path.getmtime(path) < 900:
        row["status"] = "running"
    if errors and rc not in (0, None):
        row["error"] = next((e for e in reversed(errors) if not e.startswith(("File ", "Traceback"))), errors[-1])[:300]
    row["disk_gb"] = round(sum(d for m in row["models"] if (d := disk_gb(m))), 2) or None
    row["what"] = describe(cfg)
    if row["what"].get("metric") and not passes:
        row["rate_metric"] = row["what"]["metric"]

    # throughput
    if passes:
        p = passes[-1]
        row.update({k: p.get(k) for k in ("output_throughput", "total_throughput", "request_throughput",
                                          "ttft_ms_p50", "ttft_ms_p99", "tpot_ms_p50", "tpot_ms_p99", "itl_ms_p50",
                                          "e2el_ms_p50", "completed", "failed", "mean_input_len", "mean_output_len")})
        # the use-case passes' own fields (pooling: docs/s; OCR: pages/min), only when the pass has them
        row.update({k: p[k] for k in ("docs_per_s", "docs_per_request", "e2el_ms_p90", "e2el_ms_p99", "kind",
                                      "pages_per_min", "concurrency", "truncated") if p.get(k) is not None})
        if p.get("duration_s") is not None:
            row["pass_duration_s"] = p["duration_s"]
        row["window"] = (p.get("start_time"), p.get("end_time"))
    elif rates:
        values = [v for _, v, _ in rates]
        row.setdefault("rate_metric", rates[0][0] if rates[0][0] != "rate" else (rates[0][2] or "rate"))
        row["rate_mean"] = statistics.fmean(values)
        row["rate_median"] = statistics.median(values)
    # the use cases' accuracy passes (BFCL extended, retrieval, VQA, OCR, RULER): every summary, compact
    kept = [{k: ev[k] for k in EVAL_KEYS if ev.get(k) is not None} for ev in evals
            if ev.get("suite") not in ("qualitybench",) and isinstance(ev.get("scores"), dict)]
    if kept:
        row["evals"] = kept
    # text-to-speech (the ComfyUI / omni packs push gen_seconds too: only a pass with rtf_x or a WER is speech)
    if not (tts.get("rtf_x") or tts.get("wer")):
        tts = {}
    if tts.get("rtf_x"):
        row["tts.rtf_x"] = statistics.median(tts["rtf_x"])
        row["tts.requests"] = len(tts["rtf_x"])
    if tts.get("ttfa_s"):
        ttfa = sorted(tts["ttfa_s"])
        row["tts.ttfa_s_p50"] = statistics.median(ttfa)
        row["tts.ttfa_s_p90"] = ttfa[min(len(ttfa) - 1, int(round(0.9 * (len(ttfa) - 1))))]
    if tts.get("ttft_s"):
        row["tts.ttft_s_p50"] = statistics.median(tts["ttft_s"])
    if tts.get("audio_seconds"):
        row["tts.audio_seconds"] = round(sum(tts["audio_seconds"]), 2)
    if tts.get("gen_seconds"):
        row["tts.gen_seconds"] = round(sum(tts["gen_seconds"]), 2)
    if tts.get("step_audio_x_realtime"):
        row["tts.x_realtime"] = statistics.fmean(tts["step_audio_x_realtime"])
    if tts.get("wer"):
        row["tts.wer"] = tts["wer"][-1]
        row["tts.wer_words"] = (tts.get("wer_words") or [None])[-1]
    # fine-tuning: LLM (finetune_summary) and diffusion (steps/s, images/s)
    if finetune:
        row.update({f"ft.{k}": finetune.get(k) for k in FT_KEYS if finetune.get(k) is not None})
        if finetune.get("window_start") and finetune.get("window_end"):
            row["window"] = (finetune["window_start"], finetune["window_end"])  # the measured steps only
    if steps:
        row.update({"ft.steps_per_s": steps.get("steps_per_second"), "ft.images_per_s": steps.get("samples_per_second"),
                    "ft.steps": steps.get("num_steps")})
    # accuracy
    for ev in evals:
        task = ev.get("task")
        if task == "logprobs":
            for key, value in (ev.get("scores") or {}).items():
                if key.startswith("ppl") and isinstance(value, (int, float)):
                    row[key.replace("ppl-", "ppl.")] = value
            continue
        if ev.get("suite") == "bfcl":  # per category: in row["evals"] (an acc.bfcl.* key would read as QualityBench's bfcl task)
            continue
        # the mode the run used (its results file is <bench>.qualitybench.thinking-<mode>.json): QualityBench files
        # a single-mode run under "off" whatever the mode (gpt-oss, scored thinking on, came back as "off")
        mode = re.search(r"\.thinking-(on|off)\.json$", str(ev.get("results") or ""))
        thinking = mode.group(1) if mode else ev.get("thinking")
        bench_name = str(row.get("bench", ""))
        # the quality pass says its tier: LiveCodeBench at the full tier is the 175 problems
        if task == "lcb" and ev.get("tier") == "full":
            task = f"{task}_full"
        key = f"acc.{ev.get('suite', 'lmeval')}.{task}" + (f".think-{thinking}" if thinking else "")
        scores = ev.get("scores") or {}
        score = scores.get("acc") if "acc" in scores else next((v for k, v in scores.items() if "acc" in k or "exact" in k), None)
        if score is not None:
            row[key] = score
            if ev.get("ci95"):
                row[key + ".ci95"] = ev["ci95"]
    for ag in agents:
        row.update({f"swebench.{k}": ag.get(k) for k in ("samples", "solved", "submitted", "step_limit", "time_limit", "looped",
                                                        "errors", "agent_hours", "solved_per_hour", "mean_steps")})
        # a resumable pass whose agent died grades what it finished: partial, until its rerun completes the tasks
        row["swebench.partial"] = bool(ag.get("partial"))
        row["swebench.attempts"] = ag.get("attempts")  # a resumed pass: its row's time and energy are the last attempt's
        row["swebench.resolved"] = (ag.get("scores") or {}).get("resolved")
        row["swebench.ci95"] = ag.get("ci95")

    # memory and power over the bench (or the pass' request window)
    energy_counter, counter = energy, None
    lo, hi = row.get("window") or (start, end)
    if lo and hi:
        in_window = [g for t, g in samples if t and lo <= t <= hi] or [g for _, g in samples]
        mem = [g["memory"][0] for g in in_window if isinstance(g.get("memory"), list) and g["memory"][0] is not None]
        power = [g["power"] for g in in_window if isinstance(g.get("power"), (int, float))]
        temp = [g["temperature"] for g in in_window if isinstance(g.get("temperature"), (int, float))]
        if mem:
            row["mem_peak_gib"] = round(max(mem) / 1024, 2)
            row["mem_total_gib"] = round(in_window[0]["memory"][1] / 1024, 1) if in_window[0]["memory"][1] else None
        if power:
            row["power_mean_w"] = round(statistics.fmean(power), 1)
            # an exported run keeps one sample per second, with that second's peak (export_run.py)
            row["power_peak_w"] = round(max(g.get("power_peak", g["power"]) for g in in_window
                                            if isinstance(g.get("power"), (int, float))), 1)
        if temp:
            row["temp_peak_c"] = max(temp)
        gpu = window(gpu_rows, lo, hi)
        counter = energy_counter
        energy = [num(r.get("energy_j")) for r in gpu if num(r.get("energy_j")) is not None]
        if len(energy) >= 2:
            row["energy_j"] = round(energy[-1] - energy[0], 1)
            row["energy_source"] = "nvml-counter"
        elif power:
            row["energy_j"] = round(statistics.fmean(power) * (hi - lo), 1)
            row["energy_source"] = "power-integral"
    # the work window: the requests (pass summary), else the items, else the server's busy time, else
    # QualityBench's tasks; energy_j is the energy over it, energy_process_j over the whole process
    if row.get("energy_j") is not None and start and end:
        row["energy_window"] = "requests" if row.get("window") else "process"
        if not row.get("window") and counter is not None:
            row["energy_process_j"] = row["energy_j"]
            run_dir, bench = os.path.dirname(path), row["bench"] or ""
            server = os.path.join(run_dir, f"{bench.split('.')[0]}.0.server.nolog.data")
            qb = os.path.join(run_dir, f"{bench}.qualitybench")
            for label, spans in (("items", lambda: merge([(max(a, start), min(b, end)) for a, b in items])),
                                 ("server busy", lambda: server_busy(server, start, end) if os.path.exists(server) else []),
                                 ("tasks", lambda: qualitybench_tasks(qb, start, end) if os.path.isdir(qb) else [])):
                found = spans()
                work = counter.over(found) if found else None
                if work is not None and 0 < work <= row["energy_process_j"] * 1.01:
                    row["energy_j"] = round(work, 1)
                    row["energy_window"] = label
                    row["work_s"] = round(sum(b - a for a, b in found), 1)
                    break
        node_mem = [num(r.get("mem_used_gib")) for r in window(mem_rows, lo, hi) if num(r.get("mem_used_gib")) is not None]
        if node_mem:
            row["node_mem_peak_gib"] = round(max(node_mem), 2)
        if row.get("energy_j") and row.get("output_throughput") and passes:
            p = passes[-1]
            tokens = p.get("output_throughput", 0) * p.get("duration_s", 0)
            row["output_tokens_per_joule"] = round(tokens / row["energy_j"], 3) if row["energy_j"] else None
    return row


PART_SUM = ("duration_s", "energy_j", "energy_process_j", "work_s")
PART_MAX = ("mem_peak_gib", "node_mem_peak_gib", "power_peak_w", "temp_peak_c")
PART_ID = re.compile(r"\.(\d+)\.(?:nolog\.)?data$")


def merge_parts(rows: list[dict]) -> list[dict]:
    """A pass measured in several runs (<bench>.<n>.data, n = 0, 1, ...: a quality pass whose thinking-on run or full
    LiveCodeBench ran apart) is one row: its scores together (a later part's over an earlier one's, for the same
    score), its time and energy summed, its peaks the highest. Each run stays in row["parts"]."""
    by_bench, out = defaultdict(list), []
    for r in rows:
        if r.get("bench") and by_bench[r["bench"]]:
            by_bench[r["bench"]].append(r)
            continue
        by_bench[r.get("bench")].append(r)
        out.append(r)
    for i, r in enumerate(out):
        parts = by_bench.get(r.get("bench")) or [r]
        if len(parts) < 2:
            continue
        parts.sort(key=lambda p: int(m.group(1)) if (m := PART_ID.search(p.get("file") or "")) else 0)
        merged = dict(parts[0])
        for p in parts[1:]:
            for key, value in p.items():
                if key.startswith(("acc.", "ppl.", "swebench.")) or key not in merged or merged[key] is None:
                    merged[key] = value
                elif key in PART_SUM and value is not None:
                    merged[key] = (merged[key] or 0) + value
                elif key in PART_MAX and value is not None:
                    merged[key] = max(merged[key] or 0, value)
                elif key == "evals":
                    merged[key] = merged[key] + value
                elif key == "lcb_cost":
                    merged[key] = {**merged[key], **value}
        merged["start"] = min(p["start"] for p in parts if p.get("start")) if any(p.get("start") for p in parts) else None
        merged["end"] = max(p["end"] for p in parts if p.get("end")) if any(p.get("end") for p in parts) else None
        bad = [p["status"] for p in parts if p.get("status") != "ok"]
        merged["status"] = bad[0] if bad else "ok"
        if merged.get("energy_j") and merged.get("duration_s"):
            merged["power_mean_w"] = round(merged["energy_j"] / merged["duration_s"], 1)
        merged["parts"] = [{"file": p.get("file"), "start": p.get("start"), "end": p.get("end"), "status": p.get("status"),
                            "duration_s": p.get("duration_s"), "energy_j": p.get("energy_j"),
                            "modes": sorted({k.rsplit(".think-", 1)[1] for k in p if k.startswith("acc.") and ".think-" in k
                                             and not k.endswith(".ci95")}),
                            "tasks": sorted({k.split(".")[2] for k in p if k.startswith("acc.") and k.count(".") >= 3
                                             and not k.endswith(".ci95")}),
                            "full": any(".lcb_full." in k for k in p)} for p in parts]
        out[i] = merged
    return out


QB_MODE = re.compile(r"\.thinking-(on|off)\.qb$")


def lcb_cost(run_dir: str, bench: str, counter: Energy) -> dict | None:
    """What the bench's LiveCodeBench replies cost, per thinking mode, from QualityBench's per-reply log
    (timing/lcb.jsonl): the time some reply was in flight (the union of the replies' intervals), the GPU energy
    over that time, the tokens generated. A pass that runs several tasks, or both modes (QUALITY=full), or was
    resumed, is costed task by task this way, not by its whole duration. A reply asked again (a resume) counts
    once, its last attempt. None without the log (runs before it existed)."""
    replies = defaultdict(dict)  # (mode, tier) -> prompt -> reply
    for path in sorted(glob.glob(os.path.join(run_dir, f"{bench}.qualitybench", "*.qb", "timing", "lcb.jsonl"))):
        qb = os.path.basename(os.path.dirname(os.path.dirname(path)))
        mode = QB_MODE.search(qb)
        if not mode:
            continue
        tier = "full" if re.search(r"\.full\d*\.", qb) else "quick"
        for line in open(path, errors="replace"):
            try:
                x = json.loads(line)
            except ValueError:
                continue
            if x.get("t_start") and x.get("t_end"):
                replies[(mode[1], tier)][x.get("prompt_sha1") or len(replies[(mode[1], tier)])] = x
    out = {}
    for (mode, tier), got in replies.items():
        spans = sorted((x["t_start"], x["t_end"]) for x in got.values())
        union = []
        for a, b in spans:
            if union and a <= union[-1][1]:
                union[-1][1] = max(union[-1][1], b)
            else:
                union.append([a, b])
        out[f"{tier}.{mode}"] = {"replies": len(got), "s": round(sum(b - a for a, b in union), 1),
                                 "j": counter.over(union) if counter else None,
                                 "tokens": sum(x.get("completion_tokens") or 0 for x in got.values()) or None}
    return out or None


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("run_dir")
    parser.add_argument("--out", default=None, help="default: <run_dir>/report")
    args = parser.parse_args(argv)
    out = args.out or os.path.join(args.run_dir, "report")
    os.makedirs(out, exist_ok=True)
    use_clock(args.run_dir)
    try:
        _disk_known.update(json.load(open(os.path.join(args.run_dir, "report", "disk_gb.json"))))
    except (OSError, ValueError):
        pass

    gpu_rows, mem_rows = nodemon_rows(args.run_dir, "gpu"), nodemon_rows(args.run_dir, "mem")
    counter = Energy(gpu_rows)
    files = sorted(glob.glob(os.path.join(args.run_dir, "*.data")))

    # server logs: vLLM's memory accounting, attached to every row of its benchmark
    server_mem = {}
    for path in files:
        first = next(events(path), {})
        cfg = first.get("data") if first.get("event") == "config" else None
        if cfg and "server" in (cfg.get("tag") or []):
            server_mem[cfg["tag"][0]] = server_memory(path)

    kills = [json.loads(line) for line in open(os.path.join(args.run_dir, "memguard.log"))] \
        if os.path.exists(os.path.join(args.run_dir, "memguard.log")) else []
    kills = [k for k in kills if k.get("event") == "kill"]

    rows = []
    for path in files:
        row = read_bench(path, gpu_rows, mem_rows, counter)
        if row is None:
            continue
        bench = row["bench"] or ""
        for server, mem in server_mem.items():
            if bench == server or bench.startswith(server + "."):
                row.update({f"vllm.{k}": v for k, v in memory_at(mem, row["start"]).items()})
        if row["start"] and row["end"] and any(row["start"] <= k["time"] <= row["end"] + 5 for k in kills):
            row["status"] = "killed-oom"
        if bench and (cost := lcb_cost(args.run_dir, bench, counter)):
            row["lcb_cost"] = cost
        rows.append(row)

    rows = merge_parts(rows)

    # a server that died before its clients ran (killed, failed to start) leaves only its own file: one failed
    # row for its benchmark, so the failure shows in the report
    for path in files:
        first = next(events(path), {})
        cfg = first.get("data") if first.get("event") == "config" else None
        if not cfg or "server" not in (cfg.get("tag") or []):
            continue
        bench = cfg["tag"][0]
        if any(r["bench"] == bench or r["bench"].startswith(bench + ".") for r in rows):
            continue
        start = end = rc = None
        errors = []
        for e in events(path):
            if e.get("event") == "start":
                start = e["data"].get("time")
            elif e.get("event") == "end":
                end, rc = e["data"].get("time"), e["data"].get("return_code")
            elif e.get("event") == "line" and isinstance(e.get("data"), str) and re.search(r"(Error|error:)", e["data"]):
                errors.append(e["data"].strip())
        if rc in (0, None) and time.time() - os.path.getmtime(path) < 900:
            continue  # still starting: its clients come next
        row = {"bench": bench, "file": os.path.basename(path), "models": model_ids(cfg), "what": describe(cfg),
               "tags": sorted(set(cfg.get("tags", []))), "start": start, "end": end, "return_code": rc,
               "status": "failed", "error": ("server: " + errors[-1][:280]) if errors else "server stopped before its clients ran"}
        if start and end and any(start <= k["time"] <= end + 5 for k in kills):
            row["status"] = "killed-oom"
            reason = next(k.get("reason") for k in kills if start <= k["time"] <= end + 5)
            row["error"] = f"memguard: {reason}"
        rows.append(row)

    json.dump(rows, open(os.path.join(out, "report.json"), "w"), indent=1)
    keys = sorted({k for r in rows for k in r}, key=lambda k: (k not in ("bench", "status"), k))
    with open(os.path.join(out, "report.csv"), "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: json.dumps(v) if isinstance(v, (list, dict)) else v for k, v in r.items()})
    write_markdown(rows, kills, os.path.join(out, "report.md"), args.run_dir)
    print(f"{len(rows)} rows -> {out}/report.{{json,csv,md}}")


def fmt(v, digits=1):
    if v is None or v == "":
        return ""
    if isinstance(v, float):
        return f"{v:.{digits}f}"
    return str(v)


def write_markdown(rows, kills, path, run_dir):
    lines = [f"# Homelab run `{os.path.basename(os.path.normpath(run_dir))}`", ""]
    status = defaultdict(int)
    for r in rows:
        status[r["status"]] += 1
    lines += [f"{len(rows)} results: " + ", ".join(f"{k} {v}" for k, v in sorted(status.items())), ""]

    serving = [r for r in rows if r.get("output_throughput") is not None]
    if serving:
        lines += ["## Serving (per pass)", "",
                  "| bench | disk GB | out tok/s | tok/s/user | TTFT p50 ms | TPOT p50 ms | mem peak GiB | weights GiB | KV GiB | power W | energy kJ | tok/J |",
                  "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in serving:
            lines.append("| " + " | ".join([r["bench"], fmt(r.get("disk_gb")), fmt(r.get("output_throughput")),
                                              fmt(r.get("tpot_ms_p50") and 1000 / r["tpot_ms_p50"]),
                                              fmt(r.get("ttft_ms_p50"), 0), fmt(r.get("tpot_ms_p50")),
                                              fmt(r.get("mem_peak_gib")), fmt(r.get("vllm.weights_gib")),
                                              fmt(r.get("vllm.kv_cache_gib")), fmt(r.get("power_mean_w")),
                                              fmt((r.get("energy_j") or 0) / 1000 or None), fmt(r.get("output_tokens_per_joule"), 2)]) + " |")
        lines.append("")

    accuracy = [r for r in rows if any(k.startswith(("acc.", "swebench.resolved")) for k in r)]
    if accuracy:
        tasks = sorted({k for r in accuracy for k in r if k.startswith("acc.") and not k.endswith(".ci95")})
        lines += ["## Accuracy", "", "| bench | " + " | ".join(t.removeprefix("acc.") for t in tasks) + " | SWE-bench solved | looped | step limit | solved/h |",
                  "|---|" + "---|" * (len(tasks) + 4)]
        for r in accuracy:
            sw = f"{r['swebench.solved']}/{r['swebench.samples']}" if r.get("swebench.samples") else ""
            lines.append("| " + " | ".join([r["bench"], *[fmt(100 * r[t]) if r.get(t) is not None else "" for t in tasks],
                                              sw, fmt(r.get("swebench.looped")), fmt(r.get("swebench.step_limit")),
                                              fmt(r.get("swebench.solved_per_hour"), 2)]) + " |")
        lines.append("")

    other = [r for r in rows if r.get("rate_mean") is not None]
    if other:
        lines += ["## Other benchmarks", "", "| bench | metric | mean | disk GB | mem peak GiB | power W | temp °C | energy kJ |",
                  "|---|---|---|---|---|---|---|---|"]
        for r in other:
            lines.append("| " + " | ".join([r["bench"], str(r.get("rate_metric")), fmt(r.get("rate_mean"), 3), fmt(r.get("disk_gb")),
                                              fmt(r.get("mem_peak_gib")), fmt(r.get("power_mean_w")), fmt(r.get("temp_peak_c"), 0),
                                              fmt((r.get("energy_j") or 0) / 1000 or None)]) + " |")
        lines.append("")

    failed = [r for r in rows if r["status"] != "ok"]
    if failed or kills:
        lines += ["## Failures", ""]
        for r in failed:
            lines.append(f"- `{r['bench']}`: {r['status']} (return code {r.get('return_code')})")
        for k in kills:
            lines.append(f"- memguard: {k.get('reason')} — killed {', '.join(v['cmd'][:60] for v in k.get('victims', [])[:2])}")
        lines.append("")
    open(path, "w").write("\n".join(lines))


if __name__ == "__main__":
    main()
