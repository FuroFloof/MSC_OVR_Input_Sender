
import threading
import openvr
import time
from pynput import keyboard

# The key to toggle autoclicker
TOGGLE_KEY = keyboard.Key.f6  
clicking = False

def send_vr_trigger_press():
    vr_system = openvr.init(openvr.VRApplication_Scene)

    while True:
        if clicking:
            # Get VR controller state
            for device_index in range(openvr.k_unMaxTrackedDeviceCount):
                if vr_system.getTrackedDeviceClass(device_index) == openvr.TrackedDeviceClass_Controller:
                    vr_system.triggerHapticPulse(device_index, 0, 3000)  # Haptic feedback
                    vr_system.triggerHapticPulse(device_index, 1, 3000)

        time.sleep(0.05)  # Adjust speed

def on_press(key):
    global clicking
    if key == TOGGLE_KEY:
        clicking = not clicking
        print(f"Auto-clicking {'enabled' if clicking else 'disabled'}.")

# Start the VR input loop
click_thread = threading.Thread(target=send_vr_trigger_press, daemon=True)
click_thread.start()

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
