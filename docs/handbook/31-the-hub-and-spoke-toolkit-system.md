---
title: "The Hub-and-Spoke Toolkit System"
description: "Keep the handbook approachable while specialized toolkits evolve independently"
status: "draft-under-review"
review_id: "C31"
last_tested: "2026-12-23"
---

# The Hub-and-Spoke Toolkit System

One repository should not try to contain every audio, graphics, document, game, and local-model workflow. The handbook is the **hub**. Specialized repositories are **spokes** that can change on their own schedules.

This structure keeps the first learning path stable without freezing useful experiments.

You will decide what belongs in the shared handbook and what should remain in a focused toolkit of its own.

## What belongs in the hub {#c31-hub}

The hub teaches durable practices:

- how to define a task and permission boundary;
- how to work with files, Git, and GitHub;
- how to integrate existing tools;
- how to save review material and ask the project owner for approval; and
- how to package a repeatable process.

The hub may summarize a toolkit and link to it. It should not copy fast-changing installation commands or large implementation guides from that toolkit.

## What belongs in a spoke {#c31-spoke}

A spoke owns its scripts, skills, examples, tests, detailed setup, dependency versions, and recovery procedures. A scene generator can release without forcing a handbook release. An audio toolkit can pin a new library without changing unrelated document guidance.

**Figure 31-1. Handbook hub and independent toolkits**

```mermaid
flowchart TB
    H[Practical Human-Led Multiagent AI Workflows handbook]
    BUILD["Creation toolkits<br/>Scene generation<br/>PDF work<br/>Audio and Audacity"]
    WORK["AI workflow toolkits<br/>ComfyUI<br/>Local models<br/>Future toolkit"]
    H --> BUILD
    H --> WORK
```

Text equivalent: the handbook links to six independent toolkit categories. The toolkits do not depend on one another and can evolve separately.

## Give every spoke a small public card {#c31-card}

The person who maintains a toolkit supplies its versions, platforms, and limits. The handbook maintainer checks that information and updates the toolkit's entry. Readers use the entry to decide whether the toolkit fits their needs:

| Field | What to record |
|---|---|
| Purpose | One concrete result the toolkit produces |
| Audience | Required computer knowledge |
| Difficulty | Beginner, intermediate, or advanced, with a reason |
| Platforms | Tested operating systems and shells |
| Tested version | Toolkit release or commit and test date |
| Status | Experimental, supported, paused, or archived |
| Data boundary | What stays local and what may leave the computer |
| Risks | Costs, destructive actions, rights, or privacy concerns |
| Link | Canonical repository and shortest safe starting page |

Avoid labels such as “easy” without stating prerequisites. Avoid “works on Mac” when only the command syntax was translated.

## Worked example: a spoke changes independently {#c31-example}

Suppose the PDF toolkit adds a new Word exporter.

**Input:** a tagged PDF toolkit release with updated tests and limits.

**Plausible failure:** the handbook copies the exporter commands. Six weeks later, the toolkit changes an option, but the handbook still teaches the old command.

**Inspectable evidence:** the spoke’s release notes and tested setup remain authoritative. The hub card records only the current supported release and links to its guide.

The handbook maintainer decides whether the new exporter changes what the handbook teaches. If the underlying advice still applies, the maintainer only updates the toolkit's entry.

## Prevent hidden coupling {#c31-coupling}

A spoke should not require an unpublished folder from the hub. The hub should not build by cloning every spoke. Cross-toolkit examples should name exact released versions and explain what data crosses the boundary.

When one spoke reuses another, record the dependency directly. Karaokeizer, for example, documents its SSLI integration and preserves the required license notice rather than pretending the borrowed component appeared from nowhere.[^karaoke-ssli]

## Review the ecosystem periodically {#c31-review}

On a periodic review, check for broken links, archived spokes, unsupported versions, and repeated reader confusion. Update a card when evidence changes. Do not promise a release schedule that the maintainers cannot sustain.

## Give feedback on this chapter

Name the example or boundary that was unclear. Tell us whether you could decide what belongs in the handbook and what belongs in a separate toolkit.

[^karaoke-ssli]: [Karaokeizer SSLI integration guide](https://github.com/hanishn/karaokeizer/blob/main/docs/ssli-integration.md), accessed December 23, 2026.
