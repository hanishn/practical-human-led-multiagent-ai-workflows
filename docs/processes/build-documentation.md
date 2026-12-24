# Build and Verify the Handbook Website

## Purpose

Convert the Markdown sources into the local multi-page HTML handbook and verify that required reader features survived conversion.

## Prerequisites

- Python 3.11 or newer
- Internet access for the first dependency installation
- PowerShell on Windows, or Bash on macOS/WSL

## Windows 11

From the repository root:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\build-site.ps1
```

## On a Mac with Bash

```bash
bash scripts/build-site.sh
```

## On Windows with WSL

Run the same Bash command from the repository's WSL path.

## Outputs and evidence

- `site/index.html` is the handbook start page.
- `site/search.json` is the generated search index.
- The verifier checks required pages, diagrams, glossary tooltips, comprehension checks, and citations.
- The build must end with `Site verification passed` and the verified site path.

## Safe recovery

If dependency installation fails, keep the Markdown sources unchanged, confirm Python and network access, and rerun the build. The generated `site/` directory is disposable; the Markdown under `docs/` remains the source of truth.

## Human gate

Automated verification proves structural requirements, not readability. A human must open the generated site and approve its voice, layout, diagrams, and usability before publication.
