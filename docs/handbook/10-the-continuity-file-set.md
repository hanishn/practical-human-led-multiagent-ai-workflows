---
title: "The Continuity File Set"
description: "Small authoritative files that let work survive a session"
status: "draft"
last_tested: "2026-12-23"
---

# The Continuity File Set

Continuity works when each file has one clear job. More notes do not automatically create better memory.

You will create a small set of records that lets you resume work without reconstructing the project from chat history.

## Use one authoritative entry point {#c10-canonical}

`CANONICAL_START_HERE.md` states the durable project rules:

- purpose and owner;
- authoritative locations;
- privacy and publication boundaries;
- required startup files;
- verification commands; and
- recovery path when records disagree.

Keep it short. Change it only when the durable operating rules change.

## Point each workspace at current work {#c10-start}

`START_HERE.md` names the current work area, required role or skill files, and the handoff to load. It can differ across coordinated workspaces.

It should not duplicate the complete project history. Links and exact paths are more useful than paraphrases.

## Make the next action concrete {#c10-next}

`NEXT_SESSION.md` is the current handoff. Use repeated fields:

```markdown
# Next session

Updated: 2026-12-23
Goal: Clarify the recipe without changing factual cooking details.
Current state: Proposed wording is committed locally at COMMIT_ID.
Verified: Recipe check passed; human reviewed the diff.
Not authorized: Push, publication, and external messages.
Blocked: Replacement source needs human relevance review.
Next action: Open the named diff and review the replacement source.
```

Replace `COMMIT_ID` with the real identifier. Never write “everything is done” when important approval remains.

## Keep dated check results in session notes {#c10-notes}

A dated session note records decisions, failures, commands, evidence, and unresolved questions. Use a sortable name such as:

```text
notes/sessions/2026-12-23_v1.0_recipe-link-review.md
```

The handoff points to relevant session notes. It does not copy all of them.

## Separate behavior from project truth {#c10-persona}

A persona or role file can specify communication style and review lens. It must not replace factual instructions, permissions, or the current handoff.

“Act as a cautious reviewer” is behavior. “Do not publish” is a permission boundary and belongs in the authoritative project record.

## Control memory and write locations {#c10-memory}

Durable memory should contain reusable decisions or lessons, not every intermediate thought. Define allowed memory and output directories. This prevents agents from scattering files or filling storage with duplicate logs.

Recommended project map:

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

Use this order unless the project states another:

1. current human instruction;
2. `CANONICAL_START_HERE.md`;
3. current `START_HERE.md`;
4. current `NEXT_SESSION.md`;
5. dated session notes;
6. chat recollection.

Do not silently choose when two authoritative files disagree. Stop, cite both statements, and ask one decision question with a recommendation.

## Worked example: stale handoff {#c10-example}

`NEXT_SESSION.md` says the check is failing. A newer session note records a passing run, but the handoff was not updated.

The fresh session should not claim success from either file alone. Run the named check against the named target. Update the handoff with the new evidence, then commit the continuity repair.

Before resuming work, decide whether the repaired record gives you enough reliable context.

## Give feedback on this chapter

Name the file whose purpose remains unclear. Include the conflicting or missing field, not private project contents.
