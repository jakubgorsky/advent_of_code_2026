
#!/usr/bin/env python3

from pathlib import Path
from datetime import datetime
from vane.vane import Vane

ROOT = Path(__file__).resolve().parent
LOG_DIR = ROOT / "logs"


def init_day(day, level="TRACE"):
    """Initialize Vane with a timestamped log file."""

    LOG_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    logfile = LOG_DIR / f"day{day}_{timestamp}.log"

    logfile.write_text(f"[INFO] STARTING DAY {day}: {timestamp}\n")

    Vane.init(str(logfile), True, level)


def load_input(day, filename="input.txt"):
    """Load an Advent of Code input file."""

    input_path = ROOT / f"day{day}" / filename

    with input_path.open() as f:
        return [line.rstrip("\n") for line in f]
