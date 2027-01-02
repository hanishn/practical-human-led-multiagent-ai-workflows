---
title: "Capstone: Build a Reusable Integration Repository"
description: "Turn one successful integration into a toolkit other people can test and adapt"
status: "draft-under-review"
review_id: "C30"
last_tested: "2026-12-23"
---

# Capstone: Build a Reusable Integration Repository

For your capstone, build a small toolkit someone else can try using only the files you've chosen to share. Start with a local copy and a safe example. Decide whether to publish after you know someone can follow the instructions and check the result.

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

Add a short architecture note that traces an input through the tools to the output and lists where files or data cross a boundary. Write one use case for a normal run and one for recovery. Link each promised capability to the check that demonstrates it. Those notes give a reviewer somewhere to look when the script and the stated behavior disagree.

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

The maintainer writes the README for someone trying the toolkit. A working agent reads the skill and uses the scripts on safe example inputs. The tests check a known-good case and a known-bad case. An independent reviewer can use those examples to check the instructions and the result before you decide whether to share the toolkit.

## Worked example: the preview packager {#c30-example}

Start with three public sample documents. The tool should create a preview for each one in a separate folder. Try pointing the output at the source folder during a test with disposable copies. The tool should refuse to write there.

Save a list that pairs each preview with its source and records the checks performed. You can then compare the previews with the originals and see if any are missing or wrong. Before sharing the toolkit, check that the sample documents are cleared for publication and inspect the exact files you plan to share.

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
