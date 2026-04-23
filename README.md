# System Usage & Uptime Tracker

## Purpose
This project is a simple Python script that tracks basic system information on a Linux machine. Each time the script runs with `--record`, it collects:

- System uptime (in seconds)
- CPU usage percentage
- Memory usage percentage

The script saves this information into a CSV file so you can review system usage over time. This project uses only basic Python and the Linux `/proc` filesystem, making it beginner‑friendly and easy to understand.

---

## Features
- Uses `argparse` for command-line options
- Includes built-in `-h` help menu
- Handles invalid arguments
- Uses a regular expression to parse uptime
- Reads system data from `/proc/uptime`, `/proc/stat`, and `/proc/meminfo`
- Writes results to a CSV file
- Output changes based on provided arguments

---

## Commands

- `python3 health_tracker.py -h` 
  Show the help menu.

- `python3 health_tracker.py --record` 
  Record a new snapshot into the default CSV file (`usage.csv`).

- `python3 health_tracker.py --show` 
  Show all recorded data from the default CSV file (`usage.csv`).

- `python3 health_tracker.py --record --csv myserver.csv`
  Record a new snapshot into a custom CSV file (`myserver.csv`).

- `python3 health_tracker.py --show --csv myserver.csv`
  Show all recorded data from a custom CSV file (`myserver.csv`).

---

## Example CSV Output
```text
timestamp,uptime_seconds,cpu_percent,mem_percent
2026-04-22T13:03:39.710305,205389.04,0.43,13.79
2026-04-22T13:04:00.892714,205410.23,0.43,13.84
2026-04-22T13:04:02.938085,205412.27,0.43,13.84
2026-04-22T13:04:04.985280,205414.32,0.43,13.84
