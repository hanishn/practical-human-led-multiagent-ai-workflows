---
title: "Present Information People Can Understand and Review"
description: "Design text, visuals, and feedback records around a decision a person must make"
status: "draft-under-review"
review_id: "C25"
last_tested: "2026-12-23"
---

# Present Information People Can Understand and Review

Three agents can send you three reports about one change. You still need to know what changed and whether you can accept it. Have the lead agent put the result, the evidence, and any open decision in one place. A person reviewing the work should be able to start there.

## Begin with the decision a person must make {#c25-01}

Identify the audience, what they already know, the decision they must make, and the time available. Put these items near the top:

- result or recommendation;
- exact target and version;
- important evidence;
- risks and unresolved questions; and
- requested decision.

Label the request before presenting it:

- **For awareness:** no response is required.
- **Please review:** comments are requested, but work does not require authorization.
- **Decision required:** the work needs a choice between stated options.
- **Approval required:** the work needs permission for an exact action.

Ask one consequential question at a time and include a recommendation with reasons.

## Separate facts, judgments, and requests {#c25-02}

Readers should be able to distinguish facts, evidence, inferences, recommendations, uncertainty, and open questions. Use headings or repeated fields instead of relying on tone.

Reveal detail progressively. Start with the decision summary, follow with evidence, and place specialist depth behind links or appendices. Do not require hidden chat history to understand a report.

## Choose the simplest useful format {#c25-03}

| Need | Representation |
|---|---|
| Explain meaning, nuance, or an argument | Prose |
| Show short independent items | List |
| Compare repeated fields exactly | Table |
| Show a trend, distribution, or outlier | Chart |
| Show relationships, flow, ownership, or state | Diagram |
| Show handoffs or changing state | Timeline |
| Prove visible interface state | Screenshot |
| Filter, annotate, or explore scenarios | Interactive view |

Do not create a chart when three numbers in a sentence are easier to compare. Do not use a screenshot where readers need copyable commands.

## Make the text readable on its own {#c25-04}

Use a stable voice and define technical terms at first use. Prefer descriptive headings, short paragraphs, meaningful links, and informative captions. State prerequisites, expected results, failure signs, recovery steps, and stopping points.

Remove transient team slang and unexplained abbreviations. Replace vague pronouns and references such as “as discussed above” when the target is unclear. A glossary supports the text; it does not excuse an unexplained first use.

## Make charts easy to interpret and verify {#c25-05}

Every chart should answer a stated question. Include a title, labeled axes, units, source, relevant date, and legend when needed. Show missing data, sample size, uncertainty, and important exclusions.

Use honest scales and baselines. Color must not be the only carrier of meaning. When exact values affect the decision, provide a table as well as the chart.

A chart claims that a new workflow is “five times faster.” Its vertical axis starts at 48 minutes, exaggerating the visible difference between 50 and 58 minutes. The sample contains only two runs, and setup time is excluded. A reviewer rejects the chart. The revision uses a zero baseline and states the sample size. It includes setup time and reports the raw values.

## Make diagrams explainable and traceable {#c25-06}

Give every diagram one level of detail, label relationships, and keep it synchronized with the real system. Provide a complete text equivalent for accessibility and for readers using printed or no-JavaScript versions.

**Figure 25.1: Feedback returns to the work**

```mermaid
flowchart TD
    TARGET[Frozen review target with version] --> REVIEW[Human reviews text, visuals, and evidence]
    REVIEW --> ITEMS[Feedback items with stable IDs]
    ITEMS --> TRIAGE[Accept, reject, defer, or question]
    TRIAGE --> WORK[Traceable changes]
    WORK --> CHECK[Checks and changed-item summary]
    CHECK --> REREVIEW[Human re-reviews affected items]
    REREVIEW -->|approved| CLOSE[Decision recorded]
```

> **Text equivalent:** A versioned target receives human review. Feedback becomes identified items that are accepted, rejected, deferred, or questioned. Accepted work produces traceable changes and checks. The reviewer sees affected items again and records the final decision.

## Support both readable pages and structured tools {#c25-07}

Use stable identifiers, consistent headings, repeated field names, and explicit allowed values. Keep filenames, paths, commands, expected output, and evidence visually distinct from prose.

When feedback must return to an automated workflow, pair the narrative with structured JSON or CSV. Define required fields and the meaning of blank, unknown, and not-reviewed values. Validate links, tables, code blocks, diagrams, and structured sidecar files.

## Make feedback easy to give and preserve {#c25-08}

A review item should capture:

```yaml
item_id: C25-F03
target_id: Figure-25.1
decision: revise # approve | reject | revise | question | not-reviewed
category: visual # correctness | clarity | evidence | accessibility | preference
severity: major # blocking | major | minor | nit
comment: "The diagram does not show what happens to rejected feedback."
reviewer: "reviewer name"
reviewed_on: YYYY-MM-DD
```

Allow comments on text, screenshots, diagrams, and test steps where practical. Preserve partial reviews without describing them as complete approval. Provide explicit save, resume, reset, undo, and export behavior in a review tool.

The reviewer writes the comment and the tool saves or exports it. The lead agent reads the export and routes each requested change to the working agent. The reviewer checks the revised item. Approval is a separate decision made by the person with that authority.

For a browser checklist, let the reviewer attach a comment to a specific step or image. If you use a right-click menu, offer a visible control and a keyboard route for the same action. Give the reviewer a place to see all comments and a way to copy or export them as JSON. Confirm what reset clears so a reviewer can save their work first.

Make the review console a visible summary of saved feedback. Show which build it applies to, how many checks remain unreviewed, and the last save or export status. Test the workflow by adding a comment, copying and exporting it, and reopening the saved review. Use a disposable review to check that reset clears only the selected review.

An export can be as small as this:

```json
{
  "target": "handbook-offline-demo",
  "items": [
    {"id": "NAV-01", "status": "pass", "comment": "The map opened."},
    {"id": "NAV-02", "status": "not-reviewed", "comment": ""}
  ]
}
```

## Connect feedback to the resulting change {#c25-09}

Link each accepted change to the feedback item that motivated it. Record why feedback was rejected or deferred. Treat feedback as outdated when the version under review changes. If the change is substantial, begin a new review.

Re-present only changed and affected items when possible. Do not force the reviewer to reread an entire package to verify one correction.

## Check whether the presentation works for its audience {#c25-10}

Run distinct checks for technical correctness, beginner language, accessibility, visual integrity, machine parsability, and evidence. Test realistic screen widths, keyboard navigation, focus order, tooltip alternatives, contrast, printing, and behavior without JavaScript.

Repeated reader confusion is a design defect, not proof that the reader failed. Strengthen the explanation, representation, or feedback mechanism.

## Give feedback on this chapter

Name the three passages that were hardest to understand. Could you quickly find the result, the risks, and the supporting material? Tell us whether the uncertainty and the decision being asked of you were also clear.
