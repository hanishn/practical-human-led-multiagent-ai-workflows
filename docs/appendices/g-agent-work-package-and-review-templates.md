---
title: "Appendix G: Agent Work-Package and Review Templates"
description: "Assignments, evidence packs, adversarial review, pull requests, and approval"
status: "draft"
last_tested: "2026-12-23"
---

# Appendix G: Agent Work-Package and Review Templates

Use these templates to pass work between a lead agent, a working agent, and an independent reviewer. One person can fill several roles on a small project. If you need an independent review, choose someone who did not make the version being checked.

## Work package

You set the goal and permissions. The lead agent writes the assignment from those decisions, and the working agent reads it before touching the files.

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

The lead agent keeps this record current from the working agents' and reviewers' reports. You can use it to check who owns a change or what still needs a decision.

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

The working agent saves the check results. The lead agent gathers them and names the exact version they apply to. An independent reviewer reads the evidence to verify claims, and you use it to make the final decision.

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

The independent reviewer writes this report and leaves the candidate unchanged. The working agent reads the findings and repairs the candidate. The lead agent sends the revised version back for verification, then presents the result to you.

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
  Severity: blocking | major | minor | nit
  Evidence:
  Consequence:
  Required correction:

## Verdict

fail | pass-with-nits | pass
```

## Pull-request body

The proposing agent or person writes the body. A reviewer uses it with the diff and checks. The owner of the destination decides whether the named version may merge or publish.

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

## Pull-request review skill {#pr-review-skill}

Save this as the instructions for a recurring review. Give the reviewer the project goal and the exact version of the proposal.

```markdown
# Review a pull request

1. Confirm the repository, base branch, and proposed commit.
2. Read the request, related proposals, and the changed files.
3. Match each important claim to evidence from the proposed commit.
4. For each finding, name the affected file, consequence, and requested fix.
5. Mark the verdict and any checks you could not complete.

Return findings and a recommendation to the project owner.
Post comments only with authorization. Leave the merge decision to the owner.
```

[Chapter 18](../handbook/18-pull-requests-humans-can-review.md#c18-09) explains how to perform the manual pass.

## Project-owner approval

You or the person who has approval authority records the decision. The lead agent reads it before proceeding. The agent can save a decision you made with a reference to where you made it.

```yaml
target_id: "COMMIT OR REVIEW ID"
approved_by: "PERSON WITH APPROVAL AUTHORITY"
decision: "approve | reject | revise | not_reviewed"
timestamp: "YYYY-MM-DDTHH:MM:SSZ"
comment: "TEXT"
authorized_action: "local_commit | merge | push | publish | none"
```

Approval applies only to the named frozen target and authorized action.
