---
title: "Delegate Without Losing Control"
description: "Write focused assignments that preserve ownership, supporting material, and decisions reserved for you"
status: "draft-under-review"
review_id: "C14"
last_tested: "2026-12-23"
---

# Delegate Without Losing Control

Delegation should reduce a person's workload without hiding the decisions that matter. A useful assignment defines the task and its boundaries. It also defines the required evidence and stopping point.

This chapter uses a broken-link investigation in the public handbook. You will decide what to keep in the main session and what to give a specialist.

## Keep short mechanical actions in the main session {#c14-01}

A **mechanical action** follows specified steps and produces an easily checked result. Copying an approved file, running a known script, or checking Git status usually belongs in the main session.

The main agent can perform those actions with the permissions you assigned. You decide where a copy may go or whether a command may run when the existing rules leave that open.

Delegating a ten-second action can cost more than doing it. You still have to describe the task and wait for the result. Then you must inspect it and return to the original work.

Keep work in the main session when it is:

- short;
- required for the coordinator's next decision;
- easy to verify immediately; or
- tightly coupled to the file currently being changed.

## Offload work that benefits from separate attention {#c14-02}

Delegation helps when the work is large, specialized, or usefully independent.

Good candidates include:

- researching several official sources;
- reading a large document and extracting specified facts;
- interpreting an image or video;
- testing an unchanged draft in another environment; and
- reviewing a result from an adversarial perspective.

Some agent systems support a manager that calls specialists for specific tasks while keeping ownership of the final response.[^openai-orchestration] The product mechanism matters less than the assignment and its limits.

When a specialist reviews many images or a large collection of files, ask it for a short report with references to the specific items it checked. Keep the source material available for spot checks. The main session can then compare findings without carrying every image or file into its conversation.

## Decide whether delegation will actually help {#c14-03}

**Figure 14.1: Decide before creating another agent**

```mermaid
flowchart TD
    TASK[New piece of work]
    SHORT{Short and easy to verify?}
    SEP{Separate owner and output?}
    MAIN[Keep in the main session]
    PACKAGE[Delegate a focused assignment]
    ASK[Redesign the task or ask]
    TASK --> SHORT
    SHORT -->|yes| MAIN
    SHORT -->|no| SEP
    SEP -->|yes| PACKAGE
    SEP -->|no| ASK
```

> **Text equivalent:** A new piece of work first passes a mechanical-work test. Short, easily verified work stays in the main session. Larger work is delegated only if it has separate ownership and a distinct output. Otherwise, the coordinator redesigns the task or asks the person for direction.

This check prevents delegation from becoming a reflex.

## Package context instead of assuming memory {#c14-04}

A delegated agent may not share the coordinator's conversation. Even a clone can lose details after a restart or context reduction.

A complete work package includes:

```markdown
# Assignment

Question: Which links in docs/setup/windows.md are broken or outdated?
Target: commit c31a880
Audience: PC-savvy reader who is new to Git
May read: target file and official pages linked from it
May write: reports/windows-link-review.md
Must not: edit the chapter, sign in, or submit forms
Output: one row per link with status, evidence, and recommended action
Evidence: URL, access time, page title, and relevant official statement
Stop when: a link requires credentials or the intended replacement is ambiguous
```

The lead agent writes this assignment. The research agent reads it and writes the link report. The lead uses the report to decide what change to propose or which question to bring to you.

## Define ownership and completion separately {#c14-05}

**Ownership** identifies who may change a target. **Completion** identifies what must be true before the assignment is finished.

For the link review:

- the writer owns `docs/setup/windows.md`;
- the reviewer owns only the report;
- a row is complete only when it contains inspectable evidence; and
- the coordinator decides whether to propose a change.

“Investigate the links” is not a completion rule. “Return one evidence row for each of 12 links” is.

## Give permissions that match the assignment {#c14-06}

The link reviewer needs web access and read access to one file. It does not need permission to edit the handbook, push to GitHub, or open private browser sessions.

Write down:

- files and services it may read;
- files it may create or edit;
- commands it may run;
- external actions it may take; and
- actions that require a new decision from you.

If the assignment expands, revise the package. Do not silently inherit every permission held by the coordinator.

## Ask one consequential question at a time {#c14-07}

A **consequential question** is one whose answer materially changes scope, risk, cost, or the public result.

Do not present a busy person with six unresolved design choices. Ask the first blocking question with enough context to answer it.

> The official page has moved, but the replacement changes the recommended setup. I recommend keeping the current wording and marking the link for revision until the setup can be retested. Should the team follow that safer path, or update the guidance now and schedule a new command test?

This question states the conflict, gives a recommendation, and explains the consequence. After the answer, record it in the work package or decision log.

If several agents investigated the choice, have the coordinator bring you one recommendation and the strongest reason to choose differently. Ask for the evidence behind any material disagreement. You can make the decision without having to compare several full reports.

## Avoid duplicate work and review theater {#c14-08}

**Duplicate work** occurs when two agents unknowingly perform the same assignment. It can be useful only when independent attempts are deliberate and the comparison method is defined.

**Review theater** occurs when a reviewer appears independent but merely repeats the maker's claims. Common signs include:

- the reviewer sees the maker's verdict before inspecting the target;
- the reviewer has no required evidence format;
- the target changes during review; or
- findings are accepted without checking the cited location.

Assign one owner per output. If two reviewers use the same lens, say why and explain how their results will be compared.

## Worked example: the research agent changes the chapter {#c14-09}

The coordinator says, “Fix the broken Windows links.” The research agent finds one missing page and edits the chapter directly. It also replaces a PowerShell command with a newer command from a forum.

The link now works, but the command has not been tested. The agent's broad verb, “fix,” hid two different jobs: research and implementation.

### Inspectable evidence

```text
Expected output: reports/windows-link-review.md
Files actually changed:
  docs/setup/windows.md
Sources:
  1 official page
  1 community forum
Command test: not run
```

### Human decision

The owner rejects the edit and keeps the research report. The next package says “identify and recommend” rather than “fix.” It restricts sources to official documentation and prohibits chapter edits.

The writer later proposes the replacement. A tester runs the command in a clean project. The person approves the exact changed line after reviewing both reports.

## Mark a blocked decision clearly {#c14-10}

When an agent cannot continue within the assignment, have it write down the blocker for the lead agent. The lead checks the evidence and brings you a short decision request:

```text
DECISION NEEDED
Question: Replace the setup method or keep the current method temporarily?
Why now: the official replacement changes a tested command
Recommendation: keep current wording and mark the link for follow-up
If accepted: no command retest is needed today
If rejected: freeze the new wording and run the Windows test package
Work preserved at: reports/windows-link-review.md
```

This format reduces mental load and preserves progress. It also prevents the coordinator from treating silence as approval.

## Give feedback on this chapter

Name the assignment field or example that needs work.

[^openai-orchestration]: [OpenAI Agents SDK documentation: Orchestration and handoffs](https://developers.openai.com/api/docs/guides/agents/orchestration), accessed December 23, 2026. The page distinguishes manager-style specialist calls from ownership handoffs.
