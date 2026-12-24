"""Fail if the generated sample site is missing its required reader features."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
HANDBOOK = ROOT / "docs" / "handbook"
APPENDICES = ROOT / "docs" / "appendices"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> int:
    index = SITE / "index.html"
    chapter = SITE / "handbook" / "02-twenty-ideas-you-need-first.html"
    glossary = SITE / "reference" / "glossary.html"
    repeatability = SITE / "standards" / "repeatable-process-standard.html"
    search = SITE / "search.json"

    for path in (index, chapter, glossary, repeatability, search):
        require(path.is_file(), f"Missing generated file: {path.relative_to(ROOT)}")
        require(path.stat().st_size > 100, f"Generated file is unexpectedly small: {path.relative_to(ROOT)}")

    chapter_sources = sorted(HANDBOOK.glob("[0-9][0-9]-*.md"))
    require(len(chapter_sources) == 32, f"Expected 32 handbook chapters; found {len(chapter_sources)}")
    for source in chapter_sources:
        generated = SITE / "handbook" / f"{source.stem}.html"
        require(generated.is_file(), f"Missing generated chapter: {generated.relative_to(ROOT)}")
        require(generated.stat().st_size > 500, f"Generated chapter is unexpectedly small: {generated.relative_to(ROOT)}")

    appendix_sources = sorted(APPENDICES.glob("*.md"))
    require(len(appendix_sources) >= 9, f"Expected at least 9 appendix files; found {len(appendix_sources)}")
    for source in appendix_sources:
        generated = SITE / "appendices" / f"{source.stem}.html"
        require(generated.is_file(), f"Missing generated appendix: {generated.relative_to(ROOT)}")

    repository_text = "\n".join(
        path.read_text(encoding="utf-8", errors="replace")
        for path in (ROOT / "docs").rglob("*.md")
    )
    require("practical_ai_brandump.txt" not in repository_text, "Private braindump filename leaked into public documentation")

    html = chapter.read_text(encoding="utf-8")
    require(
        'href="./01-welcome-what-you-can-build.html"' in html
        and 'href="./03-choose-the-right-kind-of-ai-help.html"' in html,
        "Chapter navigation does not use direct offline-friendly HTML links",
    )
    require(
        'href="01-welcome-what-you-can-build/"' not in html,
        "Directory-style chapter URLs remain in the offline build",
    )
    require("Twenty Ideas You Need First" in html, "Chapter title is missing from generated HTML")
    mermaid_classes = re.findall(r'class="[^"]*\bmermaid\b[^"]*"', html)
    require(len(mermaid_classes) >= 3, "Required Mermaid diagrams were not preserved for rendering")
    require(html.count("<abbr") >= 20, "Glossary tooltip definitions were not added")
    require("National Institute of Standards and Technology" in html, "NIST tooltip or first-use explanation is missing")
    require(html.count("Text equivalent") >= 3, "Diagram text equivalents are missing")
    require("c02-01" in html and "c02-20" in html, "Stable concept review IDs are missing")
    require("Check your understanding" in html, "Applied comprehension check is missing")
    require("<summary>Suggested answers</summary>" not in html, "Suggested answers are hidden in a collapsible element")
    require("Suggested answers" in html, "Suggested answers are missing")
    require("Give feedback on this chapter" in html, "Structured review instructions are missing")
    require("Our example: repair a public recipe guide" in html and "See the complete recipe workflow" in html, "End-to-end example is missing")
    require("NIST" in html and "GitHub Docs" in html, "Primary-source citations are missing")

    repeatability_html = repeatability.read_text(encoding="utf-8")
    require("Required process package" in repeatability_html, "Repeatable process standard is incomplete")
    require("Human judgment remains human" in repeatability_html, "Human approval boundary is missing")

    internal_links = 0
    site_root = SITE.resolve()
    for generated_page in SITE.rglob("*.html"):
        if generated_page.name == "404.html":
            continue
        page_html = generated_page.read_text(encoding="utf-8")
        for href in re.findall(r'href="([^"]+)"', page_html):
            parsed = urlsplit(href)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            require(
                not parsed.path.endswith("/"),
                f"Directory-style offline link in {generated_page.relative_to(ROOT)}: {href}",
            )
            target = (generated_page.parent / unquote(parsed.path)).resolve()
            require(
                target == site_root or site_root in target.parents,
                f"Internal link escapes the generated site in {generated_page.relative_to(ROOT)}: {href}",
            )
            require(
                target.is_file(),
                f"Broken offline link in {generated_page.relative_to(ROOT)}: {href}",
            )
            internal_links += 1

    print("Site verification passed:")
    print(f"  pages: {len(list(SITE.rglob('*.html')))}")
    print(f"  handbook chapters: {len(chapter_sources)}")
    print(f"  appendix files: {len(appendix_sources)}")
    print(f"  verified offline links: {internal_links}")
    print(f"  chapter bytes: {chapter.stat().st_size}")
    print(f"  search index bytes: {search.stat().st_size}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
