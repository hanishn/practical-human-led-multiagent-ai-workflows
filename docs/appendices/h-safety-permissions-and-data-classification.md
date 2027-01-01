---
title: "Appendix H: Safety, Permissions, and Data Classification"
description: "A practical reference for deciding what an AI may see and do"
status: "draft"
last_tested: "2026-12-23"
---

# Safety, Permissions, and Data Classification

Use this appendix before giving an AI access to files, websites, accounts, or programmable tools. The central rule is simple: grant the smallest permission needed for the current task.

## Classify the information first

| Class | Examples | Default treatment |
| --- | --- | --- |
| Public | A public GitHub repository, published documentation | May be shared with an approved service |
| Personal | Family notes, unpublished photos, local preferences | Keep local unless the owner approves sharing |
| Private project | Unpublished plans, internal source files, draft research | Use only inside the approved project boundary |
| Secret | Passwords, API keys, recovery codes, private keys | Never place in prompts, logs, screenshots, or repositories |
| Regulated or highly sensitive | Medical, legal, financial, employment, or identity records | Stop and obtain appropriate human guidance |

Classification belongs to the information owner. An agent may flag uncertainty, but it must not quietly decide that private material is safe to upload.

## Match permissions to the task

Prefer a short ladder of authority:

1. Read named files.
2. Write inside a named project folder.
3. Run named local tools.
4. Use a named network service.
5. Change an external system.

Each step adds risk. Reading a public repository does not authorize posting an issue. Drafting a pull request description does not authorize opening the pull request. Possessing a credential does not authorize using it.

Where the tools allow it, enforce those limits in the workspace, account, or command runner. For example, a reviewer can receive a read-only copy without publishing credentials. Check the boundary with a disposable file or a harmless denied operation before using real data. If the product cannot enforce a limit, use a narrower environment that can.

## Actions that require your decision

Pause before a public or costly action. Do the same for actions that are destructive, difficult to reverse, or able to affect another person. Common examples include:

- publishing or sending a message;
- deleting or overwriting material;
- installing software with broad system access;
- spending money or starting a paid service;
- changing account permissions or security settings;
- merging code into a protected branch;
- uploading nonpublic data to a cloud model.

The approval request should name the exact action and target. “May I publish this release to `owner/project`?” is useful. “Can I continue?” is not.

## If a secret is exposed

Treat the secret as compromised even if the repository or chat was private.

1. Revoke or rotate the secret at its source.
2. Remove it from current files and logs.
3. Check repository history and shared artifacts.
4. Record what was exposed, where, and for how long.
5. Ask the service owner whether further action is required.

Deleting one visible line is not enough when Git history or a cloud service may retain a copy.

## A reusable permission record

```yaml
task: "Build the handbook website"
allowed_reads:
  - "docs/**"
allowed_writes:
  - "site/**"
allowed_tools:
  - "the documented build command"
network_access: "none"
external_changes: "none"
human_approval_required_for:
  - "publishing"
  - "deleting source material"
```

Keep this record with the work package. A reviewer can then compare what happened with what was authorized.

## Before sharing a public repository

- Search for passwords, tokens, personal paths, private names, and copied private documents.
- Confirm that examples use public or invented data.
- Check images for private tabs, notifications, and account details.
- Verify that the license matches what you intend others to reuse.
- Build from a fresh copy so missing local-only files are discovered.
- Require a human yes or no before the first publication.
