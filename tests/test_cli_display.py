"""Verify terminal usability without changing piped JSON or sample credit truth."""
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from stablecoin_snapshot.cli import main, parser


class DisplayTests(unittest.TestCase):
    def test_sample_is_offline_and_human_receipt_keeps_warnings(self):
        with tempfile.TemporaryDirectory() as directory, \
             patch("stablecoin_snapshot.cli.load_key", side_effect=AssertionError("Credential access")), \
             patch("stablecoin_snapshot.cli.live_quotes", side_effect=AssertionError("Network access")), \
             patch("sys.stdout", new_callable=io.StringIO) as stdout:
            path = Path(directory) / "sample"
            code = main(["--sample", "--human", "--scenario", "missing-stale", "--output", str(path)])
            text = stdout.getvalue()
            self.assertEqual(code, 2)
            self.assertIn("synthetic data", text)
            self.assertIn("API credits: 0", text)
            self.assertIn("Data warnings:", text)
            self.assertIn(str(path / "report.html"), text)
            for artifact in path.iterdir():
                self.assertIn(artifact.name, text)

    def test_explicit_json_overrides_terminal_and_preserves_receipt(self):
        with tempfile.TemporaryDirectory() as directory, \
             patch("sys.stdout", new_callable=io.StringIO) as stdout, \
             patch.object(stdout, "isatty", return_value=True):
            self.assertEqual(main(["--sample", "--json", "--output", str(Path(directory) / "run")]), 0)
            receipt = json.loads(stdout.getvalue())
            self.assertEqual(receipt["mode"], "fixture")
            self.assertEqual(receipt["reported_api_credits"], 0)
            self.assertEqual(receipt["artifact_count"], 12)

    def test_terminal_lists_names_and_pipes_keep_json(self):
        with patch("sys.stdout", new_callable=io.StringIO) as stdout, \
             patch.object(stdout, "isatty", return_value=True):
            self.assertEqual(main(["--list-assets"]), 0)
            self.assertIn("USDT", stdout.getvalue())
            self.assertFalse(stdout.getvalue().startswith("{"))
        with patch("sys.stdout", new_callable=io.StringIO) as stdout:
            self.assertEqual(main(["--list-assets"]), 0)
            self.assertEqual(len(json.loads(stdout.getvalue())["assets"]), 10)

    def test_sample_cannot_be_combined_with_live(self):
        with patch("sys.stderr", new_callable=io.StringIO), self.assertRaises(SystemExit) as result:
            parser().parse_args(["--sample", "--mode", "live"])
        self.assertEqual(result.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
