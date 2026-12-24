[CmdletBinding()]
param(
    [switch]$SkipInstall
)

$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
$venvPython = Join-Path $projectRoot '.venv-docs\Scripts\python.exe'
$zensical = Join-Path $projectRoot '.venv-docs\Scripts\zensical.exe'

Push-Location $projectRoot
try {
    if (-not (Test-Path -LiteralPath $venvPython)) {
        python -m venv .venv-docs
    }

    if (-not $SkipInstall) {
        & $venvPython -m pip install --disable-pip-version-check --requirement requirements-docs.txt
    }

    & $venvPython scripts\verify-process-packages.py
    if ($LASTEXITCODE -ne 0) {
        throw "Process package verification failed with exit code $LASTEXITCODE."
    }

    $proseFiles = @(
        Get-ChildItem -LiteralPath docs\handbook -Filter '*.md' |
            Where-Object { $_.Name -ne 'PROPOSED-TOC.md' }
        Get-ChildItem -LiteralPath docs\appendices -Filter '*.md'
    )
    & $venvPython scripts\check-human-facing-prose.py @($proseFiles.FullName)
    if ($LASTEXITCODE -ne 0) {
        throw "Human-facing prose verification failed with exit code $LASTEXITCODE."
    }

    & $zensical build --clean --strict
    if ($LASTEXITCODE -ne 0) {
        throw "Zensical build failed with exit code $LASTEXITCODE."
    }

    & $venvPython scripts\verify-site.py
    if ($LASTEXITCODE -ne 0) {
        throw "Site verification failed with exit code $LASTEXITCODE."
    }

    Write-Host "Verified site: $projectRoot\site\index.html"
}
finally {
    Pop-Location
}
