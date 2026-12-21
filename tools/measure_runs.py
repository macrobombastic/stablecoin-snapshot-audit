"""Measure fresh CLI processes; retain receipts and avoid claiming a human baseline."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import platform
import statistics
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("fixture", "live"), default="fixture")
    parser.add_argument("--runs", type=int, choices=range(1, 6), default=5)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    target = args.output.resolve()
    if target.exists():
        parser.error("Choose a new measurement directory; existing evidence is preserved.")
    target.mkdir(parents=True)
    started_at = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    observations = []
    for index in range(1, args.runs + 1):
        output = target / f"run-{index:02d}"
        command = [sys.executable, "run.py", "--mode", args.mode, "--json", "--output", str(output)]
        start = time.perf_counter()
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=120)
        wall = time.perf_counter() - start
        if result.returncode:
            # The CLI already sanitizes diagnostics; keep only its structured receipt.
            try:
                error = json.loads(result.stderr.strip())
            except ValueError:
                error = {"error_code": "measurement_process_failed"}
            (target / "interrupted.json").write_text(json.dumps({"completed_runs": observations, "failed_run": index, "error": error}, indent=2) + "\n")
            raise SystemExit(f"Stopped at run {index}; no further requests made.")
        receipt = json.loads(result.stdout)
        row = {"index": index, "process_wall_seconds": round(wall, 6), "receipt": receipt}
        observations.append(row)
        (target / f"receipt-{index:02d}.json").write_text(json.dumps(row, indent=2) + "\n")
        print(json.dumps({"run": index, "wall_seconds": round(wall, 3), "cli_seconds": receipt["elapsed_seconds"],
                          "reported_api_credits": receipt["reported_api_credits"], "status": receipt["status"]}), flush=True)
    walls = [row["process_wall_seconds"] for row in observations]
    cli = [row["receipt"]["elapsed_seconds"] for row in observations]
    summary = {"started_at_utc": started_at, "mode": args.mode, "runs": observations,
               "environment": {"python": platform.python_version(), "platform": platform.platform(), "machine": platform.machine()},
               "setup": "Existing installed dependencies; each run starts a fresh Python process in the same working checkout. OS and font caches are not cleared.",
               "wall_seconds": {"median": statistics.median(walls), "min": min(walls), "max": max(walls)},
               "cli_seconds": {"median": statistics.median(cli), "min": min(cli), "max": max(cli)},
               "reported_api_credits": (sum(row["receipt"]["reported_api_credits"] for row in observations)
                                       if all(row["receipt"]["reported_api_credits"] is not None for row in observations) else None),
               "credit_metadata_complete": all(row["receipt"]["reported_api_credits"] is not None for row in observations),
               "selected_run": observations[-1]["receipt"]["run_id"],
               "selection_rule": "Final successful run, selected independently of speed; no fastest-run selection.",
               "human_workflow_baseline": None,
               "limits": ["One machine and a small sample; not a performance guarantee.",
                          "Excludes dependency installation, API-key setup, analyst interpretation, editing and publication.",
                          "No measured manual-workflow comparison or customer time-savings claim."]}
    (target / "measurement.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({"summary": str(target / "measurement.json"), "wall_seconds": summary["wall_seconds"], "cli_seconds": summary["cli_seconds"]}))


if __name__ == "__main__":
    main()
