# SysMon – Linux Process Monitoring Tool
## Overview
SysMon is a Linux system process monitoring application.
It provides real-time visibility into running system processes along with CPU and memory usage, and allows basic process control operations.

The project is implemented using :
- C for the backend (low-level system access)
- Python (PyQt) for the frontend ( interactive GUI )

Communication between frontend and backend is handled using UNIX domain sockets.

## Features

### Backend (C)
- Reads live process information from `/proc`
- Displays:
  - PID, PPID, state
  - CPU usage percentage (snapshot-based)
  - Memory usage (RSS)
- Supports process control:
  - Kill process
  - Stop process
  - Resume process
- Uses UNIX domain sockets for IPC

### Frontend (Python)
- Fixed, clean graphical interface
- System overview dashboard (CPU & memory graphs)
- Interactive process list
- Process information panel
- Buttons to:
  - Kill
  - Stop
  - Resume 
      selected process

## Architecture
Frontend (python/ pyqt)
        |
Unix Domain Socket 
        |
Backend (C) 
	      |
/proc filesystem
	      |
Linux Kernel 

## Requirements
=> System
- Linux OS
- GCC compiler
- Python 3

=> Python Libraries
- PyQt5
- pyqtgraph

Install Python dependencies using:
- pip install PyQt5 pyqtgraph

# author 
Rohit Goswami 
