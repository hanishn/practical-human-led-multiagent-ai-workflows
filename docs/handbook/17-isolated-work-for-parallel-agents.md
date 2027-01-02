---
title: "Isolated Work for Parallel Agents"
description: "Give each agent a separate workspace, branch, and review path"
status: "draft-under-review"
review_id: "C17"
last_tested: "2026-12-23"
---

# Isolated Work for Parallel Agents

If two agents edit the same working folder at the same time, one can overwrite or confuse the other's work. Give each agent a separate workspace and branch, then bring the reviewed results together deliberately.

This chapter gives two agents isolated workspaces for separate handbook chapters. Windows PowerShell is the main path.

You will create those workspaces, inspect each result separately, and combine only the work you accept.

## Choose a worktree or a separate clone {#c17-01}

A **clone** is a complete local copy of a Git repository with its own Git data. Use separate clones when workers need strong separation, different credentials, or incompatible dependencies.

A **worktree** is an additional working folder linked to the same local repository. Git worktrees share repository data while allowing several branches to be checked out at once.[^git-worktree]

Worktrees are usually faster and use less disk space. They also share parts of the same repository configuration and history. A destructive repository-level action can affect every linked worktree.

For this handbook, keep linked worktrees inside the repository's ignored `.git-worktrees` folder. This makes ownership visible and avoids scattering temporary folders across the drive.

## Assign the branch, files, and output before creating the workspace {#c17-02}

Have the lead agent record one ownership row per agent. Each working agent reads its own row before editing. You can review the table to spot overlap or permissions that are too broad:

| Agent | Branch | Workspace | Owned files | Required output |
|---|---|---|---|---|
| Writer A | `docs/chapter-12` | `.git-worktrees/chapter-12` | Chapter 12 only | Commit and prose report |
| Writer B | `docs/chapter-13` | `.git-worktrees/chapter-13` | Chapter 13 only | Commit and prose report |

Owning a branch does not authorize every file on that branch. File ownership prevents two agents from quietly editing the same target.

Keep one pull request active per agent session. A second unrelated change should receive another branch and session.

## Create two worktrees on Windows {#c17-03}

Start in the main repository. These commands do not modify existing tracked files, but they do create branches and working folders.

```powershell
Set-Location 'C:\Projects\PracticalAIWorkflows'
git rev-parse --show-toplevel
git status --short --branch
git fetch origin
New-Item -ItemType Directory -Force -Path '.git-worktrees'
git worktree add -b 'docs/chapter-12' '.git-worktrees\chapter-12' 'origin/main'
git worktree add -b 'docs/chapter-13' '.git-worktrees\chapter-13' 'origin/main'
git worktree list
```

Stop if the main status shows unexpected changes. Confirm that `origin/main` is the intended starting point before creating the branches.

Add `.git-worktrees/` to `.gitignore` once, review that change, and commit it through the normal process. Do not stage files from the linked worktrees in the main branch.

Each agent starts in its assigned folder:

```powershell
Set-Location 'C:\Projects\PracticalAIWorkflows\.git-worktrees\chapter-12'
git status --short --branch
```

## Keep work and communication separate {#c17-04}

**Figure 17.1: Parallel work joins only through review**

```mermaid
flowchart TD
    MAIN[Reviewed main branch]
    A[Worktree A: chapter 12]
    B[Worktree B: chapter 13]
    PRA[Pull request A]
    PRB[Pull request B]
    REVIEW[Human and independent review]
    MAIN --> A
    MAIN --> B
    A --> PRA
    B --> PRB
    PRA --> REVIEW
    PRB --> REVIEW
    REVIEW -->|approved merge| MAIN
```

> **Text equivalent:** Two worktrees start from the reviewed main branch. Each produces its own pull request. Human and independent review occur before either change is merged back into main.

Agents can exchange short messages, but a message does not transfer file ownership. If Agent B needs a definition owned by Agent A, the coordinator can freeze and share the definition or make the work sequential.

## Review one branch before merging it {#c17-05}

In each worktree, inspect and commit only the owned files:

```powershell
git status --short
git diff -- 'docs/handbook/12-from-one-agent-to-a-team.md'
git add -- 'docs/handbook/12-from-one-agent-to-a-team.md'
git diff --cached -- 'docs/handbook/12-from-one-agent-to-a-team.md'
git commit -m 'docs: add guide to multi-agent team shapes'
```

Push or open a pull request only after checking the destination and receiving the required authorization.

Have an independent reviewer inspect each pull request. If the second depends on the first, the lead agent records that relationship and gives the reviewer the intended order. The working agents correct their own changes. You decide what can merge.

## Resolve conflicts without erasing another agent's work {#c17-06}

A **merge conflict** occurs when Git cannot safely combine changes. It marks the affected files and waits for a person or assigned integrator to choose the final content.

Do not resolve a conflict by automatically taking all of “ours” or all of “theirs.” Those labels describe Git sides, not quality or ownership.

Use this sequence:

1. Stop both agents from editing the conflicted files.
2. Record the branch names and target commits.
3. Run `git status` to list conflicts.
4. Compare both intended changes and the shared requirements.
5. Edit the final content deliberately.
6. Run affected checks again.
7. Show the resolved diff before committing.

When two agents were assigned the same lines, fix the ownership plan as well as the conflict.

## Worked example: two agents share one branch {#c17-07}

Agent A and Agent B both use `docs/handbook-update`. Agent A commits Chapter 12. Agent B starts from an older view of the branch and rewrites the same commit while adding Chapter 13.

The branch now contains Chapter 13 but not Agent A's final corrections.

### Inspectable evidence

```text
Agent A reported commit: 4f2a10c
Agent B reported commit: 91c770e
Branch tip: 91c770e
git merge-base --is-ancestor 4f2a10c 91c770e
Result: nonzero; Agent A's commit is not an ancestor
```

The nonzero result is evidence that the branch tip does not contain Agent A's commit. It does not explain why.

### Human decision

The owner pauses integration and preserves both commits. The coordinator creates separate branches from the last reviewed main commit, then reapplies each owned change in its own worktree.

The owner reviews two pull requests. No history is force-pushed, and neither workspace is removed until both results are verified.

## Clean up only after verification {#c17-08}

Before removing a linked worktree, confirm that its work is committed, reviewed, and merged or intentionally abandoned.

From the main repository:

```powershell
Set-Location 'C:\Projects\PracticalAIWorkflows'
git worktree list
git -C '.git-worktrees\chapter-12' status --short --branch
git branch --merged main
```

If the expected branch appears as merged and the worktree status is clean:

```powershell
git worktree remove '.git-worktrees\chapter-12'
git branch -d 'docs/chapter-12'
git worktree list
```

`git worktree remove` deletes the linked working folder. Do not run it until the exact path and clean status have been verified. The branch deletion uses lowercase `-d`, which refuses to delete an unmerged branch under normal conditions.

## On a Mac with Bash {#c17-09}

Use forward slashes and Bash folder commands:

```bash
cd "$HOME/Projects/PracticalAIWorkflows"
git status --short --branch
git fetch origin
mkdir -p .git-worktrees
git worktree add -b docs/chapter-12 .git-worktrees/chapter-12 origin/main
git worktree list
```

The ownership, review, and cleanup gates are unchanged.

## On Windows with WSL {#c17-10}

Use the WSL form of the project path:

```bash
cd /mnt/c/Projects/PracticalAIWorkflows
git status --short --branch
mkdir -p .git-worktrees
git worktree add -b docs/chapter-12 .git-worktrees/chapter-12 origin/main
```

Create and manage a worktree with one Git environment. Do not alternate Windows Git and WSL Git inside the same active worktree without understanding their configuration and line-ending differences.

## Give feedback on this chapter

Name the isolation or cleanup step that feels unsafe or unclear.

[^git-worktree]: [Git documentation: git-worktree](https://git-scm.com/docs/git-worktree), accessed December 23, 2026.
