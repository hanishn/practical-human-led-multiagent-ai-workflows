---
title: "Install and Verify the Essentials"
description: "A Windows-first setup with evidence instead of assumed success"
status: "draft"
last_tested: "2026-12-23"
---

# Install and Verify the Essentials

In the first exercise, you'll edit one recipe, save the change locally, and undo it. Set up the tools for that exercise first. Checking them one at a time makes it easier to tell what went wrong if a command fails.

## What you need {#c05-needs}

The main path uses:

- Git for local version history;
- a plain-text editor;
- PowerShell inside Windows Terminal; and
- one model or agent product.

You can create a GitHub account when you reach the sharing chapters.

Codex is the tested agent path for this edition. The workflow does not depend on one provider. Claude, Gemini, Grok, and local models can fill similar roles. Future products can also work when they provide the required capabilities and evidence.

## Install Git from its official source {#c05-git}

Download Git from [git-scm.com](https://git-scm.com/downloads). Keep the installer defaults unless you understand why the project needs something different.

Open a new PowerShell tab after installation:

```powershell
git --version
```

Expected result:

```text
git version 2.x.x.windows.x
```

Your numbers will differ. A printed version is evidence that this shell can find Git. It does not prove that your name, email, or GitHub authentication is configured.

### On a Mac with Bash

Use the [official Git installation choices](https://git-scm.com/download/mac). Then open a new terminal and run:

```bash
git --version
```

### On Windows with WSL

Install Git inside the Linux distribution even if Windows Git is already installed. For Ubuntu:

```bash
sudo apt update
sudo apt install git
git --version
```

`sudo` authorizes an administrative action inside WSL. Read the package list before approving.

## Prepare a GitHub account without publishing anything {#c05-github}

GitHub recommends verifying your email and configuring two-factor authentication (2FA).[^github-account] Creating an account does not upload your local files.

Do not paste a GitHub password or access token into a project file, agent prompt, or screenshot. Authentication belongs in the approved credential system for the tool you use.

GitHub is optional until the sharing chapters. Git works locally without a GitHub account.

## Choose an editor you can inspect {#c05-editor}

Use an editor that shows plain text, file paths, and changed lines. Visual Studio Code, Notepad++, and other maintained editors can work. The handbook does not require a particular editor extension.

Turn on visible file extensions in Windows Explorer. `notes.md` and `notes.md.txt` are different filenames.

## Install one agent environment {#c05-agent}

Follow the product's current official installation instructions. For Codex, use the [official Codex documentation](https://developers.openai.com/codex/). Record the product version and installation date.

Do not grant broad filesystem, network, or account access merely to make the first test easier. Begin in a disposable practice folder.

## Run a small verification {#c05-verify}

Create an empty practice folder, then collect versions:

```powershell
$practice = Join-Path $env:USERPROFILE 'Documents\practical-ai-practice'
New-Item -ItemType Directory -Force -Path $practice | Out-Null
Set-Location -LiteralPath $practice
git --version
$PSVersionTable.PSVersion
Get-Location
```

The evidence should show a Git version, a PowerShell version, and the practice path. Save no credentials in the report.

!!! warning "Pause before continuing"

    Confirm that the printed path is the disposable practice folder. Do not initialize Git in your home folder, Documents folder, or another broad location.

## Diagnose the common failures {#c05-failures}

| Symptom | Likely cause | First check |
|---|---|---|
| `git` is not recognized | Old terminal session or Git missing from `PATH` | Open a new tab and run `git --version` |
| Permission denied | Protected folder or wrong account | Print the current path and identity |
| Command works in PowerShell but not WSL | Separate environments | Install and verify inside WSL |
| Strange line changes | Line-ending conversion | Inspect the actual diff before committing |
| Agent cannot see a file | Wrong project root or denied permission | Print the root and review allowed paths |

Do not respond to a setup failure by installing several unrelated packages. Identify the failing command, shell, path, and expected result first.

[^github-account]: GitHub Docs, [Getting started with your GitHub account](https://docs.github.com/get-started/onboarding/getting-started-with-your-github-account).

## Give feedback on this chapter

Report the operating system, shell, exact command, exact error, and official installation page used. Remove credentials and private paths.
