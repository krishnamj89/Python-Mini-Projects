import re
from collections import Counter
from datetime import datetime

LOG_FILE = "sample.log"

LOG_PATTERN = re.compile(
    r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"\[(?P<level>\w+)\] (?P<message>.*)"
)


def create_sample_log():
    lines = [
        "2026-07-01 09:00:01 [INFO] Server started",
        "2026-07-01 09:01:15 [INFO] User login: krishna",
        "2026-07-01 09:05:32 [WARNING] High memory usage",
        "2026-07-01 09:10:47 [ERROR] Database connection failed",
        "2026-07-01 09:11:02 [INFO] Retrying database connection",
        "2026-07-01 09:11:05 [INFO] Database connected",
        "2026-07-01 10:22:10 [ERROR] Null pointer exception",
        "2026-07-01 11:00:00 [WARNING] Disk space low",
        "2026-07-01 12:15:30 [INFO] User login: admin",
        "2026-07-01 13:45:00 [ERROR] Timeout on request",
    ]
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def parse_log(path):
    entries = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            match = LOG_PATTERN.match(line.strip())
            if match:
                entries.append(match.groupdict())
    return entries


def count_by_level(entries):
    counts = Counter(e["level"] for e in entries)
    for level, count in counts.items():
        print(f"{level}: {count}")


def filter_by_level(entries):
    level = input("Level (INFO/WARNING/ERROR): ").strip().upper()
    matches = [e for e in entries if e["level"] == level]
    if not matches:
        print("No entries at that level.")
        return
    for e in matches:
        print(f"{e['timestamp']} {e['message']}")


def entries_in_range(entries):
    start = input("Start time (HH:MM:SS): ").strip()
    end = input("End time (HH:MM:SS): ").strip()
    matches = []
    for e in entries:
        t = e["timestamp"].split(" ")[1]
        if start <= t <= end:
            matches.append(e)
    if not matches:
        print("No entries in that range.")
        return
    for e in matches:
        print(f"{e['timestamp']} [{e['level']}] {e['message']}")


def busiest_hour(entries):
    hours = Counter(e["timestamp"][11:13] for e in entries)
    if not hours:
        print("No entries.")
        return
    hour, count = hours.most_common(1)[0]
    print(f"Busiest hour: {hour}:00 with {count} entries")


MENU = """
1. Load/create sample log
2. Count entries by level
3. Filter by level
4. Entries in time range
5. Busiest hour
6. Exit
"""


def main():
    entries = []
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "1":
            import os
            if not os.path.exists(LOG_FILE):
                create_sample_log()
            entries = parse_log(LOG_FILE)
            print(f"Loaded {len(entries)} entries.")
        elif choice == "2":
            count_by_level(entries)
        elif choice == "3":
            filter_by_level(entries)
        elif choice == "4":
            entries_in_range(entries)
        elif choice == "5":
            busiest_hour(entries)
        elif choice == "6":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
