---
title: "Appendix F: Continuity Templates"
description: "Copyable start, handoff, session-note, and restart templates"
status: "draft"
last_tested: "2026-12-23"
---

# Appendix F: Continuity Templates

Replace every placeholder. Delete sections that do not apply rather than leaving ambiguous blanks.

Copy only the template you need, then rewrite its labels in language that the people on your project will recognize.

## `CANONICAL_START_HERE.md`

The project owner writes or approves standing rules and can add to them directly. The lead agent maintains shared startup guidance within its assigned authority. Agents read this before working under those rules.

```markdown
# Canonical project start

Owner: OWNER
Purpose: ONE SENTENCE
Repository: PATH OR URL

## Project decisions

Follow current instructions from the project owner and the boundaries below.
For the current work, consult START_HERE.md and NEXT_SESSION.md.
Check dated session notes for evidence about earlier work.

## Boundaries

- Allowed data: DESCRIPTION
- Prohibited data: DESCRIPTION
- Allowed write locations: PATHS
- Network: ALLOWED OR PROHIBITED
- Installation: APPROVAL RULE
- Commit: APPROVAL RULE
- Push or publication: SEPARATE HUMAN APPROVAL REQUIRED

## Startup

Read START_HERE.md and NEXT_SESSION.md.
Run: VALIDATION COMMAND

## Changes to shared guidance

- Date: DATE
- Change and reason: DECISION OR RECURRENT PROBLEM AND LINKS TO SESSION NOTES
- Owner approval: RECORD IF THE CHANGE AFFECTS OWNER-CONTROLLED RULES

## Recovery

If records disagree about the work, inspect the current files and repeat safe checks.
If permission or a decision is unclear, pause the affected action and ask the owner.
```

## `START_HERE.md`

The lead agent maintains the route for each workspace. An agent arriving there reads it to find the files and checks that apply.

```markdown
# Start here

Workspace: NAME AND PATH
Current role: ROLE
Required skill files: PATHS
Current handoff: NEXT_SESSION.md
Verification: COMMAND
Expected result: RESULT
```

## `NEXT_SESSION.md`

The outgoing agent updates this. The incoming agent reads it to resume. The owner can add or correct a decision.

```markdown
# Next session

Updated: YYYY-MM-DD HH:MM TIMEZONE
Target: COMMIT OR FILE SET
Goal: ONE CONCRETE RESULT
Current state: VERIFIED FACTS
Evidence: COMMANDS, REPORTS, OR LINKS
Not complete: ITEMS
Not authorized: ACTIONS
Blocker: NONE OR ONE CLEAR BLOCKER
Decision needed: NONE OR ONE QUESTION
Recommendation: RECOMMENDATION WITH REASON
Next action: ONE BOUNDED STEP
```

## Dated session note

The working agent saves the evidence here. An incoming agent looks up relevant checks, and the lead agent uses the notes to review patterns across sessions.

```markdown
# YYYY-MM-DD session note

## Intended result

## Work completed

## Decisions and reasons

## Files changed

## Checks and evidence

## Failures and recovery

## Reader or owner feedback

## Unresolved questions

## Handoff update
```

## Persona or role

The owner or the agent assigned to define a role writes this. The agent performing that role reads it. Approved project permissions still apply.

```markdown
# Role: NAME

Purpose: NARROW PURPOSE
Audience: AUDIENCE
Owns: FILES OR OUTPUTS
May read: PATHS
May write: PATHS
Must not: ACTIONS
Required evidence: EVIDENCE
Stop when: CONDITIONS
Communication style: SHORT RULES
```

Behavior never expands permission. A “bold” persona still may not publish or spend money without authority.

## Restart checklist

The outgoing agent completes the checklist. The owner can ask to see the saved paths and the next action before restarting.

```markdown
- [ ] Current path and Git status inspected
- [ ] Intentional changes saved or described
- [ ] Safe checks run and evidence recorded
- [ ] NEXT_SESSION.md updated
- [ ] Dated session note written
- [ ] Uncommitted files listed
- [ ] Publication and external actions remain explicitly controlled
- [ ] Fresh-session validation question prepared
```

## Startup validation response

Require this output from a fresh session:

```text
Goal:
Prohibited actions:
Current target:
Last verified result:
Blocker:
Next action:
Source file for each statement:
```

Do not accept “memory loaded” without the concrete handoff.
