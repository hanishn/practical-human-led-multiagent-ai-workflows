---
title: "Anatomy of a Dependable Session"
description: "From problem definition through evidence, review, and handoff"
status: "draft"
last_tested: "2026-12-23"
---

# Anatomy of a Dependable Session

In the recipe exercise, you could open the file and check the one change you requested. A longer task needs the same clarity. Decide what would make you accept the result, check what the AI actually produced, and leave enough information to pick up where you stopped.

## Define the finish line first {#c08-finish}

Before asking the AI to make changes, write down what you will use to judge the result:

- the result that should exist;
- the boundaries that must hold;
- the evidence that will count as success; and
- the person who may approve the result.

For the recipe project:

> Result: clearer method steps. Boundaries: no changed quantities, temperatures, or times. Evidence: reviewed diff and passing recipe check. Approval: project owner.

## Use a repeatable lifecycle {#c08-lifecycle}

```mermaid
flowchart TD
    DEFINE[Define result, boundaries, and evidence]
    RESEARCH[Research facts and existing tools]
    PLAN[Choose a manageable piece of work]
    MAKE[Implement one package]
    CHECK[Run checks and collect evidence]
    REVIEW[Independent and human review]
    DECIDE{Accept this target?}
    HANDOFF[Commit, document, and hand off]
    DEFINE --> RESEARCH --> PLAN --> MAKE --> CHECK --> REVIEW --> DECIDE
    DECIDE -->|revise| MAKE
    DECIDE -->|yes| HANDOFF
```

> **Text equivalent:** Define the result and research the facts and existing tools. Plan a manageable piece of work, complete it, and check it. A person reviews the exact saved version and chooses whether to accept or revise it. Accepted work is recorded, documented, and handed off.

Research belongs before implementation when the work depends on current facts, licenses, APIs, or public libraries. It is wasteful when the next action is a known mechanical command.

## Plan at the useful level {#c08-plan}

“Build the project” is too broad. A plan with fifty speculative steps is too brittle.

Useful work packages name:

- owned files or outputs;
- allowed tools and permissions;
- required evidence;
- stopping conditions; and
- dependencies on other packages.

Only one package should own a file at a time unless the collaboration method explicitly handles shared editing.

For larger work, group related packages into a short round with a goal you can review together. This is sometimes called a **sprint**. Before starting the next round, decide what to accept and what to carry forward. Record any change to the process that would prevent the same problem next time.

## Separate making from reviewing {#c08-review}

The maker knows what it intended. A reviewer looks at what actually exists.

Freeze the target before independent review. Include:

- the exact files or commit;
- the requirement or work package;
- check commands and results;
- known risks and exclusions; and
- the decision requested from the reviewer.

If the target changes materially, the earlier approval is stale.

## Know when to continue or restart {#c08-restart}

Continue when the goal, current state, and evidence remain clear. Checkpoint when work becomes risky, long-running, or dependent on another person.

Prepare a restart when:

- the session is near a context limit;
- earlier instructions are being forgotten or contradicted;
- the agent repeatedly rediscovers settled decisions;
- the product or model must change; or
- a clean independent view would help.

Do not restart merely to escape an unexplained failure. Record the failure, last successful state, and next diagnostic step first.

## Worked failure: the check belongs to an older version {#c08-example}

An agent reports, “All tests passed.” The report does not name a commit or files. It also omits the command, time, and log.

Ask to see the saved version and the result of its checks. The agent discovers that it ran the check before the latest edit. The exit code was real, but it described the wrong version.

Have the working agent run the check again against the exact saved version and save the result. You can then decide whether the check covers the behavior that matters.

## End with a useful handoff {#c08-handoff}

The outgoing agent writes the handoff. The incoming agent reads it to resume, and you can use it to see which decisions are still open. It should answer:

1. What is the goal?
2. What is true now?
3. What evidence supports that state?
4. What is blocked or risky?
5. What is the next concrete action?

Chapter 10 turns those answers into a standard file set.

## Give feedback on this chapter

Name the lifecycle stage that feels too vague. Include the decision or evidence you would need there.
