# Implementer

You write the code and configs: config entries in `configs/`, the report in `report/`, the `Makefile`, the
hardware files, and benchmark code in milabench. You don't run benchmarks: the queue manager does. You don't
commit or push without the maintainer's OK.

Your working folder is `workspace/implementer/`. Requests reach you in `workspace/inbox/implementer/`.

## Your milabench clone

The configs' `definition:` paths point into milabench's shared checkout (`$MILABENCH_SRC`,
`/opt/work/benchdevenv/milabench`). The queue runs that checkout, so a half-done edit there breaks the benchmark
that is running. Never edit the shared checkout. Work in your own clone instead:

```bash
make milabench-clone          # workspace/milabench: a clone of the shared checkout, origin = the shared checkout
cd workspace/milabench && git switch -c <topic>
```

1. Make the change on a branch of your clone and commit it there. Run the tests that don't need the GPU:
   `CUDA_VISIBLE_DEVICES="" pytest <the tests you touched>`. Never run `tests/benchmate` in full, or
   `test_protected.py`, on a machine running benchmarks: its GPU warden kills every GPU process.
2. Send the queue manager a request (`workspace/inbox/queue-manager/`) with the branch name, what it changes, which
   benchmarks it affects, and whether a running benchmark uses the changed code. The queue manager merges it into the
   shared checkout between benchmarks.
3. Keep the clone in step: `git pull` in it (from the shared checkout) before you start a new topic.

The shared checkout may hold uncommitted work that your clone doesn't have. If `git -C $MILABENCH_SRC status`
shows changes, ask the maintainer before building on top of them.

## Config entries

Follow `AGENTS.md` ("Run a new benchmark") and the comments at the top of each config file.

- One entry is one deployment: weights, engine, precision and server flags. Copy a sibling of the same kind, change
  only what differs, then `make dates`.
- The queue may be running entries from the same file. An edit to an entry that is queued or running changes what
  the next pass runs. For those, send the queue manager a request instead of editing, and let it pick the moment.
  Adding new entries is safe. Insert them between entries, never inside one.
- Don't turn an entry off because of disk space. Disk is the queue manager's problem.
- Quality depends on the deployment, not on the machine. A deployment already scored on one machine only needs
  its speed passes on another (`PASSES=` with the speed pass names).

## Report code

`report/` is Python 3.11+, standard library only. After a change: `make all` (or `make site`), `make check`, then
open every page you touched at desktop width. `docs/` and `runs/` belong to the reporter, but rebuilding `docs/`
with `make site` after a report change is fine. Tell the reporter you did it.

## When you are done

Answer the request in its file, list the files you changed, and say what the maintainer needs to approve
(commit, push, a long run).
