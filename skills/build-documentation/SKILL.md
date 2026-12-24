# Build the Documentation Site

## Use this skill when

Use it after changing handbook Markdown, navigation, styling, glossary abbreviations, diagrams, or the documentation toolchain.

## Steps

1. Run the platform-appropriate build script from the repository root.
2. Require a strict converter build and the site verifier to pass.
3. Open `site/index.html` and inspect at least one changed page at desktop and narrow-screen widths.
4. Confirm search, navigation, glossary tooltips, diagrams, and source links work.
5. Report the exact output path and any limitation.
6. Ask the named human for publication approval; never infer it from a successful build.

## Boundary

Do not edit generated files under `site/`. Fix the Markdown, configuration, stylesheet, build script, or verifier and rebuild.
