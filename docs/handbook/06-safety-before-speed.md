---
title: "Safety Before Speed"
description: "Data boundaries, permissions, credentials, and reversible work"
status: "draft"
last_tested: "2026-12-23"
---

# Safety Before Speed

Safe work is not work without risk. It is work where the important risks are visible, limited, and recoverable.

You will learn where private data, credentials, money, and irreversible actions require an explicit pause.

## Classify before sharing {#c06-classify}

Use a simple classification before giving material to any model, agent, service, or public repository.

| Class | Examples | Default action |
|---|---|---|
| Public | Published website, public repository, released manual | May be shared, subject to license and accuracy checks |
| Private | Family notes, unfinished work, internal plans | Keep inside approved people, devices, and services |
| Sensitive | Health, financial, legal, identity, or private media | Require an explicit data path and approval |
| Secret | Password, access token, private key, recovery code | Never place in prompts, project files, or logs |
| Licensed | Purchased media, fonts, models, or restricted datasets | Follow the license; do not assume a private copy may be published |

One file can contain several classes. A public script may point to a private input folder and use a secret credential.

## Draw the data boundary {#c06-boundary}

```mermaid
flowchart TD
    PRIVATE[Private input on your computer]
    LOCAL[Local script or model]
    CLOUD[External model or service]
    REPO[Git repository]
    PUBLIC[Public GitHub repository]
    PRIVATE --> LOCAL
    LOCAL -->|explicit upload?| CLOUD
    LOCAL -->|selected output| REPO
    REPO -->|separate approval| PUBLIC
```

> **Text equivalent:** Private input begins on the user's computer. A local script or model may process it. Upload to an external service is a separate boundary. Selected output may enter a local Git repository. Publishing that repository to GitHub requires another approval.

Label each arrow with the data that crosses it. “The agent has access” is too vague.

## Grant the smallest useful permission {#c06-permissions}

Permissions should name both the capability and the boundary.

Weak permission:

> Use whatever you need.

Bounded permission:

> Read Markdown files under `docs/`. Write proposed changes only under `draft/`. Do not use the network, install software, commit, push, or contact anyone.

Expand permission only after a visible need. Repeated permission prompts may indicate that the work package is badly designed. They are not a reason to approve everything.

## Recognize consequential commands {#c06-consequential}

Pause before a command or tool can:

- delete, overwrite, move, or encrypt material;
- install software or change system settings;
- upload or publish files;
- spend money or consume a paid service;
- contact another person;
- change account permissions; or
- operate on a broad path rather than one project.

Ask for the exact target, expected effect, recovery method, and evidence of success.

## Keep secrets out of Git {#c06-secrets}

A `.gitignore` file helps prevent selected paths from being added. It does not erase a secret already committed.

```gitignore
private-input/
output/
.env
*.key
```

Use the credential storage recommended by the service or agent product. If a secret appears in a commit or public location, treat it as exposed. Revoke or rotate it before cleaning history.[^github-secrets]

## Prefer reversible steps {#c06-reversible}

| Safer first step | Riskier alternative |
|---|---|
| Copy an original to a dated backup | Edit the only copy |
| Write generated files to `output/` | Overwrite source files |
| Create a local Git commit | Push immediately |
| Preview a command's target list | Use a broad wildcard |
| Test in a practice repository | Test in a family archive |

Reversibility is not permission. A reversible action can still expose private data or waste money.

## Worked failure: the helpful upload {#c06-example}

An agent cannot read text from a scanned family document. It proposes uploading the PDF to a cloud optical-character-recognition service.

The proposal may be technically reasonable. It changes the data boundary.

Before approving, identify:

1. the exact file;
2. the service and account;
3. the service's retention and training settings;
4. whether a local alternative is adequate; and
5. the output that will be retained.

Use the documented data path and the service settings to decide whether the benefit justifies disclosing the file. If you are unsure, stop before uploading it.

[^github-secrets]: GitHub Docs, [Removing sensitive data from a repository](https://docs.github.com/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).

## Give feedback on this chapter

Describe the boundary or permission that was unclear. Replace real private data and credentials with obvious placeholders.
