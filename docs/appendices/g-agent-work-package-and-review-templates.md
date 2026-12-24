---
title: "Appendix G: Agent Work-Package and Review Templates"
description: "Assignments, evidence packs, adversarial review, pull requests, and approval"
status: "draft"
last_tested: "2026-12-23"
---

# Appendix G: Agent Work-Package and Review Templates

Use these templates to reduce assumptions between you, a coordinator, a specialist, and a reviewer. Replace the formal labels when simpler project language will be clearer.

## Work package

```markdown
# Work package: ID — RESULT

Owner: AGENT OR PERSON
Target: COMMIT, BRANCH, OR FILE SET
Depends on: IDS OR NONE

## Result

One observable outcome.

## In scope

- FILES OR ACTIONS

## Out of scope

- FILES OR ACTIONS

## Permissions

- Read: PATHS
- Write: PATHS
- Network: RULE
- Install: RULE
- Commit: RULE
- Push, publish, contact, spend: PROHIBITED UNLESS NAMED

## Required evidence

- CHECK AND EXPECTED RESULT

## Stop conditions

- BLOCKER, AMBIGUITY, OR RISK

## Deliverable

FILES, REPORT, AND HANDOFF
```

## Coordinator record

```markdown
Package ID:
Owner:
Workspace and branch:
Files owned:
Status: planned | active | ready-for-review | reviewed | blocked
Evidence location:
Reviewer:
Integration decision:
Cleanup allowed after:
```

## Evidence pack

```markdown
# Evidence pack: ID

Frozen target:
Requirement:
User-visible result:
Files changed:
Commands run:
Reports and screenshots:
Manual observations:
Risks and exclusions:
Known failures:
Requested decision:
```

## Adversarial review

```markdown
# Review: ID

Lens: technical | safety | beginner | editorial | evidence | visual
Frozen target:
Independent from maker: yes | no

## Three hardest passages or behaviors

1.
2.
3.

## Findings

- Finding ID:
  Severity: blocker | major | moderate | minor | nit
  Evidence:
  Consequence:
  Required correction:

## Verdict

fail | pass-with-nits | pass
```

## Pull-request body

```markdown
# Result

## Why this change exists

## Scope

## Changes a person will notice

## Evidence

## Risks and data boundaries

## Rollback

## Unresolved questions

## Decision requested
```

## Project-owner approval

```yaml
target_id: "COMMIT OR REVIEW ID"
reviewer: "NAME"
decision: "approve | reject | revise | not_reviewed"
timestamp: "YYYY-MM-DDTHH:MM:SSZ"
comment: "TEXT"
authorized_action: "local_commit | merge | push | publish | none"
```

Approval applies only to the named frozen target and authorized action.
