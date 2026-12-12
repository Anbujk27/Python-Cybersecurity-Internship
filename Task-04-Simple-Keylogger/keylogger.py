
import tkinter as tk
from datetime import datetime

recording = False

def start_logging():
    global recording
    recording = True
    status_label.config(text="Status: Recording", fg="green")
    text_area.focus_set()

def stop_logging():
    global recording
    recording = False
    status_label.config(text="Status: Stopped", fg="red")

def record_key(event):
    if recording:
        if event.char and event.char.isprintable():
            key = event.char
        else:
            key = f"<{event.keysym}>"

        with open("keystrokes.txt", "a", encoding="utf-8") as file:
            file.write(key)

def close_app():
    stop_logging()
    root.destroy()

root = tk.Tk()
root.title("Simple Keylogger - Consent Based")
root.geometry("450x350")

heading = tk.Label(
    root,
    text="SIMPLE KEYLOGGER",
    font=("Arial", 16, "bold")
)
heading.pack(pady=10)

notice = tk.Label(
    root,
    text="Records keys only inside this application.\nDo not enter passwords or sensitive information.",
    fg="blue"
)
notice.pack(pady=5)

status_label = tk.Label(
    root,
    text="Status: Stopped",
    font=("Arial", 11, "bold"),
    fg="red"
)
status_label.pack(pady=10)

text_area = tk.Text(root, height=8, width=45)
text_area.pack(pady=10)

text_area.bind("<KeyPress>", record_key)

start_button = tk.Button(
    root,
    text="Start Recording",
    command=start_logging,
    bg="lightgreen"
)
start_button.pack(pady=5)

stop_button = tk.Button(
    root,
    text="Stop Recording",
    command=stop_logging,
    bg="tomato"
)
stop_button.pack(pady=5)

root.protocol("WM_DELETE_WINDOW", close_app)

root.mainloop()
