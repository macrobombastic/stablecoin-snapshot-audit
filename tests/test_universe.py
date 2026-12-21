"""Configurable identity selection, one-call acquisition and complete small/large layouts."""

import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pptx import Presentation
from pptx.util import Inches
from stablecoin_snapshot.cli import main
from stablecoin_snapshot.export import write_pack
from stablecoin_snapshot.model import ASSETS, AuditError
from stablecoin_snapshot.normalize import normalize_quotes
from stablecoin_snapshot.pack import build_pack
from stablecoin_snapshot.sources import live_quotes, load_fixture
from stablecoin_snapshot.universe import select_assets


class UniverseTests(unittest.TestCase):
    def test_default_catalog_has_ten_unique_verified_identities(self):
        assets = select_assets()
        self.assertEqual(len(assets), 10)
        self.assertEqual(len({asset[0] for asset in assets}), 10)
        index = {symbol: asset_id for asset_id, symbol, _ in assets}
        self.assertEqual({symbol: index[symbol] for symbol in ["USDe", "RLUSD", "PYUSD", "USDG", "USD1"]},
                         {"USDe": 29470, "RLUSD": 34387, "PYUSD": 27772, "USDG": 33793, "USD1": 36148})

    def test_selection_preserves_user_order_and_canonical_case(self):
        result = select_assets([" rlUsd,usde ", "USDG"])
        self.assertEqual([asset[1] for asset in result], ["RLUSD", "USDe", "USDG"])

    def test_invalid_symbols_fail_before_credentials_or_network(self):
        for value in ("", "USDT,", "UNKNOWN", "USDE,usde", ",".join(["USDT"] * 11)):
            with self.subTest(value=value), self.assertRaises(AuditError):
                select_assets(value)
        with patch("stablecoin_snapshot.cli.load_key", side_effect=AssertionError("Credential access")), \
             patch("sys.stderr", new_callable=io.StringIO):
            self.assertEqual(main(["--mode", "live", "--symbols", "UNKNOWN"]), 1)

    def test_list_assets_is_offline_and_key_free(self):
        with patch("stablecoin_snapshot.cli.load_key", side_effect=AssertionError("Credential access")), \
             patch("stablecoin_snapshot.cli.live_quotes", side_effect=AssertionError("Network access")), \
             patch("sys.stdout", new_callable=io.StringIO) as stdout:
            self.assertEqual(main(["--list-assets"]), 0)
            self.assertEqual(len(json.loads(stdout.getvalue())["assets"]), 10)

    def test_ten_assets_are_one_id_batch_without_symbol_discovery(self):
        calls = []

        def fetch(source, endpoint, params, **kwargs):
            calls.append((source, endpoint, params))
            return "receipt"

        self.assertEqual(live_quotes("synthetic-test-secret", fetch=fetch), "receipt")
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0][2], {"id": ",".join(str(a[0]) for a in ASSETS), "convert": "USD"})
        self.assertNotIn("symbol", calls[0][2])

    def test_subset_fixture_contains_only_selected_records_and_exact_query(self):
        assets = select_assets("USDG,RLUSD,USDe")
        clock, receipt, macro = load_fixture(assets=assets)
        rows, _, _ = normalize_quotes(receipt, clock, assets=assets)
        self.assertEqual([row["symbol"] for row in rows], ["USDG", "RLUSD", "USDe"])
        self.assertEqual(receipt.query_parameters["id"], "33793,34387,29470")
        with self.assertRaises(AuditError):
            normalize_quotes(load_fixture()[1], clock, assets=assets)

    def test_one_four_eight_and_ten_asset_exports_remain_complete_and_five_slides(self):
        for count in (1, 4, 8, 10):
            with self.subTest(count=count), tempfile.TemporaryDirectory() as directory:
                assets = ASSETS[:count]
                clock, receipt, macro = load_fixture(assets=assets)
                pack = build_pack(receipt, macro, clock, mode="fixture", assets=assets)
                output = Path(directory) / "run"
                write_pack(pack, output)
                records = json.loads((output / "snapshot.json").read_text())["records"]
                self.assertEqual(len(records), count)
                self.assertEqual(pack["manifest"]["selected_symbols"], [asset[1] for asset in assets])
                slides = Presentation(output / "presentation.pptx")
                self.assertEqual(len(slides.slides), 5)
                table = next(shape.table for shape in slides.slides[1].shapes if shape.has_table)
                self.assertEqual(len(table.rows), count + 1)
                notes = next(shape for shape in slides.slides[1].shapes if shape.has_text_frame and shape.text.startswith("Display-rounded"))
                self.assertLess(notes.top + notes.height, Inches(6.66))
                chart = next(shape.chart for shape in slides.slides[2].shapes if shape.has_chart)
                self.assertEqual(len(chart.series[0].values), count)
                self.assertEqual([category.label for category in chart.plots[0].categories], [asset[1] for asset in assets])
                html = (output / "report.html").read_text()
                article = (output / "article.md").read_text()
                for _, symbol, _ in assets:
                    self.assertIn(symbol, html)
                self.assertIn("--symbols " + ",".join(asset[1] for asset in assets), article)

    def test_degraded_ten_asset_pack_preserves_missing_slot_and_valid_new_assets(self):
        clock, receipt, macro = load_fixture("missing-stale")
        pack = build_pack(receipt, macro, clock, mode="fixture")
        self.assertEqual(len(pack["records"]), 10)
        self.assertIsNone(pack["records"][1]["price_usd"])
        self.assertEqual(pack["records"][2]["volume_24h_usd"], "0")
        claims = {claim["asset_id"] for claim in pack["findings"]["claims"]}
        self.assertNotIn(825, claims)
        self.assertIn(34387, claims)


if __name__ == "__main__":
    unittest.main()
