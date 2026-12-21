"""Pure source normalization with explicit identity, time and missingness rules."""

from datetime import date
from decimal import Decimal, InvalidOperation, localcontext
import xml.etree.ElementTree as ET

from .model import (ASSETS, AuditError, Rules, decode_json, decimal_text, decimal_value,
                    iso_utc, issue, timestamp, TREASURY_ENDPOINT)

ATOM = "http://www.w3.org/2005/Atom"
DATA = "http://schemas.microsoft.com/ado/2007/08/dataservices"
META = "http://schemas.microsoft.com/ado/2007/08/dataservices/metadata"
MACRO_FIELD = "ROUND_B1_YIELD_13WK_2"


def normalize_quotes(receipt, clock, rules=Rules(), *, synthetic=False, assets=ASSETS):
    payload = decode_json(receipt.body)
    if not isinstance(payload, dict) or not isinstance(payload.get("status"), dict):
        raise AuditError("invalid_schema", "CoinMarketCap API response lacks a success envelope.")
    status = payload["status"]
    # The public keyed operation was observed returning success as the string "0";
    # offline/keyless examples also use integer 0. Accept only these two values.
    error_code = status.get("error_code")
    if not ((type(error_code) is int and error_code == 0) or (type(error_code) is str and error_code == "0")):
        raise AuditError("provider_error", "CoinMarketCap API did not return a successful response.")
    data = payload.get("data")
    if not isinstance(data, list):
        raise AuditError("invalid_schema", "Expected a CoinMarketCap API v3 asset array.")
    expected = {asset_id: symbol for asset_id, symbol, _ in assets}
    index = {}
    for asset in data:
        if not isinstance(asset, dict) or type(asset.get("id")) is not int:
            raise AuditError("identity_mismatch", "An asset has no valid numeric identity.")
        asset_id = asset["id"]
        if asset_id not in expected or asset_id in index or asset.get("symbol") != expected[asset_id]:
            raise AuditError("identity_mismatch", "Returned asset identities do not match the selected universe.")
        index[asset_id] = asset
    if not index:
        raise AuditError("no_assets", "The source returned no requested assets.")

    records, issues = [], []
    for asset_id, symbol, name in assets:
        row_issues = []

        def flag(code, field, message, severity="warning"):
            item = issue(code, field, message, asset_id=asset_id, severity=severity)
            row_issues.append(item)
            issues.append(item)

        row = {"coinmarketcap_id": asset_id, "symbol": symbol, "name": name,
               "source": "CoinMarketCap API", "source_endpoint": receipt.endpoint,
               "source_api_version": "v3", "quote_currency": "USD",
               "price_unit": "USD/token", "supply_unit": "tokens",
               "volume_unit": "USD", "volume_window": "rolling 24 hours",
               "market_cap_unit": "USD", "reference_peg_usd": "1",
               "peg_deviation_unit": "basis points relative to USD 1",
               "retrieved_at_utc": receipt.retrieved_at_utc,
               "input_loaded_at_utc": receipt.loaded_at_utc,
               "circulating_supply_observed_at_utc": None,
               "data_kind": "synthetic" if synthetic else "live"}
        if synthetic:
            flag("synthetic_fixture", "record", "Independently authored synthetic demonstration data.", "info")
        flag("supply_time_unknown", "circulating_supply_observed_at_utc",
             "An independent circulating-supply observation time is not supplied.", "info")
        asset = index.get(asset_id)
        quote = {}
        if asset is None:
            flag("missing_asset", "record", f"{symbol} was requested but not returned.")
            asset = {}
        else:
            quotes = asset.get("quote")
            if not isinstance(quotes, list):
                raise AuditError("invalid_schema", "Expected the v3 quote array.")
            if len(quotes) > 1:
                raise AuditError("currency_mismatch", "Expected exactly one USD quote per returned asset.")
            if not quotes:
                flag("missing_quote", "quote", f"{symbol} has no quote observation.")
            else:
                quote = quotes[0]
                if not isinstance(quote, dict) or quote.get("symbol") != "USD":
                    raise AuditError("currency_mismatch", "Returned quote currency is not USD.")
                if "id" in quote and (type(quote["id"]) is not int or quote["id"] != 2781):
                    raise AuditError("currency_mismatch", "Returned USD identity does not match the currency contract.")

        for field, raw, positive in (
            ("price_usd", quote.get("price"), True),
            ("circulating_supply_tokens", asset.get("circulating_supply"), False),
            ("volume_24h_usd", quote.get("volume_24h"), False),
            ("market_cap_usd", quote.get("market_cap"), False),
        ):
            number = decimal_value(raw, positive=positive)
            row[field] = decimal_text(number)
            if number is None and asset:
                flag("missing_value" if raw is None else "invalid_value", field,
                     f"{symbol}: {field} is unavailable or invalid; it is not zero-filled.")

        for field, raw in (("quote_observed_at_utc", quote.get("last_updated")),
                           ("asset_record_updated_at_utc", asset.get("last_updated"))):
            parsed = timestamp(raw)
            row[field] = iso_utc(parsed) if parsed else None
            if parsed is None and asset:
                flag("missing_time" if raw is None else "invalid_time", field,
                     f"{symbol}: a valid timezone-aware {field} is unavailable.")
            elif parsed and (parsed - clock).total_seconds() > rules.future_tolerance_seconds:
                flag("future_time", field, f"{symbol}: {field} is beyond the future-time tolerance.")
        quote_time = timestamp(row["quote_observed_at_utc"])
        row["quote_age_seconds"] = int((clock - quote_time).total_seconds()) if quote_time else None
        if quote_time and (clock - quote_time).total_seconds() > rules.stale_seconds:
            flag("stale", "quote_observed_at_utc", f"{symbol}: the quote exceeds the configured freshness limit.")

        # A supplied price is preserved even if its timestamp is unusable, but a derived
        # reference deviation requires a usable timestamp and is never treated as fresh.
        invalid_quote_time = quote_time is None or any(
            i["code"] == "future_time" and i["field"] == "quote_observed_at_utc" for i in row_issues)
        price = decimal_value(row["price_usd"], positive=True)
        with localcontext() as context:
            context.prec = 80
            row["peg_deviation_bps"] = decimal_text((price - Decimal(1)) * Decimal(10000)) if price is not None and not invalid_quote_time else None
        row["quality_flags"] = sorted({item["code"] for item in row_issues})
        row["quality_status"] = "partial" if any(i["severity"] != "info" for i in row_issues) else "complete"
        records.append(row)

    credit = status.get("credit_count")
    if credit is not None and (type(credit) is not int or credit < 0):
        raise AuditError("invalid_schema", "CoinMarketCap API credit metadata is invalid.")
    provider_time = timestamp(status.get("timestamp"))
    metadata = {"credit_count": credit, "provider_response_at_utc": iso_utc(provider_time) if provider_time else None}
    return records, issues, metadata


def treasury_observation(body, clock):
    if b"<!DOCTYPE" in body.upper() or b"<!ENTITY" in body.upper():
        raise AuditError("macro_schema", "Treasury XML contains unsupported declarations.")
    try:
        root = ET.fromstring(body)
    except (ET.ParseError, ValueError):
        raise AuditError("macro_schema", "Treasury returned invalid XML.") from None
    if root.tag != f"{{{ATOM}}}feed":
        raise AuditError("macro_schema", "Treasury XML feed namespace changed.")
    observations = []
    for entry in root.findall(f"{{{ATOM}}}entry"):
        properties = entry.find(f"{{{ATOM}}}content/{{{META}}}properties")
        if properties is None:
            raise AuditError("macro_schema", "Treasury entry namespaces or properties changed.")
        raw_date = properties.find(f"{{{DATA}}}QUOTE_DATE")
        raw_rate = properties.find(f"{{{DATA}}}{MACRO_FIELD}")
        if raw_date is None or raw_rate is None:
            raise AuditError("macro_schema", "The Treasury date or coupon-equivalent field is absent.")
        try:
            observation_date = date.fromisoformat((raw_date.text or "").split("T")[0])
        except ValueError:
            raise AuditError("macro_schema", "Treasury supplied an invalid observation date.") from None
        if raw_rate.get(f"{{{META}}}null") == "true" or not (raw_rate.text or "").strip():
            continue
        try:
            rate = Decimal(raw_rate.text)
        except InvalidOperation:
            raise AuditError("macro_schema", "Treasury supplied an invalid rate.") from None
        if not rate.is_finite() or abs(rate) > 10000:
            raise AuditError("macro_schema", "Treasury supplied a nonfinite or out-of-range rate.")
        if observation_date <= clock.date():
            observations.append((observation_date, rate))
    if not observations:
        return None
    latest = max(day for day, _ in observations)
    rates = {rate for day, rate in observations if day == latest}
    if len(rates) != 1:
        raise AuditError("macro_conflict", "Treasury supplied conflicting rates for one observation date.")
    return latest, rates.pop()


def normalize_treasury(receipts, clock, rules=Rules(), *, source_error=None):
    macro = {"source": "U.S. Treasury", "measure": "13-week Treasury bill coupon-equivalent yield",
             "source_endpoint": TREASURY_ENDPOINT, "source_query_parameters": None,
             "maturity": "13 weeks", "unit": "percent per year (annualized coupon-equivalent)",
             "source_field": MACRO_FIELD, "source_date_field": "QUOTE_DATE",
             "observation_date": None, "observed_at_utc": None, "yield_pct_pa": None,
             "retrieved_at_utc": None, "input_loaded_at_utc": None, "age_calendar_days": None,
             "role": "Separate macro context; not stablecoin yield or a comparable realized return.",
             "quality_flags": []}
    issues = []
    if source_error:
        issues.append(issue(source_error.code, "macro", str(source_error)))
    else:
        try:
            candidates = []
            for receipt in receipts:
                result = treasury_observation(receipt.body, clock)
                if result:
                    candidates.append((result[0], result[1], receipt))
            if candidates:
                observation_date, rate, chosen = max(candidates, key=lambda item: item[0])
                age = (clock.date() - observation_date).days
                macro.update(observation_date=observation_date.isoformat(), yield_pct_pa=decimal_text(rate),
                             retrieved_at_utc=chosen.retrieved_at_utc, age_calendar_days=age,
                             input_loaded_at_utc=chosen.loaded_at_utc,
                             source_query_parameters=chosen.public()["query_parameters"])
                if age > rules.macro_stale_days:
                    issues.append(issue("macro_stale", "macro", "Treasury context exceeds the configured calendar-age limit."))
            else:
                issues.append(issue("macro_missing", "macro", "No eligible Treasury observation was available in the bounded months."))
        except AuditError as error:
            issues.append(issue(error.code, "macro", str(error)))
    issues.append(issue("macro_time_unknown", "macro.observed_at_utc",
                        "Treasury supplies a calendar date, not an exact UTC observation/publication time.", severity="info"))
    macro["quality_flags"] = sorted({item["code"] for item in issues})
    macro["quality_status"] = "partial" if any(i["severity"] != "info" for i in issues) else "complete"
    return macro, issues
