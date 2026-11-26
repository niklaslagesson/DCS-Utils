# DCS Utils

A collection of useful scripts and utilities for **Digital Combat Simulator (DCS) World**.

The scripts are provided free of charge for the DCS community. Use them at your own risk and review them before running. You are responsible for ensuring they are compatible with your system and DCS installation.

## Included utilities

### AutoCam

Python utilities for automating external DCS camera movement and views.

- `AutoCam.py` — Cycles between selected DCS views with optional zoom and mouse movement.
- `F2_Circling.py` — Keeps an F2 view active while applying smooth camera movement and zoom.
- `setup_script.bat` — Creates a Python virtual environment and installs the dependencies from `requirements.txt`.

Run the setup script before using the AutoCam utilities. DCS should remain the active window while the scripts are running.

### Redirect DCS Downloads

The PowerShell utility in `RedirectDcsDownload/` redirects the DCS World `_downloads` cache to another drive with a Windows NTFS directory junction. This can help when the DCS installation drive has limited free space.

See [RedirectDcsDownload/README.md](RedirectDcsDownload/README.md) for configuration and usage instructions.

## Disclaimer

These tools are supplied as-is, without warranty of any kind. The author and contributors are not responsible for any damage, data loss, configuration changes, or other issues caused by using or misusing them.

Always back up important files and close DCS World and related processes before running a utility.
