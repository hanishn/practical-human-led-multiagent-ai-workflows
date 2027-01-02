---
title: "Pull Requests People Can Review"
description: "Turn a branch into a self-contained proposal another person can review"
status: "draft-under-review"
review_id: "C18"
last_tested: "2026-12-23"
---

# Pull Requests People Can Review

You have a branch with changes to Chapter 12 and want someone to review it before it joins the handbook. In the pull request, explain what changed for the reader, why it matters, and what you checked. That gives the reviewer enough context to read the changes and decide whether to accept them.

## A pull request is a proposal, not a victory notice {#c18-01}

A **pull request** proposes merging changes from one branch into another. GitHub uses pull requests for discussion, line-by-line review, automated checks, and the final merge decision.[^github-about-prs]

The person or agent proposing the change drafts the pull-request body and links the evidence. An independent reviewer reads it alongside the changed files and records findings. If you own the destination branch, you decide whether to merge under the project's rules. Passing checks are part of the evidence for that decision.

Lead with the result a reader or user will notice. Implementation details come after the reviewer understands the purpose.

## Make the body self-contained {#c18-02}

A useful pull-request body answers these questions:

1. What changes for the reader?
2. Why is the change needed?
3. What files and behaviors are in scope?
4. What is deliberately out of scope?
5. How was this exact version checked?
6. What could still go wrong?
7. How can the change be reversed?
8. What decision or unresolved question remains?

Links can provide depth. They should not replace the explanation needed for the decision.

## Use one review packet {#c18-03}

**Figure 18.1: A reviewable pull request joins purpose, change, and evidence**

```mermaid
flowchart TD
    GOAL[User-visible goal]
    DIFF[Exact changed files]
    EVIDENCE[Tests, renders, and source checks]
    RISKS[Known risks and rollback]
    PR[Self-contained pull request]
    REVIEW[Human review]
    GOAL --> DIFF
    DIFF --> EVIDENCE
    EVIDENCE --> RISKS
    RISKS --> PR
    PR --> REVIEW
```

> **Text equivalent:** One pull request gathers the user-visible goal, exact changed files, and test evidence. It also records known risks and the rollback plan. A person reviews that packet and the underlying diff before deciding whether to approve it.

The pull request does not need every raw log in its body. It needs the meaningful result and a stable link or path to the full evidence.

## Start with a reusable body {#c18-04}

```markdown
## Reader-visible result

Adds a beginner chapter that explains when several agents help and when they create coordination overhead.

## Why

The handbook introduced agents but did not explain team shapes, isolated context, or agent caps.

## Scope

- Adds `docs/handbook/12-from-one-agent-to-a-team.md`
- Adds one Mermaid diagram with a text equivalent
- Adds official source notes and a feedback prompt

## Out of scope

- No navigation changes
- No shared scripts
- No publication or release

## Evidence

- Prose checker: passed on commit `4f2a10c`
- Site build: passed on commit `4f2a10c`
- Desktop render: `reports/pr-142/chapter-12-desktop.png`
- Mobile render: `reports/pr-142/chapter-12-mobile.png`
- Independent review: nits only; report linked below

## Risks and limitations

- Product-specific agent controls still vary
- Diagram was checked at two widths, not on every browser

## Rollback

Revert commit `4f2a10c`. The change adds one standalone chapter.

## Decision needed

Approve the chapter content for integration. Publication remains a separate decision.
```

Replace every example value. A template full of unchecked claims is worse than a short honest description.

## Explain evidence, not merely commands {#c18-05}

An **exit code** is a number a program returns when it ends. Code `0` usually means the program reported success. It does not prove that the right target was tested or that the visible result is correct.

Weak evidence:

```text
Tests passed.
```

Useful evidence:

```text
Command: python scripts/check-human-facing-prose.py docs/handbook/12-from-one-agent-to-a-team.md
Target: commit 4f2a10c
Result: exit code 0; no warnings
Rendered checks: 1440 px desktop and 390 px mobile
Known gap: print layout not yet checked
```

Include the command, target, meaningful result, and limitation. Link the full log when it helps investigation.

## Show visual changes visually {#c18-06}

When a change affects a page, diagram, image, or application screen, include screenshots at useful sizes.

Each screenshot needs:

- a short caption;
- the target version;
- the viewport or device size when relevant; and
- a clear note telling the reviewer where to look.

Do not use a screenshot to hide inaccessible or unselectable text. The underlying files and diff remain part of the review.

## Write comments a person can act on {#c18-07}

A useful review comment separates observation, consequence, and requested action.

```text
Location: Chapter 12, “Shared context is not shared understanding”
Observation: “Independent context” is used before it is defined.
Consequence: a first-time reader cannot compare the two review modes.
Request: add one plain sentence defining independent context before the comparison.
Severity: minor
```

Avoid comments such as “bad,” “unclear,” or “AI slop.” They express a reaction but do not identify a repair.

GitHub allows reviewers to comment on specific changed lines, mark files as viewed, approve, or request changes.[^github-reviewing] Use a summary comment to state the overall verdict and remaining risk.

## Review related work and earlier decisions {#c18-08}

Before approving, check:

- the issue or request that defines the goal;
- related pull requests that change the same files or assumptions;
- earlier decisions cited by the author;
- the base branch and destination repository; and
- whether the branch contains unrelated commits.

A technically correct pull request can still conflict with a newer decision. Link the controlling decision in the body so later reviewers do not have to rediscover it.

For dependent PRs, name the dependency and review order. Do not describe two dependent proposals as independently mergeable.

## Use a repeatable manual sanity check {#c18-09}

Automated checks support review. They do not replace this pass.

1. Read the title and reader-visible result without opening the diff.
2. Confirm the base and compare branches.
3. Scan the changed-file list for unrelated files, generated output, and secrets.
4. Read every changed file.
5. Match each evidence claim to the exact commit.
6. Inspect screenshots or rendered pages when appearance matters.
7. Check unresolved conversations and related PRs.
8. Confirm the rollback description is realistic.
9. State approve, request changes, or question with a reason.

Save this checklist as a skill or pull-request review template when the project repeats the process.

## Worked example: the green PR tests the wrong commit {#c18-10}

An agent opens a pull request for commit `4f2a10c`. The body says the prose checker and site build passed.

After those checks, the agent adds commit `5bd991e` to fix a heading. The new commit accidentally breaks a Markdown fence. The old green evidence remains in the body.

### Inspectable evidence

```text
Pull-request head commit: 5bd991e
Prose report target: 4f2a10c
Site build report target: 4f2a10c
Files changed after report: docs/handbook/12-from-one-agent-to-a-team.md
```

The checks may have exited successfully. They did not test the current pull-request head.

### Human decision

The reviewer requests changes and does not merge. The agent reruns the checks on `5bd991e`, repairs the fence, and pushes `777ca31`.

The agent runs the checks again on `777ca31` and links the fresh report. An independent reviewer confirms that the rendered page and report match that commit. The project owner can then decide whether to merge.

## Define ready to merge and ready to publish separately {#c18-11}

**Ready to merge** means the reviewed commits may enter the target branch under the project's rules.

**Ready to publish** means the resulting branch or release may be shared with its intended audience. Publication may require another build, privacy check, release note, or approval from the project owner.

Check what the merge will trigger. If your site deploys automatically when changes land on the target branch, complete the publication checks and get the necessary approval before merging.

## Give feedback on this chapter

Name the pull-request field or review step that is missing or unclear.

[^github-about-prs]: [GitHub Docs: About pull requests](https://docs.github.com/en/pull-requests/get-started/about-pull-requests), accessed December 23, 2026.
[^github-reviewing]: [GitHub Docs: Reviewing proposed changes in a pull request](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request), accessed December 23, 2026.
