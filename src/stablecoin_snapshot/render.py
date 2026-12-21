"""Local figures and readable report/article documents from one checked pack."""

from decimal import Decimal
from html import escape
import textwrap

from .model import QUESTION
from .pack import LIMITATIONS, compact_number, display_number
from .themes import THEMES


def badge(pack):
    return "SYNTHETIC DEMONSTRATION" if pack["metadata"]["mode"] == "fixture" else "LIVE SNAPSHOT"


def warnings(pack):
    return [item for item in pack["quality"]["issues"] if item["severity"] != "info"]


def commentary(pack):
    return pack["findings"]["analyst_interpretation"] or "Author input required. Add a supported interpretation after reviewing the observations and limitations."


def render_figure(pack, directory):
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt

    theme = THEMES[pack["metadata"]["theme"]]
    count = len(pack["records"])
    dense = count > 5
    with plt.rc_context({"font.family": "DejaVu Sans", "svg.fonttype": "path",
                         "axes.unicode_minus": False, "font.size": 13}):
        fig = plt.figure(figsize=(16, 9), dpi=100, facecolor="white")
        fig.text(.055, .94, "STABLECOIN SNAPSHOT / REFERENCE PRICE", fontsize=12,
                 color="#" + theme["muted"], weight="bold")
        fig.text(.055, .875, "Price deviation from a USD 1 reference", fontsize=26,
                 color="#" + theme["ink"], weight="bold")
        fig.text(.055, .825, f"{badge(pack)}  |  DRAFT  |  Evaluated {pack['metadata']['evaluation_as_of_utc']}",
                 fontsize=11, color="#" + theme["muted"])
        axis = fig.add_axes((.11, .33, .57, .41))
        values = [abs(float(r["peg_deviation_bps"])) for r in pack["records"] if r["peg_deviation_bps"] is not None]
        span = max(values + [4]) * 1.4
        axis.set_xlim(-span, span)
        axis.set_ylim(-.6, count - .4)
        axis.invert_yaxis()
        axis.set_yticks(range(count), [r["symbol"] for r in pack["records"]], fontsize=12 if dense else 15, color="#" + theme["ink"])
        axis.set_xlabel("Basis points from USD 1  /  1 bp = 0.01%", labelpad=16, color="#" + theme["muted"])
        axis.set_axisbelow(True)
        axis.xaxis.grid(True, color="#" + theme["line"], linewidth=.8)
        axis.axvline(0, color="#" + theme["ink"], linewidth=1)
        for spine in axis.spines.values():
            spine.set_visible(False)
        axis.tick_params(axis="both", length=0)
        fig.text(.74, .75, "USD QUOTE / DATA STATUS", fontsize=10, color="#" + theme["muted"], weight="bold")
        for index, row in enumerate(pack["records"]):
            value = row["peg_deviation_bps"]
            partial = row["quality_status"] != "complete"
            if value is not None:
                axis.barh(index, float(value), height=.34, color="#" + theme["accent"],
                          edgecolor="#" + theme["ink"], linewidth=.5,
                          hatch="///" if partial else None, alpha=.5 if partial else 1)
                label_x = float(value) + (span * .035 if float(value) >= 0 else -span * .035)
                axis.text(label_x, index, display_number(value), va="center",
                          ha="left" if float(value) >= 0 else "right", fontsize=12, color="#" + theme["ink"])
            else:
                axis.text(0, index, "  Unavailable", va="center", fontsize=12, color="#" + theme["muted"])
            position_y = .33 + .41 * (1 - (index + .6) / (count + .2))
            fig.text(.74, position_y + (.003 if dense else .012), "USD " + display_number(row["price_usd"], 6)
                     if row["price_usd"] is not None else "Quote unavailable", fontsize=12 if dense else 15, color="#" + theme["ink"])
            visible_flags = [f for f in row["quality_flags"] if f not in ("supply_time_unknown", "synthetic_fixture")]
            fig.text(.74, position_y - (.02 if dense else .025), textwrap.fill(" / ".join(visible_flags), 34) if visible_flags else "Quote checks passed",
                     fontsize=8 if dense else 10, color="#" + theme["muted"])
        fig.text(.055, .20 if dense else .185, "SOURCE OBSERVATIONS (UTC)", fontsize=10, color="#" + theme["muted"], weight="bold")
        for index, row in enumerate(pack["records"]):
            fig.text(.055 + (index // 5) * .32 if dense else .055,
                     .17 - (index % 5) * .025 if dense else .153 - index * .025,
                     f"{row['symbol']}  {row['quote_observed_at_utc'] or 'observation time unavailable'}", fontsize=8 if dense else 10, color="#" + theme["muted"])
        note_x = .70 if dense else .50
        fig.text(note_x, .153, "Source: CoinMarketCap API / v3 latest quotes", fontsize=8 if dense else 10, color="#" + theme["muted"])
        fig.text(note_x, .123, "Missing values are not zero. Hatched bars carry data warnings.", fontsize=7 if dense else 10, color="#" + theme["muted"])
        fig.text(note_x, .093, "A snapshot does not establish stability or reserve health.", fontsize=8 if dense else 10, color="#" + theme["muted"])
        fig.text(.055, .033, f"Run {pack['metadata']['run_id']}  |  Generated {pack['metadata']['generated_at_utc']}",
                 fontsize=9, color="#" + theme["muted"])
        fig.savefig(directory / "snapshot.png", dpi=100, metadata={"Software": "Stablecoin Snapshot Audit", "Description": pack["metadata"]["run_id"]})
        fig.savefig(directory / "snapshot.svg", metadata={"Date": pack["metadata"]["generated_at_utc"], "Description": "CoinMarketCap API; " + pack["metadata"]["run_id"]})
        plt.close(fig)


def markdown_report(pack, *, article=False):
    m = pack["metadata"]
    heading = "Stablecoin research article — draft" if article else "Stablecoin snapshot — executive brief"
    lines = [f"# {heading}", "", f"**{badge(pack)} · DRAFT**", "",
             f"Question: {QUESTION}", "", f"Run: `{m['run_id']}`  ",
             f"Evaluated: {m['evaluation_as_of_utc']}  ", f"Generated: {m['generated_at_utc']}", "",
             "## What the checked observations show", ""]
    if pack["findings"]["claims"]:
        for claim in pack["findings"]["claims"]:
            lines.append(f"- **{claim['claim_id']}** — {claim['text']} Source: {claim['source']}.")
    else:
        lines.append("No complete descriptive claim passed the configured checks. Inspect the data issues below.")
    lines += ["", "## Reference-price figure", "", "![Price deviation from the USD 1 reference; source, dates and data warnings are inside the figure.](snapshot.png)", "",
              "Source: CoinMarketCap API. Basis points relative to USD 1; this is a point-in-time comparison, not historical peg stability.", "",
              "## Selected observations", "",
              "| Asset | USD/token | Supply (tokens) | Volume (USD, rolling 24h) | Market cap (USD) | Quote time (UTC) | Data status |",
              "| --- | ---: | ---: | ---: | ---: | --- | --- |"]
    for row in pack["records"]:
        flags = ", ".join(f for f in row["quality_flags"] if f not in ("synthetic_fixture", "supply_time_unknown")) or "Complete quote checks"
        lines.append(f"| {row['symbol']} | {display_number(row['price_usd'], 6)} | {row['circulating_supply_tokens'] or 'Unavailable'} | {row['volume_24h_usd'] if row['volume_24h_usd'] is not None else 'Unavailable'} | {row['market_cap_usd'] if row['market_cap_usd'] is not None else 'Unavailable'} | {row['quote_observed_at_utc'] or 'Unavailable'} | {flags} |")
    lines += ["", "## Analyst interpretation — author review required", "", commentary(pack), "",
              "Author-supplied interpretation is not verified by this tool. Manual edits do not update other exports.", "",
              "## Data issues", ""]
    lines += [f"- {item['message']} ({item['code']}; {item['field']})" for item in warnings(pack)] or ["No warning-level issues under the declared operational rules. This is not a financial-risk assessment."]
    macro = pack["macro"]
    lines += ["", "## Separate macro context", "",
              f"13-week Treasury bill coupon-equivalent yield: {display_number(macro['yield_pct_pa'])}% per year." if macro["yield_pct_pa"] is not None else "Treasury context is unavailable.",
              f"Observation calendar date: {macro['observation_date'] or 'unavailable'}. Exact observation/publication time is unknown.",
              "Source: U.S. Treasury; this is not stablecoin yield or a comparable realized return.", "",
              "## Methodology and limitations", "",
              "Signed price deviation = (price_usd / 1 - 1) × 10,000. Missing/invalid values remain null. Raw financial values are decimal strings in JSON; CSV nulls are blank. Display rounding uses ROUND_HALF_UP.", ""]
    lines += [f"- {item}" for item in LIMITATIONS]
    lines += ["", "## Sources and reproduction", "",
              "- [CoinMarketCap API documentation](https://coinmarketcap.com/api/documentation/)",
              "- [U.S. Treasury daily interest-rate feed](https://home.treasury.gov/treasury-daily-interest-rate-xml-feed)",
              "- [Data CSV](snapshot.csv), [data JSON](snapshot.json), [claim lineage](findings.json), [quality rules/issues](quality.json), [run manifest](manifest.json).", "",
              f"Tool version: {m['tool_version']}; source revision: `{pack['manifest']['source_revision']}`.", "",
              "```bash",
              f"python run.py --mode {m['mode']} --symbols {','.join(m['selected_symbols'])}" + (f" --scenario {m['scenario']}" if m['mode'] == 'fixture' else '') + f" --theme {m['theme']} --stale-seconds {pack['quality']['rules']['stale_seconds']} --macro-stale-days {pack['quality']['rules']['macro_stale_days']} --output out/reproduction",
              "```", "",
              "Reproduce with the recorded mode, scenario, rules and theme in manifest.json. A later live request observes a new snapshot; raw live data is not redistributed by this repository.", ""]
    if article:
        # An article draft leads with its question and evidence, leaving the full
        # observation table to the accompanying executive brief and data export.
        start = lines.index("## Selected observations")
        end = lines.index("## Analyst interpretation — author review required")
        lines[start:end] = ["## Scope of the evidence", "",
                            f"This draft describes one {len(pack['records'])}-asset snapshot using CoinMarketCap API quotes. A separately dated official Treasury bill quote supplies supporting macro context. The source definitions, timing checks and unresolved data issues constrain the interpretation.", "",
                            "The accompanying executive brief and CSV contain the complete observation table. The chart and claims above can be reused with their source notes and timestamps intact.", ""]
    return "\n".join(lines)


def render_documents(pack, directory):
    (directory / "report.md").write_text(markdown_report(pack), encoding="utf-8")
    (directory / "article.md").write_text(markdown_report(pack, article=True), encoding="utf-8")
    theme = THEMES[pack["metadata"]["theme"]]
    e = escape
    m = pack["metadata"]
    rows = []
    for row in pack["records"]:
        flags = [f for f in row["quality_flags"] if f not in ("supply_time_unknown", "synthetic_fixture")]
        status = "Check data" if flags else "Quote checks passed"
        rows.append(f"""<tr><th scope="row">{e(row['symbol'])}<small>CoinMarketCap ID {row['coinmarketcap_id']}</small></th>
<td>{display_number(row['price_usd'], 6)}<small>USD / token</small></td>
<td>{display_number(row['peg_deviation_bps'])}<small>basis points</small></td>
<td>{compact_number(row['circulating_supply_tokens'])}<small>tokens</small></td>
<td>{compact_number(row['volume_24h_usd'])}<small>USD · rolling 24 hours</small></td>
<td>{compact_number(row['market_cap_usd'])}<small>USD</small></td>
<td><span class="{'attention' if flags else 'status'}">{status}</span><small>{e(', '.join(flags))}</small><small>{e(row['quote_observed_at_utc'] or 'Quote time unavailable')}</small></td></tr>""")
    warning_items = "".join(f"<li>{e(item['message'])} <code>{e(item['code'])}</code></li>" for item in warnings(pack))
    warning_panel = f'<ul>{warning_items}</ul>' if warning_items else '<p>No warning-level issues under the declared rules. This checks data usability, not financial risk.</p>'
    claims = "".join(f"<li><span class=claim>{e(claim['claim_id'])}</span>{e(claim['text'])}</li>" for claim in pack["findings"]["claims"])
    if not claims:
        claims = "<li>No complete claim passed the checks. Review the data issues before reuse.</li>"
    limits = "".join(f"<li>{e(item)}</li>" for item in LIMITATIONS)
    macro = pack["macro"]
    macro_value = display_number(macro["yield_pct_pa"]) + "% per year" if macro["yield_pct_pa"] is not None else "Unavailable"
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="referrer" content="no-referrer"><title>Stablecoin research brief · {e(m['run_id'])}</title>
<style>
:root{{--ink:#{theme['ink']};--muted:#{theme['muted']};--accent:#{theme['accent']};--soft:#{theme['soft']};--line:#{theme['line']};--warning:#{theme['warning']}}}
*{{box-sizing:border-box}}body{{margin:0;background:#f6f7fa;color:var(--ink);font:16px/1.6 Arial,Helvetica,sans-serif}}a{{color:var(--accent)}}
.masthead{{background:var(--ink);color:#fff;padding:18px max(24px,calc((100vw - 1200px)/2));font-size:13px;letter-spacing:.08em}}
main{{max-width:1250px;margin:auto;padding:38px 24px 60px}}header{{padding:8px 0 24px}}h1{{font-size:clamp(28px,4vw,44px);line-height:1.15;letter-spacing:-.03em;margin:16px 0}}h2{{font-size:22px;margin:0 0 14px}}h3{{margin:0 0 8px;font-size:16px}}
.eyebrow{{font-size:12px;font-weight:bold;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}}.badge{{display:inline-block;border:1px solid var(--accent);border-radius:4px;padding:4px 9px;color:var(--accent);font-size:11px;font-weight:bold;letter-spacing:.06em}}
.lead{{max-width:900px;color:var(--muted);font-size:18px}}.meta{{display:flex;flex-wrap:wrap;gap:12px 32px;font-size:13px;color:var(--muted)}}.meta strong{{display:block;color:var(--ink)}}
.exports{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:12px 0 28px}}.export{{display:block;padding:18px 20px;text-decoration:none;background:#fff;border:1px solid var(--line);border-radius:8px}}.export:hover{{border-color:var(--accent)}}.export strong{{display:block;font-size:16px}}.export span{{color:var(--muted);font-size:13px}}
section{{background:#fff;border:1px solid var(--line);border-radius:8px;padding:26px;margin:20px 0}}.grid{{display:grid;grid-template-columns:1.4fr 1fr;gap:20px}}.grid section{{margin:0}}.count{{font-size:36px;font-weight:bold;line-height:1.2}}.caption{{font-size:13px;color:var(--muted)}}
.table-wrap{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:14px}}th,td{{text-align:left;padding:16px 12px;border-bottom:1px solid var(--line);vertical-align:top}}thead th{{font-size:11px;letter-spacing:.04em;text-transform:uppercase;background:var(--soft)}}tbody th{{font-size:16px}}small{{display:block;color:var(--muted);font-size:11px;font-weight:normal;margin-top:4px}}.status,.attention{{font-size:12px;font-weight:bold}}.attention{{color:var(--warning)}}
.observations{{padding-left:22px}}.observations li{{margin:14px 0}}.claim{{display:inline-block;margin-right:8px;color:var(--muted);font:11px monospace}}.interpretation{{white-space:pre-wrap;background:var(--soft);padding:18px;border-radius:4px}}figure{{margin:0}}figure img{{display:block;width:100%;height:auto}}code{{font-size:12px;overflow-wrap:anywhere}}summary{{cursor:pointer;font-weight:bold}}footer{{color:var(--muted);font-size:12px;margin-top:30px;overflow-wrap:anywhere}}.sources a{{margin-right:14px}}a:focus-visible,summary:focus-visible{{outline:3px solid var(--accent);outline-offset:3px}}
@media(max-width:850px){{.exports,.grid{{grid-template-columns:1fr}}section{{padding:18px}}}}@media print{{body{{background:#fff}}main{{max-width:none;padding:0}}.masthead{{padding:10px}}.exports{{display:none}}section{{break-inside:avoid;border:0;padding:16px 0}}a{{color:inherit}}details{{display:block}}}}
</style></head><body><div class="masthead">PUBLIC DATA RESEARCH / POWERED BY THE CoinMarketCap API</div><main>
<header><span class="badge">{badge(pack)} · DRAFT</span><h1>Stablecoin research brief</h1><p class="lead">{e(QUESTION)}</p>
<div class="meta"><div>Evaluation clock<strong>{e(m['evaluation_as_of_utc'])}</strong></div><div>Generated (UTC)<strong>{e(m['generated_at_utc'])}</strong></div><div>Universe<strong>{e(' · '.join(m['selected_symbols']))}</strong></div><div>Data usability<strong>{e(pack['quality']['status'].upper())}</strong></div></div></header>
<nav class="exports" aria-label="Research pack exports"><a class="export" href="presentation.pptx" download><strong>Present in a meeting ↗</strong><span>Five slides · editable PowerPoint</span></a><a class="export" href="article.md" download><strong>Prepare an article ↗</strong><span>Editable draft · author interpretation required</span></a><a class="export" href="snapshot.csv" download><strong>Continue in Excel ↗</strong><span>CSV · source dates, units and flags</span></a></nav>
<div class="grid"><section><div class="eyebrow">Checked descriptive observations</div><ul class="observations">{claims}</ul><p class="caption">These statements describe supplied observations. No trend, recommendation or reserve-health conclusion is generated.</p></section><section><div class="eyebrow">Data issues to review</div><div class="count">{pack['quality']['warning_count']}</div>{warning_panel}<p class="caption">Freshness: {pack['quality']['rules']['stale_seconds']} seconds for quotes; {pack['quality']['rules']['macro_stale_days']} calendar days for macro context. Independent supply time is unknown.</p><a href="quality.json">Inspect quality details</a></section></div>
<section><h2>Selected market observations</h2><p class="caption">Compact values are display-rounded. The CSV/JSON preserve raw decimal values. Circulating supply, market cap and volume have different meanings.</p><div class="table-wrap"><table><thead><tr><th>Asset</th><th>Quote</th><th>USD 1 deviation</th><th>Reported supply</th><th>Reported volume</th><th>Market cap</th><th>Checks / source time</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div></section>
<section><h2>Reference-price comparison</h2><figure><img src="snapshot.svg" alt="Selected-asset signed price deviations from the USD 1 reference; missing and stale observations are labeled."><figcaption class="caption">Source: CoinMarketCap API. Point-in-time price observations; a price reference is not a redemption guarantee.</figcaption></figure><p><a href="snapshot.png" download>Download PNG</a> · <a href="snapshot.svg" download>Download SVG</a></p></section>
<section><h2>Analyst interpretation</h2><p class="caption">{e(pack['findings']['interpretation_status'].replace('_', ' '))}. Author commentary is separate from calculated observations.</p><div class="interpretation">{e(commentary(pack))}</div><p class="caption">Edit the article or presentation in your usual application. Edits do not automatically update other formats.</p></section>
<section><div class="eyebrow">Supporting macro context</div><h2>13-week U.S. Treasury bill</h2><div class="count">{macro_value}</div><p>Annualized coupon-equivalent quote · observation date {e(macro['observation_date'] or 'unavailable')}</p><p class="caption">Source: U.S. Treasury. Date-only observation; exact publication time is unknown. This is separate context, not stablecoin yield. Flags: {e(', '.join(macro['quality_flags']))}.</p></section>
<section><details><summary>Methodology, sources and limitations</summary><p>Signed price deviation = (price / USD 1 − 1) × 10,000. Missing data remains null. Operational data checks do not certify investment safety.</p><ul>{limits}</ul><div class="sources"><a href="https://coinmarketcap.com/api/documentation/">CoinMarketCap API documentation</a><a href="https://home.treasury.gov/treasury-daily-interest-rate-xml-feed">U.S. Treasury feed</a></div><p><a href="manifest.json">Run manifest</a> · <a href="findings.json">Claim lineage</a> · <a href="snapshot.json">JSON records</a> · <a href="report.md">Markdown brief</a></p></details></section>
<footer>Run {e(m['run_id'])} · Method {e(m['methodology_version'])} · Template {e(m['template_version'])} · Theme {e(theme['name'])}<br>Source revision {e(pack['manifest']['source_revision'])}<br>Public-source research draft. Review source-data terms before external redistribution. No background refresh, tracking or remote chart service.</footer>
</main></body></html>"""
    (directory / "report.html").write_text(html, encoding="utf-8")
