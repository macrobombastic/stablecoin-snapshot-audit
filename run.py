#!/usr/bin/env python3
"""Run the research pack from a source checkout."""

import sys
from pathlib import Path

if sys.version_info < (3, 11):
    sys.stderr.write("Python 3.11 or later is required. See README.md for setup.\n")
    raise SystemExit(1)

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from stablecoin_snapshot.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
