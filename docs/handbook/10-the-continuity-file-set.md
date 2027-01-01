---
title: "The Continuity File Set"
description: "Small authoritative files that let work survive a session"
status: "draft"
last_tested: "2026-12-23"
---

# The Continuity File Set

You come back to a recipe edit the next morning. Yesterday's chat says the wording is ready. Which copy was checked? Is the source link settled? Did anyone approve publishing it? Reading the whole conversation means sorting through old plans and guesses to find the decisions that still apply.

You should be able to ask the next agent for a short account of where things stand. For that to work, have the agent save its checks and next step with the project before the session ends. The next agent can then find yesterday's result and the rules you set for today's work.

## What you decide and what the agent keeps track of {#c10-purpose}

You can write directly in the canonical start file. Put the goal and your standing instructions there, then add or revise them as you learn what the project needs. In the recipe project, you might add a standing rule that the agent may check links and that you approve any replacement source.

When you return, ask the agent where the work stands and whether it needs a decision from you. A useful answer might sound like this:

> I found the recipe draft. The link check passed on that copy. I still need you to decide whether the replacement page is the source you want to cite. Publishing is still awaiting your approval.

The agent gets that answer by reading your standing rules in `CANONICAL_START_HERE.md` and locating the draft through `START_HERE.md`. It reads `NEXT_SESSION.md` to learn what is open and follows the link to a dated note to see what was checked. Ask it to point you to the evidence if you want to inspect the result.

A check can pass today while your publishing rule stays in place for months. Separate files let the agent update the check result and the next step while keeping your standing instructions easy to find.

| Record | Who writes or updates it | Who reads it and why |
|---|---|---|
| `CANONICAL_START_HERE.md` | You write and amend goals, standing rules, and permissions. The lead agent can maintain shared startup guidance within the authority you give it. | The lead agent and anyone starting work read the rules that apply to them. You review changes that affect project policy. |
| `START_HERE.md` | The lead agent sets up and maintains the directions for each workspace or role. Its working agent can update local details if assigned that responsibility. | The incoming agent reads it to find its workspace, role, required files, and handoff. |
| `NEXT_SESSION.md` | The agent doing the work updates it at checkpoints and before handing off. You can add a decision or correction it needs to carry forward. | The incoming agent reads it to resume. You or the lead agent can use it to check what's open. |
| Dated session notes | The agent that did the work records checks, failures, decisions, and links to evidence. | The next agent reads the relevant notes to verify the handoff. The lead agent compares notes across sessions to find recurring problems. |

On a one-agent project, that agent can also do the lead agent's maintenance work if you assign it. [Appendix F has copyable templates](../appendices/f-continuity-templates.md).

## Use one authoritative entry point {#c10-canonical}

`CANONICAL_START_HERE.md` answers the question, “What must not be forgotten even when the current task changes?” It states the durable project rules:

- purpose and owner;
- authoritative locations;
- privacy and publication boundaries;
- required startup files;
- verification commands; and
- recovery path when records disagree.

You can write this yourself or have the lead agent draft it with you. Return to it when there is a lasting correction, such as a rule to keep private scans out of published examples. After reviewing session notes, the lead agent might add an approved startup check here if it applies to the entire project. Changes to permissions and acceptance rules need your decision.

Here is an adaptation of our staff restart procedure for a shared project. In the actual setup, a shared procedure applied across staff, and each agent's start file pointed to its own handoff and dated notes.

```markdown
## Owner rule
Keep private inputs in their approved folders. Ask me before publishing.

## Shared startup and restart procedure
Follow the workspace start file to the current handoff and relevant dated note.
Report the current target and next action with the files that support them.
Before reporting ready for restart, save the handoff and dated note.
Check that the workspace start file still points to the current handoff.
```

The owner can amend the first rule directly. The lead agent maintains the shared procedure and records what prompted a change.

## Point each workspace at current work {#c10-start}

The agent uses `START_HERE.md` to find the working folder and the current handoff. If you move the work or split editing and review across folders, have the agent update the directions so both still point back to your project rules.

## Make the next action concrete {#c10-next}

Ask the agent to keep the current handoff in `NEXT_SESSION.md`. When you look at it, you should be able to see what is ready and what still needs your attention. Here is what the agent might write:

```markdown
# Next session

Updated: 2026-12-23
Goal: Clarify the recipe without changing factual cooking details.
Current state: Proposed wording is committed locally at COMMIT_ID.
Verified: Recipe check passed. The editor reviewed the changes.
Not authorized: Push, publication, and external messages.
Decision needed: Does the replacement page support the recipe wording?
Next action: Show the project owner the wording and the proposed source.
```

In a real handoff, the agent replaces `COMMIT_ID` with the identifier for the checked version.

## Keep dated check results in session notes {#c10-notes}

Have the agent save a dated note when it runs an important check or when you make a decision someone will need later. The note gives you a way to inspect what happened if a short handoff leaves a question open. An agent might save the recipe check here:

```text
notes/sessions/2026-12-23_v1.0_recipe-link-review.md
```

The agent links the note from the handoff and records which copy it checked. If you ask how it knows the check passed, it can show you the command and result.

## Separate behavior from project truth {#c10-persona}

You or the lead agent can write a persona or role file. The agent assigned that role reads it to understand how you want the work approached. It can specify a communication style or what to look for in a review. The project rules still govern what the agent can do.

“Act as a cautious reviewer” is behavior. “Do not publish” is a permission boundary and belongs in the authoritative project record.

## Control memory and write locations {#c10-memory}

You or the lead agent can record lessons in the project's longer-term notes. For example, you may learn which scans are the originals and want everyone to use them. Future agents read the notes relevant to their task. Decide which folders each agent may write to and which evidence it may read. Give the lead agent permission to review the session notes it needs across workspaces.

Here is where the continuity files might sit in a larger project. Create the other folders as you need them.

```text
CANONICAL_START_HERE.md
START_HERE.md
NEXT_SESSION.md
AGENTS.md
docs/
notes/sessions/
scripts/
skills/
output/
private-input/
```

`AGENTS.md` is a common tool-required filename for project-local agent instructions. Document it as a naming exception when the project otherwise uses dated filenames.

Have the lead agent keep a short search map in the start file or link to one from it. Name the page source and the script that builds it. Include the folder where the checks write their reports. If a path moves, the agent updates the map. When an agent hits its storage limit, it reports what it needs to retain and asks before clearing any evidence.

## Resolve contradictions explicitly {#c10-conflict}

When the agent finds conflicting records, ask it to tell you what conflicts and what it can verify. You should only need to step in for a decision it cannot make within the rules you set.

- **Permission.** The agent checks your current instructions and the project rules. If the records leave publishing permission unclear, the agent pauses publication and asks you.
- **Work status.** The agent compares the handoff with the actual files and saved evidence. It repeats a safe check if needed and updates the handoff with the verified result.
- **Next step.** The agent can continue if the next step fits the evidence and your authorization. If it needs a choice from you, it shows you the relevant records and asks for that choice.

## Worked example: stale handoff {#c10-example}

`NEXT_SESSION.md` says the check is failing. A newer session note records a passing run, but the handoff was not updated.

The new agent compares the version in the note with the current files. If the files changed, it reruns the check and updates the handoff. You can ask to see the result. If the choice of source is still open, the agent brings you the proposed link and the wording it is meant to support.

## Give feedback on this chapter

Name the file whose purpose remains unclear. Include the conflicting or missing field, not private project contents.
