#!/usr/bin/env python3
"""What landed in a run during one ISO week: the deployments whose first result falls in that week, their passes,
and whether an update (updates/*.toml) lists them yet. Prints [[model]] stubs for the ones no update lists.

    python3 report/whatsnew.py --machine GB10                # this week, every run of the machine
    python3 report/whatsnew.py runs/<machine>/<run>          # this week, one run
    python3 report/whatsnew.py runs/<run> --week 2026-W49
    python3 report/whatsnew.py runs/<run> --since 2026-11-30 # from a date to now
"""

import argparse
import datetime as dt
import glob
import json
import os
import sys
import tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import report_html as rh  # noqa: E402

ROOT = os.path.dirname(HERE)


def week_bounds(week: str) -> tuple[dt.datetime, dt.datetime]:
    year, num = week.upper().split("-W")
    monday = dt.date.fromisocalendar(int(year), int(num), 1)
    start = dt.datetime.combine(monday, dt.time())
    return start, start + dt.timedelta(days=7)


def listed() -> dict[str, str]:
    out = {}
    for path in glob.glob(os.path.join(ROOT, "updates", "*.toml")):
        with open(path, "rb") as f:
            u = tomllib.load(f)
        for m in u.get("model") or []:
            for b in m.get("benchmarks") or []:
                out[b] = os.path.basename(path)
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("run_dir", nargs="?", help="one run (runs/<machine>/<run>)")
    p.add_argument("--machine", help="every run of this machine (runs/<machine>/*) instead of one")
    p.add_argument("--week", help="ISO week, e.g. 2026-W49 (default: this week)")
    p.add_argument("--since", help="a date (YYYY-MM-DD) instead of a week: from it to now")
    a = p.parse_args(argv)
    if a.since:
        lo, hi = dt.datetime.fromisoformat(a.since), dt.datetime.now()
        label = f"since {a.since}"
    else:
        week = a.week or dt.date.today().strftime("%G-W%V")
        lo, hi = week_bounds(week)
        label = week
    if a.machine:
        import machines as mc
        runs = mc.machine_runs(os.path.join(mc.RUNS, a.machine))
        if not runs:
            sys.exit(f"no runs in runs/{a.machine}/")
    elif a.run_dir:
        runs = [a.run_dir]
    else:
        p.error("give a run folder or --machine")
    rows = [r for run in runs for r in json.load(open(os.path.join(run, "report", "report.json")))]
    first, passes = {}, {}
    for r in rows:
        if not r.get("start"):
            continue
        head = rh.model_key(r["bench"])[0]
        first[head] = min(first.get(head, r["start"]), r["start"])
        passes.setdefault(head, []).append(r)
    new = sorted((h for h, t in first.items() if lo.timestamp() <= t < hi.timestamp()), key=lambda h: first[h])
    done = listed()
    print(f"{len(new)} deployment(s) with their first result in {label} ({lo:%Y-%m-%d} to {hi:%Y-%m-%d})\n")
    missing = []
    for h in new:
        rs = passes[h]
        ok = sum(r["status"] == "ok" for r in rs)
        what = next((r.get("what") for r in rs if r.get("what")), {}) or {}
        where = done.get(h)
        print(f"  {h}  [{what.get('engine', '?')} · {what.get('precision', '?')}]  {ok}/{len(rs)} passes ok"
              f"  first {dt.datetime.fromtimestamp(first[h]):%Y-%m-%d}  -> {where or 'NOT IN ANY UPDATE'}")
        bad = [f"{r['bench'].split('.', 1)[-1] if '.' in r['bench'] else r['bench']}={r['status']}" for r in rs if r["status"] != "ok"]
        if bad:
            print(f"      not ok: {', '.join(bad)}")
        if not where:
            missing.append((h, what, first[h]))
    if missing:
        print("\n# [[model]] stubs for updates/" + (label if not a.since else "<year>-W<week>") + ".toml "
              "(write the title, tagline and summary from the results; check the numbers on the site):")
        for h, what, t in missing:
            print(f'\n[[model]]\ntitle = "TODO"\ntagline = "{what.get("engine", "")}, {what.get("precision", "")}"\n'
                  f'date = {dt.datetime.fromtimestamp(t):%Y-%m-%d}\nbenchmarks = ["{h}"]\nsummary = """\nTODO\n"""')


if __name__ == "__main__":
    main()
