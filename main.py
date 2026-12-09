"""Deterministic make.fun entry emitting a one-line SOL/USD call for 2026-12-10."""

import os
from pathlib import Path

ENTRY = (
    "SOL/USD drops to $58.80 tomorrow as longs trapped by the 14% weekly drop "
    "sell today's 6% bounce near $63.30, flushing late perp longs into thin bids."
)


def main() -> None:
    """Atomically write the SOL/USD competition entry to /output/entry.txt."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = output_path.with_name(".entry.txt.tmp")
    with temp_path.open("wb") as handle:
        handle.write(ENTRY.encode("utf-8"))
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temp_path, output_path)


if __name__ == "__main__":
    main()
