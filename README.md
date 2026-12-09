# Homelab benchmarks

What prosumer AI machines can do: chat and coding models, image / video / audio generation, tool calling,
embeddings, long context, vision, OCR, text to speech, batch jobs and fine-tuning. For each model we measure speed,
accuracy, memory and energy, the same way on every machine, with [milabench](https://github.com/milabench/milabench).
The machines are described in [`hardware/`](hardware/): so far a GB10 machine (a Dell Pro Max with GB10, 128 GB
unified memory), with an AMD Strix Halo machine planned.

**The report:** https://milabench.github.io/homelab/ (GitHub Pages, served from [`docs/`](docs/)). The left sidebar
has the sections:

- **Updates** (the landing page): one page per week the suite changed (we aim for one a week): the models added
  that week, their rank on each criterion, and every chart they are in, in pink against the leaderboard's top 5.
- **LLM**: the leaderboard, with sub-pages **Serving** (quality, throughput, memory, energy, long context, batch),
  **Agents** (time to solution, Terminal-Bench, tool calling), **Embedding**, **Multi Modality (Image)** and
  **Fine Tuning**.
- **Asset Generation**: every generation model by kind, with sub-pages **Image**, **Video** and **Audio** for the
  outputs.
- **OCR**, **Text To Speech**, **Speech to Text**.
- **Hardware**: every machine's specifications side by side, and the same deployments compared across machines.
- **Serving Stacks**: the same model on vLLM, SGLang and llama.cpp, on each machine.

Every heading has a link to itself (the `#` that shows on hover), to share a section; a link into a folded table
opens it.

The right sidebar highlights one model in every chart and table of the page. The choice stays as you move between
pages. Add `?pick=<model>` to a page's address to share a highlighted view.

## What is in this repository

| path | what |
|---|---|
| `configs/` | The milabench configs the results were measured with: `configs/homelab/*.yaml` plus `configs/_defaults.yaml`. This is a copy of the configs the run queue used (frozen 2026-11-26, with fixes logged since). |
| `runs/<machine>/<run>/` | A run's data: a lean, consolidated export of milabench's run folder (see [Run data](#run-data)). A machine has a run per campaign: a batch of models, or a new version of the stack. The pages show each benchmark's newest run. |
| `runs/<machine>/<run>/report/` | `report.json` / `.csv` / `.md`: one row per benchmark and pass, derived from the data by `report/report.py`. Also the run plan, model sizes, the quarantine, the run machine's clock, the milabench commits used, and the software of each deployment (`stack.json`). |
| `hardware/<id>/hardware.toml` | One folder per machine: its specifications. |
| `updates/<year>-W<week>.toml` | One file per weekly update (ISO week). |
| `report/` | The report code: `report.py` (data → rows), `report_html.py` (rows → HTML sections), `build_site.py` (sections → the site's pages and sidebars), `export_run.py` (milabench run folder → `runs/<machine>/<run>`), `machines.py` (machines, runs, the merged view), `compare.py` (Hardware, Serving Stacks), `whatsnew.py`, `release_dates.*`, `lcb_prompt_sha1.*`. |
| `docs/` | The generated site, with its media under `docs/gallery/`. Don't edit it by hand: rebuild it. |

## Rebuild the report from this repository

The day-to-day steps (refresh with new results, run a benchmark, write the weekly update, add a machine) are in
[`AGENTS.md`](AGENTS.md), with `make` targets for each (`make help`).

No GPU needed. Python 3.11+, standard library only:

```bash
python3 report/report.py runs/GB10/homelab.2026-11-11_00-11-41      # a run's report/report.json from its data
python3 report/build_site.py --machine GB10 --out docs                 # the site: each benchmark from its newest run
make serve                                                              # http://127.0.0.1:8000
```

`report.py` takes about 30 s, and `build_site.py` a few seconds. The media in the export are already converted, so
neither Pillow nor ffmpeg is needed.

### Add the week's update

Create `updates/<year>-W<week>.toml`, named for the ISO week (Monday to Sunday) the models landed
(`date +%G-W%V`). See [`updates/2026-W49.toml`](updates/2026-W49.toml):

```toml
summary = """What changed in the suite this week."""

[[model]]                                            # one per model added this week (none is fine)
title = "Qwen4 35B-A3B (FP8, MTP)"
tagline = "vLLM, FP8 weights, MTP speculative decoding"
date = 2026-12-06
benchmarks = ["homelab-vllm-qwen4-35b-a3b-fp8-mtp"]  # the model's benchmark names in report.json (without the .pass)
summary = """Why it matters, what to look at."""
```

Then rebuild the site. The build stops if a listed benchmark has no results. The page is `update-<year>-w<week>.html`,
and the Updates page and the sidebar list the weeks newest first.

### Add a machine

Create `hardware/<id>/hardware.toml` (see [`hardware/GB10/hardware.toml`](hardware/GB10/hardware.toml)): `name`,
`short`, `status` (`measured` or `planned`), `unified_memory`, and the `[chip]`, `[memory]`, `[system]` and
`[software]` tables. Run the same configs on it and export the run into `runs/<id>/` (step 6 below). The Hardware
page compares every deployment that two machines or more have measured. Its numbers come from the run's own
`report.json`, so the main pages keep showing the run given to `build_site.py`.

## Reproduce the measurements

You need the hardware for this part. The steps below are what produced `runs/GB10/homelab.2026-11-11_00-11-41`.

1. **Machine.** One of the machines in `hardware/` (the run in this repository is from `hardware/GB10`), Ubuntu with the NVIDIA driver, `podman` (for the code-grading and
   Terminal-Bench containers), and disk for the weights: hundreds of GB per config, more than 1 TB for the
   whole suite. You can delete a model's weights once its benchmarks have passed.
2. **milabench.** Clone https://github.com/milabench/milabench and check out the commit your benchmarks need.
   `runs/<machine>/<run>/report/provenance.json` lists the commits the run used and which benchmarks ran with each. The run
   started on `xpu` at `731c4ded` and later benchmarks ran on later commits of that branch. The working tree
   sometimes had uncommitted changes, so treat a commit as the nearest published state, not an exact one.
3. **Configs.** Use `configs/homelab/` from this repository. Each `definition:` points to an absolute path in the
   milabench checkout (`/opt/work/benchdevenv/milabench/benchmarks/...`). Replace that prefix with your checkout:
   ```bash
   sed -i "s|/opt/work/benchdevenv/milabench/|$PWD/milabench/|" configs/homelab/*.yaml
   ```
4. **Environment.** These are the defaults of milabench's `scripts/homelab/run.sh`:
   ```bash
   export MILABENCH_BASE=/opt/milabench                     # venvs, weights (data/hub), runs
   uv venv -p 3.12 $MILABENCH_BASE/venv/homelab-cli
   uv pip install --python $MILABENCH_BASE/venv/homelab-cli/bin/python -e milabench -e milabench/benchmate nvidia-ml-py
   ```
   Engines provisioned outside milabench (ComfyUI, llama.cpp, the container images some vLLM models need) are
   described in `configs/homelab/_base.yaml` and in each entry's comments.
5. **Run.** All of it, or one config / a few benchmarks:
   ```bash
   CONFIG=$PWD/configs/homelab/all.yaml nohup milabench/scripts/homelab/run.sh > $MILABENCH_BASE/runs/homelab.log 2>&1 &
   CONFIG=$PWD/configs/homelab/text.yaml SELECT=homelab-vllm-gemma4-31b-nvfp4-mtp milabench/scripts/homelab/run.sh
   ```
   `run.sh` starts the node monitor (nodemon: GPU power, the NVML energy counter, temperature, memory, once per
   second) and the memory guard, which stops a benchmark before the machine runs out of unified memory. Benchmarks
   that hung the machine are listed in `runs/<machine>/<run>/report/quarantine.json`.
6. **Export into this repository**, then rebuild:
   ```bash
   python3 report/export_run.py $MILABENCH_BASE/runs/<run> runs/<machine>/<run> --force
   python3 report/report.py runs/<machine>/<run> && python3 report/build_site.py --machine <machine> --out docs
   ```

### SWE-bench time limit

From 2026-12-08, each SWE-bench task also has 1 hour of wall-clock (`time_limit: 3600` in the `swebench` pass
of `configs/homelab/text.yaml`), on top of the 250-step limit. A task over the limit stops before its next model
call and counts as unsolved. The pass summary reports it as `time_limit`, next to `step_limit`. Earlier SWE-bench
results ran without it.

**Why:** mini-swe-agent starts each task's container as `sleep 2h`. One task (Qwen4 NVFP4, `django__django-16263`)
was still running when its container expired. The agent then kept querying the model against a dead container until
the step limit, for hours, and the pass waited for it. Killing the agent loses the pass, because the grading runs
only after the agent exits.

**The change** is in milabench's `benchmate/benchmate/benchserve/swebench.py` (uncommitted on `xpu` when this was
written). If your checkout doesn't read `time_limit`, add two overrides to the `mini-swe-agent swebench` command it
builds (mini-swe-agent 2.x):

```python
time_limit = int(spec.get("time_limit", 3600))
agent += ["-c", f"agent.wall_time_limit_seconds={time_limit}",
          # the container must outlive the agent: mini-swe-agent runs `sleep <container_timeout>`, default 2h
          "-c", f"environment.container_timeout={time_limit + 1800 if time_limit else 6 * 3600}s"]
```

Then count `TimeExceeded` as its own status in the summary: `"time_limit": statuses.get("TimeExceeded", 0)`,
and subtract it from `errors`. `time_limit: 0` turns the limit off.

**Resuming a pass.** The same change makes the pass resumable. Before it, a killed or crashed agent lost every
task, because `subprocess.run(agent, check=True)` raised before the grading.
- Run the agent with `check=False`.
- Grade whatever `trajectories/preds.json` holds. Tasks that didn't finish show as `missing` and count in `errors`.
- Push that summary with `partial: true`, then fail the pass so the queue reruns it.

A rerun (milabench `RESUME`) uses the same trajectories folder. mini-swe-agent skips every task already in
`preds.json`, so only the unfinished tasks run again. Each attempt's wall time is appended to
`trajectories/agent_attempts.jsonl`. `agent_hours` is the sum of those, or a line's `counted_seconds` if it has
one. The first use of this was Qwen4 NVFP4 on 2026-12-08: its killed attempt counts until 10:35, when its other 49
tasks were done. To check that a run had it: the pass's `AGENT (...)` line in
the benchmark's output carries `agent.wall_time_limit_seconds=`, and its `agent_summary` has `time_limit_setting`.

Rerunning won't reproduce the numbers exactly. Speeds depend on the driver, CUDA, vLLM and llama.cpp versions
(the server command of each benchmark is in its `.data` file's config event), and on temperature: a small
machine throttles under sustained load (the GB10 does).

## Run data

`report/export_run.py` turns milabench's run folder (9.7 GB for this run) into `runs/<machine>/<run>` (about
350 MB). It keeps exactly what the report reads:

- **One attempt per benchmark.** A rerun appends to its `.data` file. The export keeps the last attempt whole and
  carries forward only the summaries of earlier attempts that it did not redo, such as an accuracy task that
  wasn't rerun. That is what the report showed anyway. Server logs keep every attempt, because a pass that wasn't
  rerun ran against an earlier server, and the report matches each pass with the server that was up when it
  started. Superseded and archived attempts (`superseded-*`, `attic-*`, `archive-*`) are left out.
- **No stdout / stderr**, except the lines the report parses: errors (the last 3 copies of each), vLLM's memory
  accounting and its 10 s throughput lines, and QualityBench's command. One OCR benchmark alone had 1.6 M lines of
  repeated worker tracebacks.
- **GPU samples once per second**, in a table beside each `.data` file (`<file>.gpu.tsv`). Memory and temperature
  keep their peak within each second. Power and load keep their mean, plus the peak power. They come from inside
  the benchmark, on any vendor's GPU.
- **nodemon**: the machine's GPU and memory samples (`nodemon/<session>/nodes/*.{gpu,mem}.tsv`), with the columns
  the report reads: the energy counter, power, temperature, SM clock, memory used. nodemon reads NVIDIA GPUs only for
  now. Elsewhere, energy comes from the benchmark's GPU samples (power × time).
- **The software** of each deployment, from the run's own logs (`report/stack.json`): vLLM, torch, CUDA or HIP,
  the kernel, the milabench commit. llama.cpp doesn't log its build yet.
- **QualityBench / Terminal-Bench**: the state, timing and grade files, and run.log's task lines. Per-sample
  outputs of the accuracy suites are not kept.
- **Media** as the report shows them: 512 px JPEG, 96 kbps MP3, 480p video.
- **Scrubbed**: the home folder becomes `~` and LAN addresses become `<lan-ip>`.

### Energy

GPU energy is read from the NVML energy counter (nodemon, one sample per second), taken over the benchmark's
**work window**. `report.json` records which window applies to each row (`energy_window`):

| `energy_window` | the window | used for |
|---|---|---|
| `requests` | first request to last reply (the client's pass summary) | serving passes, batch jobs |
| `items` | first item's start to last item's end | image / video / audio generation, ASR |
| `server busy` | the time vLLM had requests running or waiting (its 10 s stats lines) | accuracy passes against vLLM (QualityBench, BFCL, RULER, VQA, Terminal-Bench) |
| `tasks` | each QualityBench task, from its start to its next log line | accuracy benchmarks on llama.cpp (no stats lines; grading time included) |
| `process` | the whole benchmark process | when none of the above is available |

Model loading, warmup, and the grading between tasks are left out of `energy_j`. `energy_process_j` keeps the
energy of the whole process. The overview cards also count everything spent: reruns, loading, and idle time
between benchmarks.
