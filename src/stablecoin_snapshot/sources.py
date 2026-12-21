"""Narrow public source acquisition; authentication never enters artifacts."""

from datetime import datetime
import json
import os
from pathlib import Path
import socket
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener

from .model import (ASSETS, AuditError, SourceError, Receipt, QUOTE_ENDPOINT,
                    TREASURY_ENDPOINT, decode_json, iso_utc, now_utc, timestamp)
from .universe import quote_parameters

MAX_BYTES = 2 * 1024 * 1024
TIMEOUT_SECONDS = 12


class NoRedirect(HTTPRedirectHandler):
    """Never forward a credential to a redirect target."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def load_key(env_file: Path) -> str:
    """Use environment first; parse one exact .env field without shell evaluation."""
    key = os.environ.get("COINMARKETCAP_API_KEY", "").strip()
    if not key and env_file.exists():
        try:
            if env_file.stat().st_size > 64 * 1024:
                raise AuditError("invalid_env", "The local environment file is too large.")
            matches = []
            for line in env_file.read_text(encoding="utf-8").splitlines():
                name, separator, value = line.strip().partition("=")
                if separator and name.strip() == "COINMARKETCAP_API_KEY":
                    value = value.strip()
                    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                        value = value[1:-1]
                    matches.append(value)
            if len(matches) > 1:
                raise AuditError("invalid_env", "The local environment file has duplicate key entries.")
            key = matches[0] if matches else ""
        except (OSError, UnicodeError):
            raise AuditError("invalid_env", "The local environment file could not be read.") from None
    if not key:
        raise AuditError("missing_key", "Set COINMARKETCAP_API_KEY locally before using live mode.")
    if len(key) > 256 or any(not (c.isascii() and (c.isalnum() or c in "-_")) for c in key):
        raise AuditError("invalid_key", "The local API key has invalid characters.")
    return key


def request_source(source, endpoint, params, *, key=None, opener=None, sleep=time.sleep):
    if endpoint not in (QUOTE_ENDPOINT, TREASURY_ENDPOINT) or (key and endpoint != QUOTE_ENDPOINT):
        raise SourceError("unsupported_endpoint", "This collector accepts only its declared source operations.")
    if set(params) - {"id", "convert", "data", "field_tdr_date_value_month"}:
        raise SourceError("unsupported_parameter", "The source query contains an undeclared parameter.")
    opener = opener or build_opener(NoRedirect())
    headers = {"Accept": "application/json" if key else "application/xml",
               "User-Agent": "StablecoinSnapshotAudit/0.1 public-research"}
    if key:
        headers["X-CMC_PRO_API_KEY"] = key
    request = Request(endpoint + "?" + urlencode(params), headers=headers)
    for attempt in (1, 2):
        try:
            with opener.open(request, timeout=TIMEOUT_SECONDS) as response:
                body = response.read(MAX_BYTES + 1)
                if len(body) > MAX_BYTES:
                    raise SourceError("response_too_large", f"{source} response exceeded the size limit.")
                stamp = iso_utc(now_utc())
                return Receipt(source, endpoint, body, stamp, stamp, response.status, attempt, dict(params))
        except HTTPError as error:
            status = error.code
            delay = 1.0
            retry_header = error.headers.get("Retry-After", "") if error.headers else ""
            error.close()
            if status in (401, 403):
                raise SourceError("not_authorized", f"{source} rejected authentication or plan access (HTTP {status}).") from None
            transient = status == 429 or 500 <= status <= 599
            if not transient or attempt == 2:
                code = "rate_limited" if status == 429 else "http_error"
                raise SourceError(code, f"{source} request failed (HTTP {status}).") from None
            if retry_header:
                try:
                    delay = max(0.0, float(retry_header))
                except ValueError:
                    # A long/date-form cooldown is not bypassed by an immediate retry.
                    raise SourceError("retry_deferred", f"{source} requested a later retry; run again later.") from None
                if not 0 <= delay <= 2:
                    raise SourceError("retry_deferred", f"{source} requested a later retry; run again later.") from None
            sleep(delay)
        except (URLError, TimeoutError, socket.timeout, OSError):
            if attempt == 2:
                raise SourceError("network_error", f"{source} could not be reached within the request bounds.") from None
            sleep(1.0)
    raise AssertionError("Unreachable request state")


def live_quotes(key, *, assets=ASSETS, fetch=request_source):
    return fetch("CoinMarketCap API", QUOTE_ENDPOINT,
                 quote_parameters(assets), key=key)


def month_keys(clock: datetime):
    previous_year = clock.year if clock.month > 1 else clock.year - 1
    previous_month = clock.month - 1 if clock.month > 1 else 12
    return (clock.strftime("%Y%m"), f"{previous_year:04d}{previous_month:02d}")


def live_treasury(clock, *, fetch=request_source):
    from .normalize import treasury_observation

    receipts = []
    for month in month_keys(clock):
        receipt = fetch("U.S. Treasury", TREASURY_ENDPOINT,
                        {"data": "daily_treasury_bill_rates", "field_tdr_date_value_month": month})
        receipts.append(receipt)
        if treasury_observation(receipt.body, clock) is not None:
            return receipts
    return receipts


def load_fixture(scenario="baseline", *, assets=ASSETS):
    """Load only packaged synthetic data. Never read a key or make a request."""
    directory = Path(__file__).with_name("fixtures")
    if scenario not in ("baseline", "missing-stale"):
        raise AuditError("invalid_scenario", "Unknown fixture scenario.")
    config = decode_json((directory / "context.json").read_bytes())
    clock = timestamp(config["evaluation_as_of_utc"])
    if clock is None:
        raise AuditError("invalid_fixture", "The fixture evaluation clock is invalid.")
    loaded = iso_utc(now_utc())
    payload = json.loads((directory / f"{scenario}.json").read_bytes())
    selected_ids = {asset_id for asset_id, _, _ in assets}
    payload["data"] = [asset for asset in payload["data"] if asset["id"] in selected_ids]
    quotes = Receipt("CoinMarketCap API", QUOTE_ENDPOINT,
                     json.dumps(payload).encode("utf-8"), None, loaded,
                     query_parameters=quote_parameters(assets))
    treasury = Receipt("U.S. Treasury", TREASURY_ENDPOINT,
                       (directory / "treasury.xml").read_bytes(), None, loaded,
                       query_parameters={"data": "daily_treasury_bill_rates", "field_tdr_date_value_month": "202601"})
    return clock, quotes, [treasury]
