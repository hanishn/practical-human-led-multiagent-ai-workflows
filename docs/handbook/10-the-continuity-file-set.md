---
title: "The Continuity File Set"
description: "Small authoritative files that let work survive a session"
status: "draft"
last_tested: "2026-12-23"
---

# The Continuity File Set

You come back to a recipe edit the next morning. Yesterday's chat says the wording is ready. Which copy was checked? Is the source link settled? Did anyone approve publishing it? Reading the whole conversation means sorting through old plans and guesses to find the decisions that still apply.

Keep those answers with the project so you or a fresh AI session can find them. Once a source-link check passes, record what you checked in a dated note and update the handoff with the next action. The place you work and the rule about who can publish may stay the same. Giving each kind of information its own home lets you update one answer without rewriting the others.

## See the route before creating the files {#c10-purpose}

When you return to a project, these four records answer different questions:

1. **What rules must remain true?** Read `CANONICAL_START_HERE.md`.
2. **Where is the current work, and what should be loaded?** Read `START_HERE.md`.
3. **What should happen next?** Read `NEXT_SESSION.md`.
4. **What was checked, and what happened?** Follow the dated session notes named by the handoff.

Start by writing down the project rules, the working location, and the handoff. Add a dated note when there is a check, decision, or failure worth tracing later. [Appendix F provides copyable templates](../appendices/f-continuity-templates.md).

## Use one authoritative entry point {#c10-canonical}

`CANONICAL_START_HERE.md` answers the question, “What must not be forgotten even when the current task changes?” It states the durable project rules:

- purpose and owner;
- authoritative locations;
- privacy and publication boundaries;
- required startup files;
- verification commands; and
- recovery path when records disagree.

Keep it short. Change it only when the durable operating rules change. Do not turn it into a daily log; that would make the stable rules harder to find.

## Point each workspace at current work {#c10-start}

Use `START_HERE.md` to point someone to the folder where the work is happening, the instructions that apply there, and the current handoff. If editing and review happen in different folders, each folder can have its own directions back to the shared project rules.

## Make the next action concrete {#c10-next}

`NEXT_SESSION.md` answers the question, “What is the safest useful next step?” It is the current handoff. Use repeated fields:

```markdown
# Next session

Updated: 2026-12-23
Goal: Clarify the recipe without changing factual cooking details.
Current state: Proposed wording is committed locally at COMMIT_ID.
Verified: Recipe check passed. The editor reviewed the changes.
Not authorized: Push, publication, and external messages.
Blocked: Replacement source needs human relevance review.
Next action: Review the replacement source against the wording at COMMIT_ID.
```

Replace `COMMIT_ID` with the real identifier. Never write “everything is done” when important approval remains.

## Keep dated check results in session notes {#c10-notes}

A dated session note answers the question, “What happened that led to this handoff?” It records decisions and failures. It also records commands, evidence, and unresolved questions. This gives you an audit trail without forcing the next session to reread every conversation. Use a sortable name such as:

```text
notes/sessions/2026-12-23_v1.0_recipe-link-review.md
```

Link the relevant notes from the handoff. If the handoff says the recipe check passed, use the note to name the copy and record the command and result.

## Separate behavior from project truth {#c10-persona}

A persona or role file answers a different question: “How should this work be approached?” It can specify communication style and review lens. It must not replace factual instructions, permissions, or the current handoff.

“Act as a cautious reviewer” is behavior. “Do not publish” is a permission boundary and belongs in the authoritative project record.

## Control memory and write locations {#c10-memory}

If you discover something worth carrying into other tasks, such as where to find the original recipe scans, give it a home in the project's longer-term notes. Decide where the AI can save notes and output so you can find them later.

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

## Resolve contradictions explicitly {#c10-conflict}

First work out what kind of answer is in dispute.

- **What are we allowed to do?** Follow the project owner's current instructions and the project rules in `CANONICAL_START_HERE.md`. If permission is unclear, pause the affected action and ask the owner. A dated note about a passing check does not grant permission to publish.
- **What is true of the work now?** Check the actual folder, files, or saved version. Use the handoff and dated notes to find the evidence. If you can safely repeat the check on the current target, do so before updating the handoff.
- **What should we do next?** Follow the handoff if it still fits what you verified and the work is authorized. If a choice remains open, show the owner the two records and explain the decision you need.

## Worked example: stale handoff {#c10-example}

`NEXT_SESSION.md` says the check is failing. A newer session note records a passing run, but the handoff was not updated.

Ask the new session to identify the version named in the passing note and compare it with the current files. If the versions differ, run the check on the current files. Update the handoff with what passed, what still needs review, and the next action. If the source still needs approval, keep that decision open.

## Give feedback on this chapter

Name the file whose purpose remains unclear. Include the conflicting or missing field, not private project contents.
