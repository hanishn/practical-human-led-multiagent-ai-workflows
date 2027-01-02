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

- The handbook author edits the Markdown in `docs/`. The build script reads those sources and writes the generated site.
- `site/index.html` is the handbook start page.
- The site generator writes `site/search.json` for the search interface.
- The verifier checks required pages, diagrams, glossary tooltips, comprehension checks, and citations.
- The person or agent running the build saves the verification result. The reviewer opens the generated pages alongside the relevant source changes.

## Safe recovery

If dependency installation fails, keep the Markdown sources unchanged, confirm Python and network access, and rerun the build. The generated `site/` directory is disposable; the Markdown under `docs/` remains the source of truth.

## Approval before publication

The verifier checks structural requirements. A reviewer checks the generated site's voice, layout, diagrams, and usability. The project owner decides whether to publish that reviewed version.
