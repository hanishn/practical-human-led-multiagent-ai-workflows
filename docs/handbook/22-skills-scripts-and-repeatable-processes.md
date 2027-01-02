---
title: "Skills, Scripts, and Repeatable Processes"
description: "Turn a successful one-off run into a package another person can verify and repeat"
status: "draft-under-review"
review_id: "C22"
last_tested: "2026-12-23"
---

# Skills, Scripts, and Repeatable Processes

You got a report out of an AI session. A week later, someone else tries to make the same report and discovers that the template lived in your personal folder. This chapter shows what to save so they can run the job and check the output. It also shows how to tell them when a decision needs your input.

## Give each part of the process one job {#c22-01}

- A **skill** tells an agent when and how to perform a kind of work.
- A **script** executes specified steps.
- A **guide** explains the purpose, setup, inputs, outputs, risks, and recovery path to a person.
- A **verifier** inspects the result and reports evidence.
- A **manifest** is a structured inventory of the required parts and tested conditions.

Do not bury executable behavior in prose or ask a model to improvise mechanics that a script can perform reliably.

## Decide what a reusable package must contain {#c22-02}

A reusable process is not complete until it has:

1. a human-readable guide;
2. an agent skill;
3. Windows automation and a Bash path where applicable;
4. an objective verifier;
5. a safe sample input you can use to test the process;
6. platform, version, owner, status, and last-tested metadata;
7. a clean-folder reproduction test; and
8. named decisions that require the project owner's approval.

The maintainer writes the guide for the person running the process and the skill for the agent. The script reads the inputs and writes the output. The verifier reads that output and writes its findings for a reviewer. The maintainer keeps the manifest current so the package checker can find each part. The project owner decides whether the package is ready to share.

## Separate judgment from repeatable mechanics {#c22-03}

Use models for interpretation, comparison, drafting, and classification when those tasks need judgment. Use scripts for repeatable copying, conversion, compilation, validation, packaging, and report generation.

Some scripts call models and therefore remain variable. Label those steps honestly. Save the model identity, inputs, settings, output, and evaluation evidence.

For a Rust build, save the command and toolchain that produced the executable. An agent can study why a multithreaded job slows down. A benchmark script should repeat the same workload so you can compare changes. For audio synthesis, an agent can propose a change while a render script produces the clips and the reviewer listens to them.

## Check that the instructions were actually loaded {#c22-04}

Placing a skill file in a repository does not prove that an agent read it. The workflow should identify required skills in project instructions and verify important requirements in outputs.

For example, a document-review skill requires stable finding IDs and three independent review lenses. The review packet should contain those fields. A validator can reject a packet that omits them.

If the instructions require a known script, have the agent save the command it ran and the result for the exact input. If it improvised a replacement, treat that run as an experiment. Ask it to run the documented process and compare the results before accepting the change.

## Repeat the process in a clean folder {#c22-05}

The original author runs a report builder successfully. A family member clones the repository and receives “template not found.” The script silently depended on a file outside the repository.

The clean-folder test captures:

- fresh project path;
- setup command;
- tool versions;
- missing-file error;
- process manifest; and
- expected and actual file lists.

The package is not ready to share. The author moves the public template into the repository, updates the manifest, and repeats the test from another new folder. Only that clean run can show that the package works on its own.

Say which kind of build you tested. An **incremental build** reuses work saved by an earlier run. A **clean build** starts without earlier generated output or build state. If you say “rebuild,” specify which one you mean. For a review, record which source version produced the output and keep the relevant log with it.

## Turn repeated mistakes into automatic checks {#c22-06}

Escalate a failure in stages:

1. record the lesson;
2. add it to the guide or skill;
3. add a verifier warning;
4. make the check fail when the risk justifies it; and
5. add a regression test.

Advice is appropriate for judgment. Automation is appropriate when the same mechanical failure keeps recurring.

## Explain terminal work instead of hiding it {#c22-07}

Provide skills that identify the current shell, working folder, repository, expected command, and recovery command. Show PowerShell, Mac Bash, and WSL Bash separately. Do not present one mixed code block and expect beginners to infer the shell.

### Windows PowerShell

```powershell
python .\scripts\verify-process-packages.py
```

### On a Mac with Bash

```bash
python3 ./scripts/verify-process-packages.py
```

### On Windows with WSL

Run the Bash command from the repository as seen inside WSL. Record whether Python and dependencies are installed in WSL rather than Windows.

## Make repeated runs safe {#c22-08}

A repeatable process defines what happens when outputs already exist. It may refuse replacement, create a new run folder, or overwrite only with explicit approval. It also defines partial-run cleanup and restart behavior.

**Figure 22.1: From one-off success to reusable process**

```mermaid
flowchart TD
    RUN[Successful one-off run] --> PACKAGE[Guide, skill, script, verifier, example, manifest]
    PACKAGE --> CLEAN[Clean-folder reproduction]
    CLEAN -->|fails| FIX[Record failure and strengthen package]
    FIX --> CLEAN
    CLEAN -->|passes| REVIEW[Human reviews evidence and risks]
    REVIEW -->|approve| RELEASE[Versioned process package]
```

> **Text equivalent:** A successful run is packaged with instructions, automation, verification, an example, and a manifest. A clean-folder reproduction test either reveals a failure that strengthens the package or produces evidence for human review. Only an approved package is released.

## Give feedback on this chapter

Name the section or figure that was confusing. Could you find, run, and check the example without relying on information hidden in a chat? Tell us whether the stopping, recovery, and repeat steps were also clear.
