---
title: "Appendix I: Troubleshooting"
description: "A calm diagnostic path for common workflow failures"
status: "draft"
last_tested: "2026-12-23"
---

# Troubleshooting

When a workflow fails, preserve the evidence before changing several things at once. The useful question is not merely “Did it fail?” It is “What was the first observable difference from the expected result?”

## First response

1. Stop repeated retries if they could overwrite work or spend money.
2. Copy the exact command and the first relevant error.
3. Record the current folder and operating system.
4. Check which files changed.
5. Make one small test that can separate two possible causes.

## Common symptoms

### “Command not found” or “not recognized”

The tool may be missing, installed under another name, or unavailable to the current terminal session.

- Open a new terminal after installation.
- Run the documented version command.
- Check that the instructions match PowerShell, Bash, or WSL.
- Do not paste commands for one shell into another without translation.

### “Not a Git repository”

You are outside the project folder or the project has not been initialized.

Run `git status`. If it reports the same problem, locate the folder containing `.git`. Do not initialize a new repository until you are certain you are in the intended project.

### Permission denied

The workflow may be trying to write outside its allowed area, execute a blocked script, or use an account without sufficient authority.

Read the full path in the error. Confirm that the requested access belongs to the task. Avoid broad administrator access as a first response.

### A generated file is missing

- Confirm that the build command finished successfully.
- Check the configured output folder.
- Look for an earlier error hidden above the final message.
- Build from a fresh project copy to expose undeclared local dependencies.

### The agent says it finished, but the result is wrong

Ask for evidence tied to the acceptance test:

- the changed file list;
- the exact test command;
- the test result;
- a screenshot or rendered page when appearance matters;
- unresolved warnings and assumptions.

A completion claim is not evidence. A green test is useful only when the test checks the promised behavior.

### A diagram looks broken

Inspect the rendered HTML rather than only the Markdown source. Check desktop and narrow mobile widths. Confirm that labels do not overlap and that the text equivalent communicates the same relationship.

### The AI keeps losing context

Ask the agent to name the start files and handoff it actually read. Have it show the current target and next action. If it finds an old record, the lead agent repairs the startup link or has the outgoing agent update the handoff. You supply any decision that the records cannot establish.

### Windows works but Mac or WSL fails

Compare these details explicitly:

| Detail | Windows PowerShell | Mac or WSL Bash |
| --- | --- | --- |
| Path separator | Usually `\` | `/` |
| Script example | `./tools/check.ps1` | `./tools/check.sh` |
| Environment variable | `$env:NAME` | `$NAME` |
| Current folder | `Get-Location` | `pwd` |

Keep the behavior the same even when commands differ.

## Make a minimal reproduction

A minimal reproduction is the smallest safe example that still fails. Copy only the necessary public or invented files into a fresh folder. Record the setup and one command. If the failure disappears, add one missing condition at a time.

Never copy private material into a public issue merely to make the example realistic.

## Escalation record

When asking a person or another agent for help, include:

```text
Expected result:
Actual result:
First relevant error:
Operating system and shell:
Exact command:
Files changed:
Tests already tried:
Data that must remain private:
```

This turns “it broke” into a reviewable work package. It also saves everyone from the traditional troubleshooting ritual of asking which folder the command ran in.
