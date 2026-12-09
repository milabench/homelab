# Agents

Four agents keep the homelab report going. Each one runs in its own session, reads `AGENTS.md` (the rules every
agent follows) and then its own file here. Start a session with, for example:

```
claude "You are the homelab queue manager. Read AGENTS.md and agents/queue-manager.md, then make status."
```

| role | file | does | runs |
|---|---|---|---|
| implementer | [implementer.md](implementer.md) | config entries, report code, benchmark code (in its milabench clone) | on request |
| scout | [scout.md](scout.md) | finds the week's new models that fit the hardware, proposes entries | weekly |
| queue manager | [queue-manager.md](queue-manager.md) | runs the benchmarks, keeps `QUEUE.md` and `PREV.md` | while a queue exists |
| reporter | [reporter.md](reporter.md) | brings new results into the repo, rebuilds the site, writes the weekly update | when a benchmark ends |

The maintainer decides: which models to run, anything that costs days of GPU time, deleting data outside the
standing rules, quarantining a benchmark, and every commit and push (the repository is public).

## Who owns what

Only the owner writes a file. Anyone else sends the owner a request.

| what | owner |
|---|---|
| `configs/`, `report/`, `hardware/`, `Makefile` | implementer |
| `workspace/milabench/` (the milabench clone) and its branches | implementer |
| milabench's shared checkout (`$MILABENCH_SRC`, what the queue runs) | queue manager: it merges the implementer's branches between benchmarks |
| `workspace/queue/` (`QUEUE.md`, `PREV.md`, queue scripts) | queue manager |
| `runs/`, `docs/`, `updates/` | reporter |
| `workspace/scout/` | scout |

## The workspace

`workspace/` is git-ignored. Agents keep their working state there: notes, scripts, logs, drafts, data. It lives
on the machine, so each machine's clone of this repo has its own. The layout is in
[../workspace/README.md](../workspace/README.md). Nothing in it is published, but it is still not the place for
tokens or passwords.

## Requests between agents

A request is a file: `workspace/inbox/<role>/<YYYY-MM-DD>-<slug>.md`. It says what is needed, why, and what
"done" looks like, with paths and benchmark names. The sender may also message the recipient's session directly
(SendMessage) to wake it up, but the file is the record.

The recipient answers at the end of the same file (`## Answer`, with the date) and moves it to
`workspace/inbox/<role>/done/`. If a request needs the maintainer, the recipient says so in the answer and asks.

The usual flow of a new model:

```
scout ──candidates──▶ maintainer picks ──▶ implementer: config entries (+ milabench branch if code changes)
   ──▶ queue manager: merges the branch, queues the entries, runs them
   ──▶ reporter: make refresh, checks the pages, weekly update ──▶ maintainer: commit and push
failures ──▶ queue manager reads the log ──▶ implementer (config/code fix) or maintainer (quarantine, decision)
```
