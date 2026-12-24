---
title: "Choose the Right Kind of AI Help"
description: "A durable decision guide for conversations, agents, teams, and local models"
status: "draft"
last_tested: "2026-12-23"
---

# Choose the Right Kind of AI Help

Use the least complicated form of AI that can produce the evidence you need. A longer tool list is not a better workflow.

## Start with the action, not the brand {#c03-action}

Imagine that you want clearer captions for twelve family photographs.

A normal model conversation may be enough if you can paste the captions, review the suggestions, and update the album yourself. An agent becomes useful when it must inspect files and preserve a format. It can also run checks and show exactly what changed.

Several agents may help when the work divides cleanly. One might research dates while another checks names. They add noise when both edit the same captions without separate ownership.

```mermaid
flowchart TD
    START[What must happen?]
    TALK{Is advice or draft text enough?}
    TOOLS{Must software or files be used?}
    SPLIT{Can independent work packages be defined?}
    START --> TALK
    TALK -->|yes| CHAT[Use a normal model conversation]
    TALK -->|no| TOOLS
    TOOLS -->|yes| SPLIT
    TOOLS -->|no| MANUAL[Use ordinary software or a script]
    SPLIT -->|no| ONE[Give one agent a defined task]
    SPLIT -->|yes| TEAM[Use a coordinator and specialists]
```

> **Text equivalent:** Begin by asking whether advice or draft text is sufficient. If so, use a normal model conversation. If the work does not require AI, use ordinary software or a script. Use one agent with a clearly defined task when files or software must be operated. Use a coordinated team only when the assignments can be completed independently.

## Compare workflow choices {#c03-choices}

| Choice | Good fit | Main risk | Evidence to request |
|---|---|---|---|
| Normal model conversation | Explanation, brainstorming, draft text | Fluent but unsupported claims | Sources, assumptions, and a reviewable draft |
| Local model | Private or repetitive work that fits local hardware | Hardware limits and weaker results on some tasks | Model name, settings, timing, and sample checks |
| One agent | Bounded work across files or tools | Excess permission or hidden changes | Changed files, commands, logs, and test results |
| Several agents | Independent research or implementation packages | Duplicate work and integration conflicts | Ownership map, separate outputs, and integration review |
| Script or application | Stable mechanical transformation | Repeating a mistake exactly | Version, inputs, output report, and regression tests |

## Select a model by constraints {#c03-model-selection}

Provider names and rankings age quickly. Write down the constraints that matter for this job:

- required input and output types;
- quality on work resembling yours;
- tool access;
- time and cost limits;
- privacy and data-location rules;
- context limits;
- local hardware requirements; and
- availability of current evaluations.

A strong model with no access to the required file may be less useful than a smaller model inside the right workflow. A fast model can be appropriate for classification and still be a poor choice for a consequential factual report.

!!! note "Capability claims require dates"

    Record the model name, product, date, and task. “Best model” without those details is not a durable statement.

## Local and cloud are workflow properties {#c03-local-cloud}

A **local model** runs on hardware you control. A **cloud model** runs on a provider's computers. A workflow can contain both.

Running a model through Ollama does not make the whole workflow local if a later script uploads the output. A cloud product may keep some files on your computer while sending selected text to a remote model.

Draw the data path before using private material. Mark each point where data crosses into another program, account, service, or person's control.

## Worked decision: repair twelve links {#c03-example}

You have twelve Markdown files with old links.

1. A script can identify links that do not respond.
2. A model can propose replacements for ambiguous cases.
3. An agent can coordinate the script, research, and file edits.
4. A person must confirm that each replacement points to the intended source.

The plausible failure is a replacement that works but supports a different claim. A successful status code is evidence that the page responded. It is not evidence that the page is relevant.

Recommended choice: use one agent with a deterministic link checker. Add independent research only for unresolved links. Decide separately whether to publish the result.

## Check your choice {#c03-check}

Before starting, complete this sentence:

> I am using ___ because the work requires ___. I will inspect ___ before accepting the result.

If the second blank describes no tool use or repeated steps, begin with a normal conversation.

## Give feedback on this chapter

Name the decision that still feels ambiguous. Include the kind of work, the data involved, and the evidence you would expect.
