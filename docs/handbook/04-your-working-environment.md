---
title: "Your Working Environment"
description: "PowerShell, Bash, WSL, project folders, and visible boundaries"
status: "draft"
last_tested: "2026-12-23"
---

# Your Working Environment

The terminal is a text interface for running programs. This handbook keeps it visible. You can verify commands and paths while also seeing results and failures.

## Separate the terminal from the shell {#c04-terminal-shell}

**Windows Terminal** is an application that can host several command-line shells in separate tabs.[^windows-terminal]

**PowerShell** is the Windows-first shell used in this handbook. **Bash** is the main shell in the Mac and Windows Subsystem for Linux (WSL) breakouts.

The same terminal window can contain different shells. Their commands, path styles, and quoting rules are not identical.

| Prompt clue | Likely shell | Example path |
|---|---|---|
| `PS C:\Projects>` | PowerShell | `C:\Projects\recipe-guide` |
| `name@mac recipe-guide %` | Mac shell | `/Users/name/Projects/recipe-guide` |
| `name@pc:~/recipe-guide$` | WSL Bash | `/home/name/recipe-guide` |

Do not decide from color alone. Run the orientation command for the tab you opened.

### Windows 11 with PowerShell

```powershell
$PSVersionTable.PSVersion
Get-Location
```

### On a Mac with Bash or Zsh

```bash
printf '%s\n' "$SHELL"
pwd
```

Modern Macs commonly open Zsh by default. The Bash examples in this handbook use features shared by ordinary Bash and Zsh unless a breakout says otherwise.

### On Windows with WSL

```bash
printf '%s\n' "$WSL_DISTRO_NAME"
pwd
```

WSL runs a Linux environment on Windows.[^wsl-overview] A path such as `/mnt/c/Users/Alex/Documents` refers to files on the Windows `C:` drive. A path beginning with `/home/` lives inside the Linux environment.

## Make shell mistakes visible {#c04-visible-shell}

Rename terminal tabs or assign different colors to PowerShell, Mac, and WSL profiles. Keep the shell name in every command heading. Never paste a command merely because it appeared in the previous section.

A common failure looks harmless:

```text
Command not found
The term is not recognized
No such file or directory
```

Before installing anything, check the shell and current folder. The failure may be a context error rather than a missing program.

## Give every kind of file a home {#c04-file-homes}

Use one clearly named project folder. Keep generated and private material in separate locations.

```text
recipe-guide/
  README.md
  docs/
  scripts/
  examples/
  output/          generated and replaceable
  private-input/   local only; excluded from Git
  .gitignore
```

Downloaded libraries belong in the project only when the license and update method are documented. Caches and temporary model files should not be mixed with source documents. Large generated output should be replaceable from recorded inputs and steps.

## The harness also shapes the work {#c04-harness}

An **agent harness** is the product or program that connects a model to its working environment. That environment can include files, tools, permissions, and interface rules. Two products using the same model can behave differently because their harnesses expose different tools or add different instructions.

Record the product as well as the model when investigating a surprising result. Ask what files were selected, which tools were available, and which instructions were applied.

If the agent keeps choosing the same unsuitable tool, try a small comparison. Give two setups the same harmless input and goal. Ask each to show the instructions and tool calls that shaped its result. If one setup searched only open files, give it the exact folder and rerun the check before blaming the model.

## Worked check: locate before changing {#c04-example}

You intend to edit `C:\Projects\recipe-guide`, but the terminal opens in `C:\Users\Alex`.

1. Run `Get-Location`.
2. Compare the result with the intended project path.
3. Use `Set-Location -LiteralPath 'C:\Projects\recipe-guide'`.
4. Run `Get-ChildItem` and confirm that `README.md` is present.

The mistake to avoid is creating a second project in the wrong folder. Compare the printed path and file listing with the project you meant to open before you continue.

[^windows-terminal]: Microsoft, [Windows Terminal overview](https://learn.microsoft.com/windows/terminal/).
[^wsl-overview]: Microsoft, [What is the Windows Subsystem for Linux?](https://learn.microsoft.com/windows/wsl/about).

## Give feedback on this chapter

Include the prompt text, command, and printed current folder. Do not include usernames, credentials, or private filenames in public feedback.
