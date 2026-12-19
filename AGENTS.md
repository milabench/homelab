# AGENTS.md

How to add results to the homelab report: run benchmarks, bring their results into this repository, write the
weekly update, and rebuild the site. The README explains what the report is and how the data and energy are
computed. This file covers the steps and the rules. `make help` lists every target.

## Roles

Four agents share the work, each in its own session: the **implementer** (configs, report code, benchmark code in
its own milabench clone), the **scout** (the week's new models), the **queue manager** (runs the benchmarks, keeps
`QUEUE.md` and `PREV.md`) and the **reporter** (new results into the repo, the site, the weekly update). Read this
file, then your role's file in [agents/](agents/README.md): who owns which files, and how to send another role a
request. Agents keep their working state in `workspace/`, which git ignores.

## Rules

- **One benchmark run at a time per machine.** The GPU memory is shared with the rest of the machine, and two runs
  push it out of memory. `make status` shows what is running. `make bench` refuses to start while a milabench run is
  on. If one is, add your benchmarks to its queue or wait. Don't pass `FORCE=1` unless the maintainer asks.
- **Don't run milabench's own test suite (`benchmate` tests) on a machine that is running benchmarks.** Its GPU
  tests kill every GPU process, the running benchmark included.
- **`docs/` is generated.** Change the code in `report/` or the files in `updates/` and `hardware/`, then rebuild
  with `make site`. Never edit HTML in `docs/` by hand.
- **`runs/` is generated too.** Only `make export` / `make refresh` write it, from milabench's run folder. Never edit a
  `.data` file or `report.json` by hand. To fix a result, rerun the benchmark.
- **The repository is public.** Ask the maintainer before you commit and push. The export removes the home folder and
  LAN addresses, so keep it that way: no tokens, personal paths, or private hostnames in code, configs or updates.
- **`configs/` is the source of truth** for the homelab suite: milabench runs these files (`make bench` passes them
  to milabench's `run.sh`). Change a benchmark here, never in milabench's `config/homelab`. The benchmark code
  stays in milabench (each `definition:` points into its checkout); code changes belong there.
- **Every entry has a `release_date:`**, the day the model's original weights were first published on Hugging
  Face, so every chart dates a model the same way. `make dates` adds the missing ones and lists the entries it
  can't date (no model repo in the entry): write theirs by hand, with the source in a comment.
- **Disk.** Model weights take hundreds of GB. Don't delete weights or caches unless the maintainer asks.
- **Report what happened.** If a pass failed, say so and give its status and the reason from the run log. Don't
  leave it out of an update, and don't rerun it again and again to get a number.
- Report code is Python 3.11+ with the standard library only.

## Runs and machines

A run is one campaign on one machine: a batch of new models, or the same models again on a new version of the
stack (vLLM, llama.cpp, torch, the driver). Its export lives in `runs/<machine>/<run>/`, and its software is
recorded in `report/stack.json`. A machine can have any number of runs.

- **The pages show each machine's latest results:** for each benchmark, the newest run that measured it (`make
  site` builds them from a merged view of the machine's runs; nothing is copied). Older results stay in their run.
- **LLM › Serving Stacks compares the runs:** a deployment measured in two runs of a machine shows each run's
  numbers, labelled with its software.
- **Start a new run** (`RUN_NAME=...`, or no `RESUME`) for a new batch of models or a new stack version. **Resume a
  run** (`RESUME=<run>`) only to redo its own failed passes, on the same software.

`make runs` lists every machine's runs with their software. `MACHINE` (default `GB10`) picks the machine for every
target below.

## Refresh the report with new results

```bash
make status                                   # the machine's runs, the newest one's milabench folder, what is running
make refresh                                  # export the newest run again, its report.json, the site
make refresh SRC=$MILABENCH_BASE/runs/<run>   # another run of the machine (a new one lands in runs/<machine>/<run>/)
make check                                    # build into a scratch folder: fails on a bad update/hardware file
make serve                                    # look at the pages you changed: http://127.0.0.1:8000
```

`make refresh` is safe while the run is going: a pass in progress shows as `running`. Export, report and site take
a few minutes in all.

## Run a new benchmark

1. **The config entry.** Add the entry to the right file in `configs/homelab/`: `text.yaml` for LLM serving and
   accuracy, `ocr.yaml`, `image.yaml`, `video.yaml`, `audio.yaml`, `tts.yaml`, `embeddings.yaml`, `finetune.yaml`
   and so on. Copy a sibling entry of the same kind (same engine, same `inherits`) and change only the model, the
   precision and the flags it needs. The comments at the top of each file and in `_base.yaml` explain the passes
   and the shared settings. One entry is one deployment: a model, an engine and a precision. Then `make dates`
   for its `release_date:`.
2. **Run it**, in a run of its own (one run per batch: the week's new models together):
   ```bash
   make bench CONFIG=text.yaml SELECT=homelab-vllm-<model>,homelab-vllm-<other> RUN_NAME=homelab.$(date +%F)-<what>
   ```
   Use `RESUME=<run>` instead only to redo failed passes of that run on the same software.
3. **Check the result.** Run `make refresh SRC=$MILABENCH_BASE/runs/<run>`, then look for the model on its pages. For each pass that didn't
   finish `ok` (`failed`, `killed-oom`, `missing-end`), read the reason in the run's log or `memguard.log` before
   rerunning. A benchmark that hangs the machine or can't run on it goes in milabench's quarantine (the maintainer
   decides).

## Write the weekly update

There is one update per ISO week the suite changed (`updates/<year>-W<week>.toml`, Monday to Sunday).

```bash
make whatsnew               # deployments with their first result this week, and the updates that list them
make whatsnew WEEK=2026-W49 # another week
make week                   # create this week's file if it doesn't exist
```

`make whatsnew` prints a `[[model]]` stub for each deployment no update lists yet. Copy the ones that belong in the
update into the week's file, then write `title`, `tagline` and `summary` from the numbers on the site. Be factual:
say what was measured and what to look at. Keep failures in. Then `make site`, and open `update-<year>-w<week>.html`.
The build stops if a listed benchmark has no results.

## Add a machine

1. Write `hardware/<id>/hardware.toml` from `hardware/GB10/hardware.toml`, with `status = "planned"` until it
   has results. Take the figures from the machine itself (`lscpu`, `/proc/meminfo`, the driver's tools) and give the
   source of any figure taken from a spec sheet.
   Set `unified_memory = true` when the GPU allocates from the system memory (GB10, Strix Halo), not for a card
   with its own memory.
2. Run the same configs on it (`make bench`, a new run). Leave out what the hardware can't run (NVFP4 needs NVIDIA
   Blackwell, for example). On a machine nodemon can't read the GPU of (it reads NVIDIA's only, for now), energy
   comes from the benchmarks' own GPU samples (power × time), which is rougher.
3. On that machine, `make refresh MACHINE=<id> SRC=$MILABENCH_BASE/runs/<run>`. The run lands in
   `runs/<id>/<run>/`. Set `status = "measured"` and run `make site`: each section's Hardware page (LLM › Hardware, Asset Generation › Hardware...) compares the benchmarks
   that two or more machines have measured. The other pages show `MACHINE` (default `GB10`).

## Change the report

| file | what it does |
|---|---|
| `report/export_run.py` | milabench run folder → `runs/<machine>/<run>`: one attempt per benchmark, lean logs, 1 Hz GPU samples in `<file>.gpu.tsv`, media, scrubbing, `stack.json`. `--slim` converts an older export in place |
| `report/report.py` | a run → `report/report.json`: one row per benchmark and pass, with energy over the work window |
| `report/machines.py` | the machines and their runs; a machine's merged view (each benchmark from its newest run); `make runs` |
| `report/report_html.py` | rows → the HTML sections and charts (Vega-Lite) |
| `report/build_site.py` | sections → the pages, the sidebars, the weekly updates, heading links |
| `report/compare.py` | the Hardware pages (LLM › Hardware, and one per domain: Asset Generation, OCR, TTS, STT) and LLM › Serving Stacks |
| `report/whatsnew.py` | what landed in a week (`make whatsnew`) |
| `report/config_dates.py` | each config entry's `release_date:` (`make dates`) |

After a change, run `make all` (or `make site` if only the pages changed), then `make check`, then open every page
you touched. Charts take their size from the page: check them at a desktop width, not just that the build works.
