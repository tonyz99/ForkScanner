import tkinter as tk
from tkinter import messagebox, filedialog
import psutil
import subprocess
import time
import os

def scan_forks(pid):
    try:
        parent = psutil.Process(pid)
        children = parent.children(recursive=True)
        result = f"PID {pid} has {len(children)} fork(s):\n"
        for child in children:
            result += f" └─ PID: {child.pid} | Name: {child.name()} | Status: {child.status()}\n"
        return result
    except psutil.NoSuchProcess:
        return f"[!] Process {pid} not found."

def simulate_fork():
    proc = subprocess.Popen(["sleep", "5"])
    time.sleep(1)
    return scan_forks(proc.ppid())

def run_scan():
    pid_input = pid_entry.get()
    if pid_input.lower() == "demo":
        output = simulate_fork()
    else:
        try:
            pid = int(pid_input)
            output = scan_forks(pid)
        except ValueError:
            output = "[!] Invalid PID. Enter a number or 'demo'."
    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END, output)

# GUI Setup
root = tk.Tk()
root.title("ForkScanner v0.1")
root.geometry("600x400")

tk.Label(root, text="Enter PID to scan (or type 'demo'):", font=("Arial", 12)).pack(pady=10)
pid_entry = tk.Entry(root, width=30, font=("Arial", 12))
pid_entry.pack()

tk.Button(root, text="Scan Forks", command=run_scan, font=("Arial", 12)).pack(pady=10)

result_box = tk.Text(root, wrap=tk.WORD, font=("Courier", 10))
result_box.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

root.mainloop()
