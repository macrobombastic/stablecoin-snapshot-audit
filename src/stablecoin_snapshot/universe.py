"""Resolve user-facing tickers to reviewed identities without another API request."""

from .model import ASSETS, AuditError


def select_assets(symbols=None):
    if symbols is None:
        return ASSETS
    tokens = [symbols] if isinstance(symbols, str) else symbols
    requested = [symbol.strip() for token in tokens for symbol in token.split(",")]
    if not requested or any(not symbol for symbol in requested):
        raise AuditError("invalid_symbols", "Select one to ten nonempty symbols from --list-assets.")
    if len(requested) > 10:
        raise AuditError("too_many_symbols", "Select at most ten symbols per research pack.")
    index = {symbol.casefold(): (asset_id, symbol, name) for asset_id, symbol, name in ASSETS}
    selected, seen = [], set()
    for symbol in requested:
        folded = symbol.casefold()
        if folded not in index:
            raise AuditError("unknown_symbol", "An unsupported symbol was supplied. Use --list-assets for the reviewed catalog.")
        if folded in seen:
            raise AuditError("duplicate_symbol", "Duplicate symbols are not allowed, including case variants.")
        selected.append(index[folded])
        seen.add(folded)
    return tuple(selected)


def quote_parameters(assets):
    return {"id": ",".join(str(asset_id) for asset_id, _, _ in assets), "convert": "USD"}
