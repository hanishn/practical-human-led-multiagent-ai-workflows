# Review a Human-Facing Document

## Use this skill when

Use this skill before presenting any handbook chapter, guide, review packet, report, or other document intended for a person to read and judge.

## Required sequence

1. Identify the audience, the decision or action the document supports, and what the reader already knows.
2. Read the opening as a first-time reader. The first paragraph must establish purpose without an overloaded sentence.
3. Test the reader's path before checking individual sentences. For a beginner document, show a concrete situation before presenting a taxonomy. Introduce a term only when the reader needs it.
4. Read the headings alone. They must form a useful story rather than a reference-manual inventory.
5. Run `python scripts/check-human-facing-prose.py <document>`.
6. Fix every reported sentence or paragraph. Do not silence a warning merely because the grammar is technically valid.
7. Check that technical terms, acronyms, organizations, and named standards are explained at first use. Add glossary entries and tooltips; tooltips reinforce visible explanations rather than replacing them.
8. Require at least one worked example that includes the input, a plausible failure, inspectable evidence, and a human decision. A passing example that merely repeats definitions is not meaningful.
9. Choose the simplest useful representation: prose, list, table, chart, diagram, timeline, screenshot, or interactive view.
10. Give every visual a title and a complete text equivalent.
11. Verify headings, lists, links, narrow-screen layout, print behavior, and no-JavaScript behavior.
12. Provide stable section or concept IDs and a structured feedback format.
13. Run independent novice, technical, and human-facing adversarial reviews. Each reviewer must identify the three hardest passages before issuing a verdict. A reviewer who cannot explain why those passages are acceptable has not completed the review.
14. Present the document only after the last round finds no minor-or-worse defects.

## Sentence rules

- Prefer one main idea per sentence.
- Treat more than 30 words as a hard review trigger.
- Keep an opening sentence to 24 words or fewer unless a human editor approves the exception.
- Treat three or more commas in a sentence as a likely overloaded construction.
- Split stacked promises, conditions, contrasts, and action lists into sentences or bullets.
- Vary sentence length, but do not use variation as an excuse for avoidable complexity.
- Read difficult sentences aloud. If the reader must hold the first clause in memory while decoding the fourth, rewrite it.
- Never assume a casual reader recognizes an institution or acronym. On first use, give its full name and one plain sentence explaining why it is relevant.
- Prefer a direct explanation over a familiar-sounding metaphor. Flag phrases such as "think of it as" and keep an analogy only when it clarifies a relationship that plain language cannot explain as well.
- Keep ordinary paragraphs below 85 words. Split a paragraph when its purpose changes.
- Do not introduce or emphasize more than two new technical terms in one ordinary paragraph.
- Put the plain explanation before institutional wording or source notes. Authority supports an explanation; it does not make the explanation readable.

## Reader-load gate

The document fails even when every sentence passes the linter if any of these are true:

- the reader receives a glossary before a reason to care;
- the main example can be removed without changing the chapter;
- headings read like an encyclopedia rather than a guided path;
- definitions arrive faster than the reader can apply them;
- the reader must remember several unexplained terms to understand the next paragraph; or
- reviewers judge sentences in isolation instead of reading the rendered document from beginning to end.

## Completion evidence

Record the linter result, rendered output path, review round, unresolved nits, and named human approval. A passing script supports human review; it does not replace it.
