---
title: "Appendix D: File Formats and Schemas"
description: "A practical guide to the formats used by AI toolkits"
status: "draft"
last_tested: "2026-12-23"
---

# Appendix D: File Formats and Schemas

A file extension is a clue about representation. It does not prove that the content is valid or safe.

Use this appendix when you need to choose a format or understand a file produced by one of the workflows.

| Format | Common use | Human-readable | Main caution |
|---|---|---:|---|
| TXT | Unstructured plain text | Yes | Meaning depends on convention |
| Markdown (`.md`) | Documents with lightweight structure | Yes | Renderers support different features |
| HTML | Structured web content | Partly | Can include active or external content |
| CSS | Visual presentation rules | Partly | Changes can affect many pages |
| JavaScript | Browser or server behavior | Yes | Running it executes code |
| CSV | Rows and columns | Yes | Quoting and character encoding vary |
| JSON | Structured data and manifests | Yes | No comments in standard JSON |
| YAML | Human-oriented structured configuration | Yes | Indentation and data types can surprise |
| SVG | Vector image represented as XML | Partly | May contain links or active features |
| PDF | Fixed-layout document exchange | Usually no | Text order and structure may be lost |

## Schema

A **schema** describes allowed fields, types, and rules for structured data. It helps a person and a program agree on what a file means.

Example review item:

```json
{
  "item_id": "DOC-017",
  "decision": "revise",
  "severity": "important",
  "comment": "Define WSL at first use.",
  "reviewer": "human"
}
```

The schema should state whether each field is required and which values are allowed. Define the meaning of an empty or unknown value.

## Manifest

A **manifest** lists inputs, outputs, versions, or work state. It turns a folder of files into an inspectable set.

Useful manifest fields include:

- stable item identifier;
- source path and hash;
- tool and version;
- processing state;
- output path and hash;
- validation result; and
- approval state.

## Log

A **log** records events. Logs can contain private paths, prompts, or credentials. Design redaction and retention before publishing them.

## Hash

A **hash** is a fixed-length value calculated from content. Matching hashes strongly support that two files are byte-for-byte identical. A hash does not prove that the content is correct or safe.

## Conversion rules

Keep the original. Write converted output to a new location. Record the converter and version. Validate both structure and visible result. When converting evidence-heavy notes into prose, preserve links and item identifiers.

Use deterministic conversion when possible. Use a model for judgment or repair only where the deterministic step cannot establish the intended meaning.
