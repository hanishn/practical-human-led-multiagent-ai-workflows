---
title: "First Hour: Make, Review, Save, and Undo One Change"
description: "A complete reversible workflow using the included recipe project"
status: "draft"
last_tested: "2026-12-23"
---

# First Hour: Make, Review, Save, and Undo One Change

You'll make an apple crisp recipe easier to read while keeping its ingredients and cooking instructions intact. You'll check the AI's edit on a practice copy. Then you'll use Git to save, undo, and restore it.

## Copy the practice project {#c07-copy}

If you're reading the website, open the [handbook repository](https://github.com/hanishn/practical-human-led-multiagent-ai-workflows). Under **Code**, choose `Download ZIP`. Unzip the download and open your shell in the folder that contains `examples`.

If you have run the exercise before, pick a fresh destination name. Run the commands for your shell.

```powershell
$destination = Join-Path $env:USERPROFILE 'Documents\recipe-guide-practice'
if (Test-Path -LiteralPath $destination) {
    Write-Warning 'That practice folder already exists. Choose a fresh destination.'
} else {
    Copy-Item -Recurse -LiteralPath '.\examples\recipe-guide' -Destination $destination -ErrorAction Stop
    Set-Location -LiteralPath $destination
    Get-ChildItem
}
```

Expected result: `README.md`, `recipes`, and `tools` appear.

### On a Mac with Bash

```bash
destination="$HOME/Documents/recipe-guide-practice"
mkdir "$destination" && cp -R ./examples/recipe-guide/. "$destination/" && cd "$destination" && ls
```

### On Windows with WSL

Use a folder inside your WSL home for the simplest first run:

```bash
destination="$HOME/recipe-guide-practice"
mkdir "$destination" && cp -R ./examples/recipe-guide/. "$destination/" && cd "$destination" && ls
```

## Record the starting version {#c07-start}

Before running Git, confirm your shell is in the new practice folder. If the copy failed or you do not see the expected files, fix that first. The Git commands below are the same in PowerShell and Bash.

```powershell
git init
git add README.md recipes tools
git status
git commit -m "Record practice recipe baseline"
```

If Git requests your name and email, follow its printed instructions. Use your real configuration only on a computer and account you control.

Run the supplied check. In Windows PowerShell:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\check-recipes.ps1
```

In Bash on Mac or WSL:

```bash
bash ./tools/check-recipes.sh
```

Expected result:

```text
Recipe checks passed: 1 file(s).
```

## Request one focused change {#c07-request}

Use a normal model conversation or an agent with access only to this practice folder.

> In `recipes/apple-crisp.md`, make the method easier for a first-time cook to scan. Do not change ingredients, quantities, temperatures, or cooking times. Show the proposed change. Do not commit or publish anything.

A plausible bad result adds an invented apple-slice thickness or changes the baking time. Those details sound helpful but alter the recipe.

If you used a chat, apply the proposed wording to the practice file yourself. If you asked an agent for a proposal only, approve the wording you want and ask it to apply just that edit before you inspect the diff.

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

If an agent worked on the practice copy, ask it to write `NEXT_SESSION.md` from what it can verify. If you worked in chat and applied the edit yourself, you can write this short note. Either way, the next person or agent can use it to find out what happened:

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
