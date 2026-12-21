"""Command-line entry point for offline and keyed live research packs."""

import argparse
import json
from pathlib import Path
import sys
import time
import webbrowser

from .export import ensure_new_directory, write_pack
from .model import AuditError, Rules, iso_utc, now_utc
from .pack import build_pack
from .sources import live_quotes, live_treasury, load_fixture, load_key
from .themes import THEMES
from .universe import select_assets


def parser():
    value = argparse.ArgumentParser(description="Create a dated stablecoin research pack with a report, editable slides and data exports.")
    mode = value.add_mutually_exclusive_group()
    mode.add_argument("--mode", choices=("fixture", "live"), default="fixture")
    mode.add_argument("--sample", action="store_const", const="fixture", dest="mode",
                      default=argparse.SUPPRESS, help="Run the offline synthetic sample without an API key.")
    display = value.add_mutually_exclusive_group()
    display.add_argument("--json", action="store_true", help="Print a machine-readable run receipt (also the default when piped).")
    display.add_argument("--human", action="store_true", help="Print a readable artifact summary (also the default in a terminal).")
    value.add_argument("--symbols", nargs="+", help="Select reviewed symbols, comma- or space-separated; defaults to all ten.")
    value.add_argument("--list-assets", action="store_true", help="List reviewed asset identities offline and exit.")
    value.add_argument("--scenario", choices=("baseline", "missing-stale"), default="baseline")
    value.add_argument("--theme", choices=tuple(THEMES), default="research-light")
    value.add_argument("--output", type=Path, help="New output directory; defaults to a unique directory under out/.")
    value.add_argument("--env-file", type=Path, default=Path(".env"), help="Local live-only key file; environment takes precedence.")
    value.add_argument("--stale-seconds", type=int, default=300)
    value.add_argument("--macro-stale-days", type=int, default=7)
    value.add_argument("--commentary-file", type=Path, help="Optional UTF-8 analyst commentary; not verified by the tool.")
    value.add_argument("--open", action="store_true", help="Open the completed local HTML report in the default browser.")
    return value


def human_summary(result, artifacts):
    """Describe a published pack, without pretending staged writes were live progress."""
    sample = result["mode"] == "fixture"
    label = "Sample pack" if sample else "Live research pack"
    state = "ready" if result["status"] == "complete" else "ready with data warnings"
    print(f"{label} {state}" + (" · synthetic data" if sample else ""))
    print()
    try:
        "✓".encode(getattr(sys.stdout, "encoding", None) or "utf-8")
        check = "✓"
    except UnicodeEncodeError:
        check = "[ok]"
    for name in artifacts:
        print(f"  {check} {name}")
    print()
    print(f"{result['asset_count']} assets · {result['artifact_count']} files · {result['elapsed_seconds']:.3f} s")
    if sample:
        print("API credits: 0 · offline sample, no network requests")
    elif result["reported_api_credits"] is None:
        print("CoinMarketCap API credits: not reported by the provider")
    else:
        print(f"CoinMarketCap API reported credits: {result['reported_api_credits']}")
    if result["warnings"]:
        print(f"Data warnings: {result['warnings']} · review quality.json before reuse")
    print(f"Open: {result['report']}")


def main(argv=None):
    args = parser().parse_args(argv)
    started = time.monotonic()
    try:
        assets = select_assets(args.symbols)
        if args.list_assets:
            if args.human or (not args.json and sys.stdout.isatty()):
                for asset_id, symbol, name in assets:
                    print(f"{symbol:<7} {asset_id:<7} {name}")
            else:
                print(json.dumps({"assets": [{"coinmarketcap_id": asset_id, "symbol": symbol, "name": name} for asset_id, symbol, name in assets]}))
            return 0
        rules = Rules(stale_seconds=args.stale_seconds, macro_stale_days=args.macro_stale_days)
        if args.mode == "live" and args.scenario != "baseline":
            raise AuditError("fixture_option_in_live", "A synthetic scenario cannot be selected in live mode.")
        output = args.output or Path("out") / f"{args.mode}-{now_utc().strftime('%Y%m%dT%H%M%SZ')}-{time.monotonic_ns() % 1000000:06d}"
        output = output.expanduser().absolute()
        ensure_new_directory(output)
        author_text = None
        if args.commentary_file:
            if args.commentary_file.stat().st_size > 12000:
                raise AuditError("commentary_too_large", "Limit analyst commentary to 12,000 UTF-8 bytes.")
            author_text = args.commentary_file.read_text(encoding="utf-8").strip() or None
        macro_error = None
        if args.mode == "fixture":
            clock, quotes, treasury = load_fixture(args.scenario, assets=assets)
        else:
            key = load_key(args.env_file)
            quotes = live_quotes(key, assets=assets)
            clock = now_utc()
            # Validate the authenticated market response before requesting macro data.
            from .normalize import normalize_quotes
            normalize_quotes(quotes, clock, rules, assets=assets)
            try:
                treasury = live_treasury(clock)
            except AuditError as error:
                treasury, macro_error = [], error
        pack = build_pack(quotes, treasury, clock, mode=args.mode, scenario=args.scenario,
                          theme=args.theme, rules=rules, macro_error=macro_error, commentary=author_text, assets=assets)
        write_pack(pack, output)
        exit_code = 2 if pack["quality"]["status"] == "partial" else 0
        try:
            display_output = output.relative_to(Path.cwd())
        except ValueError:
            display_output = output
        result = {"status": pack["quality"]["status"], "mode": args.mode,
                  "data_kind": pack["metadata"]["data_kind"], "run_id": pack["metadata"]["run_id"], "asset_count": len(assets),
                  "report": str(display_output / "report.html"), "output_directory": str(display_output),
                  "artifact_count": len(list(output.iterdir())),
                  "reported_api_credits": 0 if args.mode == "fixture" else pack["manifest"]["coinmarketcap"]["credit_count"],
                  "warnings": pack["quality"]["warning_count"],
                  "elapsed_seconds": round(time.monotonic() - started, 3), "exit_code": exit_code}
        if args.human or (not args.json and sys.stdout.isatty()):
            primary = ("report.html", "presentation.pptx", "snapshot.png", "snapshot.svg", "snapshot.csv", "snapshot.json")
            remaining = sorted(item.name for item in output.iterdir() if item.name not in primary)
            human_summary(result, [*primary, *remaining])
        else:
            print(json.dumps(result))
        if args.open:
            webbrowser.open((output / "report.html").as_uri())
        return exit_code
    except AuditError as error:
        print(json.dumps({"status": "error", "error_code": error.code, "message": str(error)}), file=sys.stderr)
    except (OSError, UnicodeError):
        print(json.dumps({"status": "error", "error_code": "local_io_error", "message": "A local file could not be read or written. Check paths and permissions."}), file=sys.stderr)
    except Exception:
        # Provider payloads and environment values never enter unexpected-error logs.
        print(json.dumps({"status": "error", "error_code": "render_or_runtime_error", "message": "The research pack could not be completed. No complete pack was published; run offline tests and check local dependencies."}), file=sys.stderr)
    return 1
