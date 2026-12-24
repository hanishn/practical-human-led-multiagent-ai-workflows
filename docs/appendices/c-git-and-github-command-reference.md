---
title: "Appendix C: Git and GitHub Command Reference"
description: "Safe commands with explanations and decision boundaries"
status: "draft"
last_tested: "2026-12-23"
---

# Appendix C: Git and GitHub Command Reference

Run Git commands from the intended repository. Print the current folder first.

## Inspect without changing state

```text
git status --short
git diff -- path/to/file
git diff --cached
git log --oneline -10
git remote -v
git branch --show-current
```

`git status --short` shows changed and untracked files. `git diff` shows unstaged changes. `git diff --cached` shows what the next commit would contain.

## Start local history

```text
git init
git add README.md docs/index.md
git diff --cached
git commit -m "Describe the change"
```

Stage named files. Avoid blanket staging until you have inspected every candidate file.

## Copy a public repository

```text
git clone https://github.com/OWNER/REPOSITORY.git
cd REPOSITORY
git status --short
```

Cloning downloads the repository and its Git history. It does not prove that the code is safe to run.

## Work on a branch

```text
git switch -c docs/clear-install-guide
git branch --show-current
```

A branch is a movable name for a line of commits. It is not a separate folder unless you use another clone or worktree.

## Record and reverse

```text
git add docs/install.md
git diff --cached
git commit -m "Clarify installation checks"
git revert --no-edit COMMIT_ID
```

`git revert` records a new commit that reverses an earlier commit. It preserves the visible history.

## Connect to GitHub

```text
git remote add origin https://github.com/OWNER/REPOSITORY.git
git remote -v
git push -u origin BRANCH_NAME
```

The push crosses a publication boundary. Confirm the account, repository visibility, remote URL, branch, and staged history first.

## Create an isolated worktree

From the main repository:

```text
git worktree add .git-worktrees/review-docs -b review/docs
git worktree list
```

Keep worktrees under the repository's designated worktree folder. Add that folder to `.gitignore`. Verify and merge the branch before cleanup.

## Commands that deserve extra care

Stop and review before using commands that force, discard, rewrite, or clean history. Examples include `reset --hard`, `clean`, forced pushes, and recursive checkout or restore operations.

The safe command depends on whether work is committed, shared, or private. Inspect state and choose a recoverable method rather than copying a generic repair command.

## Pull-request evidence

A pull request should name the result, files, tests, risks, rollback, screenshots when visual, and unresolved decisions. A green automated check does not replace human review of the target.

Official references: [Git documentation](https://git-scm.com/doc) and [GitHub Docs](https://docs.github.com/).
