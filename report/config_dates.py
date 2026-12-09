#!/usr/bin/env python3
"""The release date of each benchmark's model, in its config entry (`release_date:`), so every chart dates a model
the same way. The date is the day the original weights were first published on Hugging Face (the repo a
quantization or GGUF comes from), as release_dates.py finds it.

    python3 report/config_dates.py                 # list the entries without a release_date
    python3 report/config_dates.py --fill          # add the missing ones (known dates first, then Hugging Face)
    python3 report/config_dates.py --fill --offline   # known dates only (report/release_dates.json)

An entry's model: the served weights its runs recorded (runs/*/*/report/report.json), else the first Hugging Face
repo its own text names (a url, --model, model:). Entries with neither are listed, to fill by hand.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CONFIGS = os.path.join(ROOT, "configs", "homelab")
ENTRY = re.compile(r"^([\w.-]+):\s*(#.*)?$")
DATE = re.compile(r"^\s+release_date:\s*['\"]?(\d{4}-\d{2}-\d{2})['\"]?\s*(?:#\s*([\w.-]+/[\w.-]+))?")
REPO = re.compile(r"huggingface\.co/([\w.-]+/[\w.-]+)|--model:\s*['\"]?([\w.-]+/[\w.-]+)|"
                  r"\bmodel:\s*['\"]?([\w.-]+/[\w.-]+)|\brepo(?:_id)?:\s*['\"]?([\w.-]+/[\w.-]+)")


def entries(folder: str = CONFIGS) -> dict[str, dict]:
    """Every top-level homelab-* entry: its file, header line, text and release_date."""
    out = {}
    for path in sorted(glob.glob(os.path.join(folder, "*.yaml"))):
        lines = open(path).read().split("\n")
        cur = None
        for i, line in enumerate(lines):
            m = ENTRY.match(line)
            if m:
                cur = m[1] if m[1].startswith("homelab-") else None
                if cur:
                    out[cur] = {"file": path, "line": i, "text": [], "date": None, "repo": None}
                continue
            if cur:
                out[cur]["text"].append(line)
                if (d := DATE.match(line)):
                    out[cur]["date"], out[cur]["repo"] = d[1], d[2]
    return out


def release_dates(folder: str = CONFIGS) -> dict[str, dict]:
    """entry -> {"date", "repo"}, from the configs (the repo: the one the date's comment names, if any)."""
    return {k: {"date": e["date"], "repo": e["repo"]} for k, e in entries(folder).items() if e["date"]}


def served_models() -> dict[str, str]:
    """entry -> the served weights its runs recorded."""
    out = {}
    for path in sorted(glob.glob(os.path.join(ROOT, "runs", "*", "*", "report", "report.json"))):
        for r in json.load(open(path)):
            if r.get("models"):
                out.setdefault(r["bench"].split(".")[0], r["models"][0])
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--fill", action="store_true", help="add the missing release dates to the configs")
    p.add_argument("--offline", action="store_true", help="with --fill: known dates only, no Hugging Face")
    a = p.parse_args(argv)
    sys.path.insert(0, HERE)
    import report_html as rh
    import release_dates as rd
    known = json.load(open(rd.OUT)) if os.path.exists(rd.OUT) else {}
    served = served_models()
    tok, cache = (None, {}) if a.offline else (rd.token(), {})
    todo = {k: e for k, e in entries().items() if not e["date"]}
    found, unknown = {}, []
    for name, e in todo.items():
        repo = served.get(name)
        if not repo:
            m = REPO.search("\n".join(e["text"]))
            repo = next((g for g in m.groups() if g), None) if m else None
        if not repo:
            unknown.append((name, "no model repo"))
            continue
        key = rh.base_weights({"models": [repo], "bench": name})
        if key in known:
            found[name] = (known[key]["date"], known[key]["repo"])
            continue
        if a.offline or not a.fill:
            unknown.append((name, f"{repo}: date not known yet"))
            continue
        root, d = rd.origin(repo, tok, cache)
        if d and d.get("createdAt"):
            found[name] = (d["createdAt"][:10], root)
            known[key] = {"repo": root, "date": d["createdAt"][:10]}
        else:
            unknown.append((name, f"{repo}: no date on Hugging Face"))
    print(f"{len(todo)} entries without a release_date: {len(found)} found, {len(unknown)} not")
    if a.fill and found:
        by_file = {}
        for name, (date, repo) in found.items():
            by_file.setdefault(todo[name]["file"], []).append((todo[name]["line"], date, repo))
        for path, adds in by_file.items():
            lines = open(path).read().split("\n")
            for line, date, repo in sorted(adds, reverse=True):  # bottom up: the line numbers stay right
                lines.insert(line + 1, f"  release_date: \"{date}\"  # {repo}: first published on Hugging Face")
            open(path, "w").write("\n".join(lines))
        json.dump(dict(sorted(known.items())), open(rd.OUT, "w"), indent=1)
        print(f"added to {len(by_file)} files")
    for name, why in unknown:
        print(f"  {name}: {why}")


if __name__ == "__main__":
    main()
