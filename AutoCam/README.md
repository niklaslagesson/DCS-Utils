# AutoCam

AutoCam provides Windows utilities that control DCS World camera views and movement from the keyboard and mouse.

> [!NOTE]
> DCS World must be the active window while a script is running. These scripts send ordinary keyboard and mouse input and may stop working correctly if another application receives focus.

## Scripts

### `AutoCam.py`

Toggles between F2, F3, and Shift+F4 views at random intervals. While in F2 or Shift+F4, the script pans horizontally and alternately zooms in and out.

- Press **Scroll Lock** to start or pause AutoCam.
- Press **Ctrl+C** in the console to stop the script.

### `F2_Circling.py`

Keeps the camera in F2 view and applies continuous horizontal circling with soft zoom transitions.

- Press **F12** to start or pause the camera movement.
- Press **Ctrl+C** in the console to stop the script.

## Requirements

- Windows
- Python 3
- DCS World

The Python dependencies are:

- `keyboard`
- `pydirectinput`

## Setup

From the `AutoCam` folder, run:

```bat
setup_script.bat
```

The setup script creates a virtual environment named `venv`, upgrades `pip`, and installs the dependencies from `requirements.txt`.

You can also set up the environment manually:

```bat
python -m venv venv
venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Usage

Run either script from the `AutoCam` folder:

```bat
venv\Scripts\python.exe AutoCam.py
```

or:

```bat
venv\Scripts\python.exe F2_Circling.py
```

1. Start DCS World.
2. Open the desired mission or view.
3. Run the script in a console.
4. Select DCS World as the active window.
5. Press the script's toggle key.

Press the toggle key again to pause. For `F2_Circling.py`, switching between active and paused state returns control to the user immediately when paused.

## How It Works

`AutoCam.py` randomly switches views every 2-5 seconds, excluding the most recently used view. F2 and Shift+F4 movements include horizontal mouse panning and F2 zoom control.

`F2_Circling.py` switches to F2, pans horizontally for 7-14 seconds per cycle, and performs a short alternating zoom. Pausing with F12 stops the zoom and pan input; resuming continues the current cycle.

Both scripts use `pydirectinput` for DCS keyboard input and low-level Windows mouse movement. `F2_Circling.py` will attempt to install missing `keyboard` or `pydirectinput` packages automatically.

## Troubleshooting

- **Camera keys are not changing:** Make sure DCS World is the active window and the view key bindings are using the default F2, F3, and Shift+F4 assignments.
- **Zoom is not working:** Check that the DCS zoom controls are assigned to the numeric keypad multiply and divide keys.
- **Python command is not found:** Install Python 3 for Windows and ensure `python` is available in `PATH`, or install Python using the Microsoft Store or the official Python installer.
- **Import errors:** Activate the virtual environment and run `pip install -r requirements.txt`.
- **Script does not respond to F12 or Scroll Lock:** Close and restart the script, then make sure no other application has registered the same hotkey.

## Disclaimer

These scripts send simulated input and are not required to work with every DCS module or control configuration. Use them only in configurations where camera automation is permitted. Review the source before running and stop the script if it produces unexpected input.
