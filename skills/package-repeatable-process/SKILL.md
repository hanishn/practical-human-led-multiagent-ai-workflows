# Package a Repeatable Process

## Use this skill when

Use this skill whenever a useful procedure is created, repeated, repaired, or prepared for another person or agent.

## Required outcome

Produce a process package that a fresh operator can run without relying on chat history or the original author's memory.

## Procedure

1. Separate deterministic mechanics from consequential human judgments.
2. Create `processes/<process-id>/process.json` using the repository schema.
3. Write a human guide covering purpose, prerequisites, inputs, outputs, safety boundaries, recovery, and decision points.
4. Write or update the agent skill. State when to use it, what not to do, and which verification is mandatory.
5. Script deterministic work for every supported platform. Prefer documented interfaces and idempotent operations.
6. Add a verifier that inspects the produced result, not merely the command's exit code.
7. Add a small safe example or fixture.
8. Run the package validator.
9. Reproduce the process from a clean folder or clean machine and record the evidence.
10. Present the evidence to the named human approver. Do not infer approval.

## Completion test

Do not call the process reusable unless:

- all manifest paths exist;
- supported platforms and versions are recorded;
- automation and verification both pass;
- recovery from a common failure is documented; and
- the required human decision is explicit and recorded.
