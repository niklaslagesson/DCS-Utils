import time
import random
import keyboard
import pydirectinput
import ctypes

autocam_active = False
current_zoom_key = None

def toggle_autocam():
    global autocam_active, current_zoom_key
    autocam_active = not autocam_active
    print(f"🎥 AutoCam är nu {'PÅ' if autocam_active else 'AV'}")
    
    # Släpp zoom-knappen direkt om vi stänger av AutoCam
    if not autocam_active and current_zoom_key:
        pydirectinput.keyUp(current_zoom_key)
        current_zoom_key = None

keyboard.add_hotkey('scroll lock', toggle_autocam)

print("DCS AutoCam (External) startad.")
print("Tryck 'Scroll Lock' för att växla läge. (DCS måste vara det aktiva fönstret)")
print("Avsluta scriptet med Ctrl+C i denna konsol.")

views = ['f2', 'f3', 'shift+f4']
last_view = None

# Variabel för att hålla koll på om vi ska zooma in eller ut i F2
f2_zoom_in = True

# Windows lågnivå-flagga för relativ musrörelse
MOUSEEVENTF_MOVE = 0x0001

try:
    while True:
        if autocam_active:
            available_views = [v for v in views if v != last_view]
            view = random.choice(available_views)
            last_view = view

            wait_time = random.uniform(2.0, 5.0)

            if '+' in view:
                mod, key = view.split('+')
                pydirectinput.keyDown(mod)
                pydirectinput.press(key)
                pydirectinput.keyUp(mod)
                print(f"Bytte till vy: {mod.capitalize()} + {key.upper()} i {wait_time:.2f} sekunder")
            else:
                pydirectinput.press(view)
                print(f"Bytte till vy: {view.upper()} i {wait_time:.2f} sekunder")
            
            is_f2 = (view == 'f2')
            is_f4 = ('f4' in view)
            
            # Slumpa muspanorering (riktning och hastighet)
            direction = random.choice([-1, 1])
            speed = random.randint(1, 2)
            
            # Hantera zoom-tangenter
            if is_f2:
                # Växla mellan 'multiply' (in) och 'divide' (ut)
                current_zoom_key = 'multiply' if f2_zoom_in else 'divide'
                f2_zoom_in = not f2_zoom_in  # Invertera flaggan till nästa gång
                pydirectinput.keyDown(current_zoom_key)
            
            start_time = time.perf_counter()
            
            while (time.perf_counter() - start_time) < wait_time and autocam_active:
                if is_f2 or is_f4:
                    # Injicera rå mus-delta för silkeslen panorering
                    ctypes.windll.user32.mouse_event(MOUSEEVENTF_MOVE, direction * speed, 0, 0, 0)
                    time.sleep(0.01)
                else:
                    time.sleep(0.1)
                    
            # Släpp zoom-tangenten innan vi byter till nästa vy
            if current_zoom_key:
                pydirectinput.keyUp(current_zoom_key)
                current_zoom_key = None
                
        else:
            time.sleep(0.1)
            
except KeyboardInterrupt:
    if current_zoom_key:
        pydirectinput.keyUp(current_zoom_key)
    print("\nAvslutar AutoCam.")