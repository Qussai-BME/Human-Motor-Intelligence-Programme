[CmdletBinding()]
param(
    [string]$BackupRoot = (Join-Path $HOME 'HMI-Legacy-Backup')
)

$ErrorActionPreference = 'Stop'
$LegacyUrl = 'https://github.com/Qussai-BME/Human-Motor-Intelligence.git'
$git = Get-Command git -ErrorAction SilentlyContinue
if (-not $git) { throw 'Git was not found. Install Git for Windows and restart PowerShell.' }

$resolvedRoot = [System.IO.Path]::GetFullPath($BackupRoot)
if (-not (Test-Path $resolvedRoot)) {
    New-Item -ItemType Directory -Path $resolvedRoot -Force | Out-Null
}
$stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$mirrorPath = Join-Path $resolvedRoot "Human-Motor-Intelligence_legacy_$stamp.git"
$bundlePath = Join-Path $resolvedRoot "Human-Motor-Intelligence_legacy_$stamp.bundle"
if ((Test-Path $mirrorPath) -or (Test-Path $bundlePath)) { throw 'Backup destination already exists; choose a different BackupRoot.' }

Write-Host "Creating a full mirror backup of $LegacyUrl" -ForegroundColor Cyan
& git clone --mirror $LegacyUrl $mirrorPath
if ($LASTEXITCODE -ne 0) { throw 'Mirror clone failed. The old repository has not been changed.' }

Write-Host 'Creating a portable Git bundle...' -ForegroundColor Yellow
& git -C $mirrorPath bundle create $bundlePath --all
if ($LASTEXITCODE -ne 0) { throw 'Git bundle creation failed. Keep the mirror directory as the backup.' }

Write-Host 'Verifying the Git bundle...' -ForegroundColor Yellow
& git bundle verify $bundlePath
if ($LASTEXITCODE -ne 0) { throw 'Git bundle verification failed. Do not archive the old repository until a valid backup exists.' }

Write-Host "`nBACKUP VERIFIED" -ForegroundColor Green
Write-Host "Mirror: $mirrorPath"
Write-Host "Bundle: $bundlePath"
Get-FileHash -Path $bundlePath -Algorithm SHA256 | Format-List
Write-Host 'The remote repository was not modified.'
