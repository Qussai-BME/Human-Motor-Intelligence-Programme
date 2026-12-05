[CmdletBinding()]
param(
    [string]$RemoteUrl = "https://github.com/Qussai-BME/Human-Motor-Intelligence-Programme.git"
)

$ErrorActionPreference = 'Stop'
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "../..")).Path
Push-Location $RepoRoot
try {
    Write-Host "HMI v2.0.0 - local GitHub upload preparation" -ForegroundColor Cyan
    Write-Host "Repository: $RepoRoot"

    $required = @(
        'README.md', 'CITATION.cff', 'LICENSE', 'registry/papers.json',
        'registry/outputs.json', 'scripts/validate_registry.py',
        'scripts/check_internal_links.py', 'tests/test_registry.py'
    )
    foreach ($item in $required) {
        if (-not (Test-Path (Join-Path $RepoRoot $item))) {
            throw "Required repository file is missing: $item"
        }
    }

    $git = Get-Command git -ErrorAction SilentlyContinue
    if (-not $git) { throw "Git was not found. Install Git for Windows, restart VS Code, and retry." }

    $py = Get-Command py -ErrorAction SilentlyContinue
    if ($py) {
        $pythonExe = $py.Source
        $pythonPrefix = @('-3')
    } else {
        $python = Get-Command python -ErrorAction SilentlyContinue
        if (-not $python) { throw "Python 3.11+ was not found. Install a supported Python version and enable the Windows py launcher or python command." }
        $pythonExe = $python.Source
        $pythonPrefix = @()
    }

    $versionArgs = @($pythonPrefix) + @('-c', 'import sys; print(str(sys.version_info.major)+chr(46)+str(sys.version_info.minor))')
    $pythonVersionOutput = & $pythonExe @versionArgs
    if ($LASTEXITCODE -ne 0) { throw "Could not determine the selected Python version using $pythonExe." }
    try { $detectedPythonVersion = [version]($pythonVersionOutput.Trim()) }
    catch { throw "Could not parse Python version output: $pythonVersionOutput" }
    if ($detectedPythonVersion -lt [version]'3.11') {
        throw "Python $detectedPythonVersion is end-of-life or unsupported for this release. Install Python 3.11 or newer and rerun."
    }
    Write-Host "Detected supported Python version: $detectedPythonVersion"

    function Invoke-PythonCheck {
        param([string[]]$Arguments)
        $all = @($script:pythonPrefix) + @($Arguments)
        & $script:pythonExe @all
        if ($LASTEXITCODE -ne 0) { throw "Python validation failed: $($Arguments -join ' ')" }
    }

    Write-Host "`n[1/5] Validating HMI registry..." -ForegroundColor Yellow
    Invoke-PythonCheck @('scripts/validate_registry.py')
    Write-Host "`n[2/5] Checking internal links..." -ForegroundColor Yellow
    Invoke-PythonCheck @('scripts/check_internal_links.py')
    Write-Host "`n[3/5] Running unit tests..." -ForegroundColor Yellow
    Invoke-PythonCheck @('-m', 'unittest', 'discover', '-s', 'tests', '-v')
    Write-Host "`n[4/5] Checking SHA-256 manifest..." -ForegroundColor Yellow
    Invoke-PythonCheck @('scripts/build_manifest.py', '--check')

    if (Test-Path (Join-Path $RepoRoot '.git')) {
        throw "A .git directory already exists. Extract this release into a clean, new folder; do not initialise over the predecessor clone or mix histories."
    }

    $userName = (& git config --get user.name 2>$null)
    $userEmail = (& git config --get user.email 2>$null)
    if (-not $userName -or -not $userEmail) {
        throw "Git author identity is not configured. Set it first, for example: git config --global user.name `"Your Name`" and git config --global user.email `"you@example.com`". Then rerun this script."
    }

    Write-Host "`n[5/5] Preparing a fresh main branch and initial commit..." -ForegroundColor Yellow
    & git init
    if ($LASTEXITCODE -ne 0) { throw 'git init failed.' }
    & git branch -M main
    if ($LASTEXITCODE -ne 0) { throw 'Could not set the main branch.' }
    & git remote add origin $RemoteUrl
    if ($LASTEXITCODE -ne 0) { throw 'Could not add origin remote.' }
    & git add --all
    if ($LASTEXITCODE -ne 0) { throw 'git add failed.' }
    & git commit -m 'Initial HMI research programme registry v2.0.0'
    if ($LASTEXITCODE -ne 0) { throw 'git commit failed.' }

    Write-Host "`nSUCCESS: the local repository is ready." -ForegroundColor Green
    Write-Host "Origin: $RemoteUrl"
    Write-Host "Branch: main"
    Write-Host "Next: use VS Code Source Control > Publish Branch, or run: git push -u origin main"
    Write-Host "This script does not delete, archive, or modify any remote repository."
}
finally {
    Pop-Location
}
