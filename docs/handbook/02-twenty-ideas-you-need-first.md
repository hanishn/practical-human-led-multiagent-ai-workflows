---
title: "Twenty Ideas You Need First"
description: "A plain-language introduction to models, agents, tools, files, Git, and human control"
status: "sample-under-review"
review_id: "C02"
last_tested: "2026-12-23"
---

# Twenty Ideas You Need First

AI work becomes easier when you can tell four things apart:

- the model that produces a response;
- the agent that manages a task;
- the tools the agent is allowed to use; and
- the person who sets the boundaries and approves the result.

This chapter explains those pieces through one small project. You will see the project files, the request, the checks, and the final decision. New terms appear when the project needs them.

You do not need to memorize everything. The goal is to build a map you can return to later.

## Our example: repair a public recipe guide

Imagine that your family shares recipes through a public GitHub project. GitHub is an online service for storing and sharing project history. The recipes are safe to publish, but the instructions need work. Some steps are vague, and several links may be broken.

You want AI assistance, but you do not want it to publish anything. The job is:

1. find unclear instructions;
2. propose clearer wording;
3. check every web link;
4. show exactly what changed; and
5. wait for your approval.

The project begins with three files:

```text
FamilyRecipes/
├── README.md
├── recipes/
│   ├── apple-crisp.md
│   └── tomato-soup.md
└── tools/
    └── check-links.ps1
```

`README.md` explains the collection. Files ending in `.md` use Markdown, a plain-text format for documents. The `recipes` folder holds the recipes. The `tools` folder contains `check-links.ps1`, a small PowerShell program that checks links.

That modest project is enough to explain the foundations.

## The whole workflow at a glance

**Figure 2.1: From a human goal to a reviewed result**

```mermaid
flowchart TD
    PERSON[Person sets the goal and boundaries]
    AGENT[Agent uses a model and permitted tools]
    DECISION[Decision: person reviews the evidence]
    PERSON --> AGENT
    AGENT -->|candidate + evidence| DECISION
    DECISION -->|revise| AGENT
    DECISION -->|approve| DONE[Accept the result]
    DECISION -->|stop| STOP[Stop the work]
```

> **Text equivalent:** A person gives an agent a goal and boundaries. The agent asks a model for proposed wording and uses permitted tools to inspect files and run checks. The changed files and check results go back to the person. The person can return the work with requested changes, accept the result, or stop the work.

The arrows matter. The model does not own the project, choose its permissions, or approve publication.

## Part 1: What produces the response?

### 1. Artificial intelligence is a broad label {#c02-01}

**Artificial intelligence (AI)** is a broad name for computer systems that produce results in support of a human goal.[^nist-ai] Those results can include text, images, predictions, recommendations, or decisions.

AI is not one product or one method. A spam filter, speech-to-text program, image generator, and chat assistant can all use different forms of AI.

This broad label is useful in conversation. It is too vague for diagnosing a problem. If a result is wrong, ask which product, model, information, and tools were involved.

### 2. Machine learning develops patterns from data {#c02-02}

Many AI systems are built with **machine learning**. During development, the system finds patterns in examples instead of relying only on rules written by programmers.[^nist-ml]

Finding patterns is not the same as understanding your purpose. A pattern can be real but irrelevant. It can also reflect old, incomplete, or biased data.

For the recipe project, a model may recognize common ways to write clear instructions. It still does not know which family details must remain unchanged unless you provide them.

### 3. Generative AI creates new material {#c02-03}

**Generative AI** produces new text, images, audio, video, code, or other digital material.[^nist-genai]

“New” does not mean verified or safe to publish. It means the system generated an output instead of only displaying a fixed stored answer. Some products combine generation with a search for relevant stored information.

In our example, the rewritten instructions are generated material. They must be compared with the original recipes before anyone accepts them.

### 4. A model is one part of a product {#c02-04}

An **AI model** receives information and produces an output.[^nist-model] The product around it may add a chat screen and instructions. It may also add safety rules, saved preferences, or connections to other software.

This distinction explains why the same model can behave differently in two products. The products may provide different instructions, information, and tools.

It also prevents a common mistake. The model alone does not open your project folder or publish to GitHub. Software around the model must provide those abilities.

### 5. A large language model works with pieces of language {#c02-05}

A **large language model (LLM)** is a model developed to work mainly with language.[^nist-llm] It processes text as small pieces called **tokens**. A token may be a word, part of a word, or punctuation.[^openai-tokens]

You rarely need to count tokens yourself. You do need to know that every model has a limit on how much information it can handle in one run.

Some products also accept images, audio, or video. These are often called **multimodal** products because they handle more than one kind of input.

For the recipe project, the LLM can suggest clearer wording. It cannot guarantee that the new wording preserves every fact. That requires comparison and review.

!!! note "The five labels in one minute"

    - **AI** is the broad field.
    - **Machine learning** is one way systems are developed from data.
    - **Generative AI** creates material.
    - A **model** is the component that produces an output.
    - An **LLM** is a model that works mainly with language.

## Part 2: What happens when you ask for help?

Here is a weak request:

> Make the recipes clearer.

The request does not identify the files, the readers, or the facts that must not change. It also says nothing about checks or approval.

Here is a more useful request:

> Review the two plain-text recipe files in the `recipes` folder. They use Markdown (`.md`). Propose clearer instructions for a reader with basic cooking experience. Do not change ingredient amounts, temperatures, or cooking times. Run the link checker. Show me the proposed changes and the check results. Do not commit or publish anything.

That request gives the system a much better starting point.

### 6. A prompt is the information sent to a model {#c02-06}

A **prompt** is the instruction and supporting information supplied to a model. A **response** is the output returned by the model.

The prompt may include more than the words you typed. A product can add its own rules, selected files, earlier messages, or descriptions of available tools.

When a response surprises you, inspect the supplied information before blaming or praising the model. The result may reflect missing instructions or the wrong file.

### 7. Context is the model’s working information {#c02-07}

**Context** is the information available to the model for its current run. It can include your prompt, selected project files, earlier messages, and results returned by tools.

The **context window** is the limit on that working information. A product may shorten old messages or select only parts of a large file to stay within the limit.

Context is not dependable project memory. Important decisions should live in project files that can be checked and loaded again.

For our example, these facts belong in a short project brief:

```markdown
# Recipe guide revision

Audience: readers with basic cooking experience
May change: explanatory wording and headings
Must not change: ingredients, amounts, temperatures, or cooking times
Required checks: link checker and human comparison with original recipes
Publishing: prohibited until the project owner approves the exact changes
```

A later session can read this file. It does not have to rely on a long chat being remembered correctly.

**Figure 2.2: One model run uses selected information**

<div class="diagram-narrow-frame" markdown="1">

```mermaid
flowchart TD
    INPUT[Request + selected files + rules]
    PRODUCT[Product builds context for this run]
    MODEL[Language model produces a response]
    INPUT --> PRODUCT
    PRODUCT --> MODEL
```

</div>

> **Text equivalent:** The product combines your request with selected project files and applicable rules. That information becomes the context for one model run. The language model uses the context to produce a response.

### 8. Producing a response is called inference {#c02-08}

**Inference** is the model producing an output from the information it has now.

Two runs can differ. The prompt may have changed, the product may have selected different context, or the service may have updated the model. Some model settings also allow variation.

Record the important inputs, product, model, and settings when a result must be reproduced or investigated.

### 9. Fluent writing is not evidence {#c02-09}

Language models are good at producing sentences that sound complete. A polished response can still contain a false claim, miss a requirement, or describe a check that never ran.

**Evidence** is something you can inspect to support a claim. Useful evidence includes:

- the exact files that changed;
- a side-by-side comparison;
- the output from a check;
- links to the sources used; and
- the name and version of the tool that produced the result.

If the system says, “All links passed,” ask for the report. A claim about a check is not the same as the check result.

## Part 3: How does a response become an action?

A model can propose text. Other software is needed to read files, run a program, or save a change.

### 10. A tool provides one capability {#c02-10}

A **tool** gives the surrounding software a specific ability. One tool might read a file. Another might search the web, edit an image, run a command, or control Blender.

Tools can connect AI work to ordinary software. This includes audio editors such as Audacity and image editors such as GIMP. It also includes 3D applications such as Blender, visual AI workflow tools such as ComfyUI, and local model runners such as Ollama.

A workflow might use a built-in command or script. It might also use a plug-in that extends the program or a documented connection made for other software.

Tools create useful power and real risk. Reading a public recipe is different from sending an email or deleting a folder.

### 11. An agent manages a task through repeated steps {#c02-11}

An **agent** is software that uses a model to help manage a task.[^nist-agent] It can inspect the current situation and choose a next step. It can then use an allowed tool, observe the result, and continue.

That repeated sequence is an **action loop**:

1. inspect;
2. choose;
3. act;
4. check; and
5. continue, ask, or stop.

An agent is not a tiny person inside the computer. It is a software process. Its abilities depend on the model, instructions, tools, permissions, and stopping rules provided to it.

In the recipe project, the agent can read the two approved files and request wording suggestions. It can also run the link checker and assemble a review packet.

### 12. Permissions set the agent’s boundaries {#c02-12}

A **permission** allows access to information or authorizes an action.

The recipe agent needs permission to read the public project. It may need permission to create proposed edits. It does not need access to private family notes, email, payment accounts, or unrelated folders.

Start with the smallest useful set of permissions. Add access only when the task requires it.

“Do not publish” should be enforced by the available tools and permissions when possible. A written warning is weaker than removing the publishing capability.

### 13. A specialist receives a narrow assignment {#c02-13}

A **specialist agent** handles one limited part of a larger job. One specialist might check technical accuracy. Another might review the writing as a first-time reader.

A useful assignment names:

- the question to answer;
- the information to inspect;
- the actions allowed;
- the required output;
- the evidence to provide; and
- when to stop or ask for help.

Several agents do not automatically provide independent judgment. They may repeat the same mistake if they receive the same assumptions or use the same model.

### 14. Skills, scripts, and workflows are different {#c02-14}

These three terms appear throughout the handbook:

| Term | Plain meaning | Recipe example |
|---|---|---|
| **Skill** | Reusable instructions that guide an agent through a kind of work | Rules for revising beginner instructions without changing facts |
| **Script** | A small program that performs specified steps | `check-links.ps1` tests every web link |
| **Workflow** | The complete ordered process, including people and decisions | Request, draft, link check, review, approval, and publication |

A script is usually best for repeated mechanical work. A model is useful when interpretation or judgment is needed. A practical workflow often uses both.

Calling something a script does not make it perfectly repeatable. A script can still depend on changing websites, software versions, or model responses.

### 15. Local and cloud describe where work runs {#c02-15}

A **local** tool runs on a computer or local network you control. A **cloud** service runs on computers operated elsewhere, usually by another organization. A rented computer or a service you manage yourself can blur these labels. Trace the real data path instead of trusting the label.

A workflow can use both. For example, a local script may read recipe files and send selected passages to a cloud model.

Local does not automatically mean private or safe. Cloud does not automatically mean better. Find out what information leaves the computer and where it goes. Check who operates the service and what the service keeps.

Ollama and many ComfyUI setups can run models locally. Chat services often use cloud models. The important question is the actual path taken by your information.

## Part 4: Where does the work live?

AI assistance becomes much easier to manage when its inputs, decisions, and evidence have clear homes.

### 16. Files have names, formats, and locations {#c02-16}

A **file** stores information. A **folder** groups files. A **path** identifies a location.

For example:

- Windows: `C:\Projects\FamilyRecipes\README.md`
- Mac: `/Users/me/Projects/FamilyRecipes/README.md`

The ending often identifies the **file format**. Markdown files end in `.md`. Other common formats include HTML (`.html`), CSV (`.csv`), JSON (`.json`), and PDF (`.pdf`).

A **schema** describes the fields expected inside structured information. A contact list might require a name and email address for every entry.

“Put the report somewhere” is vague. A repeatable instruction names the path, format, required contents, and rule for replacing an older report.

### 17. A project includes more than its files {#c02-17}

A **project** includes the goal, files, decisions, tools, checks, and people involved.

For the recipe project, the Markdown files are only part of the work. The project also includes the link checker and the review evidence. Your rules and publication decision belong to the project too.

Keep private or licensed material outside a public project unless you have confirmed that it may be shared.

### 18. Git records selected versions of files {#c02-18}

**Git** is software for recording the history of selected project files.[^git-basics]

A **commit** is a recorded snapshot with a short message. Git can show what changed between commits and help restore an earlier recorded version.

Git does not automatically preserve every file. New and changed files must be included in a commit. Uncommitted work can still be lost.

Git is also not a privacy filter. If you commit a secret or private note, it enters the repository history. Deleting the visible file later may not remove that history.

### 19. GitHub stores Git repositories and supports review {#c02-19}

**GitHub** is an online service that hosts Git repositories. It also provides tools for discussion, review, issue tracking, and automated checks.

Saving a commit and sharing it are separate actions:

1. **Commit:** record a snapshot in the local Git repository.
2. **Push:** send selected commits to a named repository elsewhere, such as GitHub.

A local commit is not automatically public. A push can make it available to other people, depending on the destination and its privacy settings.

Before committing, decide what may enter the history. Before pushing, confirm the destination and whether it is public or private.

!!! note "Git vocabulary so far"

    - A **repository** holds the project and its Git history.
    - A **commit** records a snapshot.
    - A **push** sends commits to another repository.

Branches and pull requests become useful when several people or agents work on separate changes. The hands-on Git chapter introduces them with a complete example.

**Figure 2.3: Recording work and sharing it are separate decisions**

```mermaid
flowchart TD
    FILES[Changed project files]
    REVIEW1[Decision: record this version locally?]
    REVIEW2[Local commit created.<br/>Decision: share it on GitHub?]
    REMOTE[Named GitHub repository]
    FILES --> REVIEW1
    REVIEW1 -->|revise| FILES
    REVIEW1 -->|yes| REVIEW2
    REVIEW2 -->|not yet| HOLD[Keep the commit local]
    REVIEW2 -->|yes| REMOTE
```

> **Text equivalent:** Changed files are reviewed before a local commit is created. Files that are not approved return for revision. After the commit, a second decision controls whether it stays local or is pushed to a named GitHub repository.

## Part 5: What must a person still decide?

### 20. Automation does not transfer responsibility {#c02-20}

An agent can research, draft, edit, test, compare, and summarize. It cannot decide what consequences you are willing to accept.

You should control:

- the goal and definition of success;
- access to files, services, accounts, money, and other people;
- which sources and checks are acceptable;
- how much uncertainty and risk are acceptable;
- whether a result may be published, purchased, sent, or deployed; and
- when the work must pause or stop.

Human control does not mean watching every keystroke. It means setting boundaries, reviewing useful evidence, and making the decisions that matter.

!!! warning "Approval should identify the exact action"

    “Looks good” is weak approval. A useful approval names the exact version and the evidence considered. It also records remaining risks, the destination, and the action being authorized.

## See the complete recipe workflow

The link checker reports which links responded. The agent reads that report and brings you a summary alongside its proposed edits. Here is what you receive:

```text
PROPOSED CHANGES
- recipes/apple-crisp.md: clarified how thinly to slice the apples
- recipes/tomato-soup.md: split one long step into three numbered steps
- No ingredients, amounts, temperatures, or cooking times changed

LINK CHECK
- 14 links tested
- 13 passed
- 1 failed: https://example.org/old-canning-guide
- Checker: tools/check-links.ps1 from existing project commit a41d9c2

ACTIONS NOT TAKEN
- No commit created
- Nothing pushed to GitHub
- Nothing published
```

You inspect the actual file comparison. The apple instruction changed from:

> Slice the apples and put them in the dish.

to:

> Slice each apple into pieces about 1/4 inch thick. Spread the slices evenly in the baking dish.

The added thickness is a problem. The original recipe never specified it. The new wording sounds helpful, but it invents a fact.

You reject that change and ask for a revision. You also ask the agent to replace or remove the broken link.

The next review packet shows:

> Cut the apples into evenly sized slices. Spread the slices evenly in the baking dish.

This version is clearer without introducing a measurement. You inspect the replacement link and confirm that it leads to the intended guidance. The automated check confirms only that the page responds; it cannot decide whether the page is relevant or trustworthy.

You may now approve the wording. Publication is still a separate decision. You can approve a local commit while refusing to push it to GitHub.

This example shows why the complete workflow matters. The model created plausible wording. The agent organized the work. The script found a broken link. Git could record the approved version. A person caught the invented detail and controlled publication.

## A compact map to keep

| If you are asking… | Look at… |
|---|---|
| What produced this text? | Product, model, prompt, and context |
| What could change files or contact a service? | Agent, tools, and permissions |
| Can I repeat the mechanical steps? | Script, versions, inputs, and checks |
| Where is the work and its history? | Project files, Git repository, commits, and GitHub destination |
| What proves the claim? | Changed files, reports, sources, tests, and logs |
| Who accepts the consequences? | The person or organization operating the workflow |

## Optional deep dive: decode a model listing

You do not need this section to follow the recipe workflow. Return to it when you compare models, run one on your own computer, or install a model add-on.

Model listings often stack several labels together. Consider this fictional listing:

> Orchard-8B-Instruct-MoE-Q4 is an open-weight LLM. An optional Recipe LoRA is available. The maker describes Orchard as a frontier model.

Most labels answer one particular question. A compound label such as **LLM** spans two: “language model” describes what it processes, while “large” makes a relative size claim.

### What does it process?

An **LLM**, or large language model, works mainly with language. A **multimodal LLM** can also accept material such as images or audio.

### How large is it?

The fictional `8B` suggests about eight billion **parameters**. Parameters are learned numeric values stored inside a model. The model documentation must say what the label counts. An MoE listing may report total parameters, parameters active for each token, or both.

**SLM** and **LLM** are informal, relative size labels. They have no universal cutoff. An SLM is intended to use fewer computer resources than the larger models being compared with it.[^microsoft-slm]

These labels do not tell you whether a model will fit your computer. Check the download size, required memory, supported software, and expected speed on hardware like yours.

### How is it built?

**MoE** means **mixture of experts**. In a common MoE design, the model chooses one or a few internal calculation blocks for each token.[^moe-paper]

A **dense model** uses the same main blocks rather than choosing among experts.

An MoE expert is a mathematical component inside one model. It is not a separate agent. MoE models can still require substantial memory and may not run faster on every computer.

### How was it prepared for use?

`Instruct` usually signals extra training on instructions and responses. This often helps with requests and conversation. It does not guarantee factual or safe answers.[^google-instruction-tuned]

A **foundation model** is trained broadly so it can be adapted for many later tasks.[^foundation-model] A **base model** is the complete starting model used for a particular adaptation. The terms can overlap, but they are not synonyms.

**Fine-tuning** continues training on selected examples to change a model's behavior. **Low-rank adaptation (LoRA)** creates a much smaller add-on while normally leaving the required base model unchanged.[^lora-paper] A LoRA is not a complete model. Check which model family and version it requires.

### How is it packaged and licensed?

`Q4` signals a **quantized** copy. Its important numbers use less storage but also have less precision. Quantization usually reduces memory use. It can change quality, speed, and software compatibility.[^hf-quantization]

**Open-weight** means the learned model values are available under stated license terms. The release may still restrict uses or omit training data and code.

The Open Source Initiative (OSI) is a nonprofit that maintains widely used open-source definitions. Its stronger **open-source AI** standard permits use for any purpose. It also requires permission to study, modify, and share the system. The practical materials needed to make changes must be available.[^osi-open-source-ai] Open weights alone do not necessarily satisfy that standard.

### How capable is it today?

**Frontier model** is an informal and policy-dependent label with no universal test. It usually means a highly capable general-purpose model near the current leading edge.[^uk-frontier] The boundary moves as newer models appear.

For the fictional Orchard listing, “frontier” is the maker's claim. Look for current evaluations on work like yours before relying on it.

!!! tip "Decode a model listing in six passes"

    Ask six questions. What does it process? How large is it? How is it built? How was it prepared for use? How is it packaged and licensed? What evidence supports its capability claims?

## Check your understanding

These questions are not an exam. Use them to find the part of the map worth revisiting.

1. A chat product rewrites one paragraph but cannot open your folder. Is it necessarily acting as an agent?
2. A local script sends text to a cloud model. Is the whole workflow local?
3. An agent says, “All links passed.” What would you ask to see?
4. You created a file but never committed it. Does Git preserve it in history?
5. You committed a private note locally. Is it public? What risk remains?
6. A reviewer approves the wording without seeing the changed files. Is the work ready to publish?

!!! example "Suggested answers"

    1. No. A normal chat response can produce text without using tools or managing an action loop.
    2. No. Part of the workflow runs in the cloud because the text leaves the local computer for model processing.
    3. Ask for the link-check report and the list of files tested. Also check when the test ran and which version of the checker was used.
    4. No. Git does not record the file until it is included in a commit.
    5. It is not public merely because it was committed locally. It remains in Git history and could be pushed later. Stop before pushing and follow the sensitive-data recovery procedure.[^github-sensitive]
    6. No. The reviewer has not confirmed the exact target. Approval should cover the changed files, evidence, risks, destination, and authorized action.

## Give feedback on this chapter

Quote the confusing words or name the section so the problem can be found. One short comment is enough. Tell us what you expected to understand at that point.

Later chapters turn this map into hands-on Windows workflows. Separate notes cover a Mac with Bash and Windows with WSL.

[^nist-ai]: [NIST glossary: artificial intelligence](https://csrc.nist.gov/glossary/term/artificial_intelligence), accessed December 23, 2026. NIST is the U.S. National Institute of Standards and Technology, a federal agency that publishes technical guidance.
[^nist-ml]: [NIST glossary: machine learning](https://csrc.nist.gov/glossary/term/machine_learning), accessed December 23, 2026.
[^nist-genai]: [NIST glossary: generative artificial intelligence](https://csrc.nist.gov/glossary/term/generative_artificial_intelligence), accessed December 23, 2026.
[^nist-model]: [NIST glossary: artificial intelligence model](https://csrc.nist.gov/glossary/term/artificial_intelligence_model), accessed December 23, 2026.
[^nist-llm]: [NIST glossary: large language model](https://csrc.nist.gov/glossary/term/large_language_model), accessed December 23, 2026.
[^openai-tokens]: [OpenAI: Understanding and counting tokens](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens), accessed December 23, 2026. Exact tokenization varies by model.
[^microsoft-slm]: [Microsoft: Phi Silica transparency note](https://learn.microsoft.com/en-us/windows/ai/apis/phi-silica-transparency-note), accessed December 23, 2026.
[^uk-frontier]: [Government of the United Kingdom: Frontier AI capabilities and risks](https://www.gov.uk/government/publications/frontier-ai-capabilities-and-risks-discussion-paper/frontier-ai-capabilities-and-risks-discussion-paper), accessed December 23, 2026.
[^moe-paper]: [Fedus, Zoph, and Shazeer: Switch Transformers—Scaling to Trillion Parameter Models with Simple and Efficient Sparsity](https://jmlr.org/papers/v23/21-0998.html), accessed December 23, 2026.
[^foundation-model]: [Stanford Center for Research on Foundation Models: On the Opportunities and Risks of Foundation Models](https://crfm.stanford.edu/report.html), accessed December 23, 2026.
[^google-instruction-tuned]: [Wei and others: Finetuned Language Models Are Zero-Shot Learners](https://arxiv.org/abs/2109.01652), accessed December 23, 2026.
[^lora-paper]: [Hu and others: LoRA—Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685), accessed December 23, 2026.
[^hf-quantization]: [Hugging Face Transformers: Quantization overview](https://huggingface.co/docs/transformers/en/quantization/overview), accessed December 23, 2026.
[^osi-open-source-ai]: [Open Source Initiative: Open Source AI Definition 1.0](https://opensource.org/ai/open-source-ai-definition), accessed December 23, 2026.
[^nist-agent]: [NIST glossary: agent](https://csrc.nist.gov/glossary/term/agent), accessed December 23, 2026.
[^git-basics]: [Pro Git: What is Git?](https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F), accessed December 23, 2026.
[^github-sensitive]: [GitHub Docs: Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), accessed December 23, 2026.
