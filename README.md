# Practical Human-Led Multiagent AI Workflows

## A Human Guide to Agents, Tools, and GitHub

This repository contains the complete v1.0 handbook. Start at [docs/index.md](docs/index.md).

The handbook has passed its automated build, prose, process-package, site, and rendered-diagram checks.

Build and verify the site on Windows:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\build-site.ps1 -SkipInstall
```

The verified local site is written to `site/index.html`.

## License

Handbook prose and diagrams are licensed under CC BY 4.0. Code and reusable
process material are licensed under MIT. See [LICENSE.md](LICENSE.md) for the
scope map and official license references.

## Repeatability rule

An operational process is not complete when it exists only as prose or as something an agent improvised once. Each process must include:

- a human-readable guide;
- a reusable agent skill;
- scripts for deterministic work on the supported platforms;
- an objective verification step;
- a small example or test fixture; and
- tested-platform, version, and maintenance information.

Human judgment is not automated away. Scripts prepare the evidence, validate the structure, and preserve the decision; a named human still makes consequential approvals.

The enforceable standard is in [docs/standards/repeatable-process-standard.md](docs/standards/repeatable-process-standard.md).
