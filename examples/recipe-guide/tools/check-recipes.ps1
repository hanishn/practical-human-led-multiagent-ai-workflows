[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$recipes = @(Get-ChildItem -LiteralPath (Join-Path $root 'recipes') -Filter '*.md' -File)
$problems = [System.Collections.Generic.List[string]]::new()

if ($recipes.Count -eq 0) {
    $problems.Add('No recipe Markdown files were found.')
}

foreach ($recipe in $recipes) {
    $text = Get-Content -Raw -LiteralPath $recipe.FullName
    foreach ($heading in '# ', '## Ingredients', '## Method') {
        if (-not $text.Contains($heading)) {
            $problems.Add("$($recipe.Name): missing '$heading'")
        }
    }
    if ($text -notmatch '\d+°F \(\d+°C\)') {
        $problems.Add("$($recipe.Name): expected Fahrenheit and Celsius oven temperatures")
    }
}

if ($problems.Count -gt 0) {
    $problems | ForEach-Object { Write-Error $_ }
    exit 1
}

Write-Output "Recipe checks passed: $($recipes.Count) file(s)."
