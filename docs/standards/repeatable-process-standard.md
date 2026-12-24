# Repeatable Process Standard

A process is repeatable when another person—or a fresh agent session—can run it from recorded inputs, obtain a predictable result, and prove what happened without relying on the original author's memory.

This is a release requirement for every operational process in this project.

## Required process package

Each process lives under `processes/<process-id>/` and has a `process.json` manifest. The manifest points to six required parts:

1. **Reader guide:** explains the purpose, prerequisites, inputs, outputs, safe stopping points, recovery, and decisions reserved for the project owner.
2. **Agent skill:** tells a new agent when and how to apply the process, including boundaries and required checks.
3. **Automation:** scripts deterministic actions. Windows is the primary path; Bash is supplied when the process supports macOS or WSL.
4. **Verification:** checks outputs and returns a clear pass or failure. A successful command exit alone is not sufficient evidence.
5. **Example:** provides a small, safe input or configuration that demonstrates the process.
6. **Maintenance record:** names supported platforms, dependencies or versions, last-tested date, status, and owner.

## Human judgment remains human

Some steps cannot and should not be automated. Approval, privacy classification, aesthetic judgment, and release decisions remain named human gates.

Automation should still make those gates repeatable by:

- preparing the same evidence each time;
- presenting explicit choices and a recommendation;
- recording approve, reject, revise, question, or not-reviewed;
- preserving the reviewer, date, target version, comments, and disposition; and
- verifying that requested changes were addressed before re-review.

## Reproduction gate

Before release, run the process from a clean folder or clean machine using only its documented prerequisites. Record:

- the exact command;
- platform and relevant versions;
- inputs used;
- verification output;
- generated artifacts; and
- any manual decisions.

A process that only works in its author's existing environment is a local experiment, not a reusable workflow.

## Change rule

When a process changes, update its guide, skill, scripts, verifier, example, manifest, and last-tested record together. If one part is stale, the package fails review.

Run `python scripts/verify-process-packages.py` to check package completeness.
