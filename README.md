# ForkScanner
# 🧠 **ForkScanner** is an open-source cybersecurity tool designed to detect forks (subprocesses) and branching exploit paths from a given process ID. It’s built on the principle:  > _“If data has a path, the path is a potential exploit vector.”_  
# ForkScanner 🔍

ForkScanner is a lightweight tool for scanning child processes (forks) of a given PID.

## Features
- PowerShell script for Windows
- Python GUI version for cross-platform use
- Demo mode to simulate forks

## Usage

### PowerShell
```powershell
.\ForkScanner.ps1 -PID 1234
.\ForkScanner.ps1 -PID demo
