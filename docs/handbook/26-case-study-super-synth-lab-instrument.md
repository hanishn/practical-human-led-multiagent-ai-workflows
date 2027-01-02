---
title: "Case Study: Super Synth Lab Instrument"
description: "How a browser synthesizer became a testable, repeatable product"
status: "draft-under-review"
review_id: "C26"
last_tested: "2026-12-23"
---

# Case Study: Super Synth Lab Instrument

Super Synth Lab Instrument (SSLI) shows what happens when an ambitious creative idea becomes a maintained software system. The public project is a browser synthesizer with many sound engines and effects. It also provides several playing surfaces and Musical Instrument Digital Interface (MIDI) support. Its repository adds a build process, tests, source inventories, and release rules.[^ssli-readme]

The useful lesson is not “ask an AI to build a synthesizer.” It is: divide a large product into inspectable parts, then make integration repeatable.

You can use the same pattern for any creative project whose parts need different kinds of testing.

## The initial problem {#c26-problem}

A musical instrument combines kinds of work that fail differently. Audio code can click or distort. A touch control can work on a desktop and fail on a phone. A browser cache can serve an old build. Documentation can describe a feature that the shipped file does not contain.

SSLI addresses that mixed problem while keeping the result easy to run. Its public build produces a self-contained HTML file that opens in a modern browser. The repository separates shared audio code, product-specific controls, build files, feature records, and tests.[^ssli-build]

## The workflow that emerged {#c26-workflow}

**Figure 26-1. SSLI source-to-instrument path**

```mermaid
flowchart TD
    A[Shared audio engines] --> D[Build script]
    B[SSLI controls and screens] --> D
    C[Product and version records] --> D
    T[Tests and linters] --> G{Gate passes?}
    D --> G
    G -- no --> F[Return evidence and repair]
    G -- yes --> O[Self-contained browser instrument]
    O --> H[Human play and listening review]
```

Text equivalent: shared audio code, product screens, and version records enter the build. Automated checks can stop the build. A passing build becomes a browser instrument, which still receives human play and listening review.

This design gives each kind of work a home. A builder assembles the product. Tests check structure and behavior. Linters search for risky code patterns. Feature records connect requirements to affected files and tests. A person still judges sound, feel, and usefulness.

## A failure worth studying: two version authorities {#c26-failure}

The public history contains a commit named “Restore SSLI build version authority.” It added `version.json` and replaced hard-coded versions with placeholders. New tests reject literal build numbers in source files.[^ssli-version-commit][^ssli-version-test]

The failure pattern is ordinary and dangerous. A version string may be copied into an HTML shell, a service worker, and a cache name. One copy can be forgotten. The product may appear updated while a browser still loads older assets.

The maintainer sets the version in `version.json`. The build reads that file and writes the version into the browser output. The test reads the source templates to check that they use placeholders. A release reviewer can compare the generated result with the version set by the maintainer.

## What the checks show—and what a person still decides {#c26-decision}

The inspectable evidence includes:

- the version manifest;
- the build code that reads and injects it;
- tests that reject missing placeholders and hard-coded versions; and
- the generated browser file.

The automated checks can establish that the build used one version source. They cannot establish that a synthesizer sounds good or that every control feels right. The person approving the release must therefore ask two questions: “Did the build obey its contract?” and “Is this instrument acceptable to play?”

## Reusable lesson {#c26-lesson}

When a project has several representations of the same fact, choose one authority and generate the rest. Then add a test that fails when somebody restores a duplicate by accident.

SSLI also demonstrates a broader pattern. Agents may help with code, tests, and documentation. The durable product is the repository structure and evidence they leave behind.

## What the public record cannot tell you {#c26-limits}

The repository establishes the checked-in architecture and history. It does not reveal every development conversation, private test, device result, or musical judgment. Feature counts in the README are project claims, not an independent benchmark. Planned commercial versions are plans, not shipped results.

## Give feedback on this chapter

Quote the sentence or name the section that was unclear. Tell us which lesson felt useful and which part still sounded too specific to this project.

[^ssli-readme]: [Super Synth Lab Instrument README](https://github.com/hanishn/SuperSynthLabInstrument/blob/main/README.md), accessed December 23, 2026.
[^ssli-build]: [SSLI build-pipeline feature record](https://github.com/hanishn/SuperSynthLabInstrument/blob/main/FeatureList/Build/01-Build-Pipeline.md), accessed December 23, 2026.
[^ssli-version-commit]: [Commit: Restore SSLI build version authority](https://github.com/hanishn/SuperSynthLabInstrument/commit/808e6df939dc44d387a51e0d5b9b9d2fdd3fbf65), accessed December 23, 2026.
[^ssli-version-test]: [SSLI source-inventory test](https://github.com/hanishn/SuperSynthLabInstrument/blob/main/Tests/Build/test_source_inventory.py), accessed December 23, 2026.
