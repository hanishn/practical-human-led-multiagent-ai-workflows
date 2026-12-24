---
title: "The Integration Method"
description: "A repeatable way to adopt existing tools and libraries without turning experiments into hidden dependencies"
status: "draft-under-review"
review_id: "C19"
last_tested: "2026-12-23"
---

# The Integration Method

Suppose you need to extract text from hundreds of PDFs. You could ask an agent to invent a new program, but a maintained public library may already solve most of the problem. Do not ask only whether AI can build this. Ask what to adopt and verify. Decide what you will own afterward.

This chapter gives you one reusable path: **discover, evaluate, install, connect, test, automate, document, and recover**. It works for public libraries and command-line programs. It also works for web services and ordinary non-agent model workflows.

## Start with a specific need {#c19-01}

Write down the input, desired output, privacy boundary, supported computers, and evidence of success. For the PDF example:

- input: public PDF files in one named folder;
- output: one text file per PDF plus a summary report;
- platforms: Windows 11 first, with Mac and Windows Subsystem for Linux (WSL) notes;
- private-data rule: no private PDFs may leave the computer; and
- success evidence: expected files exist, page counts match, and three samples pass human comparison.

This brief prevents an attractive library from redefining the problem.

## Look for existing solutions before rebuilding {#c19-02}

Search official package indexes, the software maker's documentation, and public GitHub repositories. Record several candidates rather than stopping at the first popular result. An ordinary chat assistant can help generate search terms or summarize documentation. It does not need permission to edit files or act as an agent.

For each candidate, save the official source, license, release date, and supported platforms. Add the required software and a small usage example. GitHub's dependency graph can show versions, licenses, and known vulnerabilities for supported package ecosystems.[^github-dependency-graph]

## Understand what you would be adopting {#c19-03}

Use the same questions for every candidate:

| Question | Evidence to inspect |
|---|---|
| May we use and redistribute it? | License file and dependency licenses |
| Is it maintained? | Releases, recent commits, open issues, and maintainer statements |
| Does it fit our computers? | Supported platforms, runtime, memory, and hardware notes |
| What can it access? | File, network, credential, and execution permissions |
| Can we replace it? | Standard input/output formats and documented interfaces |
| Can we reproduce it? | Versioned releases, lock files, checksums, and installation instructions |

Popularity is evidence of use, not proof of fitness or safety. A repository with many stars can still have an unsuitable license or an abandoned dependency.

## Try it in an isolated experiment {#c19-04}

Do not install an untested candidate into the dependable workflow first. Create a disposable folder or environment. Pin the version, save the exact command, and keep the first test input public and harmless.

!!! warning "Pause before running copied commands"

    Read installation commands before running them. Stop if a command requests administrator access or disables security controls. Also stop for an unexplained download or a write outside the experiment folder.

### On Windows 11

Use PowerShell and write the exact working folder above each command. Prefer a project-local virtual environment or the tool's official installer. Record whether the tool changed the system `PATH` or installed a background service.

### On a Mac with Bash

Use the vendor's documented macOS method. Record whether the Mac is Apple silicon or Intel, because packages may differ. Keep Bash commands separate from PowerShell commands.

### On Windows with WSL

Treat WSL as a Linux environment with its own packages and paths. Record whether files live inside WSL or under `/mnt/c`. A tool installed in Windows is not automatically installed in WSL.

## Use the smallest stable connection {#c19-05}

Prefer documented inputs and outputs. These may be a command or a well-defined file format. They may also be an application programming interface (API) or plug-in interface. Keep the adapter small. It should translate your project's request into the tool's interface and return inspectable results.

An agent may decide when to call the adapter. A script should perform repeatable actions such as file enumeration, conversion, and report creation. A normal model call can handle a limited judgment such as classifying extracted pages. These parts can coexist without turning every step into an autonomous agent task.

## Find out how it fails {#c19-06}

The PDF candidate succeeds on one clean document, then fails on a scanned file. It exits without an error but produces an empty text file. A file-exists check would report success.

The improved test records:

- the tool and version;
- source filename and page count;
- output byte count;
- whether optical character recognition was required;
- warnings and errors; and
- a human comparison for selected pages.

The test shows that ordinary PDFs work while scanned PDFs need a separate optical character recognition step. You could therefore adopt the library for PDFs containing embedded text and document scanned files as a known limitation.

## Make the integration repeatable and recoverable {#c19-07}

Once the experiment passes, package it as a small process:

1. a guide explaining purpose, inputs, outputs, and risks;
2. a skill telling an agent when and how to use it;
3. a script for repeatable mechanics;
4. a verifier that checks the result;
5. a safe example;
6. version and platform metadata; and
7. recovery instructions.

Record how to resume after interruption. Preserve original inputs, write outputs to a new location, and make reruns either idempotent or explicit about replacement. An **idempotent** step can run again without creating duplicate or contradictory results.

## Separate the reusable toolkit {#c19-08}

If the integration becomes generally useful, place it in an independent toolkit repository. Include its scripts, skills, examples, and documentation. Keep private data, purchased assets, credentials, and organization-specific settings outside it. Link the toolkit from the handbook instead of copying an implementation that will drift.

**Figure 19.1: The integration lifecycle**

```mermaid
flowchart TD
    NEED[Bounded need] --> DISCOVER[Discover candidates]
    DISCOVER --> EVALUATE[Evaluate license, maintenance, fit, and access]
    EVALUATE --> EXPERIMENT[Install in an isolated experiment]
    EXPERIMENT --> CONNECT[Connect through a documented interface]
    CONNECT --> TEST[Test success and failure paths]
    TEST -->|fails| DISCOVER
    TEST -->|passes| PACKAGE[Automate and document]
    PACKAGE --> RECOVER[Verify recovery and clean reproduction]
    RECOVER --> RELEASE[Human approves dependable use]
```

> **Text equivalent:** Begin with a specific need. Discover and evaluate possible solutions, then install one in an isolated experiment. Connect through a documented interface and test success and failure. A failed option returns to discovery. Automate and document an option that passes. Test its recovery steps before asking the project owner to approve it.

## Give feedback on this chapter

Name the section or figure that was confusing. Could you identify the software being adopted, its version, and its license? Tell us whether its access, failure behavior, and replacement plan were also clear. The section labels `C19-01` through `C19-08` remain available in the page links if you want to point to an exact location.

[^github-dependency-graph]: [GitHub Docs: Dependency graph](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-graph), accessed December 23, 2026.
