import os
import sys
import subprocess

def ensure_dependencies():
    missing = []
    try:
        import keyboard
    except ImportError:
        missing.append('keyboard')
    try:
        import pydirectinput
    except ImportError:
        missing.append('pydirectinput')
    
    if missing:
        print(f"Installerar saknade paket ({', '.join(missing)})...")
        subprocess.check_call([sys.executable, "-m", "pip", "install"] + missing)
        print("Installation klar!\n")

ensure_dependencies()

import time
import random
import keyboard
import pydirectinput
import ctypes

is_running = False
current_zoom_key = None

def release_zoom():
    global current_zoom_key
    if current_zoom_key:
        pydirectinput.keyUp(current_zoom_key)
        current_zoom_key = None

def toggle_autocam():
    global is_running
    is_running = not is_running
    
    if is_running:
        print("▶️ AutoCam: IGÅNG")
    else:
        release_zoom()
        print("⏸️ AutoCam: PAUSAD")

keyboard.add_hotkey('f12', toggle_autocam)

print("DCS AutoCam (Endast F2, Mjuk Zoom & Start/Paus) redo.")
print("Tryck 'F12' för att starta eller pausa. (DCS måste vara det aktiva fönstret)")
print("Avsluta scriptet med Ctrl+C i denna konsol.")

f2_initialized = False
f2_zoom_in = True
MOUSEEVENTF_MOVE = 0x0001

try:
    while True:
        if is_running:
            if not f2_initialized:
                pydirectinput.press('f2')
                f2_initialized = True
                print("Bytte till vy: F2")

            # Slumpa väntetid mellan 7 och 14 sekunder för panorering
            wait_time = random.uniform(7.0, 14.0)
            
            # Slumpa muspanorering (riktning och hastighet 1-2)
            direction = random.choice([-1, 1])
            speed = random.randint(1, 2)
            
            dir_text = "höger" if direction == 1 else "vänster"
            print(f"Cirkulerar {dir_text} i {wait_time:.2f} sekunder...")
            
            # Välj zoom-riktning
            target_key = 'multiply' if f2_zoom_in else 'divide'
            f2_zoom_in = not f2_zoom_in
            
            # Kontinuerlig (hackfri) zoom med balanserade tider
            if target_key == 'divide':
                zoom_duration = random.uniform(0.4, 1.0)  # Max 2s utzoomning så planet inte blir för litet
                zoom_text = "ut"
            else:
                zoom_duration = random.uniform(0.5, 1.5)  # Mjuk inzoomning i 2-4.5s
                zoom_text = "in"
            
            # Tryck ner och HÅLL KVAR tangenten (ingen pulsering = 0% hack)
            current_zoom_key = target_key
            pydirectinput.keyDown(current_zoom_key)
            print(f"Zoomar {zoom_text} mjukt i {zoom_duration:.2f} sekunder...")
            
            start_time = time.perf_counter()
            
            while (time.perf_counter() - start_time) < wait_time:
                # Hantera paus med F12
                if not is_running:
                    release_zoom()
                    pause_start = time.perf_counter()
                    while not is_running:
                        time.sleep(0.05)
                    start_time += (time.perf_counter() - pause_start)
                    # Återuppta zoom om det fortfarande var tid kvar på zoomningen
                    if (time.perf_counter() - start_time) < zoom_duration:
                        current_zoom_key = target_key
                        pydirectinput.keyDown(current_zoom_key)
                
                current_time = time.perf_counter() - start_time
                
                # Släpp zoom-knappen när zoom-tiden är slut, fortsätt bara panorera
                if current_zoom_key and current_time >= zoom_duration:
                    release_zoom()
                    
                # Injicera rå mus-delta för silkeslen panorering
                ctypes.windll.user32.mouse_event(MOUSEEVENTF_MOVE, direction * speed, 0, 0, 0)
                time.sleep(0.01)
                    
            release_zoom()
                
        else:
            time.sleep(0.1)
            
except KeyboardInterrupt:
    release_zoom()
    print("\nAvslutar AutoCam.")