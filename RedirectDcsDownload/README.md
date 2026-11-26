# Redirect DCS World `_downloads` Folder (`Redirect-DCSDownloads.ps1`)

A lightweight PowerShell utility that redirects the **DCS World** updater temporary download cache (`_downloads`) to a secondary drive using a Windows NTFS Directory Junction (`ReparsePoint`).

## Why Use This?

The standalone DCS Updater stages all compressed update archives inside `<DCS_Install_Dir>\_downloads` before unpacking and applying them. For major updates or new terrain modules, this staging cache can easily exceed **200+ GB**, causing `Not enough disk space in the download folder` errors on smaller primary (`C:`) SSDs—even when plenty of space is available on another drive.

By replacing `_downloads` with a directory junction pointing to a secondary volume (e.g., `F:\DCS_Downloads`), the updater transparently downloads and stages files on the larger drive without requiring a full game migration.

---

## Features

- **Process Safety Check:** Verifies that `DCS.exe` and `DCS_updater.exe` are not running before modifying directories.
- **Idempotent Cleanup:** Safely removes existing `_downloads` folders or stale junctions/symlinks before creating the new link.
- **Automated Provisioning:** Creates the target staging directory on the secondary drive if it does not already exist.
- **Built-in Verification:** Confirms the `ReparsePoint` attribute and target path resolution upon completion.

---

## Prerequisites

- **OS:** Windows 10 or Windows 11 (NTFS file system required on both source and target drives).
- **Privileges:** Administrator rights (`#Requires -RunAsAdministrator`).
- **Disk Space:**
  - **Target Drive (`F:`):** Must have enough free space to hold the entire download payload reported by the DCS Updater.
  - **Install Drive (`C:`):** Must still have enough free space to accommodate the final unpacked/installed delta once extraction begins.

---

## Configuration

Open `Redirect-DCSDownloads.ps1` and adjust the configuration block at the top of the script to match your environment:

```powershell
# --- CONFIGURATION ---
$DcsInstallPath     = "C:\Program Files\Eagle Dynamics\DCS World"
$TargetDownloadPath = "F:\DCS_Downloads"
# ---------------------
```

---

## Usage

1. Close **DCS World** and the **DCS Updater**.
2. Open **Windows Terminal** or **PowerShell** as **Administrator** (`Win + X` → *Terminal (Admin)*).
3. Navigate to the directory containing the script and run:

```powershell
# Allow script execution for the current session if restricted by policy
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

# Execute the script
.\Redirect-DCSDownloads.ps1
```

### Expected Output

```text
Creating target folder: F:\DCS_Downloads
Creating junction: 'C:\Program Files\Eagle Dynamics\DCS World\_downloads' -> 'F:\DCS_Downloads'
SUCCESS: Directory junction verified.
Link:   C:\Program Files\Eagle Dynamics\DCS World\_downloads
Target: F:\DCS_Downloads
```

---

## Reverting the Change

If you later free up space on your primary drive and want to restore the standard local `_downloads` folder:

1. Ensure DCS World and the updater are closed.
2. Delete the `_downloads` junction inside your DCS installation directory via File Explorer (this only removes the link, **not** the files on `F:`), or run in an elevated PowerShell prompt:
   ```powershell
   (Get-Item "C:\Program Files\Eagle Dynamics\DCS World\_downloads" -Force).Delete()
   ```
3. Optionally delete the `F:\DCS_Downloads` folder. The DCS Updater will automatically recreate a standard `_downloads` folder on `C:` the next time it runs.