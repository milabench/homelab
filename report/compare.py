"""The comparison pages: the same deployments across machines (hardware/<id>/hardware.toml), and the same model across
serving stacks (vLLM, SGLang, llama.cpp...). Both read the per-deployment numbers of the LLM leaderboard, from any
exported run's report/report.json."""

import glob
import json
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
             "gpus": what.get("gpus") or 1}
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
    charts, rows = [], []
    for key, label, unit, digits, up in METRICS[:4] + METRICS[5:6]:
        data = [{"model": m["data"]["deployments"][b]["name"], "machine": m["short"], key: m["data"]["deployments"][b][key],
                 "precision": m["data"]["deployments"][b]["precision"] + cards(m["data"]["deployments"][b], " · ")}
                for b in shared for m in measured if m["data"]["deployments"][b][key] is not None]
        if data:
            charts.append(chart(f"hw-{key}", f"{label}", data, key, unit, "model", "machine", offset=True))
    ref = measured[0]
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
    h.append("<h2>Comparison</h2>" + "".join(charts))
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
         "is the stack and its quantization together; the precision is on every bar. Same client and passes for "
         "every stack: 1 user, 8 and 32 users, a 4k prompt.</p>"]
    any_group = False
    for m in machines:
        if not m["data"]:
            continue
        groups = {}
        for d in m["data"]["deployments"].values():
            if d["base"]:
                groups.setdefault(d["base"], []).append(d)
        groups = {k: sorted(v, key=lambda d: (d["stack"], d["precision"])) for k, v in sorted(groups.items())
                  if len({d["stack"] for d in v}) > 1}
        stacks = sorted({d["stack"] for v in groups.values() for d in v})
        h.append(f"<h2>{esc(m['short'])}</h2>")
        if not groups:
            h.append("<p class=sub>No model measured on two stacks on this machine yet.</p>")
            continue
        any_group = True
        h.append(f"<p class=sub>{len(groups)} models on more than one stack: {esc(', '.join(stacks))}.</p>")
        data = [dict(d, model=d["name"], label=f"{d['stack']} · {d['precision']}") for v in groups.values() for d in v]
        for key, label, unit, *_ in (METRICS[0], METRICS[2], METRICS[1]):
            vals = [{"model": x["model"], "base": x["base"], "stack": x["stack"], "precision": x["precision"], key: x[key]}
                    for x in data if x[key] is not None]
            if vals:
                h.append(chart(f"st-{m['id']}-{key}", f"{label}", vals, key, unit, "base", "stack"))
        head = "".join(f"<th>{esc(label)} <span class=unit>{esc(unit)}</span></th>" for _, label, unit, *_ in METRICS)
        rows = []
        for base, v in groups.items():
            for i, d in enumerate(v):
                rows.append(f"<tr><td class=left>{esc(base) if not i else ''}</td><td class=model>{esc(d['name'])}"
                            f"<span class=desc>{esc(d['stack'])} · {esc(d['precision'])}</span></td>"
                            + "".join(f"<td>{fmt(d[k], g)}</td>" for k, _, _, g, _ in METRICS) + "</tr>")
        h.append("<details class=tables><summary><h2>Tables</h2> every deployment of these models</summary>"
                 f"<div class=wrap><table class=uc><tr><th>model</th><th class=model>deployment</th>{head}</tr>"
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
