---
title: "Git Without Mysticism"
description: "Inspect, record, and recover project changes without treating Git as magic"
status: "draft-under-review"
review_id: "C16"
last_tested: "2026-12-23"
---

# Git Without Mysticism

Git records selected versions of project files. It does not understand which version is good, protect every uncommitted file, or publish anything by itself.

You will use a small set of Git commands while keeping every change visible and reversible.

This chapter records an approved handbook correction on Windows 11. The commands are small because every step must remain inspectable.

## Know the places a change can exist {#c16-01}

A **repository** is a project managed by Git. Its **working tree** is the set of files you can currently open and edit.

The **staging area** is the proposed contents of the next commit. A **commit** is a recorded snapshot with a message and identifier.

A **branch** is a movable name for a line of commits. A **remote** is a saved name for another Git repository, often one hosted on GitHub.

**Figure 16.1: A change moves through separate decisions**

```mermaid
flowchart TD
    FILE[Changed working file]
    STAGE[Staged selection]
    COMMIT[Local commit]
    REMOTE[Named remote repository]
    FILE -->|git add named file| STAGE
    STAGE -->|git commit| COMMIT
    COMMIT -->|git push after approval| REMOTE
```

> **Text equivalent:** A changed file is first selected for staging. A commit records the staged selection in local history. A later, separate push sends commits to a named remote repository after approval.

The arrows are separate actions. A successful commit is not proof that the correct files were selected. A successful push is not proof that publication was authorized.

## Confirm the repository before changing history {#c16-02}

Open PowerShell in the project folder. Replace the example path with the real one.

```powershell
Set-Location 'C:\Projects\PracticalAIWorkflows'
git rev-parse --show-toplevel
git status --short --branch
```

`git rev-parse --show-toplevel` prints the repository root. Stop if it reports that the folder is not a Git repository.

`git status --short --branch` shows the current branch and changed, staged, or untracked files. An **untracked file** exists in the working tree but is not yet part of Git history.

## Read changes before staging them {#c16-03}

Use `git diff` to inspect unstaged changes:

```powershell
git diff -- 'docs/handbook/16-git-without-mysticism.md'
```

The text comparison is called a **diff**. Lines beginning with `-` were removed. Lines beginning with `+` were added.

For a new untracked file, `git diff` shows nothing until the file is staged. Open the file directly, then stage it by name and inspect the staged diff.

## Stage named files, not the whole folder {#c16-04}

Git calls the staging command `git add`. The command copies the current contents of the named file into the staging area.[^git-add]

```powershell
git add -- 'docs/handbook/16-git-without-mysticism.md'
git status --short
git diff --cached -- 'docs/handbook/16-git-without-mysticism.md'
```

The `--` separates command options from filenames. It is especially useful when a filename could begin with a dash.

Avoid blanket commands such as `git add .` in a mixed or agent-edited workspace. They can stage logs, secrets, generated files, or another person's unfinished work.

## Commit only the inspected selection {#c16-05}

After the staged diff matches the intended change:

```powershell
git commit -m 'docs: explain inspect-first Git workflow'
git log -1 --stat
git status --short --branch
```

`git log -1 --stat` shows the newest commit and its changed-file summary. The final status confirms whether other work remains.

A clear commit message states the area and result. It does not need to tell the whole project story; the pull request can hold the larger explanation.

## Branches separate lines of work {#c16-06}

Create and switch to a branch before starting a focused change:

```powershell
git switch -c 'docs/git-chapter'
```

`git switch` changes the checked-out branch. The `-c` option creates the named branch first.

A **merge** combines one branch's commits into another branch. A merge can require human resolution when both branches changed the same lines.

A **tag** is a name attached to a particular commit. Projects often use tags such as `v1.0.0` to identify a version.

A **release** is a published package or announcement associated with a version. Git can store a tag locally. A hosting service such as GitHub adds the release page and downloadable materials.

## Undo the right layer {#c16-07}

The word “undo” hides several different actions.

### Unstage a file but keep its working changes

```powershell
git restore --staged -- 'docs/handbook/16-git-without-mysticism.md'
```

### Discard uncommitted changes to a file

```powershell
git diff -- 'docs/handbook/16-git-without-mysticism.md'
git restore -- 'docs/handbook/16-git-without-mysticism.md'
```

The second command discards the displayed working changes. Save a copy elsewhere if they may be needed.

### Reverse an existing commit without rewriting history

```powershell
git revert <commit-id>
```

`git revert` creates a new commit that reverses an earlier commit. This is usually easier to audit than rewriting shared history. Git's official documentation distinguishes `restore`, `revert`, and `reset`; they do not affect the same layer.[^git-main]

Do not use a destructive reset merely because it appears in a search result. First identify whether the problem is in the working tree, staging area, local history, or shared history.

## Worked example: the broad stage includes a private note {#c16-08}

An agent updates one handbook chapter and runs:

```powershell
git add .
git status --short
```

The status shows:

```text
A  docs/handbook/16-git-without-mysticism.md
A  notes/private-test-account.txt
A  .tmp/command-output.log
```

The commit has not been created yet.

### Inspectable evidence

```powershell
git diff --cached --name-status
git diff --cached -- 'notes/private-test-account.txt'
```

The staged-file list proves that the selection exceeds the approved scope.

### Human decision

The owner refuses the commit. The agent unstages everything without discarding working files:

```powershell
git restore --staged -- .
git add -- 'docs/handbook/16-git-without-mysticism.md'
git diff --cached --name-status
```

The person approves the one-file staged selection. The private note is moved outside the public project, and the temporary folder is added to the project's ignore rules after review.

## Treat secrets and large generated files separately {#c16-09}

A **secret** is a credential such as a password, private key, or access token. Do not commit secrets. Deleting the visible file later may leave the secret in history.

GitHub offers push protection that can block some recognized secrets before they reach a repository.[^github-push-protection] It is a safety layer, not permission to stage credentials.

Large generated audio, video, model, and image files can make a repository slow and expensive to copy. Git Large File Storage stores a small pointer in Git while keeping the large object separately.[^github-lfs] Decide the storage policy before adding large files. Do not assume that service is available or free of plan limits.

## On a Mac with Bash {#c16-10}

The Git commands are the same. Folder navigation and path style differ.

```bash
cd "$HOME/Projects/PracticalAIWorkflows"
git rev-parse --show-toplevel
git status --short --branch
git diff -- 'docs/handbook/16-git-without-mysticism.md'
```

Bash uses `/` between folder names. Quote paths that contain spaces.

## On Windows with WSL {#c16-11}

The Windows Subsystem for Linux (WSL) provides a Linux shell on Windows. A Windows path such as `C:\Projects\PracticalAIWorkflows` appears as `/mnt/c/Projects/PracticalAIWorkflows` in a typical WSL setup.

```bash
cd /mnt/c/Projects/PracticalAIWorkflows
git rev-parse --show-toplevel
git status --short --branch
```

Use one Git environment consistently for a work session. Windows Git and WSL Git can have different credential, configuration, permission, and line-ending behavior. Microsoft documents WSL Git setup and warns that Windows and Linux line endings can appear as widespread file changes.[^microsoft-wsl-git]

## Give feedback on this chapter

Name the command or Git layer that remains unclear.

[^git-add]: [Git documentation: git-add](https://git-scm.com/docs/git-add), accessed December 23, 2026.
[^git-main]: [Git documentation: Reset, restore and revert](https://git-scm.com/docs/git.html#_reset_restore_and_revert), accessed December 23, 2026.
[^github-push-protection]: [GitHub Docs: Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection), accessed December 23, 2026.
[^github-lfs]: [GitHub Docs: About Git Large File Storage](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage), accessed December 23, 2026.
[^microsoft-wsl-git]: [Microsoft Learn: Get started using Git on WSL](https://learn.microsoft.com/en-us/windows/wsl/tutorials/wsl-git), accessed December 23, 2026.
