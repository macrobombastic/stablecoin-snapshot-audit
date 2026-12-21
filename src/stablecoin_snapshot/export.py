"""Write a complete staged output bundle; never silently overwrite a run."""

import csv
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import tempfile

from .model import AuditError


def ensure_new_directory(output: Path):
    if output.exists() or output.is_symlink():
        raise AuditError("output_exists", "Choose a new output directory; existing runs are never overwritten.")


def json_file(path, content):
    path.write_text(json.dumps(content, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def write_pack(pack, output: Path):
    from .render import render_figure, render_documents
    from .slides import render_slides

    ensure_new_directory(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".snapshot-stage-", dir=output.parent))
    try:
        json_file(stage / "snapshot.json", {**pack["metadata"], "records": pack["records"]})
        for key in ("macro", "quality", "findings"):
            json_file(stage / f"{key}.json", pack[key])
        with (stage / "snapshot.csv").open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(pack["records"][0]))
            writer.writeheader()
            for record in pack["records"]:
                writer.writerow({**record, "quality_flags": ";".join(record["quality_flags"])})
        render_figure(pack, stage)
        render_documents(pack, stage)
        render_slides(pack, stage / "presentation.pptx")
        fingerprints = {p.name: sha256(p.read_bytes()).hexdigest() for p in sorted(stage.iterdir())}
        json_file(stage / "manifest.json", {**pack["manifest"], "artifacts": fingerprints})
        ensure_new_directory(output)
        os.rename(stage, output)
    except Exception:
        shutil.rmtree(stage, ignore_errors=True)
        raise
    return output
