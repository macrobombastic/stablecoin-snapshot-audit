#!/usr/bin/env python3
"""Build public synthetic examples, preserving replaced samples in ignored storage."""

import argparse
import json
from pathlib import Path
import sys
import time
import uuid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from stablecoin_snapshot.export import write_pack
from stablecoin_snapshot.pack import build_pack
from stablecoin_snapshot.sources import load_fixture


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replace", action="store_true", help="Move existing samples into ignored out/ backups before replacing.")
    args = parser.parse_args()
    definitions = [("baseline", "research-light", "research-light"),
                   ("baseline", "print-mono", "print-mono"),
                   ("missing-stale", "research-light", "missing-stale")]
    if not args.replace and any((ROOT / "examples" / name).exists() for _, _, name in definitions):
        parser.error("Examples already exist. Use --replace to preserve backups and regenerate them.")
    batch = ROOT / "out" / ("sample-build-" + uuid.uuid4().hex[:8])
    measurements = []
    for scenario, theme, name in definitions:
        started = time.monotonic()
        clock, quotes, macro = load_fixture(scenario)
        pack = build_pack(quotes, macro, clock, mode="fixture", scenario=scenario, theme=theme)
        write_pack(pack, batch / name)
        measurements.append({"scenario": scenario, "theme": theme, "status": pack["quality"]["status"],
                             "elapsed_seconds": round(time.monotonic() - started, 3), "run_id": pack["metadata"]["run_id"]})
    backup = batch / "previous-examples"
    for _, _, name in definitions:
        destination = ROOT / "examples" / name
        if destination.exists():
            backup.mkdir(exist_ok=True)
            destination.rename(backup / name)
        (batch / name).rename(destination)
    (ROOT / "out" / "fixture-measurements.json").write_text(json.dumps(measurements, indent=2) + "\n")
    print(json.dumps({"status": "generated", "examples": measurements, "previous_samples": str(backup.relative_to(ROOT))}))


if __name__ == "__main__":
    main()
