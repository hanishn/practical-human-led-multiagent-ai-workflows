---
title: "Appendix E: Models, Providers, and Local AI"
description: "A durable comparison framework for a changing model landscape"
status: "draft"
last_tested: "2026-12-23"
---

# Appendix E: Models, Providers, and Local AI

Model names change faster than evaluation habits. Record the full workflow rather than treating one model label as a conclusion.

## Separate the layers

| Layer | Question |
|---|---|
| Model | Which trained model produced the output? |
| Provider | Who operates or distributes it? |
| Product or harness | Which files, tools, and instructions surrounded it? |
| Workflow | Which people, scripts, applications, and approvals were involved? |

The same model can behave differently across products. A local model can still be part of a cloud workflow.

## Record an evaluation

```text
Task:
Date:
Model and version:
Product or runner:
Settings:
Inputs and permissions:
Hardware or service tier:
Elapsed time and cost:
Checks:
Human decision:
Known limitations:
```

Use examples that resemble the real task. A model that writes attractive prose may perform poorly on source grounding or strict file formats.

## Local AI

Local model runners such as Ollama can improve control over data location and recurring service cost. They also move responsibility to the operator.

Check:

- model license and source;
- download size and available memory;
- supported operating system and hardware;
- model format and quantization;
- runner version;
- context and tool limitations;
- storage used by model caches; and
- whether another step sends data to the cloud.

Use [Ollama's official documentation](https://docs.ollama.com/) for current installation and model-management commands.

## Cost and privacy

Cloud pricing, retention, and training settings can change. Link to the current provider documentation and record the date checked. Do not put private data into an evaluation merely to learn whether the model is capable.

Local processing reduces one boundary. It does not remove software supply-chain risk, insecure plug-ins, accidental publication, or harmful output.

## Capability claims

“Frontier,” “reasoning,” and benchmark rankings require dates and definitions. Ask whether the evaluation measured the capability you need under similar conditions.

Prefer a small acceptance set you can rerun. Keep private examples outside a public repository and publish sanitized fixtures when possible.

## When to change models

Change models when the current one cannot meet a named requirement. A material change in cost, time, privacy, or availability can also justify the switch. Do not change during a failing workflow without recording the old state. Otherwise model differences become mixed with tool and prompt changes.

The optional model-label deep dive in Chapter 2 explains the most common labels. These include SLM, LLM, MoE, LoRA, quantization, open weights, and frontier models.
