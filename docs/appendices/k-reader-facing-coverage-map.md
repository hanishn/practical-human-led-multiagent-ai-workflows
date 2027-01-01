---
title: "Appendix K: Reader-Facing Coverage Map"
description: "Where to find each concept, practice, example, and platform path"
status: "draft"
last_tested: "2026-12-23"
---

# Reader-Facing Coverage Map

Use this map when you know what you need but not which chapter owns it.

## Learn the foundations

| Need | Start here |
| --- | --- |
| Understand models, agents, prompts, tools, and your control over the workflow | Chapter 2 |
| Choose between a conversation, a script, and an agent | Chapter 3 |
| Set up Windows, Mac, or WSL | Chapters 4 and 5 |
| Classify data and limit permissions | Chapter 6 and Appendix H |
| Complete one safe first project | Chapter 7 |

## Preserve and coordinate work

| Need | Start here |
| --- | --- |
| Structure a dependable work session | Chapter 8 |
| Understand why sessions forget | Chapter 9 |
| Know who reads and maintains each continuity file | [Chapter 10](../handbook/10-the-continuity-file-set.md#c10-purpose) and Appendix F |
| Verify startup, checkpoint, restart, and recover from stale records | [Chapter 11](../handbook/11-start-checkpoint-and-end-a-session.md) and Appendix I |
| Have a lead agent review logs and improve startup instructions | [Chapter 11](../handbook/11-start-checkpoint-and-end-a-session.md#c11-metacognition), Chapters 13 and 32 |
| Move from one agent to several | Chapters 12 through 14 |
| Run independent adversarial review | Chapter 15; Appendix G |
| Use Git, worktrees, and pull requests | Chapters 16 through 18; Appendix C |

## Connect tools and build repeatable workflows

| Need | Start here |
| --- | --- |
| Plan an integration | Chapter 19 |
| Connect Ollama, ComfyUI, or other model workflows | Chapter 20 |
| Control Audacity, Blender, GIMP, or Godot | Chapter 21 |
| Package repeatable skills and scripts | Chapter 22 |
| Create tests and evidence | Chapters 23 and 24 |
| Build a manual test checklist and collect comments and structured feedback | Chapters 23 and 25 |

## Learn from public projects

| Case study | Main lesson |
| --- | --- |
| Super Synth Lab Instrument | Combine creative software, repeatable tools, and reviewable outputs |
| GODOTSceneGenerator | Turn structured intent into editable application content |
| PDFRejuvenator | Restore difficult documents while preserving evidence |
| karaokeizer | Join audio tools into a repeatable media workflow |
| Capstone | Carry one project from idea through verified release |
| Hub-and-spoke toolkits | Keep independent toolkits reusable without merging them into one repository |

## Platform routes

Windows 11 with PowerShell is the primary path. Mac examples use Bash. Windows users who prefer Linux tools can follow the WSL breakouts. Platform-specific commands may differ, but the checkpoints and evidence should remain equivalent.

## Reference routes

| Question | Reference |
| --- | --- |
| What does this term mean? | Glossary |
| Which command should I use? | Appendices B and C |
| What file format is expected? | Appendix D |
| How do model labels relate? | Appendix E and Chapter 2 |
| Can I copy a continuity or review template? | Appendices F and G |
| Is this permission or data use safe? | Appendix H |
| Why did the workflow fail? | Appendix I |
| Which sources and versions were tested? | Sources and tested versions |

## Coverage by concern {#coverage-by-concern}

Use the links below to go straight to the section that answers your question. For feedback tools, the handbook includes a worked checklist and export example you can adapt.

### Session continuity and startup {#audit-continuity}

| Concern | Where it is addressed |
| --- | --- |
| Interruptions, lost context, compression, and recency bias | [What ends a session](../handbook/09-why-sessions-forget.md#c09-failures) · [Context limits](../handbook/09-why-sessions-forget.md#c09-limits) · [Recency](../handbook/09-why-sessions-forget.md#c09-recency) |
| Canonical instructions and a practice-based example | [Owner rules and example](../handbook/10-the-continuity-file-set.md#c10-canonical) |
| Workspace startup directions, role files, and context selection | [Workspace start](../handbook/10-the-continuity-file-set.md#c10-start) · [Persona](../handbook/10-the-continuity-file-set.md#c10-persona) · [Context for an assignment](../handbook/14-delegate-without-losing-control.md#c14-04) |
| Who reads and writes the startup, handoff, and dated notes | [Reader and writer table](../handbook/10-the-continuity-file-set.md#c10-purpose) · [Handoff example](../handbook/10-the-continuity-file-set.md#c10-next) · [Dated notes](../handbook/10-the-continuity-file-set.md#c10-notes) · [Copyable templates](f-continuity-templates.md) |
| Memory cultivation, allowed write locations, and disk use | [Memory and storage](../handbook/10-the-continuity-file-set.md#c10-memory) · [Caches and generated files](../handbook/20-connect-local-models-and-visual-workflows.md#c20-06) |
| Mid-session hooks and evidence before long or risky actions | [Checkpoint triggers and contents](../handbook/11-start-checkpoint-and-end-a-session.md#c11-checkpoint) |
| Prepare for restart, validate what loaded, and recover stale records | [Outgoing session](../handbook/11-start-checkpoint-and-end-a-session.md#c11-restart) · [Incoming session](../handbook/11-start-checkpoint-and-end-a-session.md#c11-after) · [Recovery](../handbook/11-start-checkpoint-and-end-a-session.md#c11-recovery) · [Conflicting records](../handbook/10-the-continuity-file-set.md#c10-conflict) |
| Messages for coordination and Markdown for durable decisions | [Messages and records](../handbook/13-the-coordinator-pattern.md#c13-04) · [Versioned handoffs](../handbook/11-start-checkpoint-and-end-a-session.md#c11-end) |

### Coordination, session design, and model choice {#audit-coordination}

| Concern | Where it is addressed |
| --- | --- |
| Child agents, clones, independent context, personas, and specialists | [Kinds of agent](../handbook/12-from-one-agent-to-a-team.md#c12-04) · [Shared context](../handbook/12-from-one-agent-to-a-team.md#c12-05) · [Review roles](../handbook/15-review-adversarially.md#c15-03) |
| Lead agent creates workspaces and assignments | [Workspace and work package](../handbook/13-the-coordinator-pattern.md#c13-02) · [Assignment example](../handbook/14-delegate-without-losing-control.md#c14-04) |
| Shared files or Git, separate workspaces, and default access limits | [Default access and lead review](../handbook/13-the-coordinator-pattern.md#c13-03) · [Separate working copies](../handbook/17-isolated-work-for-parallel-agents.md#c17-01) · [Coordination across copies](../handbook/17-isolated-work-for-parallel-agents.md#c17-04) |
| Weekly log review, counting failures, applying a shared fix, and escalation | [Lead review loop](../handbook/11-start-checkpoint-and-end-a-session.md#c11-metacognition) · [Escalation from note to check](../handbook/22-skills-scripts-and-repeatable-processes.md#c22-06) · [Maintenance examples](../handbook/32-releases-contributions-and-maintenance.md#c32-maintenance) |
| Silent agents and recruits in Clairvoyance versus shell workers | [Recovery sequence](../handbook/13-the-coordinator-pattern.md#c13-06) · [What differs in practice](../handbook/13-the-coordinator-pattern.md#c13-07) |
| Definition, research, planning, execution, verification, and review | [Acceptance criteria](../handbook/08-anatomy-of-a-dependable-session.md#c08-finish) · [Lifecycle](../handbook/08-anatomy-of-a-dependable-session.md#c08-lifecycle) · [Independent review and owner decision](../handbook/08-anatomy-of-a-dependable-session.md#c08-review) |
| Review rounds, sprints, merge decisions, handoffs, and future work | [Sprints](../handbook/08-anatomy-of-a-dependable-session.md#c08-plan) · [Merge and publication](../handbook/18-pull-requests-humans-can-review.md#c18-11) · [End-of-round handoff](../handbook/08-anatomy-of-a-dependable-session.md#c08-handoff) |
| When to continue, compress, restart, or change models | [Restart decision](../handbook/08-anatomy-of-a-dependable-session.md#c08-restart) · [Compression](../handbook/09-why-sessions-forget.md#c09-limits) · [Validate the new session](../handbook/11-start-checkpoint-and-end-a-session.md#c11-after) · [Model selection](../handbook/03-choose-the-right-kind-of-ai-help.md#c03-model-selection) |
| Choose among models, including local models, by capability, cost, time, and access | [Selection criteria](../handbook/03-choose-the-right-kind-of-ai-help.md#c03-model-selection) · [Local and cloud](../handbook/03-choose-the-right-kind-of-ai-help.md#c03-local-cloud) · [Local tradeoffs](../handbook/20-connect-local-models-and-visual-workflows.md#c20-01) · [Model evaluation record](e-models-providers-and-local-ai.md) |
| Inference and tools, specialist models, and repeatable work | [Choice of tool or agent](../handbook/03-choose-the-right-kind-of-ai-help.md#c03-choices) · [Specialist model](../handbook/12-from-one-agent-to-a-team.md#c12-04) · [Model judgment and scripts](../handbook/22-skills-scripts-and-repeatable-processes.md#c22-03) |
| Delegate research, large reads, image analysis, and independent review | [Delegation examples](../handbook/14-delegate-without-losing-control.md#c14-02) · [Scope and evidence](../handbook/14-delegate-without-losing-control.md#c14-04) · [Independent review](../handbook/15-review-adversarially.md#c15-04) |
| Keep copies and commands in the main session and parallelize separate work | [Mechanical actions](../handbook/14-delegate-without-losing-control.md#c14-01) · [Delegation decision](../handbook/14-delegate-without-losing-control.md#c14-03) · [Parallel work](../handbook/12-from-one-agent-to-a-team.md#c12-06) |
| Agent and recruit caps | [Product and project limits](../handbook/12-from-one-agent-to-a-team.md#c12-08) |

### Shells, files, repositories, and skills {#audit-repositories}

| Concern | Where it is addressed |
| --- | --- |
| Plain text, Markdown, web formats, structured data, and schemas | [File formats and schemas](d-file-formats-and-schemas.md) |
| Versioned builds and clean versus incremental builds | [Build evidence](../handbook/22-skills-scripts-and-repeatable-processes.md#c22-05) · [Versions and releases](../handbook/32-releases-contributions-and-maintenance.md#c32-branches) |
| Label or color-code shells and diagnose harness bias | [Shell orientation](../handbook/04-your-working-environment.md#c04-visible-shell) · [Harness comparison](../handbook/04-your-working-environment.md#c04-harness) · [Shell reference](b-terminal-and-shell-deep-dive.md) |
| File placement, code and content search map, and output boundaries | [File layout](../handbook/04-your-working-environment.md#c04-file-homes) · [Search map and allowed writes](../handbook/10-the-continuity-file-set.md#c10-memory) · [Data boundary](../handbook/06-safety-before-speed.md#c06-boundary) |
| One pull request per session and an isolated repository copy per agent | [Worktree or clone](../handbook/17-isolated-work-for-parallel-agents.md#c17-01) · [Assignment and one active proposal](../handbook/17-isolated-work-for-parallel-agents.md#c17-02) |
| Self-contained pull request, readable comments, and related proposals | [Self-contained body](../handbook/18-pull-requests-humans-can-review.md#c18-02) · [Body example](../handbook/18-pull-requests-humans-can-review.md#c18-04) · [Comments](../handbook/18-pull-requests-humans-can-review.md#c18-07) · [Related work](../handbook/18-pull-requests-humans-can-review.md#c18-08) |
| Reusable pull-request review skill and manual sanity check | [Copyable skill](g-agent-work-package-and-review-templates.md#pr-review-skill) · [Manual review](../handbook/18-pull-requests-humans-can-review.md#c18-09) |
| Gather and categorize recurring patterns, then apply a reusable fix | [Find patterns](../handbook/11-start-checkpoint-and-end-a-session.md#c11-metacognition) · [Apply and verify fixes](../handbook/22-skills-scripts-and-repeatable-processes.md#c22-06) · [Examples](../handbook/32-releases-contributions-and-maintenance.md#c32-maintenance) |
| Research or write custom skills for specialized work | [Research existing tools](../handbook/19-the-integration-method.md#c19-02) · [Skill and script roles](../handbook/22-skills-scripts-and-repeatable-processes.md#c22-01) · [Rust, concurrency, and audio examples](../handbook/22-skills-scripts-and-repeatable-processes.md#c22-03) |
| Use repeatable processes for compilation and catch agents improvising around them | [Repeatable mechanics](../handbook/22-skills-scripts-and-repeatable-processes.md#c22-03) · [Evidence of skill and script use](../handbook/22-skills-scripts-and-repeatable-processes.md#c22-04) |

### Writing, ground truth, verification, and decisions {#audit-review}

| Concern | Where it is addressed |
| --- | --- |
| Plain, self-contained prose, defined terms, and glossary | [Readable prose](../handbook/25-present-information-humans-can-understand-and-review.md#c25-04) · [Glossary](../reference/glossary.md) · [Voice rules](../processes/review-human-facing-document.md#voice-and-audience-contract) |
| Prose checking, punctuation and run-ons, and separate review passes | [Prose review procedure](../processes/review-human-facing-document.md#repeatable-procedure) · [Review passes](../handbook/15-review-adversarially.md#c15-05) · [Build terms](../handbook/22-skills-scripts-and-repeatable-processes.md#c22-05) |
| Ground factual statements before rewriting them for a reader | [Sources close to claims](../handbook/24-ground-claims-before-polishing-prose.md#c24-02) · [Claim ledger](../handbook/24-ground-claims-before-polishing-prose.md#c24-03) · [Reader-facing rewrite](../handbook/24-ground-claims-before-polishing-prose.md#c24-06) |
| Build a hands-on checklist and record actual results | [Checklist fields](../handbook/23-tests-and-evidence-for-non-developers.md#c23-07) · [Worked checklist builder](../handbook/23-tests-and-evidence-for-non-developers.md#c23-checklist-builder) |
| Right-click or keyboard comments, review console, copy, reset, and JSON export | [Feedback workflow and export](../handbook/25-present-information-humans-can-understand-and-review.md#c25-08) |
| Define, enforce, and manually approve permissions | [Define authority](../handbook/06-safety-before-speed.md#c06-permissions) · [Enforce limits](h-safety-permissions-and-data-classification.md#match-permissions-to-the-task) · [Manual decision](h-safety-permissions-and-data-classification.md#actions-that-require-your-decision) |
| Review stalls and turn safe, repeatable steps into scripts | [Review from logs](../handbook/11-start-checkpoint-and-end-a-session.md#c11-metacognition) · [Permission-stall example](../handbook/32-releases-contributions-and-maintenance.md#c32-maintenance) |
| Document architecture, use cases, and observable capabilities | [Architecture and use cases](../handbook/30-capstone-build-a-reusable-integration-repository.md#c30-contract) · [Capability specification](../handbook/23-tests-and-evidence-for-non-developers.md#c23-01) |
| Unit, regression, integration, browser, and acceptance tests | [Layers of testing](../handbook/23-tests-and-evidence-for-non-developers.md#c23-02) |
| Turn failures into tests and require evidence beyond exit codes | [Evidence](../handbook/23-tests-and-evidence-for-non-developers.md#c23-03) · [Misleading success](../handbook/23-tests-and-evidence-for-non-developers.md#c23-04) · [Regression from a failure](../handbook/23-tests-and-evidence-for-non-developers.md#c23-06) |
| Ask one question, give context and a combined recommendation, and mark the request | [Question and synthesized recommendation](../handbook/14-delegate-without-losing-control.md#c14-07) · [Blocked decision](../handbook/14-delegate-without-losing-control.md#c14-10) · [Mark the action needed](../handbook/25-present-information-humans-can-understand-and-review.md#c25-01) |

## A note for adapters

You may adopt only the parts that fit your work. Preserve the safety boundaries, acceptance tests, and decisions reserved for the project owner. If you change a workflow, update its instructions and verifier together so the written promise and tested behavior do not drift apart.
