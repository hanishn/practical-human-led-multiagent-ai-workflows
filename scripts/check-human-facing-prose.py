"""Flag sentence structures that commonly damage human readability."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path


WORD = re.compile(r"\b[\w'-]+\b", re.UNICODE)
SENTENCE_END = re.compile(r"(?<=[.!?])(?:[\"')\]]*)\s+")
MARKDOWN_LINK = re.compile(r"!?\[([^]]*)\]\([^)]+\)")
INLINE_CODE = re.compile(r"`[^`]+`")
HTML_TAG = re.compile(r"<[^>]+>")
ACRONYM = re.compile(r"\b[A-Z]{2,6}\b")
ABBREVIATION = re.compile(r"^\*\[([^]]+)\]:")
ANALOGY_CUE = re.compile(r"\bthink of (?:it|this|them|the [a-z -]+) as\b", re.IGNORECASE)
BOLD_SPAN = re.compile(r"\*\*([^*]+)\*\*")
SPECIFICATION_HEADING = re.compile(r"^#{2,6}\s+(?:C\d{2}-\d{2}\.|Review C\d{2}\b)")
BOT_DIRECTED_HEADING = re.compile(
    r"^#{2,6}\s+(?:Inspect records instead of|Report status|Return evidence|Escalate blockers)\b",
    re.IGNORECASE,
)
READER_ADDRESS = re.compile(r"\b(?:you|your)\b", re.IGNORECASE)
BOT_PERSPECTIVE = re.compile(r"\bthe human\b", re.IGNORECASE)


@dataclass
class Finding:
    path: Path
    line: int
    reason: str
    sentence: str


def visible_text(text: str) -> str:
    text = MARKDOWN_LINK.sub(r"\1", text)
    text = INLINE_CODE.sub("code", text)
    text = HTML_TAG.sub("", text)
    text = re.sub(r"\[\^[^]]+\]", "", text)
    text = re.sub(r"[*_~]", "", text)
    return " ".join(text.split())


def prose_lines(path: Path) -> list[tuple[int, str]]:
    rows: list[tuple[int, str]] = []
    in_frontmatter = False
    in_fence = False
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        stripped = raw.strip()
        if number == 1 and stripped == "---":
            in_frontmatter = True
            continue
        if in_frontmatter:
            if stripped == "---":
                in_frontmatter = False
            continue
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or not stripped or stripped.startswith(("#", "|", "[^", "!!!", "???")):
            continue
        text = re.sub(r"^\s*(?:[-*+] |\d+\. |>\s*)", "", raw)
        if text.strip():
            rows.append((number, text.strip()))
    return rows


def known_abbreviations() -> set[str]:
    abbreviation_file = Path(__file__).resolve().parents[1] / "includes" / "abbreviations.md"
    if not abbreviation_file.is_file():
        return set()
    return {
        match.group(1)
        for line in abbreviation_file.read_text(encoding="utf-8").splitlines()
        if (match := ABBREVIATION.match(line))
    }


def inspect(path: Path, known_acronyms: set[str]) -> list[Finding]:
    findings: list[Finding] = []
    source_lines = path.read_text(encoding="utf-8").splitlines()
    for line, text in enumerate(source_lines, 1):
        if SPECIFICATION_HEADING.match(text):
            findings.append(
                Finding(path, line, "specification-style heading addresses a process instead of a reader", text)
            )
        if BOT_DIRECTED_HEADING.match(text):
            findings.append(Finding(path, line, "bot-directed heading requires human-facing wording", text))
    if path.parent.name == "handbook" and re.match(r"^\d{2}-", path.name):
        first_heading = next((i for i, text in enumerate(source_lines) if text.startswith("# ")), -1)
        next_section = next(
            (i for i, text in enumerate(source_lines[first_heading + 1 :], first_heading + 1) if text.startswith("## ")),
            len(source_lines),
        )
        introduction = " ".join(source_lines[first_heading + 1 : next_section])
        if not READER_ADDRESS.search(introduction):
            findings.append(
                Finding(
                    path,
                    first_heading + 1,
                    "chapter opening does not address the reader as you",
                    visible_text(introduction),
                )
            )
        if "## Give feedback on this chapter" not in source_lines:
            findings.append(
                Finding(
                    path,
                    1,
                    "chapter is missing the standard human-facing feedback section",
                    path.name,
                )
            )
        else:
            feedback_line = source_lines.index("## Give feedback on this chapter")
            feedback_tail = source_lines[feedback_line + 1 :]
            if "```yaml" in feedback_tail:
                findings.append(
                    Finding(
                        path,
                        feedback_line + 1,
                        "reader feedback section contains an internal YAML review form",
                        "Move structured review records to Appendix G.",
                    )
                )
    rows = prose_lines(path)
    first_prose_line = rows[0][0] if rows else -1
    for line, text in rows:
        visible = visible_text(text)
        if BOT_PERSPECTIVE.search(visible):
            findings.append(
                Finding(path, line, 'bot-perspective phrase "the human"; address the reader or name the role', visible)
            )
        paragraph_words = len(WORD.findall(visible))
        if paragraph_words > 85:
            findings.append(Finding(path, line, f"paragraph has {paragraph_words} words (limit 85)", visible))
        defined_terms = BOLD_SPAN.findall(text)
        if len(defined_terms) > 2 and paragraph_words >= 25:
            findings.append(
                Finding(
                    path,
                    line,
                    f"paragraph introduces or emphasizes {len(defined_terms)} terms at once",
                    visible,
                )
            )
        if ANALOGY_CUE.search(visible):
            findings.append(Finding(path, line, "stock analogy cue requires explicit editorial review", visible))
        for acronym in sorted(set(ACRONYM.findall(visible)) - known_acronyms):
            findings.append(Finding(path, line, f"acronym {acronym!r} has no site-wide tooltip definition", visible))
        for sentence in SENTENCE_END.split(visible):
            sentence = sentence.strip()
            if not sentence:
                continue
            words = len(WORD.findall(sentence))
            reasons: list[str] = []
            if line == first_prose_line and words > 24:
                reasons.append(f"opening sentence has {words} words (limit 24)")
            if words > 30:
                reasons.append(f"sentence has {words} words (review above 30)")
            if sentence.count(",") >= 3 and words >= 18:
                reasons.append(f"sentence has {sentence.count(',')} commas")
            if sentence.count(";") > 1:
                reasons.append(f"sentence has {sentence.count(';')} semicolons")
            if reasons:
                findings.append(Finding(path, line, "; ".join(reasons), sentence))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path)
    args = parser.parse_args()
    findings: list[Finding] = []
    known_acronyms = known_abbreviations()
    for path in args.paths:
        if not path.is_file():
            parser.error(f"not a file: {path}")
        findings.extend(inspect(path, known_acronyms))
    if findings:
        for item in findings:
            print(f"{item.path}:{item.line}: {item.reason}\n  {item.sentence}")
        print(f"Human-facing prose check failed: {len(findings)} finding(s)", file=sys.stderr)
        return 1
    for path in args.paths:
        rows = prose_lines(path)
        sentences = [
            sentence.strip()
            for _, text in rows
            for sentence in SENTENCE_END.split(visible_text(text))
            if sentence.strip()
        ]
        word_count = sum(len(WORD.findall(sentence)) for sentence in sentences)
        average = word_count / len(sentences) if sentences else 0
        longest_paragraph = max((len(WORD.findall(visible_text(text))) for _, text in rows), default=0)
        print(
            f"  {path}: {word_count} prose words, {len(sentences)} sentences, "
            f"{average:.1f} words/sentence, longest paragraph {longest_paragraph} words"
        )
    print(f"Human-facing prose check passed: {len(args.paths)} document(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
