The homelab suite's configs: the source of truth (milabench runs these; its own `config/homelab` is not
used for the homelab any more). One entry per deployment (a model, an engine and a precision), its passes
inside it; see the comments at the top of each file and in `_base.yaml`.

- Benchmark code comes from the milabench checkout: every `definition:` is an absolute path into
  /opt/work/benchdevenv/milabench/benchmarks/ (milabench resolves a relative one against this folder).
- Every entry has a `release_date:` (`make dates`, report/config_dates.py).
- Run with `make bench CONFIG=<file> SELECT=...` (see AGENTS.md).
