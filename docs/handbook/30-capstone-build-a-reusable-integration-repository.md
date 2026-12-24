---
title: "Capstone: Build a Reusable Integration Repository"
description: "Turn one successful integration into a toolkit other people can test and adapt"
status: "draft-under-review"
review_id: "C30"
last_tested: "2026-12-23"
---

# Capstone: Build a Reusable Integration Repository

Your capstone is not a clever demonstration. It is a small public toolkit that another person can understand, test, and adapt without access to your private working files.

Choose one repeated task. Good candidates connect existing software through a script, skill, or documented workflow. Examples include preparing audio for review, generating scenes, checking documents, or packaging a local model workflow.

## Start with a person and a decision {#c30-start}

Write three sentences before you write code:

1. **Reader:** Who will use this, and what do they already know?
2. **Action:** What exact result should they produce?
3. **Decision:** What must a person inspect before accepting that result?

If the action is “make files better,” narrow it. “Create preview images for ten PDFs and flag pages that need manual review” is testable.

## Research before rebuilding {#c30-research}

Look for maintained libraries and command-line tools that already solve parts of the problem. Record each candidate’s license, supported platforms, current release, input and output formats, and known limits.

Do not paste a library into your repository merely because an agent found it. Prefer a documented dependency or a small adapter. Preserve required notices and check whether redistribution is allowed.

## Define the contract {#c30-contract}

Your first specification should fit on one screen:

| Question | Required answer |
|---|---|
| Input | Exact file types, folders, and required fields |
| Output | Exact files and where they are written |
| Permissions | Read, write, network, account, and publication access |
| Failure | What stops, what is preserved, and where evidence appears |
| Success | Checks that can be repeated on a clean computer |
| Human decision | What automation cannot approve |

## Build a small repository {#c30-repository}

Use a structure people can scan:

```text
toolkit-name/
|-- README.md
|-- LICENSE
|-- NOTICE
|-- SECURITY.md
|-- CONTRIBUTING.md
|-- scripts/
|-- skills/
|-- examples/
|-- tests/
`-- docs/
```

The README explains the shortest safe path. Scripts perform repeatable actions. Skills tell an agent when and how to use those scripts. Examples contain only synthetic or cleared material. Tests include a known-good case and a known-bad case.

## Worked example: the preview packager {#c30-example}

**Input:** a folder containing three public sample documents.

**Plausible failure:** the packager creates previews but writes them over the source files.

**Inspectable evidence:** a manifest lists source hashes, output paths, command version, and validation status. A negative test confirms the tool refuses an output folder that contains source files.

**Human decision:** the reviewer compares each preview with its source, confirms that the samples are publishable, and approves only the staged files.

This example matters because it joins the code, evidence, and approval boundary. Removing any one of those pieces makes the toolkit harder to trust.

## Support three terminal environments {#c30-platforms}

Make Windows 11 with PowerShell the primary path. Add two clearly labeled breakouts when the toolkit supports them:

- **On a Mac with Bash:** show path and activation differences.
- **On Windows with Windows Subsystem for Linux (WSL):** explain which side owns the files and which executable is used.

Do not claim support from syntax review alone. Record the operating system, tool versions, command, fixture, and result actually tested.

## Test from a clean location {#c30-test}

Create a fresh temporary folder. Follow the public instructions without private environment variables, unlisted files, or remembered setup. Test the expected failure as well as the happy path.

The review packet should contain:

- the exact commit or file set;
- commands and results;
- known limitations;
- sample provenance and license notes;
- security and privacy boundaries; and
- the protected action that still requires approval.

## Completion checklist {#c30-gate}

The capstone is ready for review when a new user can identify its purpose and run the sample. The user must also find the evidence, recover from the documented failure, and tell what remains unproven.

It is not ready merely because the primary author can run it.

## Give feedback on this chapter

Name the capstone step that still feels too large or vague. Tell us what example or checkpoint would make it easier to begin.
