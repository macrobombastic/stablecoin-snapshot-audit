#!/usr/bin/env python3
"""Verify a research pack's fingerprints and cross-format numerical contract."""

import argparse
import csv
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile, BadZipFile

EXPECTED = {"snapshot.csv", "snapshot.json", "macro.json", "quality.json", "findings.json",
            "report.html", "report.md", "article.md", "presentation.pptx", "snapshot.png", "snapshot.svg"}


def verify(directory):
    manifest = json.loads((directory / "manifest.json").read_text())
    if set(manifest["artifacts"]) != EXPECTED:
        raise ValueError("The manifest artifact set differs from the declared research pack.")
    for name, fingerprint in manifest["artifacts"].items():
        path = directory / name
        if path.is_symlink() or sha256(path.read_bytes()).hexdigest() != fingerprint:
            raise ValueError(f"Artifact fingerprint mismatch: {name}")
    snapshot = json.loads((directory / "snapshot.json").read_text())
    for name in ("snapshot", "macro", "findings", "quality"):
        document = json.loads((directory / f"{name}.json").read_text())
        if document["run_id"] != manifest["run_id"] or document["mode"] != manifest["mode"]:
            raise ValueError(f"Run identity mismatch: {name}")
    with (directory / "snapshot.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != len(snapshot["records"]):
        raise ValueError("CSV/JSON record counts differ.")
    for csv_row, json_row in zip(rows, snapshot["records"]):
        for field in ("price_usd", "circulating_supply_tokens", "volume_24h_usd", "market_cap_usd",
                      "peg_deviation_bps", "quote_observed_at_utc", "run_id"):
            expected = "" if json_row[field] is None else str(json_row[field])
            if csv_row[field] != expected:
                raise ValueError(f"CSV/JSON value mismatch: {field}")
    ns = {"c": "http://schemas.openxmlformats.org/drawingml/2006/chart"}
    with ZipFile(directory / "presentation.pptx") as archive:
        chart = ET.fromstring(archive.read("ppt/charts/chart1.xml"))
        points = {int(p.get("idx")): Decimal(p.find("c:v", ns).text)
                  for p in chart.findall(".//c:val/c:numRef/c:numCache/c:pt", ns)}
        for index, row in enumerate(snapshot["records"]):
            raw = row["peg_deviation_bps"]
            if raw is None:
                if index in points:
                    raise ValueError("The native chart filled a missing observation.")
            elif index not in points or abs(points[index] - Decimal(raw)) > Decimal("0.000000001"):
                raise ValueError("The native chart differs from the exported deviation.")
        if chart.find(".//c:dispBlanksAs", ns).get("val") != "gap":
            raise ValueError("The native chart is not configured to preserve missing gaps.")
    return {"status": "pass", "run_id": manifest["run_id"], "artifact_count": 12,
            "fingerprints": "verified", "csv_json": "consistent", "native_chart": "consistent"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.directory)))
    except (OSError, ValueError, KeyError, TypeError, ET.ParseError, BadZipFile, AttributeError):
        print(json.dumps({"status": "fail", "message": "Pack verification failed; inspect the original generated artifacts and manifest."}))
        raise SystemExit(1)
