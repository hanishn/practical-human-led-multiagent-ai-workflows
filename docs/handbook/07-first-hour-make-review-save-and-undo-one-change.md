---
title: "First Hour: Make, Review, Save, and Undo One Change"
description: "A complete reversible workflow using the included recipe project"
status: "draft"
last_tested: "2026-12-23"
---

# First Hour: Make, Review, Save, and Undo One Change

This chapter completes one small loop. You will copy a practice project and record its starting state. Then you will request one change, inspect it, check it, save it, and restore the earlier version.

## Copy the practice project {#c07-copy}

From the handbook repository root in PowerShell:

```powershell
$destination = Join-Path $env:USERPROFILE 'Documents\recipe-guide-practice'
Copy-Item -Recurse -LiteralPath '.\examples\recipe-guide' -Destination $destination
Set-Location -LiteralPath $destination
Get-ChildItem
```

Expected result: `README.md`, `recipes`, and `tools` appear.

!!! warning "Pause before continuing"

    Confirm that the destination is a new practice folder. Do not overwrite another recipe folder.

### On a Mac with Bash

```bash
cp -R ./examples/recipe-guide "$HOME/Documents/recipe-guide-practice"
cd "$HOME/Documents/recipe-guide-practice"
ls
```

### On Windows with WSL

Use a folder inside your WSL home for the simplest first run:

```bash
cp -R ./examples/recipe-guide "$HOME/recipe-guide-practice"
cd "$HOME/recipe-guide-practice"
ls
```

## Record the starting version {#c07-start}

```powershell
git init
git add README.md recipes tools
git status
git commit -m "Record practice recipe baseline"
```

If Git requests your name and email, follow its printed instructions. Use your real configuration only on a computer and account you control.

Run the supplied check:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\check-recipes.ps1
```

Expected result:

```text
Recipe checks passed: 1 file(s).
```

## Request one focused change {#c07-request}

Use a normal model conversation or an agent with access only to this practice folder.

> In `recipes/apple-crisp.md`, make the method easier for a first-time cook to scan. Do not change ingredients, quantities, temperatures, or cooking times. Show the proposed change. Do not commit or publish anything.

A plausible bad result adds an invented apple-slice thickness or changes the baking time. Those details sound helpful but alter the recipe.

## Inspect before accepting {#c07-inspect}

```powershell
git status --short
git diff -- recipes/apple-crisp.md
```

Check each changed line. Confirm that the boundaries were followed. Then run the recipe check again.

The automated check can confirm headings and temperature format. It cannot decide whether the wording is clear or whether an invented cooking detail is safe. That remains a human review.

## Save the accepted version {#c07-save}

```powershell
git add recipes/apple-crisp.md
git diff --cached
git commit -m "Clarify apple crisp method"
git log --oneline -2
```

Specific staging names the file you reviewed. `git add .` may collect unrelated material.

This commit is local. Nothing has been pushed to GitHub.

## Undo without destroying history {#c07-undo}

Create a new commit that reverses the latest change:

```powershell
git revert --no-edit HEAD
git log --oneline -3
```

The file returns to its earlier content. The history records both the accepted change and its reversal.

To restore the clearer version again, revert the reversal:

```powershell
git revert --no-edit HEAD
```

## Record the session {#c07-note}

Create `NEXT_SESSION.md` with four facts:

```markdown
# Next session

Current state: The clearer recipe wording is restored and committed locally.
Checks: Recipe checks passed for one file.
Not done: Nothing was pushed or published.
Next action: Review the diff once more before choosing a remote repository.
```

The file makes the state inspectable after the chat closes.

## Give feedback on this chapter

Include the step, shell, command, expected result, and actual result. Remove personal paths and account details.
