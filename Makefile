RUN  ?= runs/homelab.2026-11-11_00-11-41
PORT ?= 8000
HOST ?= 127.0.0.1
PY   ?= python3

.PHONY: serve site report all

## serve: serve docs/ at http://$(HOST):$(PORT) (make serve PORT=8080, HOST=0.0.0.0 to reach it from another machine)
serve:
	@echo "http://$(HOST):$(PORT)/"
	$(PY) -m http.server $(PORT) --bind $(HOST) --directory docs

## report: runs/<run>/report/report.json from the run data
report:
	$(PY) report/report.py $(RUN)

## site: docs/ from the report and updates/*.toml
site:
	$(PY) report/build_site.py $(RUN) --out docs

## all: report, then site
all: report site
