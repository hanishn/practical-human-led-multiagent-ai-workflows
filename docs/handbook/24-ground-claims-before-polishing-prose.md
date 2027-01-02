---
title: "Ground Claims Before Polishing Prose"
description: "Connect factual claims to sources, tests, artifacts, or clearly labeled judgment"
status: "draft-under-review"
review_id: "C24"
last_tested: "2026-12-23"
---

# Ground Claims Before Polishing Prose

Smooth prose can hide weak evidence. A model may turn an uncertain note into a confident sentence without adding any support. Establish what is known, how it is known, and what remains judgment before polishing the writing.

You will separate facts from inferences and recommendations before asking a model to improve the prose.

## Know what kind of statement you are making {#c24-01}

Use four practical categories:

1. **Fact:** supported by a source, test, or artifact.
2. **Inference:** a reasoned conclusion from stated evidence.
3. **Recommendation:** a proposed action based on goals and tradeoffs.
4. **Unknown:** information that has not been established.

Do not convert “unknown” into a fact because the paragraph sounds incomplete.

## Use support that is close to the claim {#c24-02}

Use official documentation for product behavior, original repositories for project code and releases, and direct tests for your environment. A search result, generated summary, or forum comment can help discovery. It should not replace the source it points toward.

Current facts need dates. Software behavior, prices, licenses, model names, and service policies can change. Record the source web address, relevant version, and access or test date.

## Track important claims before writing the final draft {#c24-03}

| Claim ID | Draft claim | Type | Support | Status |
|---|---|---|---|---|
| CLM-01 | The workflow runs on Windows 11 | Fact | clean-machine test report | supported |
| CLM-02 | Library A is easier for beginners | Judgment | comparison notes | label as recommendation |
| CLM-03 | No files leave the computer | Fact | network design and test | verify |

The person or agent drafting the document writes this list in a table or structured file. An independent reviewer checks that each source supports the claim it is attached to. You decide what to do with uncertain claims that matter to the result.

For a document people will rely on, check each substantive claim in the working draft before polishing it. Record the test or source that supports it. If you cannot support a claim, qualify it, mark it for review, or remove it. When you rewrite for the reader, keep citations close to the claims they support.

## Record the alternatives and why one was chosen {#c24-04}

If you recommend one library, name serious alternatives and the selection criteria. “Best” has no useful meaning without a task, platform, cost boundary, maintenance expectation, and evidence.

For the PDF integration, Candidate A produces better tables but requires a cloud service. Candidate B runs locally but misses handwriting. The project contains private scans, so the project owner chooses Candidate B plus manual review. That choice fits this project's needs; it is not a universal ranking.

## Look for a realistic factual failure {#c24-05}

A draft says, “The local workflow keeps all data private.” The diagram shows a local script and local model, so the sentence looks reasonable. The installation log reveals that one plug-in sends usage information to a remote service.

The review material includes the claim list, plug-in documentation, configuration, observed network destination, and corrected data-flow diagram. The project owner rejects the privacy claim. The revised prose says which steps run locally, which network requests remain, and how to disable the plug-in if supported.

## Turn working notes into prose for people {#c24-06}

After grounding:

- lead with the conclusion relevant to the reader;
- cite the sentence or paragraph that depends on the source;
- move long evidence lists to a table or appendix;
- preserve uncertainty and important exclusions;
- distinguish observed behavior from documented promises; and
- keep the source trail when converting formats.

A citation should help the reader inspect support. It should not force the reader to reconstruct the author's reasoning.

## Keep sources useful and readable {#c24-07}

Use descriptive link text. Prefer a small number of primary sources that directly support the claim. Avoid attaching one footnote to a paragraph containing several unrelated claims.

For a tested instruction, cite the official documentation and state what you tested locally. Documentation supports the intended behavior; your test supports what happened in the named environment.

**Figure 24.1: From evidence to readable claim**

```mermaid
flowchart TD
    NOTE[Working note or model output] --> CLASSIFY[Fact, inference, recommendation, or unknown]
    CLASSIFY --> SUPPORT[Attach source, test, or artifact]
    SUPPORT --> CHECK{Support sufficient?}
    CHECK -->|no| QUALIFY[Research, test, qualify, or remove]
    CHECK -->|yes| WRITE[Write plain-language claim]
    WRITE --> REVIEW[Human checks meaning and evidence]
```

> **Text equivalent:** Classify each working claim, attach its source or evidence, and check whether support is sufficient. Unsupported claims receive research, testing, qualification, or removal. Supported claims become plain language and receive human review.

## Give feedback on this chapter

Quote the sentence that was hard to trust or understand. Tell us what kind of statement you thought it was, what support you could find, and whether the wording showed enough uncertainty.
