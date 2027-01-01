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

1. **Start.** The incoming agent reads the startup files and shows you what it understands about the work.
2. **Checkpoint.** The working agent saves progress and evidence when it reaches a point it can verify or is about to leave work running.
3. **End.** The outgoing agent checks what it actually leaves behind and writes the handoff for the next session.
4. **Resume.** The incoming agent checks that the handoff still matches the files. You settle any open decisions it brings back.

## Check where you're starting {#c11-start}

Ask the AI to show which folder it opened and which changes are already there. Have it read `CANONICAL_START_HERE.md` for the project rules. Then have it read `START_HERE.md` for the working directions and `NEXT_SESSION.md` for the handoff.

Before it edits anything, ask what it plans to do next and which file or result supports that plan. Check that it has the right target and understands any limits you set. Have the agent run any startup check named in the start files. If a required record is missing, have it report that and follow the recovery steps below.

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

Set the conditions that tell the working agent to save a checkpoint. For example, have it write one before:

- a long-running command;
- a risky or destructive action;
- a model, product, or agent handoff;
- waiting for human input;
- context compression; or
- ending the workday.

The working agent writes the checkpoint in `NEXT_SESSION.md` and links any durable evidence it saves. For the PDF conversion, it records the source and output folder before starting. The converter or agent records each validated page in a manifest, a list the next run can use to resume. The agent links that list from the handoff.

```text
Target: commit or exact file set
Last successful check: command, time, and result
Current failure: exact symptom and saved evidence
Decision needed: one question, context, and recommendation
Safe next action: one specific step
```

## Leave the next session a handoff {#c11-restart}

Before closing, ask the outgoing agent to verify what's on disk and update the same handoff it used for the checkpoint. It should flag work still running or awaiting approval and list local changes that the next copy may lack. The agent writes a dated note for significant results or decisions and checks Git status if the project uses Git.

In our staff restart procedure, the outgoing agent checks that its start file points to the current handoff and that both the handoff and dated note were saved. Only then does it report that it is ready for restart. You can use that signal to decide when to close or switch sessions.

## Check the handoff when you return {#c11-after}

Ask the incoming agent to name the start and handoff files it actually read, the current target, and the first action it can take. For the PDF, have it verify the source, the output folder, and the last page marked complete. You can spot-check the answer or ask to see the evidence.

In one staff recovery, the startup files were on disk, but a running agent still reported it had not loaded them. Later, the saved roster was correct while the live runtime still could not find the agents. Those were separate checks. Verify what the new session actually loaded and what it can access now.

## Recover from missing or contradictory records {#c11-recovery}

Use the [conflict guidance in Chapter 10](10-the-continuity-file-set.md#c10-conflict). The agent inspects the current files and any Git history. It looks up checks in dated notes, repeats safe checks, and records what it confirmed. If a permission or project decision is unclear, the agent brings the decision to you before taking the affected action.

## Worked failure: an interrupted conversion {#c11-example}

A PDF conversion stops after creating twelve of twenty pages. The output folder exists, but no manifest records which pages passed validation.

Suppose pages one through eleven pass and page twelve will not open. The agent records eleven verified pages and proposes retrying page twelve. If the converter cannot resume, the agent can prepare a separate output folder for the next run. You decide whether the partial files can be discarded.

## Have the lead agent learn from several sessions {#c11-metacognition}

In our multi-agent projects the lead agent reviews dated logs from the workspaces it oversees. We also call this role the master coordinator. This periodic review is a form of **metacognition**. The lead looks at how the work was done and finds failures the team can prevent next time.

Set a cadence that fits your project, such as once a week or after several handoffs.

1. Have the lead review a few recent session notes and group failures by cause. Ask for the count and links to the evidence. A permission stall and a stale handoff may both stop work, but they need different fixes.
2. Ask the lead to propose one change at the level where the problem recurs. A stale handoff link in one workspace belongs in its `START_HERE.md`. A missing startup check across workspaces belongs in the shared `CANONICAL_START_HERE.md`.
3. Let the lead make the maintenance changes you've delegated. If a change affects standing rules or permissions, decide it yourself and have the lead record your decision. Keep links to the original notes so you can trace the change.
4. Ask a fresh session to try the revised route. If a failure keeps recurring, consider a startup check or a script that makes the problem visible. Keep any required approval in that process.

## Keep the handoff with the project {#c11-end}

Messages are useful for immediate coordination. Put decisions, evidence, and handoffs in versioned Markdown so another person can inspect them later.

[Appendix F](../appendices/f-continuity-templates.md) has a restart checklist and a prompt for checking what a fresh session understood. [Chapter 22](22-skills-scripts-and-repeatable-processes.md) shows how to package a routine so others can repeat it.

## Give feedback on this chapter

Report which startup or recovery step failed. Include the filenames and validation result, but not private contents.
