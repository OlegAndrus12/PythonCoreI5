import re
from pathlib import Path

# Count how many log lines came from each IP address.
# Path(__file__).parent: find logs.txt next to this script, wherever you run it from.
LOGS = Path(__file__).parent / "logs.txt"
IP = re.compile(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}")

ips = {}
with open(LOGS, encoding="utf-8") as file:
    for line in file:
        match = IP.search(line)
        if match is None:  # a line without an IP: skip it instead of crashing on .group()
            continue
        ip = match.group()
        ips[ip] = ips.get(ip, 0) + 1

for ip, count in sorted(ips.items(), key=lambda item: item[1], reverse=True):
    print(f"{ip:<15} {count}")
