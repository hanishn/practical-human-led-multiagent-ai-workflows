---
title: "Connect Local Models and Visual Workflows"
description: "Use Ollama and ComfyUI as inspectable parts of a larger workflow"
status: "draft-under-review"
review_id: "C20"
last_tested: "2026-12-23"
---

# Connect Local Models and Visual Workflows

A local model can keep selected work on hardware you control. A visual workflow can make a complex generation process inspectable. Neither benefit appears automatically. You still need to trace data and record versions. Test hardware limits and save enough information for another person to reproduce the result.

This chapter uses Ollama for local language-model inference and ComfyUI for node-based visual workflows. Both can participate in ordinary scripted processes without giving an agent control of the entire computer.

## Know why you want local processing {#c20-01}

Local processing may improve privacy, offline availability, control, or predictable marginal cost. It may be slower or require expensive hardware. It can also consume substantial disk space or produce weaker results than a suitable cloud model.

Write the reason before choosing the tool. “Local” is not a safety certification. A local application may download models or contact update services. Community extensions and optional cloud features can create more network activity.

## Begin with a small Ollama test {#c20-02}

Ollama provides a local model runner and a documented application programming interface. Start with a public, harmless prompt and record:

- Ollama version;
- exact model name and digest when available;
- model download size;
- context setting;
- processor and memory use;
- prompt file; and
- saved response.

Ollama documents that larger context settings require more memory. Its `ollama ps` output reports the loaded model, processor split, and allocated context.[^ollama-context]

```powershell
ollama list
ollama ps
```

These commands inspect state; they do not prove response quality. Save the input and compare the response against a known expectation.

### On a Mac with Bash

Use the official macOS application or documented command-line installation. Record whether the Mac uses Apple silicon or Intel. Model performance and available memory can differ even when the command is identical.

```bash
ollama list
ollama ps
```

### On Windows with WSL

Decide whether Ollama runs in Windows or inside WSL. Do not describe a Windows service as “running in WSL” merely because a WSL script calls it over a network address. Record the boundary and test it after a restart.

## Use a simple model call when that is enough {#c20-03}

A script can send one prompt to a local model, save the response, and stop. That is useful automation, but it is not automatically an agent. Use the least powerful design that solves the problem.

For example, a script may ask a model to propose alt text for public images. The script records each image, prompt, model, and draft response. A person approves or rewrites the alt text. No autonomous planning loop is required.

## Understand ComfyUI as a connected workflow {#c20-04}

ComfyUI is an open-source, node-based interface and inference engine for visual AI. Nodes represent operations; links carry data between them. ComfyUI can run locally, on a server, or through hosted services.[^comfy-overview] The phrase “a ComfyUI workflow” does not tell you where data went.

Save the workflow definition and the versions of models and custom nodes. Add input assets, the random seed when applicable, output settings, and the generated result. A screenshot of the graph is helpful orientation, but it is not a runnable workflow.

**Figure 20.1: A recorded visual workflow**

```mermaid
flowchart TD
    INPUT[Approved input image] --> LOAD[Load-image node]
    RECIPE[Model, version, prompt, seed, and settings] --> GENERATE[Generation nodes]
    LOAD --> GENERATE
    GENERATE --> OUTPUT[Candidate image]
    OUTPUT --> CHECK[Automated file checks]
    CHECK --> REVIEW[Human visual review]
```

> **Text equivalent:** An approved image, named model, prompt, seed, and settings feed the generation nodes. Automated file checks run on the output, then a person reviews it visually.

## Try a realistic failure case {#c20-05}

An image workflow runs successfully on its author's computer but fails on the Mac Mini. The graph opens with red missing-node warnings because it depends on an undocumented community node. Replacing the node makes the graph run, but the output differs because the model file also has a different version.

The review material contains:

- exported workflow file;
- missing-node names;
- model filenames and hashes;
- ComfyUI and custom-node versions;
- input image hash;
- output image; and
- an annotated visual comparison.

At this point, do not describe the workflow as portable. First record the dependencies and model versions, then repeat the workflow from a clean folder.

## Keep large caches out of project records {#c20-06}

Model downloads and caches can be large. Do not commit them to Git merely to make the project “complete.” Store the source and license in a manifest. Add the exact identity and expected location. Include a verification hash. Keep the workflow and small public fixtures in the repository. Keep restricted models and private inputs in approved storage.

## Save enough detail for someone else to repeat the run {#c20-07}

A reproducible run package should answer:

1. What tool and version ran?
2. What model and add-ons were loaded?
3. What exact inputs and settings were used?
4. Where did processing occur?
5. What output was produced?
6. Which automated checks passed?
7. What did a person inspect and decide?

The answer may be “this cannot reproduce exactly because the remote model changed.” That is better than promising repeatability you do not have.

## Give feedback on this chapter

Name the section or figure that was confusing. Could you follow where the data goes and what hardware the example assumes? Tell us whether the model, required software, and decisions reserved for you were also clear.

[^ollama-context]: [Ollama documentation: Context length](https://docs.ollama.com/context-length), accessed December 23, 2026.
[^comfy-overview]: [ComfyUI official documentation](https://docs.comfy.org/), accessed December 23, 2026.
