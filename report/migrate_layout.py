#!/usr/bin/env python3
"""Rewrite an exported run made with the old homelab configs into the current layout: one config entry per LLM
deployment (homelab-vllm-<model>), every measurement a pass of it. After it, the report reads one layout only.

    python3 report/migrate_layout.py runs/<machine>/<run>            # what it would do (nothing written)
    python3 report/migrate_layout.py runs/<machine>/<run> --apply    # do it, in place

The old configs gave a model several entries, each with its own server:
  homelab-{toolcall,longctx,vlm,tb2,agent}-<model>.<pass>  ->  homelab-vllm-<model>.<pass>
      (the model's text entry, matched by name, whatever the old server's flags: the maintainer's call,
      2026-12-07); their QualityBench passes (toolcall's bfcl, longctx's needle) join the model's quality pass
  <entry>-think.quality, <entry>-effort-none.quality             ->  <entry>.quality (thinking on; effort none
      is an always-reasoning model's "off")
  <entry>-lcbfull.lcbfull, -think-lcbfull, -effort-none-lcbfull  ->  <entry>.quality, its LiveCodeBench at the
      full tier (the QualityBench folder <entry>.quality.qualitybench.full1.thinking-<mode>.qb)
  homelab-llamacpp-<model>-lcbfull                               ->  homelab-llamacpp-<model>-quality
A pass measured in several runs keeps one data file per run (<bench>.<n>.data): report.py merges them into one
row. The servers of a model's old entries go into its one server log, in time order (a rerun appends there too).
File contents follow: every bench name and path inside the data files and the result files is rewritten.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys

OLD_PREFIX = re.compile(r"^homelab-(toolcall|longctx|vlm|tb2|agent)-(?P<model>.+)$")
SUFFIXES = [  # longest first
    ("-effort-none-lcbfull", "full", "off"), ("-think-lcbfull", "full", "on"), ("-lcbfull", "full", None),
    ("-effort-none", None, "off"), ("-think", None, "on"),
]
TO_QUALITY = {"toolcall": {"bfcl"}, "longctx": {"needle"}}  # QualityBench tasks: the quality pass's now
TEXT = (".data", ".stderr", ".json", ".jsonl", ".log", ".txt", ".md", ".csv", ".html")
SERVER = re.compile(r"^(?P<head>[^.]+)\.(?P<idx>\d+)\.server\.(?P<rest>.+)$")
ITEM = re.compile(r"^(?P<head>[^.]+)(?:\.(?P<part>[^.]+))?(?P<rest>\..+)?$")


def heads(run_dir: str) -> set[str]:
    return {name.split(".")[0] for name in os.listdir(run_dir) if name.startswith("homelab-")}


def old_kind(head: str):
    """(new head, kind, tier, mode) of an old-layout head, else None. kind: the old config family."""
    if (m := OLD_PREFIX.match(head)):
        return None, m.group(1), None, None
    for suffix, tier, mode in SUFFIXES:
        if head.endswith(suffix):
            return head[: -len(suffix)], suffix.strip("-"), tier, mode
    return None


def plan(run_dir: str) -> tuple[dict, list[str]]:
    """old bench or head -> its new name and how its QualityBench results are filed. Benches: <head>.<pass>."""
    all_heads = heads(run_dir)
    current = {h for h in all_heads if old_kind(h) is None}

    def model_entry(model: str) -> str:
        exact = f"homelab-vllm-{model}"
        if exact in current:
            return exact
        longer = sorted((h for h in current if h.startswith(exact + "-")), key=len)
        return longer[0] if longer else exact  # no text entry: the deployment gets its own

    mapping, notes = {}, []
    for head in sorted(all_heads):
        kind = old_kind(head)
        if kind is None:
            continue
        new_head, family, tier, mode = kind
        if new_head is None:  # toolcall / longctx / vlm / tb2 / agent
            model = OLD_PREFIX.match(head).group("model")
            # the Terminal-Bench smoke test: the current configs' <entry>-tbsmoke
            new_head = model_entry(model[len("smoke-"):]) + "-tbsmoke" if family == "tb2" and model.startswith("smoke-") \
                else model_entry(model)
            mapping[head] = {"head": new_head, "family": family, "tier": None, "mode": None}
            notes.append(f"{head} -> {new_head}" + ("" if new_head in current else "  (no text entry: its own)"))
            continue
        if head.startswith("homelab-llamacpp-"):  # llama.cpp: one bench per entry, no passes
            target = new_head + "-quality"  # its accuracy bench (the current llama.cpp layout)
            mapping[head] = {"head": target, "family": family, "tier": tier, "mode": mode, "bench_only": True}
            notes.append(f"{head} -> {target}")
            continue
        mapping[head] = {"head": new_head, "family": family, "tier": tier, "mode": mode}
        notes.append(f"{head} -> {new_head}" + ("" if new_head in current else "  (no text entry: its own)"))
    return mapping, notes


def new_part(m: dict, part: str | None) -> str | None:
    if part is None or m.get("bench_only"):
        return part
    if m["family"] in TO_QUALITY and part in TO_QUALITY[m["family"]]:
        return "quality"
    if m["tier"] or m["family"] in ("think", "effort-none"):
        return "quality"
    return part


def rewriter(mapping: dict):
    """A function rewriting every old bench / head name inside a string to the new one (and a QualityBench run's
    folder to its new tier and mode)."""
    rules = []
    for head, m in mapping.items():
        # benches (<head>.<pass>), then the bare head (server files, config tags): a name ends at anything but a
        # name character
        for part in sorted({p for p in ("quality", "lcbfull", "bfcl", "needle") if new_part(m, p) != p} | {"quality"}):
            old, new = f"{head}.{part}", f"{m['head']}.{new_part(m, part)}"
            rules.append((re.compile(re.escape(old) + r"(?![\w-])"), new, m))
        if m.get("bench_only"):
            rules.append((re.compile(re.escape(head) + r"(?![\w-])"), m["head"], m))
        else:
            rules.append((re.compile(re.escape(head) + r"(?![\w-])"), m["head"], None))
    rules.sort(key=lambda r: -len(r[0].pattern))

    def qb_fix(s: str, new: str, m: dict) -> str:
        """A QualityBench run merged into the quality pass: its run folder tagged, as the quality pass tags its
        own (full<N>): full1 the old full-tier LiveCodeBench, think1 the old thinking-on run (an always-reasoning
        model ran thinking on in both), bfcl1 / needle1 the old tool-call / needle runs,
        which would otherwise land on the base run's thinking-off folder. Effort none: thinking off."""
        if m is None:
            return s
        tag = {"toolcall": "bfcl1.", "longctx": "needle1.", "think": "think1."}.get(m["family"], "full1." if m.get("tier") == "full" else "")
        if tag:
            s = s.replace(f"{new}.qualitybench.thinking-", f"{new}.qualitybench.{tag}thinking-")
        if m.get("mode") == "off" and m["family"].startswith("effort-none"):
            s = s.replace(f"{new}.qualitybench.{tag}thinking-on", f"{new}.qualitybench.{tag}thinking-off")
        return s

    def rw(s: str) -> str:
        for pattern, new, m in rules:
            if pattern.search(s):
                s = pattern.sub(new, s)
                s = qb_fix(s, new, m)
        return s
    return rw


def rewrite_json(value, rw):
    if isinstance(value, str):
        return rw(value)
    if isinstance(value, list):
        return [rewrite_json(v, rw) for v in value]
    if isinstance(value, dict):
        return {rw(k): rewrite_json(v, rw) for k, v in value.items()}
    return value


def rewrite_data_line(line: str, rw, m: dict | None) -> str:
    """One event of a .data file: names rewritten; an old full-tier LiveCodeBench run says its tier, an effort-none
    run its "off" mode (what the current quality pass writes)."""
    try:
        e = json.loads(line)
    except ValueError:
        return rw(line)
    e = rewrite_json(e, rw)
    data = e.get("data") if isinstance(e, dict) else None
    if m and isinstance(data, dict) and isinstance(data.get("eval_summary"), dict):
        ev = data["eval_summary"]
        if m.get("tier") == "full" and ev.get("task") == "lcb":
            ev["tier"] = "full"
        if m.get("mode") == "off" and str(m.get("family", "")).startswith("effort-none") and ev.get("thinking") == "on":
            ev["thinking"] = "off"
    return json.dumps(e) + "\n"


def migrate(run_dir: str, apply: bool = False) -> list[str]:
    mapping, notes = plan(run_dir)
    if not mapping:
        return ["nothing to migrate: the run is in the current layout"]
    rw = rewriter(mapping)
    taken = set(os.listdir(run_dir))
    moves, servers, index = [], {}, {}  # (src, dest, mapping entry); new head -> server files; data file -> index
    for name in sorted(os.listdir(run_dir)):
        head = name.split(".")[0]
        if head not in mapping:
            continue
        m = mapping[head]
        if (s := SERVER.match(name)):
            servers.setdefault((m["head"], s.group("rest")), []).append(os.path.join(run_dir, name))
            continue
        it = ITEM.match(name)
        part = it.group("part")
        rest = it.group("rest") or ""
        np = new_part(m, part)
        dest = rw(name) if m.get("bench_only") else f"{m['head']}" + (f".{np}" if np else "") + rest
        dest = rw(dest) if dest == name else dest
        # a data file of a pass the new bench already has: the next free index (<bench>.<n>.<...>)
        if os.path.isfile(os.path.join(run_dir, name)) and (mi := re.match(r"^(.*?\.)(\d+)(\..+)$", dest)):
            stem, idx, tail = mi.groups()
            # one index per old data file and its companions (.stderr, .gpu.tsv): the next one the pass has free
            key = (stem, re.sub(r"\.(nolog\.)?(gpu\.tsv|stderr|data)$", "", name))
            if key not in index:
                n = int(idx)
                used = index.setdefault("_used", set())
                while any(t.startswith(f"{stem}{n}.") for t in taken) or (stem, n) in used:
                    n += 1
                index[key] = n
                used.add((stem, n))
            dest = f"{stem}{index[key]}{tail}"
        taken.add(dest)
        moves.append((name, dest, m))
    # every file's final path: two old files on one path, or onto a file there already, stop the migration
    finals = {}
    for name, dest, m in moves:
        for src_file, dest_file in walk(os.path.join(run_dir, name), os.path.join(run_dir, dest), rw):
            if dest_file in finals or (os.path.exists(dest_file) and not dest_file.startswith(os.path.join(run_dir, name))):
                notes.append(f"CONFLICT {os.path.relpath(src_file, run_dir)} -> {os.path.relpath(dest_file, run_dir)}"
                             f" (also {os.path.relpath(finals.get(dest_file, dest_file), run_dir)})")
            finals[dest_file] = src_file
    notes.append(f"{len(moves)} files / folders renamed, {sum(len(v) for v in servers.values())} server files "
                 f"merged into {len(servers)}")
    if any(n.startswith("CONFLICT") for n in notes):
        if apply:
            raise SystemExit("migration stopped, nothing moved:\n" + "\n".join(n for n in notes if n.startswith("CONFLICT")))
        return notes
    if not apply:
        return notes + [f"  {a} -> {b}" for a, b, _ in moves]
    for src, dest, m in moves:
        move(os.path.join(run_dir, src), os.path.join(run_dir, dest), rw, m)
    for (head, rest), files in servers.items():
        merge_servers(files, os.path.join(run_dir, f"{head}.0.server.{rest}"), rw)
    report = os.path.join(run_dir, "report")
    for name in ("quarantine.json", "plan.json", "provenance.json", "disk_gb.json", "stack.json"):
        path = os.path.join(report, name)
        if os.path.exists(path):
            json.dump(rewrite_json(json.load(open(path)), rw), open(path + ".tmp", "w"), indent=1)
            os.replace(path + ".tmp", path)
    json.dump({"layout": "one entry per deployment", "migrated": {h: m["head"] for h, m in mapping.items()}},
              open(os.path.join(report, "layout.json"), "w"), indent=1)
    return notes



def write_text(src: str, dest: str, rw, m) -> None:
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    tmp = dest + ".tmp"
    with open(src, errors="surrogateescape") as f, open(tmp, "w", errors="surrogateescape") as out:
        if src.endswith(".data"):
            for line in f:
                out.write(rewrite_data_line(line, rw, m) if line.strip() else line)
        else:
            out.write(rw(f.read()))
    os.replace(tmp, dest)


def walk(src: str, dest: str, rw):
    """(file, its final path) for a file or every file of a folder, as move() names them."""
    if os.path.isdir(src):
        for name in sorted(os.listdir(src)):
            yield from walk(os.path.join(src, name), os.path.join(dest, rw(name)), rw)
    else:
        yield src, dest


def move(src: str, dest: str, rw, m) -> None:
    """A file or a folder to its new name, its text files rewritten; a folder into an existing one merges."""
    if os.path.isdir(src):
        for name in sorted(os.listdir(src)):
            move(os.path.join(src, name), os.path.join(dest, rw(name)), rw, m)
        os.rmdir(src)
        return
    if os.path.exists(dest):
        raise SystemExit(f"refusing to overwrite {dest}")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if src.endswith(TEXT):
        write_text(src, dest, rw, m)
        os.remove(src)
    else:
        os.replace(src, dest)


def first_time(path: str) -> float:
    try:
        with open(path, errors="replace") as f:
            for line in f:
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                t = (e.get("data") or {}).get("time") if isinstance(e.get("data"), dict) else None
                if t:
                    return float(t)
    except OSError:
        pass
    return 0.0


def merge_servers(files: list[str], dest: str, rw) -> None:
    """Old servers of one deployment into its server log, oldest first (each keeps its config / start / end)."""
    parts = sorted(set(files) | ({dest} if os.path.exists(dest) else set()),
                   key=lambda p: first_time(p) if p.endswith(".data") else 0)
    tmp = dest + ".tmp"
    with open(tmp, "w", errors="surrogateescape") as out:
        header = None
        for p in parts:
            with open(p, errors="surrogateescape") as f:
                for i, line in enumerate(f):
                    if dest.endswith(".gpu.tsv") and i == 0:
                        if header is None:
                            header = line
                            out.write(line)
                        continue
                    out.write(rewrite_data_line(line, rw, None) if p.endswith(".data") and line.strip() else rw(line))
    os.replace(tmp, dest)
    for p in parts:
        if p != dest:
            os.remove(p)
    if dest.endswith(".gpu.tsv"):  # samples in time order
        lines = open(dest).read().splitlines(True)
        head, body = lines[:1], lines[1:]
        body.sort(key=lambda l: float(l.split("\t", 1)[0] or 0))
        open(dest, "w").writelines(head + body)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("run_dir")
    p.add_argument("--apply", action="store_true", help="rewrite the run in place (default: show what it would do)")
    a = p.parse_args(argv)
    for line in migrate(a.run_dir, a.apply):
        print(line)


if __name__ == "__main__":
    sys.exit(main())
