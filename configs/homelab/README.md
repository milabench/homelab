Frozen copy of milabench config/homelab (+ config/_defaults.yaml) taken 2026-11-26 for the homelab queue,
so the repo's configs can be restructured freely (user decision 2026-11-26). Benchmark code still comes
from the live tree: every definition is an absolute path into /opt/work/benchdevenv/milabench/benchmarks/.
Queue scripts use CONFIG=../../../configs/homelab/<file>.yaml (run.sh prefixes config/homelab/).
Edit these files only for queue fixes; log changes in /opt/milabench/runs/QUEUE.md.
