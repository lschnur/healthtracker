#!/usr/bin/env python3

import argparse
import csv
import os
import re
from datetime import datetime

# Regex to parse uptime from /proc/uptime
UPTIME_REGEX = re.compile(r"^(\d+\.\d+)\s+(\d+\.\d+)$")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Basic system usage and uptime tracker."
    )

    parser.add_argument(
        "--record",
        action="store_true",
        help="Record a new snapshot into the CSV file."
    )

    parser.add_argument(
        "--csv",
        default="usage.csv",
        help="CSV file to read/write (default: usage.csv)"
    )

    parser.add_argument(
        "--show",
        action="store_true",
        help="Show all rows in the CSV."
    )

    return parser.parse_args()


def get_uptime_seconds():
    """Reads /proc/uptime and extracts uptime seconds using regex."""
    try:
        with open("/proc/uptime", "r") as f:
            content = f.read().strip()

        m = UPTIME_REGEX.match(content)
        if not m:
            return None

        return float(m.group(1))

    except FileNotFoundError:
        return None


def get_cpu_usage():
    """Reads /proc/stat and calculates CPU usage percentage."""
    try:
        with open("/proc/stat", "r") as f:
            line = f.readline()

        parts = line.split()
        if parts[0] != "cpu":
            return None

        user, nice, system, idle = map(int, parts[1:5])
        total = user + nice + system + idle

        # Basic CPU usage formula
        usage = 100 * (total - idle) / total
        return round(usage, 2)

    except Exception:
        return None


def get_memory_usage():
    """Reads /proc/meminfo and calculates memory usage percentage."""
    try:
        with open("/proc/meminfo", "r") as f:
            lines = f.readlines()

        mem_total = None
        mem_free = None

        for line in lines:
            if line.startswith("MemTotal"):
                mem_total = int(line.split()[1])
            if line.startswith("MemAvailable"):
                mem_free = int(line.split()[1])

        if mem_total and mem_free:
            used = mem_total - mem_free
            return round((used / mem_total) * 100, 2)

        return None

    except Exception:
        return None


def record_snapshot(csv_path):
    """Writes a single row of system stats to the CSV."""
    timestamp = datetime.now().isoformat()
    uptime = get_uptime_seconds()
    cpu = get_cpu_usage()
    mem = get_memory_usage()

    row = [timestamp, uptime, cpu, mem]

    file_exists = os.path.isfile(csv_path)

    with open(csv_path, "a", newline="") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow(["timestamp", "uptime_seconds", "cpu_percent", "mem_percent"])

        writer.writerow(row)

    print("Snapshot recorded.")


def show_csv(csv_path):
    if not os.path.isfile(csv_path):
        print("No CSV file found.")
        return

    with open(csv_path, "r") as f:
        print(f.read())


def main():
    args = parse_args()

    if args.record:
        record_snapshot(args.csv)
        return

    if args.show:
        show_csv(args.csv)
        return

    print("No action provided. Use --record or --show.")


if __name__ == "__main__":
    main()
