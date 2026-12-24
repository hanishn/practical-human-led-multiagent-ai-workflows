---
title: "Appendix B: Terminal and Shell Deep Dive"
description: "Paths, quoting, variables, pipes, exit codes, and safe recovery"
status: "draft"
last_tested: "2026-12-23"
---

# Appendix B: Terminal and Shell Deep Dive

Use this reference after Chapter 4. The terminal displays a shell; the shell interprets commands.

## Identify the environment

| Need | PowerShell | Bash on Mac or WSL |
|---|---|---|
| Current folder | `Get-Location` | `pwd` |
| List visible files | `Get-ChildItem` | `ls` |
| List hidden files | `Get-ChildItem -Force` | `ls -la` |
| Change folder safely | `Set-Location -LiteralPath 'C:\My Project'` | `cd '/path/My Project'` |
| Print shell information | `$PSVersionTable` | `printf '%s\n' "$SHELL"` |
| Last exit status | `$LASTEXITCODE` | `$?` |

## Paths

PowerShell accepts Windows paths such as `C:\Projects\guide`. Bash uses paths such as `/Users/name/Projects/guide` on a Mac or `/home/name/guide` in WSL.

Quote paths containing spaces. In PowerShell, `-LiteralPath` prevents wildcard characters in a filename from being treated as patterns.

Do not use a home directory or drive root as the target of a recursive delete, move, or bulk rewrite. Print and inspect the resolved target first.

## Quoting

Single quotes usually preserve text exactly. Double quotes allow variable expansion.

PowerShell:

```powershell
$projectPath = 'C:\Projects\Recipe Guide'
Write-Output "Project: $projectPath"
```

Bash:

```bash
project_path='/Users/name/Projects/Recipe Guide'
printf 'Project: %s\n' "$project_path"
```

Copy commands as a complete unit. Smart quotes copied from formatted prose are not shell quotes.

## Environment variables

Environment variables pass configuration to programs. They are not automatically safe places for secrets. Child programs may inherit them, and diagnostic output can expose them.

PowerShell reads `$env:NAME`. Bash reads `$NAME`. Never print credential variables merely to confirm they exist. Use a command that reports only present or absent.

## Pipes and redirection

A **pipe** sends one program's output to another. Redirection writes output to a file.

```powershell
Get-ChildItem -File | Select-Object Name,Length
```

```bash
find . -maxdepth 1 -type f -print | sort
```

Pipes can hide which program failed. Test a complex pipeline on non-destructive input and inspect the saved result.

## Exit codes and evidence

An exit code of zero normally means the program completed according to its own rules. It does not prove that the correct files were tested or that the output is useful.

Record:

- command and shell;
- working folder;
- tool version;
- target files;
- exit code;
- report or log path; and
- manual observation.

## Recovery checklist

When a command fails:

1. stop repeating it;
2. print the shell and current folder;
3. copy the exact error;
4. check whether any files changed;
5. inspect the command's official help;
6. reduce the command to one small test; and
7. update the handoff before restarting.

Do not install a second shell or package manager until you know the first failure requires it.
