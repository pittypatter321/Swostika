import tkinter as tk
import time
import random

def update_clock():
    now = time.strftime("%H:%M:%S")
    label.config(text=now, fg=random.choice(colors))
    root.after(1000, update_clock)

colors = ["red", "green", "blue", "yellow", "cyan", "magenta", "white"]

root = tk.Tk()
root.title("Animated Clock")
root.configure(bg='black')

label = tk.Label(root, font=('Courier', 48), bg='black')
label.pack(padx=20, pady=20)

update_clock()
root.mainloop()
