---
title: "Start, Checkpoint, and End a Session"
description: "A repeatable continuity routine with validation and recovery"
status: "draft"
last_tested: "2026-12-23"
---

# Start, Checkpoint, and End a Session

Continuity is a routine. A perfect handoff that nobody validates is still a failure point.

You will practice starting from saved records, capturing useful checkpoints, and leaving the next session a clear place to begin.

## Start by proving the project state {#c11-start}

Use this startup sequence:

1. Print the project path and Git status.
2. Read `CANONICAL_START_HERE.md`.
3. Read the current `START_HERE.md` and `NEXT_SESSION.md`.
4. Load only the role, skill, and evidence files they name.
5. State the goal, boundaries, verified state, blocker, and next action with file citations.
6. Run the lightweight startup validator.

If required files are missing, stop before implementation.

### Windows 11 with PowerShell

```powershell
Get-Location
git status --short
Get-Content -Raw -LiteralPath '.\CANONICAL_START_HERE.md'
Get-Content -Raw -LiteralPath '.\START_HERE.md'
Get-Content -Raw -LiteralPath '.\NEXT_SESSION.md'
```

### On a Mac with Bash

```bash
pwd
git status --short
sed -n '1,220p' ./CANONICAL_START_HERE.md
sed -n '1,220p' ./START_HERE.md
sed -n '1,220p' ./NEXT_SESSION.md
```

### On Windows with WSL

Use the same Bash commands. Confirm whether the project is under `/home/` or `/mnt/c/` before editing.

## Checkpoint before the context becomes fragile {#c11-checkpoint}

Update continuity files before:

- a long-running command;
- a risky or destructive action;
- a model, product, or agent handoff;
- waiting for human input;
- context compression; or
- ending the workday.

A checkpoint records state. It does not claim the work is finished.

```text
Target: commit or exact file set
Last successful check: command, time, and result
Current failure: exact symptom and saved evidence
Decision needed: one question, context, and recommendation
Safe next action: one specific step
```

## Prepare for restart {#c11-restart}

Before restarting:

1. save or discard intentional file changes;
2. run the checks that are safe now;
3. update `NEXT_SESSION.md`;
4. add a dated session note;
5. inspect `git status`;
6. commit the continuity files when appropriate; and
7. record anything deliberately left uncommitted.

Do not write “ready for restart” until another reader can locate the target and next action.

## Validate after restart {#c11-after}

Ask the fresh session to restate the handoff with citations. Compare its answer with the files. Run one cheap check before resuming expensive work.

If the session loads an old handoff, stop and repair the startup path. Repeating the current instruction in chat hides the continuity defect.

## Recover from missing or contradictory records {#c11-recovery}

Use evidence in this order:

1. inspect the working tree and Git history;
2. run safe checks against the current files;
3. compare dated session notes;
4. identify the last state supported by evidence; and
5. ask the project owner about decisions that cannot be reconstructed.

Never invent completion to make the handoff tidy.

## Worked failure: an interrupted conversion {#c11-example}

A PDF conversion stops after creating twelve of twenty pages. The output folder exists, but no manifest records which pages passed validation.

Do not restart from page thirteen based only on filenames. Some files may be partial. Validate each existing page or remove only the known temporary output after confirming the target path.

Improve the process by writing a manifest after each validated page. The next run can resume from recorded state. You decide whether partial output may be discarded or must be preserved for investigation.

## End with communication that survives {#c11-end}

Messages are useful for immediate coordination. Put decisions, evidence, and handoffs in versioned Markdown so another person or agent can inspect them later.

The appendix provides copyable continuity templates. Chapter 22 shows how to package this routine as a skill, script, validator, and worked example.

## Give feedback on this chapter

Report which startup or recovery step failed. Include the filenames and validation result, but not private contents.
