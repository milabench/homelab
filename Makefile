PORT ?= 8123
HOST ?= 0.0.0.0
PY   ?= python3

# the machine (hardware/<id>/) and the run (runs/<machine>/<run>/, default: the machine's newest)
MACHINE ?= GB10
# computed once (:=): an export removes the run's report.json while it rewrites the folder, and a lazy value read
# after it would lose the run
ifeq ($(origin RUN),undefined)
RUN := $(patsubst %/report/,%,$(lastword $(sort $(wildcard runs/$(MACHINE)/*/report/))))
endif

# milabench: the checkout the configs' definition: paths point to, and its base (venvs, weights, runs)
MILABENCH_SRC  ?= /opt/work/benchdevenv/milabench
MILABENCH_BASE ?= /opt/milabench
# the milabench run folder to export (default: the one RUN came from)
ifeq ($(origin SRC),undefined)
SRC := $(patsubst %/,%,$(MILABENCH_BASE))/runs/$(notdir $(RUN))
endif
WEEK ?= $(shell date +%G-W%V)

.PHONY: help serve site report all export refresh whatsnew week check bench status runs dates milabench-clone

## help: list the targets
help:
	@grep -E '^## ' $(MAKEFILE_LIST) | sed 's/^## /  /'

## serve: serve docs/ at http://$(HOST):$(PORT) (make serve PORT=8080, HOST=0.0.0.0 to reach it from another machine)
serve:
	@echo "http://$(HOST):$(PORT)/"
	$(PY) -m http.server $(PORT) --bind $(HOST) --directory docs

## runs: every machine and its runs, oldest first, with each run's software (report/stack.json)
runs:
	@$(PY) report/machines.py

## report: report.json of RUN from its data (default: MACHINE's newest run)
report:
	$(PY) report/report.py $(RUN)

## site: docs/ for MACHINE (each benchmark from the newest run that measured it), the updates, the hardware
site:
	$(PY) report/build_site.py --machine $(MACHINE) --out docs

## all: report, then site
all: report site

## export: milabench's run folder (SRC=...) into runs/$(MACHINE)/<its name>, replacing it: lean, consolidated, scrubbed
export:
	@test -d "$(SRC)" || { echo "no run folder $(SRC): set SRC=<milabench run folder>"; exit 1; }
	$(PY) report/export_run.py $(SRC) runs/$(MACHINE)/$(notdir $(SRC)) --force

## refresh: export SRC, its report, the site: pick up a run's new results (safe while it runs: a pass in progress shows as running)
refresh: export
	$(MAKE) report RUN=runs/$(MACHINE)/$(notdir $(SRC))
	$(MAKE) site

## whatsnew: MACHINE's deployments whose first result is in WEEK (default this week), and the updates that list them
whatsnew:
	$(PY) report/whatsnew.py --machine $(MACHINE) --week $(WEEK)

## week: create updates/$(WEEK).toml (this ISO week) from the template, if it does not exist
week:
	@f=updates/$(WEEK).toml; if [ -e $$f ]; then echo "$$f exists"; else \
	  printf '%s\n' '# Week $(WEEK): see README "Add the week'"'"'s update". Fill it from `make whatsnew`.' '' \
	    'summary = """' 'TODO: what changed in the suite this week.' '"""' > $$f; echo "created $$f"; fi

## dates: add a release_date to every config entry without one (Hugging Face), list those to date by hand
dates:
	$(PY) report/config_dates.py --fill

## check: build the site into a scratch folder: fails on a bad update or hardware file, or a model without results
check:
	@tmp=$$(mktemp -d /tmp/homelab-check.XXXXXX) || exit 1; \
	  if $(PY) report/build_site.py --machine $(MACHINE) --out $$tmp/docs > $$tmp/log 2>&1; then tail -1 $$tmp/log | cut -c1-200; echo check ok; \
	  else cat $$tmp/log; echo "check failed (build output kept in $$tmp)"; exit 1; fi

## status: the machine's runs, the newest one's milabench source, this week's update, and whether a benchmark is running
status:
	@echo "MACHINE $(MACHINE): $$(ls -d runs/$(MACHINE)/*/ 2>/dev/null | wc -l) run(s) in runs/$(MACHINE)/"
	@echo "RUN  $(RUN)  ($$(ls $(RUN) 2>/dev/null | wc -l) files)"
	@echo "SRC  $(SRC)  $$(test -d $(SRC) && echo "(last change $$(stat -c %y $(SRC) | cut -c1-16))" || echo '(missing)')"
	@echo "WEEK $(WEEK)  $$(test -e updates/$(WEEK).toml && echo 'update exists' || echo 'no update yet (make week)')"
	@pids=$$(pgrep -f '^[^ ]*python[^ ]* [^ ]*bin/milabench run '); if [ -n "$$pids" ]; then for p in $$pids; do \
	  echo "busy: pid $$p, up $$(ps -o etime= -p $$p | tr -d ' '), $$(ps -o args= -p $$p | grep -oE -- '--(select|run-name) [^ ]+' | tr '\n' ' ')"; done; \
	  else echo "idle: no milabench run on this machine"; fi

## bench: run benchmarks: make bench CONFIG=text.yaml SELECT=a,b [RUN_NAME=<new run> | RESUME=<run>] (refuses while another milabench run is on)
bench:
	@test -n "$(CONFIG)" || { echo "set CONFIG=<file in configs/homelab> and SELECT=<bench,...>"; exit 1; }
	@if pgrep -f '^[^ ]*python[^ ]* [^ ]*bin/milabench run ' > /dev/null && [ -z "$(FORCE)" ]; then \
	  echo "a milabench run is already on this machine (make status): one at a time, the GPU memory is shared."; \
	  echo "queue your benchmarks with it, or wait; FORCE=1 to run anyway."; exit 1; fi
	CONFIG=$(abspath configs/homelab/$(CONFIG)) SELECT=$(SELECT) $(if $(RESUME),RESUME=$(RESUME)) $(if $(RUN_NAME),RUN_NAME=$(RUN_NAME)) \
	  MILABENCH_BASE=$(MILABENCH_BASE) $(MILABENCH_SRC)/scripts/homelab/run.sh

## milabench-clone: the implementer's own milabench clone in workspace/milabench (agents/implementer.md): git pull there to update it
milabench-clone:
	@if [ -d workspace/milabench/.git ]; then echo "workspace/milabench exists: git -C workspace/milabench pull"; else \
	  git clone $(MILABENCH_SRC) workspace/milabench && \
	  git -C workspace/milabench remote add github "$$(git -C $(MILABENCH_SRC) remote get-url origin)" && \
	  echo "workspace/milabench: origin = $(MILABENCH_SRC) (the shared checkout), github = the GitHub repository"; fi
