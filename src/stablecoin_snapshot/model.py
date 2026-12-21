"""Shared constants, receipts, timestamps and explicit failure categories."""

from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from hashlib import sha256
from pathlib import Path
import json

CATALOG = json.loads(Path(__file__).with_name("assets.json").read_text(encoding="utf-8"))
ASSETS = tuple((asset["id"], asset["symbol"], asset["name"]) for asset in CATALOG["assets"])
QUOTE_ENDPOINT = "https://pro-api.coinmarketcap.com/v3/cryptocurrency/quotes/latest"
TREASURY_ENDPOINT = "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml"
QUESTION = "What do these USD-referenced assets show at this snapshot, and what needs checking before reuse?"
SCHEMA_VERSION = "1.1.0"
METHOD_VERSION = "1.1.0"
TEMPLATE_VERSION = "1.1.0"


class AuditError(Exception):
    """An expected failure with a safe, nonsecret public message."""

    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code


class SourceError(AuditError):
    """A bounded request failed without a usable response."""


@dataclass(frozen=True)
class Rules:
    stale_seconds: int = 300
    future_tolerance_seconds: int = 60
    macro_stale_days: int = 7

    def __post_init__(self):
        if any(type(n) is not int or n < 0 for n in self.__dict__.values()):
            raise AuditError("invalid_rules", "Freshness limits must be nonnegative integers.")


@dataclass(frozen=True)
class Receipt:
    source: str
    endpoint: str
    body: bytes
    retrieved_at_utc: str | None
    loaded_at_utc: str
    http_status: int | None = None
    attempts: int = 0
    query_parameters: dict | None = None

    def public(self):
        return {"source": self.source, "endpoint": self.endpoint,
                "retrieved_at_utc": self.retrieved_at_utc,
                "input_loaded_at_utc": self.loaded_at_utc,
                "response_sha256": sha256(self.body).hexdigest(),
                "http_status": self.http_status, "attempts": self.attempts,
                "query_parameters": {key: value for key, value in (self.query_parameters or {}).items()
                                     if key in {"id", "convert", "data", "field_tdr_date_value_month"}}}


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def iso_utc(value: datetime) -> str:
    return value.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def timestamp(value) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        return None
    return parsed.astimezone(timezone.utc)


def decimal_value(value, *, positive=False) -> Decimal | None:
    if isinstance(value, bool) or value is None or isinstance(value, (dict, list)):
        return None
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError):
        return None
    if not result.is_finite() or result < 0 or (positive and result == 0):
        return None
    if result.adjusted() > 30 or result.adjusted() < -30 or len(result.as_tuple().digits) > 38:
        return None
    return result


def decimal_text(value: Decimal | None) -> str | None:
    return None if value is None else format(value, "f")


def decode_json(body: bytes):
    def reject_constant(_):
        raise ValueError("Nonfinite JSON constant")

    try:
        return json.loads(body, parse_float=Decimal, parse_constant=reject_constant)
    except (ValueError, UnicodeError, RecursionError):
        raise AuditError("invalid_json", "The source returned invalid JSON.") from None


def issue(code, field, message, *, asset_id=None, severity="warning"):
    return {"code": code, "field": field, "asset_id": asset_id,
            "severity": severity, "message": message}
