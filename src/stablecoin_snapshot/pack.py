"""One checked research pack supplies every downstream presentation format."""

from dataclasses import asdict
from decimal import Decimal, ROUND_HALF_UP, localcontext
from hashlib import sha256
from importlib.metadata import version
from pathlib import Path
import uuid

from . import __version__
from .model import (ASSETS, METHOD_VERSION, QUESTION, SCHEMA_VERSION, TEMPLATE_VERSION,
                    QUOTE_ENDPOINT, TREASURY_ENDPOINT, Rules, iso_utc, now_utc, timestamp)
from .normalize import normalize_quotes, normalize_treasury
from .universe import quote_parameters

LIMITATIONS = [
    "The selected universe is not complete stablecoin-market coverage or an automatic market-cap ranking.",
    "One snapshot cannot establish a trend, depeg duration or historical peg stability.",
    "Reported trading volume is not order-book liquidity or execution depth.",
    "Reported circulating supply and market capitalization do not independently verify reserves.",
    "An independent circulating-supply observation time is unknown.",
    "A USD 1 price reference is not a redemption guarantee or solvency assessment.",
    "Treasury context has a separate calendar date; its annualized rate is not stablecoin yield.",
    "Freshness limits are configurable operational defaults, not financial risk grades or provider SLAs.",
    "All generated material is draft; analyst interpretation and publication require human review.",
]

DEFINITIONS = {
    "coinmarketcap_id": {"unit": "integer", "definition": "Stable numeric asset identity in the CoinMarketCap namespace."},
    "price_usd": {"unit": "USD/token", "window": "source quote instant", "definition": "Reported USD quote, not an executable price or redemption promise."},
    "circulating_supply_tokens": {"unit": "tokens", "window": "independent observation time unknown", "definition": "Reported circulating units; not independently verified reserves."},
    "volume_24h_usd": {"unit": "USD", "window": "rolling 24 hours as reported at quote time", "definition": "Reported trading volume, not market depth or payments activity."},
    "market_cap_usd": {"unit": "USD", "window": "provider quote record", "definition": "Provider-reported circulating market capitalization, not a reserve audit."},
    "peg_deviation_bps": {"unit": "basis points", "formula": "(price_usd / reference_peg_usd - 1) * 10000", "definition": "Signed price deviation from an explicit USD 1 reference; null for missing/invalid price or unusable quote time."},
    "reference_peg_usd": {"unit": "USD/token", "definition": "Fixed analytical reference of 1, not a contractual redemption value."},
    "quote_observed_at_utc": {"unit": "ISO 8601 UTC", "definition": "The USD quote's last_updated, normalized from a timezone-aware source timestamp."},
    "asset_record_updated_at_utc": {"unit": "ISO 8601 UTC", "definition": "The asset record's last_updated; not an independent supply measurement."},
    "retrieved_at_utc": {"unit": "ISO 8601 UTC or null", "definition": "Actual successful live response receipt; null for offline fixtures."},
    "input_loaded_at_utc": {"unit": "ISO 8601 UTC", "definition": "Actual input receipt/load time, distinct from source observation and fixture evaluation."},
    "yield_pct_pa": {"unit": "percent per year", "window": "Treasury observation calendar date", "definition": "13-week bill annualized coupon-equivalent yield, not the bank-discount measure."},
}


def display_number(value, places=2):
    if value is None:
        return "Unavailable"
    with localcontext() as context:
        context.prec = 80
        number = Decimal(str(value)).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
    return f"{number:,.{places}f}"


def compact_number(value):
    if value is None:
        return "Unavailable"
    number = Decimal(str(value))
    for divisor, suffix in ((Decimal("1e12"), "T"), (Decimal("1e9"), "B"), (Decimal("1e6"), "M")):
        if abs(number) >= divisor:
            return display_number(number / divisor) + suffix
    return display_number(number)


def source_revision():
    directory = Path(__file__).parent
    digest = sha256()
    for path in sorted(directory.rglob("*")):
        if path.is_file() and path.suffix in (".py", ".json", ".xml"):
            digest.update(path.relative_to(directory).as_posix().encode())
            digest.update(b"\0" + path.read_bytes() + b"\0")
    return "sha256:" + digest.hexdigest()


def build_pack(quote_receipt, treasury_receipts, clock, *, mode, scenario=None,
               theme="research-light", rules=Rules(), macro_error=None, commentary=None, assets=ASSETS):
    records, quote_issues, quote_metadata = normalize_quotes(quote_receipt, clock, rules, synthetic=mode == "fixture", assets=assets)
    macro, macro_issues = normalize_treasury(treasury_receipts, clock, rules, source_error=macro_error)
    issues = quote_issues + macro_issues
    generated = iso_utc(now_utc())
    run_id = f"{mode}-{now_utc().strftime('%Y%m%dT%H%M%SZ')}-{uuid.uuid4().hex[:8]}"
    metadata = {"schema_version": SCHEMA_VERSION, "methodology_version": METHOD_VERSION,
                "template_version": TEMPLATE_VERSION, "tool_version": __version__,
                "run_id": run_id, "mode": mode, "data_kind": "synthetic" if mode == "fixture" else "live",
                "draft_status": "draft", "generated_at_utc": generated,
                "evaluation_as_of_utc": iso_utc(clock), "scenario": scenario if mode == "fixture" else None,
                "theme": theme, "question": QUESTION, "selected_symbols": [symbol for _, symbol, _ in assets]}
    for row in records:
        row.update(run_id=run_id, generated_at_utc=generated,
                   evaluation_as_of_utc=metadata["evaluation_as_of_utc"], mode=mode,
                   schema_version=SCHEMA_VERSION, methodology_version=METHOD_VERSION)
    macro.update(run_id=run_id, mode=mode, data_kind=metadata["data_kind"], generated_at_utc=generated)
    findings = []
    for row in records:
        if row["peg_deviation_bps"] is not None and row["quality_status"] == "complete":
            findings.append({
                "claim_id": f"F-{row['coinmarketcap_id']}", "type": "descriptive_observation",
                "text": f"{row['symbol']} was quoted at USD {display_number(row['price_usd'], 6)} per token at {row['quote_observed_at_utc']}; its signed deviation from the USD 1 reference was {display_number(row['peg_deviation_bps'])} basis points.",
                "source": "CoinMarketCap API", "asset_id": row["coinmarketcap_id"],
                "input_fields": [f"snapshot.json#/records/{records.index(row)}/{field}" for field in
                                 ("price_usd", "quote_observed_at_utc", "peg_deviation_bps", "reference_peg_usd")],
                "calculation": DEFINITIONS["peg_deviation_bps"]["formula"],
            })
    if macro["yield_pct_pa"] is not None and macro["quality_status"] == "complete":
        findings.append({"claim_id": "F-TREASURY", "type": "separate_macro_context",
                         "text": f"The separate U.S. Treasury 13-week bill coupon-equivalent quote was {display_number(macro['yield_pct_pa'])}% per year on {macro['observation_date']}. This is not stablecoin yield.",
                         "source": "U.S. Treasury", "asset_id": None,
                         "input_fields": ["macro.json#/yield_pct_pa", "macro.json#/observation_date"]})
    degraded = any(item["severity"] != "info" for item in issues)
    quality = {**metadata, "status": "partial" if degraded else "complete",
               "warning_count": sum(item["severity"] != "info" for item in issues),
               "issues": issues, "rules": asdict(rules),
               "interpretation": "Data usability checks only; not an investment-risk or reserve-health grade."}
    figure = {"title": "Price deviation from a USD 1 reference",
              "unit": "basis points (1 basis point = 0.01%)", "reference": "USD 1 per token",
              "records": [{key: row[key] for key in ("coinmarketcap_id", "symbol", "price_usd", "peg_deviation_bps", "quote_observed_at_utc", "quality_status", "quality_flags")} for row in records]}
    return {"metadata": metadata, "records": records, "macro": macro, "quality": quality,
            "findings": {**metadata, "claims": findings, "analyst_interpretation": commentary,
                         "interpretation_status": "author_supplied_unverified" if commentary else "author_input_required",
                         "limitations": LIMITATIONS},
            "figure": figure,
            "manifest": {**metadata, "source_revision": source_revision(), "asset_universe": [{"coinmarketcap_id": asset_id, "symbol": symbol} for asset_id, symbol, _ in assets],
                         "sources": [quote_receipt.public()] + [r.public() for r in treasury_receipts],
                         "coinmarketcap": {**quote_metadata, "expected_credits_per_attempt": 1,
                                           "reported_credits_are_synthetic": mode == "fixture"},
                         "query_parameters": {"CoinMarketCap API": quote_parameters(assets),
                                              "U.S. Treasury": {"requests": [r.public()["query_parameters"] for r in treasury_receipts],
                                                                "policy": "Current month and at most one previous-month fallback"}},
                         "serialization": {"json_financial_quantities": "decimal strings", "csv_null": "empty field", "json_null": None,
                                           "numeric_input_bounds": "Nonnegative market quantities; positive price; at most 38 significant digits and adjusted exponent in [-30, 30]. Derived deviation uses decimal precision 80.",
                                           "display_rounding": "ROUND_HALF_UP; USD quotes 6 decimals, deviation/rates 2 decimals; raw decimal values retained",
                                           "csv_quality_flags": "semicolon separated", "macro_date": "calendar date, not exact UTC publication time"},
                         "freshness_rules": asdict(rules), "field_definitions": DEFINITIONS,
                         "limitations": LIMITATIONS,
                         "renderer_versions": {name: version(name) for name in ("matplotlib", "python-pptx")},
                         "artifact_fingerprints_exclude": "manifest.json itself to avoid a circular fingerprint"}}
