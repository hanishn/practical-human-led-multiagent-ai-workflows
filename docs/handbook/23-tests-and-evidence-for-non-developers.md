---
title: "Tests and Evidence for Non-Developers"
description: "Use checks, reports, screenshots, and observation to decide whether work is actually complete"
status: "draft-under-review"
review_id: "C23"
last_tested: "2026-12-23"
---

# Tests and Evidence for Non-Developers

A test is a question with a repeatable way to inspect the answer. You do not need to be a programmer to ask good test questions. You do need to separate “the command finished” from “the result is correct.”

## Describe the expected result in plain language {#c23-01}

Write what the user should be able to do and the starting conditions. Add the expected result and important failures. For a generated HTML handbook:

- starting condition: a clean copy of the documented source;
- action: run the documented build command;
- expected result: every listed page builds and internal links work;
- user check: navigation and search work at a realistic screen width; and
- failure behavior: the build identifies the source file and reason.

This statement is a **capability specification**. It describes observable behavior rather than internal implementation.

## Use more than one kind of test {#c23-02}

| Test | Question it answers | Plain example |
|---|---|---|
| Unit | Does one small component behave correctly? | Does the filename checker reject a missing date? |
| Regression | Did a previously fixed failure return? | Does the scanned-PDF fixture still trigger a warning? |
| Integration | Do connected parts work together? | Does the build script call the diagram renderer correctly? |
| Browser or application | Does the result work in the real interface? | Can a reader use search and keyboard navigation? |
| User acceptance | Does the result solve the person's problem? | Can a newcomer follow the guide without hidden help? |

Not every project needs every category. Match the test to the risk.

For a browser test, you can use a tool such as Playwright to open a generated page and check a link or a search result. Save an assertion result or a screenshot that shows what it found. A browser test and a person's acceptance check answer different questions. A link can work while its label still leaves a first-time reader guessing.

## Keep results that you can inspect {#c23-03}

Useful evidence includes:

- exact changed files;
- tool and version;
- command and working folder;
- log or generated report;
- screenshot with relevant state visible;
- file hash when identity matters;
- manual observation with reviewer and date; and
- unresolved warnings.

A hash is a calculated identifier for a file. Matching hashes are strong evidence that two file copies are identical, but they do not prove the file is correct or safe.

The script can write logs and reports, or the agent that ran the check can save them. Have the working agent label the result with the exact version it tested. The independent reviewer reads the evidence and records any claims it cannot verify. You decide whether the evidence covers the result you care about.

## A successful command does not prove a successful result {#c23-04}

An exit code reports how a program says it ended. Zero commonly means that the program did not report an error. It does not prove that the correct files were processed or that the output is useful.

A link checker returns success after testing only the first folder. The log says “12 links passed,” but the project contains 37 links. The evidence exposes the missing coverage. A person rejects the run and requires the report to name every tested file and the total links discovered.

## Start clean and repeat the result {#c23-05}

When a result is surprising:

1. stop consequential actions;
2. preserve the failed output and log;
3. record the current versions and input;
4. reset to a known starting state;
5. rerun the smallest failing case; and
6. compare expected and actual results.

Do not repair the only failed sample before preserving evidence. The failure may be the best clue you have.

## Keep important failures as future tests {#c23-06}

When practical, keep a small safe fixture that reproduces the failure. Add a test that fails before the fix and passes afterward. Name the user-visible risk in the test description.

If the failure contains private data, create a synthetic fixture with the same relevant structure. Do not place the private original in a public repository.

## Write a practical checklist for hands-on testing {#c23-07}

Some outcomes require sight, hearing, judgment, or real interaction. A manual checklist should specify:

- item identifier;
- starting state;
- action;
- expected result;
- actual result;
- pass, fail, blocked, or not reviewed;
- evidence link; and
- reviewer and date.

Preserve partial results. “Three of five items passed; two not reviewed” is not the same as approval.

### Build a checklist from a real task {#c23-checklist-builder}

Give the agent the exact version to review, the expected behavior, and any known risks. Ask it to draft the checklist and leave observations and verdicts blank until somebody runs the checks. For example:

> Draft checks a new reader can perform on the offline handbook without a terminal. Start at the home page and follow the topic index to the instructions on restarting a session. For each check, give the starting point and one action. Add the expected result and leave space for evidence.

| Check | Starting point | Action | Expected result | Verdict and evidence |
|---|---|---|---|---|
| NAV-01 | Local home page open in a browser | Follow the link to the topic index | The topic index opens with section links | Not reviewed |
| NAV-02 | Topic index open | Follow the link about recovering a stale handoff | The recovery section opens in Chapter 11 | Not reviewed |

Run the checks yourself when they depend on judgment. Use [the feedback guidance](25-present-information-humans-can-understand-and-review.md#c25-08) if you want the checklist to collect comments in a browser.

**Figure 23.1: Evidence supports a decision**

```mermaid
flowchart TD
    SPEC[Plain-language expected result] --> RUN[Run automated and manual checks]
    RUN --> EVIDENCE[Reports, files, screenshots, logs, observations]
    EVIDENCE --> COMPARE[Compare expected and actual]
    COMPARE -->|failure| PRESERVE[Preserve fixture and add regression test]
    COMPARE -->|acceptable| DECIDE[Human decision]
```

> **Text equivalent:** Start with the expected result, run automated and manual checks, and save results you can inspect. Compare the actual result with what you expected. Preserve important failures as future test cases. When the checks are sufficient, the project owner decides whether to accept the work.

## Show the result before the supporting detail {#c23-08}

Lead with the outcome, scope, failures, and requested decision. Place full logs behind links or in an evidence folder. Never paste thousands of successful lines where a reader needs one failed item and its context.

## Give feedback on this chapter

Name the section or figure that was confusing. Tell us which testing idea was hardest to understand and whether any claim of success seemed unsupported. If something important was not tested, describe what you would need to see before trusting the result.
