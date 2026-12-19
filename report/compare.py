"""The comparison pages: the same deployments across machines (hardware/<id>/hardware.toml), and the same model across
serving stacks (vLLM, SGLang, llama.cpp...). Both read the per-deployment numbers of the LLM leaderboard, from any
exported run's report/report.json."""

import glob
import json
import math
import os
import re
import tomllib

import report_html as rh

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
esc = rh.esc if hasattr(rh, "esc") else (lambda v: __import__("html").escape(str(v), quote=True))

# (key, label, unit, digits, higher is better)
METRICS = [("speed", "1 user", "tok/s", 1, True), ("ttft", "1 user TTFT", "ms", 0, False),
           ("c8", "8 users", "tok/s", 0, True), ("c32", "32 users", "tok/s", 0, True),
           ("quality", "quality", "%", 1, True), ("eff", "efficiency", "tok/J", 2, True),
           ("mem", "weights", "GiB", 1, False)]
QUANT = re.compile(r"[-_.](gguf|fp8(-dynamic)?|nvfp4|mxfp4|awq|gptq|int4|int8|w4a16|w8a8|bf16|fp16|q\d\w*)$")


def base_model(m: dict) -> str | None:
    """The model a deployment serves, whatever its quantization: a GGUF build lists its base repo last."""
    repos = m.get("models") or []
    if not repos:
        return None
    name = (repos[-1] if "gguf" in repos[0].lower() and len(repos) > 1 else repos[0]).split("/")[-1].lower()
    for prefix in ("meta-", "nvidia_", "stepfun-ai_"):
        name = name.removeprefix(prefix)
    while (stripped := QUANT.sub("", name)) != name:
        name = stripped
    return name


def stack_of(m: dict) -> str:
    engine = (m.get("what") or {}).get("engine") or "?"
    return {"llama.cpp (native)": "llama.cpp"}.get(engine, engine)


def load_run(run_dir: str) -> dict:
    """One run's LLM deployments, with the leaderboard's numbers: {bench: {...}}."""
    rows = json.load(open(os.path.join(run_dir, "report", "report.json")))
    qfile = os.path.join(run_dir, "report", "quarantine.json")
    quarantine = {k: v for k, v in (json.load(open(qfile)) if os.path.exists(qfile) else {}).items() if not k.startswith("_")}
    unsupported = {b for b, e in quarantine.items() if e.get("kind") == "unsupported"}
    models = rh.model_rows([r for r in rows if rh.use_case(r) not in rh.NOT_LLM_SERVING], unsupported)
    rh.share_full_lcb(models)
    weights = rh.quality_weights(models)
    board = {d["bench"]: d for d in rh.board_data(models, weights, run_dir, rows)}
    out = {}
    for m in models:
        p = m["passes"]
        single = p.get("single") or p.get("conc1")
        effs = [r.get("output_tokens_per_joule") for r in p.values() if r.get("output_tokens_per_joule")]
        b = board.get(m["bench"], {})
        what = m.get("what") or {}
        gib = rh.weights_gib(m, run_dir)
        if gib and what.get("tensor_parallel", 1) > 1:  # vLLM reports one GPU's share of the weights
            gib *= what["tensor_parallel"]
        d = {"bench": m["bench"], "name": rh.board_name(m["bench"]) if hasattr(rh, "board_name") else
             m["bench"].replace("homelab-", "").replace("vllm-", "").replace("llamacpp-", "llama.cpp "),
             "base": base_model(m), "stack": stack_of(m), "precision": (m.get("what") or {}).get("precision") or "",
             "speed": rh.per_user(single), "ttft": (single or {}).get("ttft_ms_p50"),
             "c8": (p.get("conc8") or {}).get("output_throughput"), "c32": (p.get("conc32") or {}).get("output_throughput"),
             "quality": b.get("quality"), "eff": max(effs) if effs else None, "mem": gib,
             "gpus": what.get("gpus") or 1,
             # 1 user's output tok/s and inter-token time: the median time per output token (TPOT; not the gap between
             # streamed chunks, ~0 when llama.cpp streams a speculative draft's tokens back to back), and the best
             # output tok/s of the serving passes
             "c1": (single or {}).get("output_throughput"), "itt": (single or {}).get("tpot_ms_p50"),
             "peak": max((r["output_throughput"] for k, r in p.items() if (k == "single" or k.startswith("conc"))
                          and r.get("output_throughput")), default=None)}
        if any(d[k] is not None for k, *_ in METRICS):
            out[m["bench"]] = d
    return {"run": os.path.basename(os.path.normpath(run_dir)), "deployments": out, "unsupported": quarantine,
            "rows": rows}


def load_hardware(hardware: str | None = None, runs: str | None = None) -> list[dict]:
    """Every machine, measured ones first. "data": its deployments, each from the newest run that measured it;
    "per_run": each run's own, with its software (report/stack.json)."""
    import machines as mc
    out = mc.load_machines(hardware or mc.HARDWARE, runs or mc.RUNS)
    for m in out:
        m["per_run"] = [dict(load_run(r), label=mc.stack_label(r), path=r) for r in m["runs"]]
        if not m["per_run"]:
            m["data"] = None
            continue
        deployments, unsupported = {}, {}
        for d in m["per_run"]:  # oldest first: each number from the newest run that measured it
            for b, dep in d["deployments"].items():
                cur = deployments.setdefault(b, dict(dep))
                cur.update({k: v for k, v in dep.items() if v is not None})
            unsupported.update(d["unsupported"])
        names = [d["run"] for d in m["per_run"]]
        m["data"] = {"run": names[-1] if len(names) == 1 else f"{len(names)} runs, latest {names[-1]}",
                     "deployments": deployments, "unsupported": unsupported}
    return out


def cards(d: dict, sep: str = "") -> str:
    """"2 GPUs" for a deployment that ran on more than one GPU of its machine, else nothing"""
    return f"{sep}{d['gpus']} GPUs" if d.get("gpus", 1) > 1 else ""


def fmt(v, digits):
    return "<span class=na>–</span>" if v is None else f"{v:,.{digits}f}"


def specs_table(machines: list[dict]) -> str:
    sections = [("chip", "Chip"), ("memory", "Memory"), ("system", "System"), ("software", "Software")]
    labels = {"bandwidth_gbs": "bandwidth (GB/s)", "size_gb": "size (GB)", "usable_gib": "usable (GiB)",
              "ai_compute": "AI compute", "low_precision": "low precision", "llama_cpp": "llama.cpp", "vllm": "vLLM",
              "os": "OS", "gpu": "GPU", "cpu": "CPU", "cuda": "CUDA"}
    h = ["<div class=wrap><table class='uc nopick'><tr><th></th>" + "".join(
        f"<th class=left style='text-align:left'>{esc(m['short'])}<span class=desc>{esc(m['name'])}"
        f"{' · <b>planned</b>' if m.get('status') == 'planned' else ''}</span></th>" for m in machines) + "</tr>"]
    for sec, title in sections:
        keys = list(dict.fromkeys(k for m in machines for k in (m.get(sec) or {})))
        if not keys:
            continue
        h.append(f"<tr><td colspan={len(machines) + 1}><b>{esc(title)}</b></td></tr>")
        for k in keys:
            cells = []
            for m in machines:
                v = (m.get(sec) or {}).get(k)
                cells.append("<td class=left>" + ("<span class=na>–</span>" if v is None else
                                                    esc(", ".join(v) if isinstance(v, list) else v)) + "</td>")
            h.append(f"<tr><td>{esc(labels.get(k, k.replace('_', ' ')))}</td>{''.join(cells)}</tr>")
    runs = "".join(f"<td class=left>{esc(m['data']['run']) if m['data'] else '<span class=na>not measured yet</span>'}</td>"
                   for m in machines)
    h.append(f"<tr><td><b>run</b></td>{runs}</tr></table></div>")
    return "\n".join(h)


def chart(cid: str, title: str, data: list[dict], metric: str, unit: str, group: str, color: str, offset: bool = False) -> str:
    """Horizontal bars: one row per `group`, a bar per `color` value, x = `metric`."""
    spec = {"data": {"values": data}, "height": {"step": 18},
            "mark": {"type": "bar", "cornerRadiusEnd": 2, "height": {"band": 0.8}},
            "encoding": {"y": {"field": "model", "type": "nominal", "title": None, "sort": None},  # a row per deployment
                         "x": {"field": metric, "type": "quantitative", "title": f"{title} ({unit})", "stack": None},
                         "color": {"field": color, "type": "nominal", "title": None, "legend": {"orient": "top"},
                                   "scale": {"range": ["SERIES0", "SERIES1", "SERIES2", "SERIES3"]}},
                         "tooltip": [{"field": "model", "title": "deployment"}, {"field": group}, {"field": color},
                                     {"field": "precision"}, {"field": metric, "format": ",.1f", "title": f"{title} {unit}"}]}}
    order = list(dict.fromkeys(d[color] for d in data))  # the legend and colours in the order given
    spec["encoding"]["color"]["scale"]["domain"] = order
    spec["encoding"]["color"]["scale"]["range"] = ["SERIES0", "SERIES1", "SERIES2", "SERIES3"][:len(order)] or ["SERIES0"]
    if offset:  # several bars on a row (one per machine)
        spec["encoding"]["yOffset"] = {"field": color, "sort": order}
        spec["height"] = {"step": 14 * len({d[color] for d in data}) + 6}
        spec["mark"]["height"] = {"band": 0.9}
    return (rh.figure(cid, title) + rh.UC_JS.replace("__SPECS__", json.dumps({cid: spec}).replace("</", "<\\/")))


SERIES = ["SERIES0", "SERIES1", "SERIES2", "SERIES3"]
SHAPES = ["circle", "square", "triangle-up", "diamond"]


def vega(cid: str, caption: str, spec: dict) -> str:
    return rh.figure(cid, caption) + rh.UC_JS.replace("__SPECS__", json.dumps({cid: spec}).replace("</", "<\\/"))


def machine_scale(names: list[str]) -> dict:
    return {"domain": names, "range": SERIES[:len(names)]}


def geomean(xs: list[float]) -> float:
    return math.exp(sum(map(math.log, xs)) / len(xs))


def speed_chart(cid: str, measured: list[dict], shared: list[str]) -> str:
    """Output tok/s at 1, 8 and 32 users in one chart: the deployments on x, best first on the reference machine at 1
    user; a colour per machine, a dash and a symbol per load. A deployment with no number at a load breaks its line."""
    ref, names = measured[0], [m["short"] for m in measured]
    loads = [("c1", "1 user"), ("c8", "8 users"), ("c32", "32 users")]
    both = [b for b in shared if all(m["data"]["deployments"][b]["c1"] for m in measured)]
    both.sort(key=lambda b: -ref["data"]["deployments"][b]["c1"])
    data = []
    for m in measured:
        for key, label in loads:
            seg = 0  # a line per run of deployments with a number: a gap starts a new segment
            for b in both:
                d = m["data"]["deployments"][b]
                if not d[key]:
                    seg += 1
                    continue
                data.append({"model": d["name"], "machine": m["short"], "load": label, "tok/s": d[key],
                             "seg": f"{m['short']} {label} {seg}", "precision": d["precision"] + cards(d, " · ")})
    if not data:
        return ""
    order = [ref["data"]["deployments"][b]["name"] for b in both]
    labels = [label for _, label in loads]
    spec = {"data": {"values": data}, "height": 320,
            "encoding": {"x": {"field": "model", "type": "nominal", "title": None, "sort": order,
                               "axis": {"labelAngle": -90, "labelLimit": 200, "labelFontSize": 9, "labelPadding": 3}},
                         "y": {"field": "tok/s", "type": "quantitative", "title": "output tok/s",
                               "scale": {"type": "log", "nice": False}, "axis": {"grid": True}},
                         "color": {"field": "machine", "type": "nominal", "title": None, "scale": machine_scale(names),
                                   "legend": {"orient": "top"}},
                         "strokeDash": {"field": "load", "type": "nominal", "title": None, "legend": {"orient": "top"},
                                        "scale": {"domain": labels, "range": [[1, 0], [5, 3], [1, 2]]}},
                         "shape": {"field": "load", "type": "nominal", "title": None, "legend": None,
                                   "scale": {"domain": labels, "range": SHAPES[:3]}},
                         "detail": {"field": "seg"},
                         "tooltip": [{"field": "model", "title": "deployment"}, {"field": "machine"}, {"field": "load"},
                                     {"field": "precision"}, {"field": "tok/s", "format": ",.1f"}]},
            "layer": [{"mark": {"type": "line", "strokeWidth": 1.4}},
                      {"mark": {"type": "point", "filled": True, "size": 26}}]}
    return vega(cid, f"Output tok/s at 1, 8 and 32 users, sorted by {ref['short']} at 1 user", spec)


# the summary's terms: (key, label, higher is better)
SCORE = [("peak", "tok/s", True), ("itt", "1/ITT", False), ("eff", "tok/J", True)]


def score_chart(cid: str, measured: list[dict], shared: list[str]) -> tuple[str, list[str]]:
    """Each machine against the reference (the first): per term, the geometric mean of its ratio over the deployments
    every machine has the term for (ITT inverted: shorter is better); the score is the geometric mean of the terms.
    Returns the chart and the terms no deployment has on every machine (left out of the score)."""
    ref, names, rows, missing = measured[0], [m["short"] for m in measured], [], []
    terms = {}
    for key, label, up in SCORE:
        both = [b for b in shared if all(m["data"]["deployments"][b][key] for m in measured)]
        if not both:
            missing.append(label)
            continue
        for m in measured:
            r = [(m["data"]["deployments"][b][key] / ref["data"]["deployments"][b][key]) ** (1 if up else -1) for b in both]
            terms.setdefault(m["short"], []).append(geomean(r))
            rows.append({"machine": m["short"], "term": label, "ratio": geomean(r), "n": len(both)})
    if not terms:
        return "", missing
    for m in names:
        rows.append({"machine": m, "term": "score", "ratio": geomean(terms[m]), "n": None})
    order = [label for _, label, _ in SCORE if label not in missing] + ["score"]
    for r in rows:
        r["text"] = f"×{r['ratio']:.2f}"
    spec = {"data": {"values": rows}, "height": 240, "width": {"step": 30 * len(order)},
            "encoding": {"x": {"field": "machine", "type": "nominal", "title": None, "sort": names,
                               "axis": {"labelAngle": 0, "labelFontSize": 12, "labelFontWeight": 600}},
                         "xOffset": {"field": "term", "sort": order},
                         "y": {"field": "ratio", "type": "quantitative", "title": f"× {ref['short']} (geometric mean)",
                               "scale": {"domainMin": 0}},
                         "color": {"field": "term", "type": "nominal", "title": None, "legend": {"orient": "top"},
                                   "scale": {"domain": order, "range": SERIES[:len(order) - 1] + ["MUTED"]}},
                         "tooltip": [{"field": "machine"}, {"field": "term"}, {"field": "ratio", "format": ".2f"},
                                     {"field": "n", "title": "deployments"}]},
            "layer": [{"mark": {"type": "bar", "cornerRadiusEnd": 2}},
                      {"mark": {"type": "text", "dy": -6, "fontSize": 10, "color": "TEXT"},
                       "encoding": {"text": {"field": "text"}}}],
            "autosize": {"type": "pad"}}
    return vega(cid, f"Score: geometric mean of tok/s, 1/ITT and tok/J, against {ref['short']}", spec), missing


def scatter_chart(cid: str, measured: list[dict], shared: list[str], ykey: str, ylabel: str) -> str:
    """Peak output tok/s (x) against another number (y), both on log scales: a point per deployment and machine, a
    colour and a symbol per machine."""
    names = [m["short"] for m in measured]
    data = [{"model": d["name"], "machine": m["short"], "peak": d["peak"], ykey: d[ykey],
             "precision": d["precision"] + cards(d, " · ")}
            for b in shared for m in measured for d in [m["data"]["deployments"][b]] if d["peak"] and d[ykey]]
    if not data:
        return ""
    spec = {"data": {"values": data}, "height": 320,
            "mark": {"type": "point", "filled": True, "size": 46, "opacity": 0.85},
            "encoding": {"x": {"field": "peak", "type": "quantitative", "title": "peak output tok/s",
                               "scale": {"type": "log", "nice": False}, "axis": {"grid": True}},
                         "y": {"field": ykey, "type": "quantitative", "title": ylabel,
                               "scale": {"type": "log", "nice": False}, "axis": {"grid": True}},
                         "color": {"field": "machine", "type": "nominal", "title": None, "scale": machine_scale(names),
                                   "legend": {"orient": "top"}},
                         "shape": {"field": "machine", "type": "nominal", "title": None,
                                   "scale": {"domain": names, "range": SHAPES[:len(names)]}},
                         "tooltip": [{"field": "model", "title": "deployment"}, {"field": "machine"}, {"field": "precision"},
                                     {"field": "peak", "format": ",.1f", "title": "peak tok/s"},
                                     {"field": ykey, "format": ",.2f", "title": ylabel}]}}
    return vega(cid, f"Speed vs {ylabel.split(' (')[0]}", spec)


DRAFTERS = [("dflash", "DFlash"), ("dspark", "DSpark"), ("eagle", "EAGLE"), ("standalone", "draft model"), ("mtp", "MTP")]
STACK_ORDER = ["vLLM", "SGLang", "llama.cpp"]
NO_DRAFT = "∅"  # no speculative decoding


def drafting(bench: str) -> str:
    parts = bench.lower().split("-")
    for key, name in DRAFTERS:
        if any(p.startswith(key) for p in parts):
            return name
    return NO_DRAFT


def flavor(d: dict) -> str:
    """Precision and drafting, the same on every stack: a GGUF BF16 is the BF16 of llama.cpp."""
    return f"{d['precision'].removeprefix('GGUF ')} · {drafting(d['bench'])}"


def stack_rank(stack: str) -> int:
    return STACK_ORDER.index(stack) if stack in STACK_ORDER else len(STACK_ORDER)


def stack_rows(groups: dict, key: str) -> list[dict]:
    """One bar per deployment, grouped by model then flavor; the stack is the bar's slot in its group
    (a grouped bar chart). The group label is a two-column table in monospace."""
    out = []
    for i, (base, v) in enumerate(groups.items()):
        v = sorted((d for d in v if d[key] is not None),
                   key=lambda d: (d["precision"].removeprefix("GGUF "), drafting(d["bench"]) != NO_DRAFT,
                                  drafting(d["bench"]), stack_rank(d["stack"]), d["bench"]))
        first = True
        for d in v:
            f = flavor(d)
            out.append({"base": base, "flavor": f, "stack": d["stack"], "precision": d["precision"],
                        "deployment": d["name"], key: d[key], "band": i % 2, "cells": (base if first else "", f)})
            first = False
    if not out:
        return out
    w = max(len(r["cells"][0]) for r in out)
    wf = max(len(r["flavor"]) for r in out)  # right-aligned: the axis trims trailing spaces
    label_of, used, slots = {}, set(), set()
    for r in out:  # non-breaking spaces: SVG text collapses plain ones and the axis trims trailing ones
        k = (r["base"], r["flavor"])
        if k not in label_of or (label_of[k], r["stack"]) in slots:  # a new group, or a variant in a taken slot
            label = r["cells"][0].ljust(w, "\u00a0") + "\u00a0\u00a0" + r["flavor"].rjust(wf, "\u00a0")
            while label in used:  # the same text in another model: a zero-width space keeps the groups apart
                label += "\u200b"
            used.add(label)
            label_of[k] = label
        r["group"] = label_of[k]
        slots.add((r["group"], r["stack"]))
        del r["cells"]
    pos, prev = 0.0, None  # each bar its own slot, a gap between groups, a wider one between models
    for r in out:
        if prev is not None:
            pos += 1.0 if r["group"] == prev["group"] else 1.7 if r["base"] == prev["base"] else 2.6
        r["pos"], prev = pos, r
    for g in {r["group"] for r in out}:
        ps = [r["pos"] for r in out if r["group"] == g]
        for r in out:
            if r["group"] == g:
                r["center"] = (min(ps) + max(ps)) / 2
    return out


def stack_chart(cid: str, title: str, unit: str, rows: list[dict], key: str) -> str:
    """Grouped horizontal bars: a group per model and flavor, only the stacks it has, its label at its centre.
    Positions are computed here (a quantitative y), so a group has no empty slot and its label sits on its bars."""
    stacks = sorted({r["stack"] for r in rows}, key=stack_rank)
    centers = list(dict.fromkeys((r["center"], r["group"]) for r in rows))
    top = max(r["pos"] for r in rows) + 0.5
    for r in rows:
        r["y0"], r["y1"] = r["pos"] - 0.42, r["pos"] + 0.42
    labels = json.dumps([g for _, g in centers])
    values = [c for c, _ in centers]
    bands, half = [], 1.3  # half the gap between two models
    for i, base in enumerate(dict.fromkeys(r["base"] for r in rows)):
        ps = [r["pos"] for r in rows if r["base"] == base]
        if i % 2:
            bands.append({"b0": min(ps) - half, "b1": max(ps) + half})
    label_px = max(len(g) for _, g in centers) * 6.7 + 10  # the monospace labels, under the band too
    domain = [-half, top - 0.5 + half]
    y_scale = {"domain": domain, "reverse": True, "nice": False, "zero": False}
    y_axis = {"values": values, "labelExpr": f"{labels}[indexof({json.dumps(values)}, datum.value)]",
              "labelFont": "Roboto Mono, ui-monospace, monospace", "labelFontSize": 11, "labelLimit": 0,
              "labelOverlap": False, "labelBound": False, "ticks": False, "domain": False, "grid": False,
              "zindex": 1}  # both layers share the axis; zindex: the labels above the bands
    spec = {"height": round(13 * (domain[1] - domain[0])),
            "layer": [
                {"data": {"values": bands}, "mark": {"type": "rect", "color": "LINE", "opacity": 0.45},
                 "encoding": {"y": {"field": "b0", "type": "quantitative", "title": None, "scale": y_scale, "axis": y_axis},
                              "y2": {"field": "b1"}, "x": {"value": -label_px}, "x2": {"value": "width"}}},
                {"data": {"values": rows}, "mark": {"type": "bar", "cornerRadiusEnd": 2},
                 "encoding": {"y": {"field": "y0", "type": "quantitative", "title": None, "scale": y_scale,
                                    "axis": y_axis},
                              "y2": {"field": "y1"},
                              "x": {"field": key, "type": "quantitative", "title": f"{title} ({unit})", "stack": None},
                              "x2": {"datum": 0},
                              "color": {"field": "stack", "type": "nominal", "title": None, "legend": {"orient": "top"},
                                        "scale": {"domain": stacks,
                                                  "range": ["SERIES0", "SERIES1", "SERIES2", "SERIES3"][:len(stacks)]}},
                              "tooltip": [{"field": "base", "title": "model"}, {"field": "flavor"}, {"field": "stack"},
                                          {"field": "deployment"},
                                          {"field": key, "format": ",.1f", "title": f"{title} {unit}"}]}}]}
    return rh.figure(cid, title) + rh.UC_JS.replace("__SPECS__", json.dumps({cid: spec}).replace("</", "<\\/"))


def hardware_page(machines: list[dict]) -> str:
    measured = [m for m in machines if m["data"]]
    h = [rh.VEGA, "<p class=intro>The same configs on every machine: the same models, engines, precisions and client passes, "
         "so a deployment's numbers compare directly from one machine to the next. A deployment only one machine can "
         "run (NVFP4 needs Blackwell, for one) has no comparison. Add a machine: <code>hardware/&lt;id&gt;/hardware.toml"
         "</code>, its runs exported to <code>runs/</code> (see the README). A deployment too large for one GPU of a "
         "machine with several runs on more of them (vLLM tensor parallel, llama.cpp layer split): its machine says how "
         "many, and its weights are the whole model's.</p>",
         "<h2>Specifications</h2>", specs_table(machines)]
    if len(measured) < 2:
        planned = [m["short"] for m in machines if not m["data"]]
        h.append("<h2>Comparison</h2><p class=sub>Only " + esc(" and ".join(m["short"] for m in measured) or "no machine")
                 + " measured so far" + (f"; {esc(', '.join(planned))} planned" if planned else "")
                 + ". The charts and tables appear here once a second machine's run is exported.</p>")
        return "\n".join(h)
    shared = sorted(set.intersection(*(set(m["data"]["deployments"]) for m in measured)))
    if not shared:
        h.append("<h2>Comparison</h2><p class=sub>No deployment measured on every machine yet.</p>")
        return "\n".join(h)
    rows, ref = [], measured[0]
    score, missing = score_chart("hw-score", measured, shared)
    head = "".join(f"<th>{esc(label)} <span class=unit>{esc(unit)}</span></th>" for _, label, unit, *_ in METRICS)
    for b in shared:
        for i, m in enumerate(measured):
            d = m["data"]["deployments"][b]
            r0 = ref["data"]["deployments"][b]
            cells = []
            for key, _, _, digits, up in METRICS:
                ratio = (f" <span class=sub>×{d[key] / r0[key]:.2f}</span>" if i and d[key] and r0[key] else "")
                cells.append(f"<td>{fmt(d[key], digits)}{ratio}</td>")
            rows.append(f"<tr><td class=model>{esc(d['name']) if not i else ''}</td><td class=left>{esc(m['short'])}"
                        f"{'<span class=desc>' + cards(d) + '</span>' if d.get('gpus', 1) > 1 else ''}</td>"
                        + "".join(cells) + "</tr>")
    h.append("<h2>Summary</h2><p class=sub>Speed is the best output tok/s of a deployment's serving passes (1, 8 or 32 "
             "users); ITT, the inter-token time, is the median time per output token for one user (TPOT); efficiency "
             "is output tokens per joule of GPU energy. Each term is the geometric mean, over the deployments every "
             "machine measured, of the ratio to " + esc(ref["short"]) + "; the score is the geometric mean of the terms"
             + (f" ({esc(', '.join(missing))}: not measured on every machine yet, left out)" if missing else "")
             + ".</p>" + score)
    h.append("<h2>Speed</h2>" + speed_chart("hw-speed", measured, shared))
    h.append("<h2>Speed vs latency and efficiency</h2>"
             + scatter_chart("hw-ttft", measured, shared, "ttft", "TTFT, 1 user (ms)")
             + scatter_chart("hw-itt", measured, shared, "itt", "ITT, 1 user (ms per token)")
             + scatter_chart("hw-eff", measured, shared, "eff", "efficiency (tok/J)"))
    h.append(f"<details class=tables><summary><h2>Tables</h2> every shared deployment, ratios against {esc(ref['short'])}"
             f"</summary><div class=wrap><table class=uc><tr><th class=model>deployment</th><th>machine</th>{head}</tr>"
             + "".join(rows) + "</table></div></details>")
    return "\n".join(h)


def versions_section(machines: list[dict]) -> str:
    """The same deployment in several runs of one machine: what a new version of the stack changed."""
    h = ["<h2>Stack versions</h2>"]
    found = False
    for m in machines:
        runs = m.get("per_run") or []
        if len(runs) < 2:
            continue
        seen = {}
        for d in runs:
            for b in d["deployments"]:
                seen.setdefault(b, []).append(d)
        again = {b: ds for b, ds in seen.items() if len(ds) > 1}
        if not again:
            continue
        found = True
        h.append(f"<h3>{esc(m['short'])}</h3><p class=sub>{len(again)} deployments measured in more than one run. "
                 "Each run's software is in its <code>report/stack.json</code>.</p>")
        for key, label, unit, *_ in (METRICS[0], METRICS[3], METRICS[2]):
            vals = [{"model": d["deployments"][b]["name"], "base": d["deployments"][b]["base"],
                     "run": f"{d['run']} ({d['label']})", "precision": d["deployments"][b]["precision"],
                     key: d["deployments"][b][key]}
                    for b, ds in sorted(again.items()) for d in ds if d["deployments"][b][key] is not None]
            if vals:
                h.append(chart(f"ver-{m['id']}-{key}", label, vals, key, unit, "model", "run", offset=True))
    if not found:
        h.append("<p class=sub>Each machine has one run so far. When a deployment is measured again in a new run "
                 "(a new vLLM, llama.cpp or driver), its numbers in each run show here, side by side.</p>")
    return "\n".join(h)


def stacks_page(machines: list[dict]) -> str:
    h = [rh.VEGA, "<p class=intro>The same model served by different stacks on the same machine: vLLM, SGLang, llama.cpp. "
         "Each stack runs the precision it does best (vLLM FP8 or NVFP4 safetensors, llama.cpp GGUF quants), so a gap "
         "is the stack and its quantization together. Bars are grouped by model, then flavor (precision and "
         "drafting, ∅ for none), with a bar per stack that ran it: the same flavor on two stacks sits side by side. "
         "Same client and passes for "
         "every stack: 1 user, 8 and 32 users, a 4k prompt.</p>"]
    any_group = False
    for m in machines:
        if not m["data"]:
            continue
        groups = {}
        for d in m["data"]["deployments"].values():
            if d["base"]:
                groups.setdefault(d["base"], []).append(d)
        groups = {k: sorted(v, key=lambda d: (d["precision"].removeprefix("GGUF "), drafting(d["bench"]) != NO_DRAFT,
                                              drafting(d["bench"]), stack_rank(d["stack"]), d["bench"]))
                  for k, v in sorted(groups.items())
                  if len({d["stack"] for d in v}) > 1}
        stacks = sorted({d["stack"] for v in groups.values() for d in v})
        h.append(f"<h2>{esc(m['short'])}</h2>")
        if not groups:
            h.append("<p class=sub>No model measured on two stacks on this machine yet.</p>")
            continue
        any_group = True
        h.append(f"<p class=sub>{len(groups)} models on more than one stack: {esc(', '.join(stacks))}.</p>")
        # memory a quantization saves: each deployment's weights against the largest deployment of the same model
        # (its BF16 or FP8 one, usually); copies, so the other pages keep their rows as they are
        groups = {base: [dict(d) for d in v] for base, v in groups.items()}
        for v in groups.values():
            ref = max((d["mem"] for d in v if d["mem"]), default=None)
            for d in v:
                d["saved"] = 100 * (1 - d["mem"] / ref) if d["mem"] and ref else None
        for key, label, unit, *_ in (METRICS[0], METRICS[2], METRICS[1], METRICS[6]):
            rows = stack_rows(groups, key)
            if rows:
                h.append(stack_chart(f"st-{m['id']}-{key}", label, unit, rows, key))
        h.append("<p class=sub>Weights: the memory the model's weights take once loaded (vLLM's own count, draft model "
                 "included; for llama.cpp the GGUF files). <em>saved</em> in the table: how much less than the largest "
                 "deployment of the same model.</p>")
        cols = METRICS + [("saved", "saved", "%", 0, True)]
        head = "".join(f"<th>{esc(label)} <span class=unit>{esc(unit)}</span></th>" for _, label, unit, *_ in cols)
        rows = []
        for base, v in groups.items():
            for i, d in enumerate(v):
                rows.append(f"<tr><td class=left>{esc(base) if not i else ''}</td><td class=left>{esc(flavor(d))}</td>"
                            f"<td class=left>{esc(d['stack'])}</td><td class=model>{esc(d['name'])}</td>"
                            + "".join(f"<td>{fmt(d[k], g)}</td>" for k, _, _, g, _ in cols) + "</tr>")
        h.append("<details class=tables><summary><h2>Tables</h2> every deployment of these models</summary>"
                 f"<div class=wrap><table class=uc><tr><th>model</th><th>flavor</th><th>stack</th><th class=model>deployment</th>{head}</tr>"
                 + "".join(rows) + "</table></div></details>")
        off = {}
        for b, e in sorted(m["data"]["unsupported"].items()):
            if e.get("kind") == "unsupported":
                why = (e.get("reason") or "unsupported").split(" (")[0].split("; ")[0].rstrip(".")
                off.setdefault(why, []).append(b.removeprefix("homelab-"))
        if off:
            items = ["<li>" + ", ".join(f"<code>{esc(b)}</code>" for b in bs) + f": {esc(why)}</li>" for why, bs in off.items()]
            h.append("<div class=note>Not measured on this machine:<ul>" + "".join(items) + "</ul></div>")
    h.append(versions_section(machines))
    if not any(d["stack"].lower().startswith("sglang") for m in machines if m["data"] for d in m["data"]["deployments"].values()):
        h.append("<div class=note>SGLang: configured (<code>homelab-sglang-*</code> in <code>configs/homelab/text.yaml</code>) "
                 "but not measured yet: it needs its own environment, which milabench does not install yet.</div>")
    return "\n".join(h) if any_group or len(h) > 1 else ""
