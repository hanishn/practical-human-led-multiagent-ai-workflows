---
title: "Review Adversarially"
description: "Use independent review to find failures before asking a person to approve the work"
status: "draft-under-review"
review_id: "C15"
last_tested: "2026-12-23"
---

# Review Adversarially

Adversarial review asks how a draft or result could fail, mislead, or burden its reader. It is not an argument for sport. Its purpose is to help you make a safer decision.

This chapter reviews the Windows guide from the previous examples. The guide looks polished and its commands return successful exit codes. That is not enough.

## Separate making from judging {#c15-01}

The maker knows what the work was meant to say. That knowledge makes missing steps and ambiguous phrases easier to overlook.

An **independent reviewer** is a person or agent who did not make the candidate. The reviewer reads a saved version and the review criteria, then writes findings in a separate report. The working agent makes any repairs. You decide whether to accept the repaired version.

Independence is not guaranteed by starting another agent. A second agent can repeat the same assumptions, especially when it receives the maker's conclusion.

Give the reviewer the goal and supporting material without announcing that the work “already passed.” This makes it easier to get an independent judgment instead of a confirmation.

## Make clear which version is being reviewed {#c15-02}

A **frozen target** is an exact version that will not change during one review round. Use a Git commit, file hash, dated build folder, or another stable identifier.

The working agent saves the candidate and the raw check results. The lead agent puts the relevant material together in a short record for the reviewer. This is the **evidence pack**. If there is no lead, ask the working agent to assemble it. It contains:

- exact file or build identifier;
- requirements and known risks;
- changed-file list;
- relevant test commands and outputs;
- screenshots or rendered pages when appearance matters; and
- actions not taken.

If the candidate changes, close the round. Create a new target and rerun the checks affected by the change.

## Use different review lenses {#c15-03}

A **review lens** is the question a reviewer is assigned to answer.

| Lens | Primary question | Useful evidence |
|---|---|---|
| Technical | Does it work as claimed? | Commands, outputs, versions, and changed files |
| Safety | Could it expose data or cause an unwanted action? | Permissions, destinations, and failure handling |
| Editorial | Is it accurate, organized, and internally consistent? | Source text, links, headings, and terminology |
| Beginner usability | Can the intended reader complete the task? | Rendered page and first-use explanations |
| Evidence | Does each success claim point to something inspectable? | Test report, logs, screenshots, and target ID |

Do not ask five reviewers only whether the prose “looks good.” Different lenses create useful disagreement.

## Review the result without relying on the maker's explanation {#c15-04}

**Figure 15.1: Evidence travels with a frozen candidate**

```mermaid
flowchart TD
    MAKER[Maker freezes a candidate]
    PACK[Evidence pack]
    REVIEWS[Independent technical, beginner, and safety reviews]
    GATE{Minor-or-worse findings?}
    FIX[Return to maker]
    OWNER[Ready for human review]
    MAKER --> PACK
    PACK --> REVIEWS
    REVIEWS --> GATE
    GATE -->|yes| FIX
    GATE -->|no| OWNER
```

> **Text equivalent:** The working agent saves the candidate with its evidence. Independent reviewers examine the same version from technical, beginner, and safety perspectives. The working agent repairs problems and the reviewers check the revised version. When required fixes are verified, the lead presents the result to the project owner for a decision.

Reviewers may use different tools. Ask each reviewer to identify the exact location and supporting material behind every finding so that you can check it yourself.

## Make each pass answer a new question {#c15-05}

An iterative review should converge. It should not rediscover the same known defects forever.

Use this cycle:

1. Review one frozen target.
2. Rank findings by severity.
3. Repair every accepted minor-or-worse finding.
4. Record rejected findings with a reason.
5. Freeze a new target.
6. Recheck the repaired areas and likely side effects.
7. Run a fresh final check.

The independent reviewer records findings. The lead agent maintains a short list showing which are still open, which the working agent says it fixed, and which the reviewer verified. You can use that list to see why a finding was deferred before deciding whether to accept the result.

```text
ID       Severity  Finding                         Status
WIN-04   major     command runs outside Git repo   fixed; retest required
WIN-07   minor     WSL path unexplained            fixed; render required
WIN-09   nit       repeated heading word           accepted for later
```

## Severity should change the workflow {#c15-06}

- A **blocking** finding prevents meaningful review or creates unacceptable immediate risk.
- A **major** finding breaks the goal, safety boundary, or central reader path.
- A **minor** finding causes a real but contained failure or confusion.
- A **nit** is a small improvement that does not block correct use.

Define severity before the round. Do not lower a finding merely because the deadline is close.

## Worked example: every command passes and the guide still fails {#c15-07}

The maker runs the Windows setup script. It exits with code `0`, which normally signals that the program reported success.

The technical reviewer checks the command output and passes the guide. The beginner reviewer starts from a clean folder and receives:

```text
fatal: not a git repository (or any of the parent directories): .git
```

The maker had tested inside an existing repository. The chapter never told the reader to create or open one.

### Inspectable evidence

```text
Maker environment: C:\Projects\existing-repo
Beginner environment: C:\Users\Example\Desktop\new-folder
Script exit code in maker environment: 0
First Git command in beginner environment: failed
Missing instruction: open or create a Git repository
```

### Human decision

The owner rates the defect major because the main reader path fails. The maker adds a repository check and a plain explanation.

The new round repeats both environments. The beginner reviewer also checks the rendered page on a narrow screen. The owner receives the candidate only after the final review reports nits alone.

## “Ready for your review” has a specific meaning {#c15-08}

“Ready for your review” does not mean perfect or published. It means:

- the target is frozen and identified;
- required automated checks ran on that target;
- independent review covered the defined lenses;
- no accepted minor-or-worse findings remain;
- unresolved nits and risks are visible; and
- the person can inspect the result without reconstructing the project.

On GitHub, a pull-request reviewer can inspect files individually, comment on specific lines, approve, or request changes.[^github-review] Chapter 18 turns the review material into a pull request another person can understand.

## Give feedback on this chapter

Name the review approach or check that is unclear.

[^github-review]: [GitHub Docs: Reviewing proposed changes in a pull request](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request), accessed December 23, 2026.
