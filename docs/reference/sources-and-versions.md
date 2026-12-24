---
title: "Sources and Tested Versions"
description: "Primary sources and the software versions used to build this sample"
status: "sample"
last_tested: "2026-12-23"
---

# Sources and Tested Versions

## Sample-site build

| Component | Tested version | Platform | Tested | Official source | Status |
| --- | --- | --- | --- | --- | --- |
| Python | 3.12.3 | Windows 11 x64 | 2026-12-23 | [Python](https://www.python.org/) | Supported locally |
| Zensical | 0.1.7 | Windows 11 x64 | 2026-12-23 | [Zensical](https://zensical.org/) | Beta; pinned pending deliberate upgrade review |
| Markdown | Python-Markdown through Zensical | Windows 11 x64 | 2026-12-23 | [Python-Markdown](https://python-markdown.github.io/) | Build dependency |
| Mermaid | Bundled by Zensical | Browser | 2026-12-23 | [Mermaid](https://mermaid.js.org/) | Used for supported diagram types |

Zensical was selected for the sample because it is the maintained successor being developed by the creators of Material for MkDocs, supports Markdown sources, built-in search, glossary tooltips, Mermaid diagrams, navigation, light/dark modes, and offline output. It is currently beta software, so the version is pinned and the generated site must be reviewed before upgrades.

## Core-concept sources

- [NIST glossary: artificial intelligence](https://csrc.nist.gov/glossary/term/artificial_intelligence)
- [NIST glossary: artificial intelligence model](https://csrc.nist.gov/glossary/term/artificial_intelligence_model)
- [NIST glossary: machine learning](https://csrc.nist.gov/glossary/term/machine_learning)
- [NIST glossary: generative artificial intelligence](https://csrc.nist.gov/glossary/term/generative_artificial_intelligence)
- [OpenAI: Understanding and counting tokens](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens)
- [Git user manual and glossary](https://git-scm.com/docs/user-manual.html)
- [GitHub glossary](https://docs.github.com/en/get-started/learning-about-github/github-glossary)
- [GitHub Docs: About pull requests](https://docs.github.com/en/pull-requests/get-started/about-pull-requests)

All were checked on December 23, 2026. Handbook definitions are concise operating definitions, not copied standards text.
