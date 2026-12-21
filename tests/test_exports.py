"""Cross-format truth, native chart gaps and atomic publication boundaries."""

import csv
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pptx import Presentation
from PIL import Image

from stablecoin_snapshot.cli import main
from stablecoin_snapshot.export import write_pack
from stablecoin_snapshot.model import AuditError
from stablecoin_snapshot.pack import build_pack
from stablecoin_snapshot.sources import load_fixture
from stablecoin_snapshot.universe import select_assets

NS = {"c": "http://schemas.openxmlformats.org/drawingml/2006/chart",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}


class ExportTests(unittest.TestCase):
    def pack(self, scenario="baseline", theme="research-light", commentary=None):
        assets = select_assets("USDT,USDC,DAI")
        clock, quotes, macro = load_fixture(scenario, assets=assets)
        return build_pack(quotes, macro, clock, mode="fixture", scenario=scenario, theme=theme, commentary=commentary, assets=assets)

    def test_both_themes_export_consistent_values_and_editable_objects(self):
        for theme in ("research-light", "print-mono"):
            with self.subTest(theme=theme), tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / "run"
                pack = self.pack(theme=theme, commentary="Analyst input <script>alert('example')</script> & context.")
                write_pack(pack, path)
                self.assertEqual(len(list(path.iterdir())), 12)
                snapshot = json.loads((path / "snapshot.json").read_text())
                with (path / "snapshot.csv").open() as stream:
                    rows = list(csv.DictReader(stream))
                for actual, exported in zip(snapshot["records"], rows):
                    for field in ("price_usd", "peg_deviation_bps", "volume_24h_usd", "run_id", "quote_observed_at_utc"):
                        self.assertEqual(actual[field], exported[field])
                self.assertIn("&lt;script&gt;", (path / "report.html").read_text())
                self.assertNotIn("<script>", (path / "report.html").read_text())
                with Image.open(path / "snapshot.png") as image:
                    self.assertEqual(image.size, (1600, 900))
                slides = Presentation(path / "presentation.pptx")
                self.assertEqual(len(slides.slides), 5)
                charts = [shape.chart for slide in slides.slides for shape in slide.shapes if shape.has_chart]
                self.assertEqual(len(charts), 1)
                self.assertEqual(tuple(charts[0].series[0].values), (2.0, -2.0, -10.0))
                axis = charts[0].value_axis
                self.assertEqual(axis.tick_labels.number_format, "0;-0;0")
                self.assertFalse(axis.tick_labels.number_format_is_linked)
                self.assertEqual(axis.minimum_scale, -axis.maximum_scale)
                self.assertGreaterEqual(axis.maximum_scale, 10)
                self.assertEqual(axis.maximum_scale % axis.major_unit, 0)
                self.assertTrue(any(shape.has_table for slide in slides.slides for shape in slide.shapes))
                self.assertIn("Analyst input", " ".join(shape.text for slide in slides.slides for shape in slide.shapes if shape.has_text_frame))
                for artifact in ("snapshot.json", "macro.json", "findings.json", "quality.json", "manifest.json"):
                    self.assertEqual(json.loads((path / artifact).read_text())["run_id"], pack["metadata"]["run_id"])

    def test_partial_chart_has_true_missing_points_and_csv_keeps_zero(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "run"
            write_pack(self.pack("missing-stale"), path)
            with ZipFile(path / "presentation.pptx") as archive:
                chart = ET.fromstring(archive.read("ppt/charts/chart1.xml"))
                values = chart.findall(".//c:val/c:numRef/c:numCache/c:pt", NS)
                self.assertEqual([(point.get("idx"), point.find("c:v", NS).text) for point in values], [("0", "2.0")])
                self.assertEqual(chart.find(".//c:dispBlanksAs", NS).get("val"), "gap")
                for filename in archive.namelist():
                    if filename.endswith(".rels"):
                        relationships = ET.fromstring(archive.read(filename))
                        for relation in relationships:
                            self.assertFalse(relation.get("TargetMode") == "External" and "hyperlink" not in relation.get("Type", ""))
            with (path / "snapshot.csv").open() as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(rows[1]["price_usd"], "")
            self.assertEqual(rows[2]["volume_24h_usd"], "0")
            self.assertIn("stale", (path / "report.html").read_text())

    def test_failed_renderer_publishes_no_partial_pack(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "run"
            with patch("stablecoin_snapshot.slides.render_slides", side_effect=ValueError("Rendering failed")):
                with self.assertRaises(ValueError):
                    write_pack(self.pack(), path)
            self.assertFalse(path.exists())
            self.assertEqual(list(Path(directory).iterdir()), [])

    def test_existing_run_is_preserved(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            (path / "important.txt").write_text("preserve")
            with self.assertRaises(AuditError):
                write_pack(self.pack(), path)
            self.assertEqual((path / "important.txt").read_text(), "preserve")

    def test_partial_exit_status_is_explicit_and_never_uses_a_key(self):
        with tempfile.TemporaryDirectory() as directory, \
             patch("stablecoin_snapshot.cli.load_key", side_effect=AssertionError("Credential access")), \
             patch("stablecoin_snapshot.cli.live_quotes", side_effect=AssertionError("Network access")), \
             patch("sys.stdout", new_callable=io.StringIO) as stdout:
            result = main(["--mode", "fixture", "--scenario", "missing-stale", "--output", str(Path(directory) / "run")])
            self.assertEqual(result, 2)
            self.assertEqual(json.loads(stdout.getvalue())["status"], "partial")

    def test_no_live_to_fixture_fallback_and_sanitized_unexpected_error(self):
        with tempfile.TemporaryDirectory() as directory, \
             patch("stablecoin_snapshot.cli.load_key", return_value="synthetic-test-secret"), \
             patch("stablecoin_snapshot.cli.live_quotes", side_effect=RuntimeError("synthetic-test-secret")), \
             patch("stablecoin_snapshot.cli.load_fixture", side_effect=AssertionError("Silent fallback")), \
             patch("sys.stderr", new_callable=io.StringIO) as stderr:
            path = Path(directory) / "run"
            self.assertEqual(main(["--mode", "live", "--output", str(path)]), 1)
            self.assertNotIn("synthetic-test-secret", stderr.getvalue())
            self.assertFalse(path.exists())


if __name__ == "__main__":
    unittest.main()
