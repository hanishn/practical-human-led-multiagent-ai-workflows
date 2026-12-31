---
title: "Why Sessions Forget"
description: "Context limits, interruptions, compression, and durable project state"
status: "draft"
last_tested: "2026-12-23"
---

# Why Sessions Forget

You can reopen a conversation and still lose track of which file the AI edited or which decision you approved. Keep those details with the project so you can check them the next time you sit down.

## A session has several failure points {#c09-failures}

A session can end because of a closed window, power loss, or service outage. Safety interruptions and expired logins can also stop it. A product update or accidental restart may end it without warning. The model may lose useful detail while the window remains open.

**Context** is the information available for the current model run. It can include recent messages, selected files, tool results, and product instructions. It is not the same as project memory.

## Context has limits {#c09-limits}

Products use a limited context window. When the conversation grows, the product may omit or summarize old material. It may select only parts of files.

**Context compression** means replacing detailed earlier material with a shorter representation. Compression can preserve the main direction while losing exceptions, exact filenames, rejected alternatives, or evidence.

Signs of degraded context include:

- asking for a decision that was already recorded;
- using an old filename or plan;
- contradicting a recent boundary;
- confusing proposed work with completed work; and
- describing evidence that is no longer attached to the current target.

These signs call for validation, not blame. Compare the session against durable project files.

## Recency can distort priorities {#c09-recency}

Recent messages are easier to emphasize than older requirements. A late request to adjust a caption can accidentally displace the earlier rule not to change factual measurements.

Keep critical boundaries in a short authoritative file. Refer to that file by name instead of trusting the model to reconstruct it from chat history.

## Chat history is useful context, not the final authority {#c09-chat}

Chat history can explain how a decision developed. It is difficult to validate automatically and may be unavailable to another tool or person.

Store current project state in versioned Markdown files. Keep detailed transcripts only when their content is permitted and useful. Do not make a future session reread thousands of messages to learn the next action.

```mermaid
flowchart TD
    CHAT[Conversation and tool activity]
    CHECKPOINT[Checkpoint extracts decisions and evidence]
    FILES[Versioned project files]
    NEW[Fresh session validates and loads them]
    CHAT --> CHECKPOINT --> FILES --> NEW
```

> **Text equivalent:** Work happens in a conversation. A checkpoint extracts current decisions and evidence into versioned project files. A fresh session validates and loads those files instead of depending on the old chat.

## Test whether context was loaded {#c09-loaded}

Do not ask, “Did you read the instructions?” Ask for facts that can be checked:

> State the current goal, prohibited actions, last verified result, and next action. Cite the project files that establish each item.

A confident answer without filenames is weak evidence. A correct citation can still be stale, so compare the file's date and status.

## Worked failure: the missing exception {#c09-example}

A session summary says to publish the finished report. The earlier project brief says the project owner must approve publication separately.

The summary preserved the goal but dropped the exception. A fresh session that trusts only the summary could publish without authority.

The fix is not a longer summary. Put the publication rule in the authoritative start file and validate it during startup. You still retain the publication decision.

## Give feedback on this chapter

Describe what the session forgot, where the correct fact existed, and how the error became visible. Remove private conversation content.
