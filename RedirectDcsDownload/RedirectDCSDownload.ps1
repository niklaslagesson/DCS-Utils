#Requires -RunAsAdministrator

# --- CONFIGURATION ---
$DcsInstallPath     = "C:\Program Files\Eagle Dynamics\DCS World"
$TargetDownloadPath = "F:\DCS_Downloads"
# ---------------------

$ErrorActionPreference = "Stop"
$JunctionPath = Join-Path -Path $DcsInstallPath -ChildPath "_downloads"

# 1. Verify DCS and DCS Updater are not running
$runningProcesses = Get-Process -Name "DCS", "DCS_updater" -ErrorAction SilentlyContinue
if ($runningProcesses) {
    Write-Warning "DCS World or DCS_updater is currently running. Close them before running this script."
    exit 1
}

# 2. Verify DCS installation directory exists
if (-not (Test-Path -Path $DcsInstallPath -PathType Container)) {
    Write-Error "DCS installation path not found: '$DcsInstallPath'. Update `$DcsInstallPath in the script and retry."
    exit 1
}

# 3. Create target folder on F: if it does not exist
if (-not (Test-Path -Path $TargetDownloadPath -PathType Container)) {
    Write-Host "Creating target folder: $TargetDownloadPath" -ForegroundColor Cyan
    New-Item -ItemType Directory -Path $TargetDownloadPath -Force | Out-Null
}

# 4. Handle existing _downloads folder or link
if (Test-Path -Path $JunctionPath) {
    $item = Get-Item -Path $JunctionPath -Force
    if ($item.Attributes -band [System.IO.FileAttributes]::ReparsePoint) {
        Write-Host "Existing junction/symlink detected at '$JunctionPath'. Removing old link..." -ForegroundColor Yellow
        $item.Delete()
    }
    else {
        Write-Host "Removing existing '_downloads' directory and temporary files on C:..." -ForegroundColor Yellow
        Remove-Item -Path $JunctionPath -Recurse -Force
    }
}

# 5. Create the Directory Junction
Write-Host "Creating junction: '$JunctionPath' -> '$TargetDownloadPath'" -ForegroundColor Cyan
New-Item -ItemType Junction -Path $JunctionPath -Target $TargetDownloadPath | Out-Null

# 6. Verify the Junction
$verifyItem = Get-Item -Path $JunctionPath -Force
if (($verifyItem.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -and ($verifyItem.Target -contains $TargetDownloadPath)) {
    Write-Host "SUCCESS: Directory junction verified." -ForegroundColor Green
    Write-Host "Link:   $($verifyItem.FullName)"
    Write-Host "Target: $($verifyItem.Target)"
}
else {
    Write-Error "Verification failed. The junction at '$JunctionPath' was not created properly."
    exit 1
}