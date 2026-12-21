"""Semantic regression tests for identity, timing, quantities and macro dates."""

from copy import deepcopy
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from stablecoin_snapshot.model import AuditError, Receipt, Rules, decode_json
from stablecoin_snapshot.normalize import normalize_quotes, normalize_treasury, treasury_observation
from stablecoin_snapshot.pack import build_pack
from stablecoin_snapshot.sources import load_fixture, month_keys
from stablecoin_snapshot.universe import select_assets

LEGACY_ASSETS = select_assets("USDT,USDC,DAI")


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.clock, self.receipt, self.macro = load_fixture(assets=LEGACY_ASSETS)
        self.payload = json.loads(self.receipt.body)

    def normalize(self, payload=None):
        receipt = Receipt(self.receipt.source, self.receipt.endpoint,
                          json.dumps(payload if payload is not None else self.payload).encode(),
                          None, self.receipt.loaded_at_utc)
        return normalize_quotes(receipt, self.clock, assets=LEGACY_ASSETS)

    def test_exact_decimal_reference_calculation(self):
        rows, _, _ = self.normalize()
        self.assertEqual([row["peg_deviation_bps"] for row in rows], ["2.0000", "-2.0000", "-10.000"])
        self.assertTrue(all(row["circulating_supply_observed_at_utc"] is None for row in rows))
        self.assertTrue(all(row["quality_status"] == "complete" for row in rows))
        self.payload["data"][0]["quote"][0]["price"] = "1.000000000000000000000000000001"
        self.assertEqual(self.normalize()[0][0]["peg_deviation_bps"], "0.000000000000000000000000010000")

    def test_keyed_string_success_is_accepted_but_boolean_is_rejected(self):
        self.payload["status"]["error_code"] = "0"
        self.assertEqual(len(self.normalize()[0]), 3)
        for invalid in (False, "00", "1", None):
            self.payload["status"]["error_code"] = invalid
            with self.subTest(invalid=invalid), self.assertRaises(AuditError):
                self.normalize()

    def test_missing_asset_keeps_its_identity_and_null_values(self):
        del self.payload["data"][1]
        rows, issues, _ = self.normalize()
        self.assertEqual(rows[1]["symbol"], "USDC")
        self.assertIsNone(rows[1]["price_usd"])
        self.assertIsNone(rows[1]["peg_deviation_bps"])
        self.assertIn("missing_asset", rows[1]["quality_flags"])
        self.assertEqual(len(rows), 3)

    def test_zero_volume_is_not_missing_but_zero_price_is_invalid(self):
        self.payload["data"][0]["quote"][0].update(volume_24h=0, price=0)
        rows, _, _ = self.normalize()
        self.assertEqual(rows[0]["volume_24h_usd"], "0")
        self.assertIsNone(rows[0]["price_usd"])
        self.assertIsNone(rows[0]["peg_deviation_bps"])

    def test_duplicate_extra_or_mismatched_asset_is_fatal(self):
        for mutate in (lambda p: p["data"].append(deepcopy(p["data"][0])),
                       lambda p: p["data"][0].update(id=999),
                       lambda p: p["data"][0].update(symbol="USDC"),
                       lambda p: p["data"][0].update(id=True)):
            payload = deepcopy(self.payload)
            mutate(payload)
            with self.assertRaises(AuditError):
                self.normalize(payload)

    def test_v2_map_and_wrong_or_duplicate_currency_are_fatal(self):
        payload = deepcopy(self.payload)
        payload["data"] = {"825": payload["data"][0]}
        with self.assertRaises(AuditError):
            self.normalize(payload)
        for quote in ([{"symbol": "EUR", "id": 2790}],
                      [self.payload["data"][0]["quote"][0]] * 2,
                      [{"symbol": "USD", "id": 999}]):
            payload = deepcopy(self.payload)
            payload["data"][0]["quote"] = quote
            with self.assertRaises(AuditError):
                self.normalize(payload)

    def test_missing_quote_is_partial_without_fabricated_zero(self):
        self.payload["data"][0]["quote"] = []
        rows, _, _ = self.normalize()
        self.assertIsNone(rows[0]["price_usd"])
        self.assertIn("missing_quote", rows[0]["quality_flags"])

    def test_stale_boundary_and_future_quote(self):
        quote = self.payload["data"][0]["quote"][0]
        quote["last_updated"] = "2026-01-05T11:55:00Z"
        self.assertNotIn("stale", self.normalize()[0][0]["quality_flags"])
        quote["last_updated"] = "2026-01-05T11:54:59Z"
        self.assertIn("stale", self.normalize()[0][0]["quality_flags"])
        quote["last_updated"] = "2026-01-05T11:54:59.500Z"
        row = self.normalize()[0][0]
        self.assertIn("stale", row["quality_flags"])
        self.assertEqual(row["quote_observed_at_utc"], "2026-01-05T11:54:59.500000Z")
        quote["last_updated"] = "2026-01-05T12:01:01Z"
        row = self.normalize()[0][0]
        self.assertIn("future_time", row["quality_flags"])
        self.assertIsNone(row["peg_deviation_bps"])

    def test_naive_or_invalid_time_is_not_inferred(self):
        for raw in ("2026-01-05T11:59:55", "not-a-date", None):
            self.payload["data"][0]["quote"][0]["last_updated"] = raw
            row = self.normalize()[0][0]
            self.assertIsNone(row["quote_observed_at_utc"])
            self.assertIsNone(row["peg_deviation_bps"])

    def test_nonfinite_json_and_invalid_quantities(self):
        with self.assertRaises(AuditError):
            decode_json(b'{"data": NaN}')
        for raw in ("NaN", "Infinity", -2, True, "1e9999"):
            self.payload["data"][0]["quote"][0]["price"] = raw
            self.assertIsNone(self.normalize()[0][0]["price_usd"])

    def test_macro_uses_coupon_equivalent_not_discount_and_preserves_date(self):
        macro, _ = normalize_treasury(self.macro, self.clock)
        self.assertEqual(macro["yield_pct_pa"], "4.00")
        self.assertEqual(macro["observation_date"], "2026-01-02")
        self.assertEqual(macro["age_calendar_days"], 3)
        self.assertIsNone(macro["observed_at_utc"])

    def test_macro_out_of_order_future_negative_and_empty(self):
        body = self.macro[0].body
        self.assertEqual(str(treasury_observation(body, self.clock)[0]), "2026-01-02")
        body = body.replace(b">4.00<", b">-0.25<")
        self.assertEqual(str(treasury_observation(body, self.clock)[1]), "-0.25")
        older_clock = datetime(2025, 12, 31, tzinfo=timezone.utc)
        self.assertIsNone(treasury_observation(body, older_clock))

    def test_macro_namespace_and_field_drift_are_visible_partial_failures(self):
        for body in (self.macro[0].body.replace(b"ROUND_B1_YIELD_13WK_2", b"NEW_FIELD"),
                     b"<feed xmlns='https://invalid.example' />",
                     b"<!DOCTYPE feed><feed/>"):
            receipt = Receipt("U.S. Treasury", "endpoint", body, None, self.receipt.loaded_at_utc)
            macro, issues = normalize_treasury([receipt], self.clock)
            self.assertEqual(macro["quality_status"], "partial")
            self.assertIsNone(macro["yield_pct_pa"])
            self.assertIn("macro_schema", {i["code"] for i in issues})

    def test_macro_calendar_age_and_previous_month_at_year_boundary(self):
        macro, _ = normalize_treasury(self.macro, datetime(2026, 1, 10, tzinfo=timezone.utc))
        self.assertIn("macro_stale", macro["quality_flags"])
        self.assertEqual(month_keys(self.clock), ("202601", "202512"))

    def test_partial_quotes_do_not_become_complete_factual_claims(self):
        clock, quotes, macro = load_fixture("missing-stale", assets=LEGACY_ASSETS)
        pack = build_pack(quotes, macro, clock, mode="fixture", assets=LEGACY_ASSETS)
        self.assertEqual(pack["quality"]["status"], "partial")
        self.assertFalse(any(c["asset_id"] is not None for c in pack["findings"]["claims"]))
        self.assertIsNone(pack["findings"]["analyst_interpretation"])

    def test_claim_pointers_resolve_to_the_exported_fields(self):
        pack = build_pack(self.receipt, self.macro, self.clock, mode="fixture", assets=LEGACY_ASSETS)
        documents = {"snapshot.json": {"records": pack["records"]}, "macro.json": pack["macro"]}
        for claim in pack["findings"]["claims"]:
            for pointer in claim["input_fields"]:
                filename, fragment = pointer.split("#", 1)
                value = documents[filename]
                for part in fragment.strip("/").split("/"):
                    value = value[int(part)] if isinstance(value, list) else value[part]
                self.assertIsNotNone(value)


if __name__ == "__main__":
    unittest.main()
