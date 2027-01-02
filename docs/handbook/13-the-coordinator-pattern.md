---
title: "The Coordinator Pattern"
description: "Give several agents clear ownership without giving up human control"
status: "draft-under-review"
review_id: "C13"
last_tested: "2026-12-23"
---

# The Coordinator Pattern

Suppose you ask three agents to draft, test, and review a Windows guide. Someone has to make sure they use the same draft and that the requested fixes make it into the guide. You can give that job to a coordinator. You still decide what the team may do and whether to accept the result.

## You remain responsible for the project {#c13-01}

The **project owner** is the person who controls the goal, publication decision, and acceptable risk.

The **coordinator** is an agent or ordinary program that organizes other agents. It can prepare assignments, check which version each worker used, and gather the proposed changes and test results for your review.

When an agent fills this role, this handbook calls it the **lead agent**. Some teams call it the master agent. The working agents produce the changes and test results. The independent reviewer checks a saved version and reports findings. You decide what to accept and what the lead may do with it.

When you use a coordinator, set two clear limits: it may not quietly widen the goal, and it must return consequential choices to you. This keeps organization with the coordinator and judgment with the person responsible for the result.

**Figure 13.1: Ownership and permission flow**

```mermaid
flowchart TD
    OWNER[Human owner]
    COORD[Coordinator]
    W[Writing workspace]
    T[Testing workspace]
    R[Independent review workspace]
    PACK[Integrated review packet]
    OWNER --> COORD
    COORD --> W
    COORD --> T
    COORD --> R
    W --> PACK
    T --> PACK
    R --> PACK
    PACK --> OWNER
```

> **Text equivalent:** The project owner gives the goal, boundaries, and approval rules to a coordinator. The coordinator sends separate assignments to writing, testing, and review workspaces. Each workspace returns its result and supporting material. The coordinator brings those results back to the project owner.

## A workspace is an ownership boundary {#c13-02}

A **workspace** is the folder, Git worktree, clone, or managed environment assigned to one job. It contains the files and records that job may use.

Each workspace needs an owner and a scope. A simple record can look like this:

```markdown
# Work package: test the Windows setup guide

Owner: command-testing agent
Target: docs/setup/windows.md at commit 84be012
May read: the repository and official tool documentation
May write: reports/windows-command-test.md
Must not change: docs/setup/windows.md
Required evidence: command, exit code, relevant output, and test folder path
Stop when: a command could alter an account, publish data, or delete existing work
```

The commit identifier freezes the target. The write rule prevents the tester from quietly repairing the file it is meant to judge.

The lead agent writes the assignment from the goal and permissions you set. The tester reads it and writes the named test report. The lead checks the version in the report before sending it to the independent reviewer with the guide. If the tester finds a defect, the writer revises the guide and the reviewer checks the new version.

## Deny access until the job requires it {#c13-03}

**Deny by default** means an agent receives no access merely because another workspace has it. Access is added for a named reason.

Writing agents do not need credentials for publication. A beginner reviewer does not need permission to edit the draft. Keep one workspace out of another workspace's private notes unless the integration task genuinely requires access.

This boundary reduces accidental interference. It also makes evidence easier to interpret because each result has a known source.

You can allow the coordinator to inspect the records needed for integration. That permission does not need to extend to unrelated files.

Give the coordinator regular access to the session notes it needs for [periodic review](11-start-checkpoint-and-end-a-session.md#c11-metacognition). It can look for the same problem across workspaces and maintain the shared startup guidance you have authorized. Individual agents still only need access to the work and records you assign them.

## Use messages for alerts and files for durable facts {#c13-04}

A message is useful for a short question or notification. A Markdown file is better for information that must survive a restart, support a review, or be compared later.

| Put this in a message | Put this in a durable file |
|---|---|
| “The test is blocked on a missing decision.” | Exact command, environment, output, and failure |
| “The draft is ready for review.” | Target version, changed files, and known risks |
| “May I inspect the private fixture?” | The resulting permission decision and its scope |

Do not make a long message thread the only record of ownership or approval.

## How to tell whether the work is actually progressing {#c13-05}

When you oversee coordinated work, check the durable record at a few useful milestones:

- assignment accepted;
- first evidence produced;
- blocker recorded;
- version saved and left unchanged for review; and
- final result delivered.

A reassuring status message tells you very little. A useful progress record identifies the version and the completed check. It also names the next action and anything blocking progress.

Frequent polling can waste agent time and flood the record. Check at planned milestones or after a reasonable deadline for the kind of work involved.

## Recover when an agent goes silent {#c13-06}

An agent is **silent** when it stops producing expected results or status records. The cause may be a product failure, lost connection, exhausted limit, or unclear assignment.

Use this recovery sequence:

1. Inspect the workspace and last durable record.
2. Confirm whether a result already exists.
3. Send one specific status request.
4. Preserve partial files and logs.
5. Reassign only the unfinished portion.
6. Record that the replacement did not observe the missing private context.

Do not start three replacements for the same job. That converts one uncertain state into four.

## Shell workers and managed agents fail differently {#c13-07}

A **shell-launched worker** is a process started from a terminal. Its useful state usually lives in files, logs, and its operating-system process.

A **managed agent platform** provides product controls for creating, messaging, waiting for, or stopping agents. It may also impose concurrency limits and retain platform-specific records. OpenAI's current multi-agent documentation, for example, describes separate subagent context and a maximum-concurrency setting.[^openai-multi-agent]

Neither form removes the need for durable records. A shell process can disappear. A managed session can time out or lose a connection. Recovery is easier when the target, permissions, and evidence path are written down.

In our Clairvoyance projects, silent managed agents and recruits caused more trouble than shell workers. That was an observation about those projects. For a shell worker, have the coordinator check whether its process and log are still active. For a managed agent, have it compare the product's status with the last saved record. In either case, preserve partial work before reassigning the task.

## Worked example: the coordinator integrates the wrong draft {#c13-08}

The writing agent finishes version `v3` of the Windows guide. The testing agent checks `v2` because its assignment said only “test the latest draft.” The reviewer examines `v3`.

All three report success.

### Inspectable evidence

The coordinator's packet contains:

```text
Writer target: commit c31a880, docs/setup/windows.md
Tester target: commit 19db22e, docs/setup/windows.md
Reviewer target: commit c31a880, rendered/windows.html
```

The target identifiers reveal that the passing test belongs to an older file.

### Human decision

The project owner refuses publication. The coordinator creates a new test package pinned to commit `c31a880`. No prose is changed while that test runs.

The owner later approves the exact commit after receiving:

- the changed file;
- the clean-project test result for that commit;
- the rendered-page review; and
- the list of actions not taken.

The coordinator did not solve the problem by averaging three “success” reports. It matched every claim to the exact version that was checked.

## Give the coordinator clear stopping rules {#c13-09}

Configure the coordinator to return control to you when:

- an assignment needs new access;
- two valid approaches would change the result materially;
- the checks contradict the proposed result;
- publication or another external action is proposed; or
- recovery could overwrite or discard work.

Ask one consequential question at a time. Give the context, state the recommended choice, and explain what changes if the person chooses differently.

Chapter 14 turns those rules into a reusable delegation package.

## Give feedback on this chapter

Name the section and the decision that felt unclear.

[^openai-multi-agent]: [OpenAI API documentation: Multi-agent](https://developers.openai.com/api/docs/guides/agents-api/multi-agent), accessed December 23, 2026. Product controls and limits can change; check the documentation for the platform you use.
