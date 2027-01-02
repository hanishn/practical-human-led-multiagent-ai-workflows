# Review a Human-Facing Document

## Purpose

Prevent technically correct material from reaching a reader with overloaded sentences, unexplained jargon, inaccessible visuals, or an unusable feedback surface.

## Inputs

- Audience and assumed knowledge
- Markdown source
- Intended reader action or decision
- Rendered HTML

## Voice and audience contract

The primary reader is a person who is comfortable using a PC but may not know programming, terminals, Git, language models, or agent systems.

Every narrative chapter must follow the same contract:

1. Address the reader as **you** when they must act, choose, inspect, or approve something.
2. Use **a person**, **the project owner**, or a named role only when contrasting people with automation. Never refer to the reader as “the human.”
3. Describe agents in the third person. Do not write headings or prose that read like commands intended to be pasted into an agent.
4. Explain the purpose before the mechanism. Define a specialized term before relying on it.
5. Prefer ordinary verbs such as *check*, *save*, *compare*, and *choose*. Introduce terms such as *frozen target* or *evidence pack* only when the distinction is necessary.
6. Keep process identifiers in stable anchors and templates. Visible headings must help a reader navigate the idea rather than expose an internal specification number.
7. End every chapter with the same plain-language invitation to identify confusing material. Do not address an internal reviewer or demand a structured verdict from a casual reader.
8. Keep examples concrete. State what the person is trying to accomplish, what can go wrong, what the checks reveal, and what the person still decides.
9. In any procedure involving agents, identify who reads, writes, verifies, and approves the important records. Read imperative sentences as a checklist for the person. If an item belongs to an agent, name the agent and say what the person needs to see or decide.
10. Review navigation and appendices as if you opened the handbook without access to the conversations that produced it. Keep private review questions and coverage findings in review records. Public headings and link labels should describe what a reader can find there.

## Who handles each review record

The working author edits the Markdown. The build script generates the HTML, and the prose checker reports testable issues. Independent reviewers read the source and the rendered pages and write findings separately. The lead agent gathers findings, assigns fixes, and records which ones were verified. The project owner reads the result and decides whether to accept or publish it.

## Repeatable procedure

1. Apply the human-facing review skill.
2. Read the rendered document from beginning to end as the intended reader. Record where the reader first encounters a purpose, concrete example, failure, evidence, and decision. Confirm that the opening speaks directly to the reader and matches the contract above.
3. Read only the headings. Confirm that they describe a guided path rather than a glossary or reference-manual inventory.
4. Run the prose checker against the Markdown source.
5. Correct every reported sentence or paragraph and rerun the check.
6. Build the HTML site using the documented build process.
7. Inspect desktop, narrow-screen, print, and no-JavaScript forms.
8. Run separate novice, technical, and human-facing adversarial reviews. Require each reviewer to name the three hardest passages and justify the severity assigned to them.
9. Revise and repeat until the final independent round reports only nits.
10. Record the exact reviewed file, build output, review round, hardest passages, and remaining nits.
11. Ask the named human for approval. Never infer approval from automated checks or independent reviewers.

## Commands

On Windows:

```powershell
.venv-docs\Scripts\python.exe scripts\check-human-facing-prose.py docs\handbook\02-twenty-ideas-you-need-first.md
```

On a Mac with Bash or on Windows with WSL:

```bash
.venv-docs/bin/python scripts/check-human-facing-prose.py docs/handbook/02-twenty-ideas-you-need-first.md
```

## Recovery

If the checker reports a sentence, revise the sentence rather than weakening the threshold. If a long sentence is truly necessary, require an explicit human-editor exception recorded beside the review evidence.
