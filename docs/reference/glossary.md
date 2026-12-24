---
title: "Glossary"
description: "Plain-language definitions for Practical Human-Led Multiagent AI Workflows"
status: "sample"
last_tested: "2026-12-23"
---

# Glossary

This glossary gives the handbook’s operating definitions. When a product or standards body uses a term differently, the handbook will say so.

## Agent

A system that uses a model to pursue a goal through multiple steps. An agent may inspect context, choose tools, take actions, observe results, revise its approach, and report evidence to a human.

## Artificial intelligence (AI)

The broad category of machine-based systems that produce predictions, recommendations, decisions, or other outputs in pursuit of human-defined goals.

## Branch

A separate line of development inside a Git repository. A branch allows changes to be made and reviewed without immediately altering the main branch.

## Cloud model

A model that runs on computers operated by a remote provider. Data must leave the local machine to reach it unless a separate privacy-preserving mechanism is explicitly provided and verified.

## Commit

A recorded set of changes in Git, identified by a unique hash and accompanied by metadata such as its author, time, and message.

## Context compression

The process of reducing earlier context—usually by summarizing it—to make room for new information. Compression can omit details and should not be treated as lossless memory.

## Context window

The limited information a model can consider during a request or active session, including instructions, messages, files, and tool results.

## File format

Rules for representing information in a file. Examples include Markdown, HTML, CSV, JSON, SVG, and PDF.

## Generative AI

AI that creates new text, images, audio, video, code, or other digital material based on patterns learned from data.

## Git

A distributed version-control system that records changes to files and supports parallel lines of development.

## GitHub

A service that hosts Git repositories and provides collaboration features such as issues, pull requests, reviews, and automated checks.

## Inference

Running a trained model on current inputs to produce an output.

## Large language model (LLM)

A model trained to work with language-like sequences and generate tokens based on its current context. Many modern LLMs also work with code, images, audio, structured data, or tool results.

## Small language model (SLM)

A language model designed to use fewer computing resources than the larger models it is being compared with. There is no permanent parameter-count boundary between an SLM and an LLM.

## Frontier model

An informal and policy-dependent label for a model considered among the most capable general-purpose models available at a particular time. Frontier describes a moving capability boundary, not a particular size or architecture.

## Parameter

A learned numeric value inside a model. Parameter count affects storage and computing needs but does not measure model quality by itself. An MoE listing may report total parameters, parameters used for each token, or both.

## Dense model

A model in which a similar set of components participates in processing each token, rather than routing tokens through a selected subset of experts.

## Mixture-of-experts model (MoE)

A common sparse MoE language-model architecture has several internal blocks called experts. A selector uses only one or a few experts for each token. These experts are mathematical components, not separate agents.

## Foundation model

A model trained on broad data so it can be adapted to many later tasks.

## Base model

A complete starting model used before further instruction tuning or task-specific adaptation.

## Instruction-tuned model

A model given additional training intended to improve how it follows human instructions or participates in conversation.

## Fine-tuning

Additional training on selected examples to change a model's behavior for a task or domain.

## Low-rank adaptation (LoRA)

A compact fine-tuning method that normally leaves the base weights unchanged and trains a smaller set of added values. A LoRA adapter requires a compatible base model.

## Quantized model

A model represented with lower-precision numeric values, usually to reduce storage or memory use and sometimes to improve speed on compatible hardware. Quantization can introduce quality and compatibility tradeoffs.

## Open-weight model

A model whose trained parameter values are available under stated terms. Open weights do not automatically include the training data, training process, or every piece of code needed to reproduce the model.

## Open source AI

An AI system supplied with permission to use it for any purpose, study it, modify it, and share it. Under the Open Source Initiative definition, the practical materials include detailed training-data information, model parameters, and the code used to train and run the model. Open weights alone do not necessarily satisfy this definition.

## Local model

A model that runs on hardware controlled by the user or organization rather than on a remote model provider’s computers.

## Machine learning (ML)

A way of building computer systems that learn useful patterns from data rather than relying only on explicitly written rules.

## Model

A computational component that receives inputs and produces outputs using learned or engineered patterns.

## National Institute of Standards and Technology (NIST)

A United States federal agency that develops technical standards, measurements, and guidance. This handbook cites NIST for stable definitions and risk guidance; citing it does not make every NIST definition the only possible definition.

## Prompt

Instructions and context supplied to a model. The complete prompt may include system instructions, files, history, retrieved documents, and tool descriptions that are not visible in the user’s latest message.

## Pull request

A GitHub proposal to merge changes from one branch into another, with a shared place for description, discussion, line-level review, and automated checks.

## Repository

A managed collection of project files and their version history.

## Schema

A definition of the expected structure, required fields, allowed values, and relationships in structured data.

## Script

Executable steps written in a programming or shell language to perform a repeatable task.

## Skill

Reusable instructions describing how an agent should perform a kind of work, including method, permissions, evidence, and stopping rules.

## Token

A unit a language model processes. A token may be a word, part of a word, punctuation, or another encoded element.

## Tool

A capability outside the model’s text generation, such as reading a file, searching the web, running a command, or controlling an application.

## Workflow

An ordered process that combines people, models, skills, scripts, tools, evidence, and decisions to reach a result.

## YAML

A plain-text format for labeled, structured information. In this handbook, small YAML records make feedback consistent enough for people and software to process without requiring a spreadsheet or database.
