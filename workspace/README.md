# workspace/

Agents keep their working state here (see `agents/README.md`). Git ignores everything in this folder except this
file. It belongs to this machine: nothing here is shared or published.

```
workspace/
  milabench/          implementer's milabench clone (make milabench-clone): branches, tests, experiments
  implementer/        notes, design drafts, scratch scripts
  scout/
    <YYYY>-W<ww>.md   the week's candidates (agents/scout.md)
    seen.tsv          every model already looked at: repo, date seen, verdict
  queue/
    QUEUE.md          what runs now and what is queued (agents/queue-manager.md)
    PREV.md           everything that ran before, newest first: never trimmed
    scripts/          queue chain scripts, pid files, their logs
  reporter/           notes, anomalies found in new results, draft update text
  inbox/
    <role>/           requests to that role; done/ once answered (agents/README.md)
```

An agent creates its own folders the first time it needs them. Don't delete another role's files. Ask its owner
instead.
