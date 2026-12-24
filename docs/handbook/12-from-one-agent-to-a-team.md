---
title: "From One Agent to a Team"
description: "Decide when several agents will improve the work and when they will only create more work"
status: "draft-under-review"
review_id: "C12"
last_tested: "2026-12-23"
---

# From One Agent to a Team

One capable agent and one attentive person are enough for many projects. Add another agent only when it can own a separate question, produce inspectable evidence, or provide a genuinely independent review.

This chapter uses one public handbook update as its example. The update needs new prose, command checks, and a beginner review. You will see when those jobs can be separated and when they must stay together.

## Start with the smallest useful team {#c12-01}

Imagine asking one agent to add a Windows setup guide to a public handbook. The request contains three different jobs:

1. draft the guide;
2. test every command on a clean Windows project; and
3. review the rendered page as a first-time reader.

One agent could perform those jobs in sequence. That is often the safest first plan because the work has one owner and one set of files.

A **team of agents** is useful when separate agents can own clearly defined parts of the job. The person operating the workflow still owns the goal, permissions, and final decision.

> **Rule of thumb:** Start with one agent. Add a specialist when the assignment or review contract becomes meaningfully different.

## Four useful team shapes {#c12-02}

### One agent with human review

The agent drafts and checks the work. You inspect the result and decide whether to accept it.

Use this shape for short work, closely connected steps, or changes to the same few files.

### Sequential specialists

One specialist finishes before the next begins. For example, a writer creates a frozen draft. A command tester then checks that exact draft.

Use this shape when the second job depends on the first job's result.

### An independent reviewer

The maker finishes a draft. A reviewer receives that exact saved version and the success criteria, but not the maker's private reasoning.

Use this shape when you need a fresh attempt to find omissions, unsafe assumptions, or confusing language.

### Parallel agents in isolated workspaces

Several agents work at the same time in separate folders or Git worktrees. Each owns different files or a different question.

Use this shape only when the assignments are genuinely independent. Chapter 17 provides the isolation recipe.

| Situation | Recommended shape | Why |
|---|---|---|
| Correct one short guide | One agent and human review | Coordination would cost more than the edit |
| Draft, then test the same commands | Sequential specialists | Testing needs a finished target |
| Challenge a safety claim | Independent reviewer | Separation reduces agreement by imitation |
| Research three unrelated tools | Parallel isolated agents | Each result can be produced independently |

## See the ownership before starting {#c12-03}

**Figure 12.1: Add agents only around separable work**

```mermaid
flowchart TD
    HUMAN[Person sets the goal and boundaries]
    LEAD[Lead defines the work packages]
    WRITE[Writing specialist]
    TEST[Command-testing specialist]
    REVIEW[Independent beginner reviewer]
    PACK[Lead integrates the final packet]
    HUMAN --> LEAD
    LEAD --> WRITE
    WRITE --> TEST
    LEAD --> REVIEW
    TEST --> PACK
    REVIEW --> PACK
    PACK --> HUMAN
    LEAD --> HUMAN
```

> **Text equivalent:** A person gives the goal and boundaries to a lead agent. A writing specialist produces a draft, which a command-testing specialist checks. An independent beginner reviewer examines the frozen result. The lead agent combines the evidence and returns one review packet to the person.

The diagram has one path from the team back to the person. Agents may disagree inside the workflow. The lead must preserve that disagreement instead of inventing a false consensus.

## Choose the kind of help you are adding {#c12-04}

These labels describe different relationships. Product names vary, so check the product's documentation before assuming a capability.

- A **child agent** is started by another agent for a limited assignment.
- A **clone** begins with much of the parent's current conversation or instructions.
- A **fresh-context agent** starts with only the assignment and files it is explicitly given.
- A **persona** is a role and set of review priorities, such as “first-time Windows reader.” It does not create independent evidence by itself.
- An **adversarial reviewer** actively looks for reasons the candidate could fail.
- A **specialist model** is a model selected for a particular kind of work, such as image interpretation. It is not automatically an agent.

Some managed platforms allow a main agent to create subagents with separate context and run independent tasks in parallel.[^openai-multi-agent] Other products use different names or do not support this pattern.

## Shared context is not shared understanding {#c12-05}

**Context** is the information available to an agent for its current run. Two agents can receive the same files and still interpret them differently.

Shared context is useful when an agent continues an existing line of work. It also carries the maker's assumptions into the review.

Independent context gives a reviewer room to form a fresh view. You lose that independence when the reviewer receives the maker's verdict and is asked only to confirm it.

A practical review package contains:

- the exact target;
- the requirements;
- the allowed actions;
- the evidence already produced; and
- the requested review output.

It does not need the maker's entire conversation.

## Parallel means independent enough to finish separately {#c12-06}

A job is **parallelizable** when each assignment can finish without waiting for or rewriting another assignment.

Researching three unrelated libraries can run in parallel. Editing three paragraphs that all depend on one new definition usually cannot.

Before starting parallel work, ask:

1. Does each agent have a distinct output?
2. Can each agent work in different files or a separate workspace?
3. Can the results be checked independently?
4. Is one person or coordinator responsible for integration?

If any answer is no, use sequential work or redesign the packages.

## Worked example: three agents produce one bad chapter {#c12-07}

The handbook owner asks three agents to improve one chapter at the same time.

```text
Agent A: simplify the introduction
Agent B: add Git definitions
Agent C: make the example more realistic
```

All three edit the same file. Agent A removes a paragraph that Agent B uses for its definitions. Agent C changes the example's filename but not the command that refers to it.

The agents report success because their individual edits looked correct.

### Inspectable evidence

The integration check shows:

```text
- two conflicting versions of the introduction
- command refers to setup-old.ps1
- project tree contains setup.ps1
- prose checker passes
- clean-project command test fails
```

The passing prose check does not prove that the command and filename agree.

### Human decision

The owner rejects the combined change. The next attempt uses sequential ownership:

1. Agent A produces a frozen draft.
2. Agent B adds definitions without changing the example.
3. Agent C reviews the whole rendered page without editing it.
4. The lead agent runs the prose and command checks.

The person approves only after seeing the final changed file and both check results.

## Work within product and project limits {#c12-08}

An **agent cap** is the maximum number of agents that a product or project allows at once. A **recruit cap** is a local policy that limits how many temporary workers may be added.

Caps protect time, cost, and attention. They also affect planning. If only three workers can run at once, reserve one slot for coordination or review rather than filling every slot with makers.

Do not treat the cap as a target. More agents can create duplicate research, conflicting edits, and a larger review burden.

## A compact decision guide {#c12-09}

Use one agent when the work is short, tightly connected, or mechanically verifiable. Add a specialist for a distinct skill or clearly defined output. Add an independent reviewer when failure matters. Use parallel agents only with separate ownership and a plan for bringing the results together.

The next chapter shows how a coordinator keeps that plan visible.

## Give feedback on this chapter

Quote the confusing words or name the section. One short comment is enough.

[^openai-multi-agent]: [OpenAI API documentation: Multi-agent](https://developers.openai.com/api/docs/guides/agents-api/multi-agent), accessed December 23, 2026. This is one product-specific implementation, not a universal agent standard.
