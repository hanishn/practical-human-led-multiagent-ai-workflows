---
title: "Start, Checkpoint, and End a Session"
description: "A repeatable continuity routine with validation and recovery"
status: "draft"
last_tested: "2026-12-23"
---

# Start, Checkpoint, and End a Session

You start converting a twenty-page PDF and your laptop restarts. The output folder contains twelve files. Can you pick up at page thirteen, or was the last file left half-written?

The [continuity files from Chapter 10](10-the-continuity-file-set.md) give you a place to keep the answer. This chapter shows when to update those files and what to check when you return. The same routine helps when you switch AI sessions or hand the work to someone else.

## What to do at each point in the session {#c11-purpose}

1. **Start** by checking where the work is and what you can do next.
2. **Checkpoint** by updating the handoff when you reach a point you can verify or are about to leave work running.
3. **End** by making sure the handoff matches what you actually leave behind.
4. **Resume** by checking that the handoff still matches the work.

## Check where you're starting {#c11-start}

Ask the AI to show which folder it opened and which changes are already there. Have it read `CANONICAL_START_HERE.md` for the project rules. Then have it read `START_HERE.md` for the working directions and `NEXT_SESSION.md` for the handoff.

Before it edits anything, ask what it plans to do next and which file or result supports that plan. Check that it has the right target and understands any limits you set. If your project names a startup check in its start files, run it now. If a required record is missing, use the recovery steps below.

You can also inspect the folder yourself with these commands. Run them from the project folder. The Git command lists local changes if the folder is a Git repository.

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
cat ./CANONICAL_START_HERE.md
cat ./START_HERE.md
cat ./NEXT_SESSION.md
```

### On Windows with WSL

Use the same Bash commands. Confirm whether the project is under `/home/` or `/mnt/c/` before editing.

## Save your place before an interruption {#c11-checkpoint}

Create a checkpoint before an event that could leave the next session guessing:

- a long-running command;
- a risky or destructive action;
- a model, product, or agent handoff;
- waiting for human input;
- context compression; or
- ending the workday.

Write the checkpoint in `NEXT_SESSION.md`. If you have a log or a result worth keeping, save it with the project and link to it from the handoff. For the PDF conversion, record the source and output folder before starting. As pages pass validation, record their numbers in a manifest, a list of pages the next run can use to resume. Link that list from the handoff.

```text
Target: commit or exact file set
Last successful check: command, time, and result
Current failure: exact symptom and saved evidence
Decision needed: one question, context, and recommendation
Safe next action: one specific step
```

## Leave the next session a handoff {#c11-restart}

Before you close the session, check what's on disk and update the same handoff you used for the checkpoint. Mention any work still running or waiting for approval. List changes that only exist in your local files so someone resuming from a different copy knows what they are missing.

Save a dated note if you need to preserve a result, a failure, or the reason for a decision. If your project uses Git, inspect `git status` and use your project's usual rules for committing. To check the handoff, read it once as if you were seeing the project for the first time. Can you find the exact files and tell what to do next?

## Check the handoff when you return {#c11-after}

Ask the fresh session to point to the handoff it found, name the current target, and explain its first action. Compare those answers with the files. For the PDF, confirm the source and output folder, then check that the last page marked complete still opens and passes validation. If the AI found an old handoff, fix the link or folder that sent it there.

## Recover from missing or contradictory records {#c11-recovery}

Use the [conflict guidance in Chapter 10](10-the-continuity-file-set.md#c10-conflict). Inspect the current files and any Git history. Look up the checks in dated notes and repeat any that are safe to run. Record what you confirmed and what is still unknown. If a permission or project decision is unclear, have the owner settle it before taking the affected action.

## Worked failure: an interrupted conversion {#c11-example}

A PDF conversion stops after creating twelve of twenty pages. The output folder exists, but no manifest records which pages passed validation.

Suppose pages one through eleven pass and page twelve will not open. Record eleven verified pages and plan to retry page twelve. If the converter can resume, give it that starting point. Otherwise, run it into a separate folder so the previous output is available for comparison. The project owner decides whether to keep or discard the partial files.

## Keep the handoff with the project {#c11-end}

Messages are useful for immediate coordination. Put decisions, evidence, and handoffs in versioned Markdown so another person can inspect them later.

[Appendix F](../appendices/f-continuity-templates.md) has a restart checklist and a prompt for checking what a fresh session understood. [Chapter 22](22-skills-scripts-and-repeatable-processes.md) shows how to package a routine so others can repeat it.

## Give feedback on this chapter

Report which startup or recovery step failed. Include the filenames and validation result, but not private contents.
