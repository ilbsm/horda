#!/usr/bin/env python3
"""Parse docs/resources.md and sum cores, RAM (GB), and GPUs across all nodes."""

import re
import sys
from pathlib import Path

def parse_resources(path: Path):
    total_cores = 0
    total_ram_gb = 0
    total_gpus = 0

    for line in path.read_text().splitlines():
        # Only process data rows (start with | and contain a hostname, not header/separator)
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.split("|")]
        if len(cells) < 6:
            continue
        hostname = cells[1]
        # Skip header and separator rows
        if not hostname or hostname.startswith("-") or hostname.lower() == "hostname":
            continue

        cores_str = cells[2]
        ram_str = cells[4]
        gpu_str = cells[6] if len(cells) > 6 else ""

        # Cores
        try:
            total_cores += int(cores_str)
        except ValueError:
            pass

        # RAM: extract leading integer (e.g. "64GB" -> 64)
        ram_match = re.match(r"(\d+)", ram_str)
        if ram_match:
            total_ram_gb += int(ram_match.group(1))

        # GPUs: sum all NxModel patterns in the GPU cell
        for m in re.finditer(r"(\d+)x", gpu_str):
            total_gpus += int(m.group(1))

    return total_cores, total_ram_gb, total_gpus


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent.parent / "docs/resources.md"
    cores, ram, gpus = parse_resources(path)
    print(f"Cores : {cores}")
    print(f"RAM   : {ram} GB")
    print(f"GPUs  : {gpus}")


if __name__ == "__main__":
    main()
