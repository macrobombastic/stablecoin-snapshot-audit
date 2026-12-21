"""Five editable slides using native PowerPoint objects and embedded chart data."""

from decimal import Decimal
import math
import textwrap

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_DATA_LABEL_POSITION, XL_TICK_MARK, XL_TICK_LABEL_POSITION
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt

from .pack import LIMITATIONS, compact_number, display_number
from .model import timestamp
from .render import badge, commentary, warnings
from .themes import THEMES


def render_slides(pack, path):
    theme = THEMES[pack["metadata"]["theme"]]
    count = len(pack["records"])
    dense = count > 5
    presentation = Presentation()
    presentation.slide_width = Inches(13.333333)
    presentation.slide_height = Inches(7.5)
    presentation.core_properties.title = "Stablecoin research brief"
    presentation.core_properties.subject = pack["metadata"]["run_id"]
    presentation.core_properties.author = "Diogo Campos"
    presentation.core_properties.last_modified_by = "Diogo Campos"
    presentation.core_properties.created = timestamp(pack["metadata"]["generated_at_utc"])
    presentation.core_properties.modified = timestamp(pack["metadata"]["generated_at_utc"])
    presentation.core_properties.keywords = "CoinMarketCap API, public research, draft, " + pack["metadata"]["data_kind"]

    def color(key):
        return RGBColor.from_string(theme.get(key, key))

    def text(slide, x, y, width, height, content, *, size=18, ink="ink", bold=False, spacing=6):
        box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(width), Inches(height))
        frame = box.text_frame
        frame.word_wrap = True
        frame.margin_left = frame.margin_right = 0
        frame.margin_top = frame.margin_bottom = 0
        for index, line in enumerate(str(content).split("\n")):
            paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
            paragraph.text = line
            paragraph.font.name = "Arial"
            paragraph.font.size = Pt(size)
            paragraph.font.bold = bold
            paragraph.font.color.rgb = color(ink)
            paragraph.space_after = Pt(spacing)
        return box

    def rect(slide, x, y, width, height, fill="soft"):
        shape = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.RECTANGLE,
                                       Inches(x), Inches(y), Inches(width), Inches(height))
        shape.fill.solid()
        shape.fill.fore_color.rgb = color(fill)
        shape.line.fill.background()
        return shape

    def new_slide(title, eyebrow, number):
        slide = presentation.slides.add_slide(presentation.slide_layouts[6])
        rect(slide, 0, 0, 13.333333, .12, "accent")
        text(slide, .6, .35, 11.8, .25, eyebrow.upper(), size=11, ink="muted", bold=True)
        text(slide, .6, .82, 12.1, .6, title, size=30, bold=True)
        rect(slide, .6, 6.66, 12.1, .012, "line")
        text(slide, .6, 6.8, 11.8, .25,
             f"{badge(pack)}  |  DRAFT  |  {pack['metadata']['run_id']}", size=10, ink="muted")
        text(slide, .6, 7.12, 12.0, .2,
             f"Source: CoinMarketCap API / U.S. Treasury (separate context)  |  Generated {pack['metadata']['generated_at_utc']}  |  {number}/5", size=9, ink="muted")
        return slide

    def status_label(record):
        flags = set(record["quality_flags"]) - {"supply_time_unknown", "synthetic_fixture"}
        labels = []
        if any(flag.startswith("missing") for flag in flags):
            labels.append("Missing data")
        if any(flag.startswith("invalid") for flag in flags):
            labels.append("Invalid data")
        if "future_time" in flags:
            labels.append("Future time")
        if "stale" in flags:
            labels.append("Stale")
        return " / ".join(labels) or "Quote checks passed"

    slide = new_slide("Stablecoin research brief", "1 / Question and scope", 1)
    text(slide, .6, 1.75, 11.5, 1.25, pack["metadata"]["question"], size=27)
    rect(slide, .6, 3.35, 12.0, 1.3)
    text(slide, .85, 3.55, 11.4, .9,
         f"Selected: {' / '.join(pack['metadata']['selected_symbols'])}\nEvaluation clock: {pack['metadata']['evaluation_as_of_utc']}", size=18 if dense else 21)
    text(slide, .6, 5.05, 11.8, 1,
         "One descriptive snapshot. Human interpretation and review are required.\nThis dataset does not establish a weekly trend, reserve health or investment safety.", size=18, ink="muted")

    slide = new_slide("Selected market observations", "2 / Data and timing", 2)
    row_height = min(.8, (3.9 - .55) / count)
    table_shape = slide.shapes.add_table(count + 1, 6, Inches(.6), Inches(1.7), Inches(12.1), Inches(.55 + row_height * count))
    table = table_shape.table
    widths = [.9, 1.8, 1.55, 1.7, 1.7, 4.45]
    for column, width in zip(table.columns, widths):
        column.width = Inches(width)
    headers = ["Asset", "USD / token", "Supply\n(tokens)", "Volume\n(USD, 24h)", "Market cap\n(USD)", "Quote source time / status"]
    for index, heading in enumerate(headers):
        table.cell(0, index).text = heading
    for row_index, record in enumerate(pack["records"], 1):
        flags = [f for f in record["quality_flags"] if f not in ("supply_time_unknown", "synthetic_fixture")]
        values = [record["symbol"], display_number(record["price_usd"], 6),
                  compact_number(record["circulating_supply_tokens"]), compact_number(record["volume_24h_usd"]),
                  compact_number(record["market_cap_usd"]),
                  (record["quote_observed_at_utc"] or "Time unavailable") + (" | " if dense else "\n") + (status_label(record) if dense else (", ".join(flags) or "Quote checks passed"))]
        for column, value in enumerate(values):
            table.cell(row_index, column).text = value
    for row_index, row in enumerate(table.rows):
        row.height = Inches(.55 if row_index == 0 else row_height)
        for cell in row.cells:
            cell.fill.solid()
            cell.fill.fore_color.rgb = color("soft" if row_index == 0 else "paper")
            for paragraph in cell.text_frame.paragraphs:
                paragraph.font.name = "Arial"
                paragraph.font.size = Pt(11 if dense else (13 if row_index == 0 else 14))
                paragraph.font.color.rgb = color("ink")
                paragraph.font.bold = row_index == 0
    text(slide, .6, 5.85 if dense else max(4.5, 2.45 + row_height * count), 11.8, .65 if count > 3 else 1.1,
         "Display-rounded values; exact decimals are in snapshot.csv / snapshot.json.\nVolume is rolling 24-hour reported trading volume, not executable liquidity.\nIndependent circulating-supply observation time is unknown.", size=12 if count > 3 else 17, ink="muted", spacing=0 if count > 3 else 6)

    slide = new_slide("Price deviation from a USD 1 reference", "3 / Editable reference-price chart", 3)
    chart_data = CategoryChartData()
    chart_data.categories = [record["symbol"] for record in pack["records"]]
    values = [float(Decimal(record["peg_deviation_bps"])) if record["peg_deviation_bps"] is not None else None for record in pack["records"]]
    chart_data.add_series("Signed deviation (basis points)", values)
    chart = slide.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(.65), Inches(1.7), Inches(7.6), Inches(4.4), chart_data).chart
    chart.has_legend = False
    chart.has_title = False
    extent = max([abs(value) for value in values if value is not None] + [4]) * 1.5
    # Use a symmetric, whole-basis-point tick grid; raw observations stay unchanged.
    desired_step = extent / 3
    magnitude = 10 ** math.floor(math.log10(desired_step))
    step = next(candidate * magnitude for candidate in (1, 2, 5, 10)
                if candidate * magnitude >= desired_step)
    limit = math.ceil(extent / step) * step
    chart.value_axis.minimum_scale = -limit
    chart.value_axis.maximum_scale = limit
    chart.value_axis.major_unit = step
    chart.value_axis.has_major_gridlines = True
    chart.value_axis.major_tick_mark = XL_TICK_MARK.NONE
    chart.category_axis.major_tick_mark = XL_TICK_MARK.NONE
    chart.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.LOW
    chart.category_axis.tick_labels.font.size = Pt(12 if dense else 15)
    chart.value_axis.tick_labels.font.size = Pt(12)
    chart.value_axis.tick_labels.number_format = "0;-0;0"
    chart.value_axis.tick_labels.number_format_is_linked = False
    series = chart.series[0]
    # Explicit negative fill and numeric sections preserve signed bars/labels in
    # the tested LibreOffice import path as well as native PowerPoint data.
    series.invert_if_negative = False
    series.format.fill.solid()
    series.format.fill.fore_color.rgb = color("accent")
    series.format.line.fill.background()
    plot = chart.plots[0]
    plot.has_data_labels = True
    plot.data_labels.number_format = "0.00;-0.00;0.00"
    plot.data_labels.font.size = Pt(11 if dense else 13)
    plot.data_labels.position = XL_DATA_LABEL_POSITION.OUTSIDE_END
    # Missing observations remain true chart gaps, never zero-filled bars.
    chart_element = chart._chartSpace.find("{http://schemas.openxmlformats.org/drawingml/2006/chart}chart")
    orientation = chart_element.find(".//{http://schemas.openxmlformats.org/drawingml/2006/chart}catAx/{http://schemas.openxmlformats.org/drawingml/2006/chart}scaling/{http://schemas.openxmlformats.org/drawingml/2006/chart}orientation")
    if orientation is not None:
        orientation.set("val", "maxMin")
    blank_behavior = chart_element.find("{http://schemas.openxmlformats.org/drawingml/2006/chart}dispBlanksAs")
    if blank_behavior is None:
        blank_behavior = OxmlElement("c:dispBlanksAs")
        chart_element.append(blank_behavior)
    blank_behavior.set("val", "gap")
    text(slide, 8.65, 1.9, 4.0, .45, "Source observations (UTC)", size=16, bold=True)
    for index, record in enumerate(pack["records"]):
        flags = [f for f in record["quality_flags"] if f not in ("supply_time_unknown", "synthetic_fixture")]
        text(slide, 8.65, 2.45 + index * min(.95, 4.1 / count), 4.0, min(.85, 4.1 / count),
             f"{record['symbol']} · {record['quote_observed_at_utc'] or 'time unavailable'}\n{status_label(record) if dense else (', '.join(flags) or 'Quote checks passed')}", size=9 if dense else 13, ink="muted", spacing=0 if dense else 6)
    text(slide, .75, 6.05, 7.6, .45, "Basis points: (price / USD 1 − 1) × 10,000. Missing values are gaps. Reference is not a redemption guarantee.", size=10 if dense else 12, ink="muted")
    slide.notes_slide.notes_text_frame.text = "\n".join(f"{record['symbol']}: {', '.join(record['quality_flags'])}" for record in pack["records"])

    slide = new_slide("Interpretation and questions to review", "4 / Human authoring", 4)
    rect(slide, .6, 1.7, 7.8, 4.45)
    text(slide, .85, 1.9, 7.25, .35, "ANALYST INTERPRETATION", size=12, bold=True, ink="muted")
    author_text = commentary(pack)
    if len(author_text) > 560:
        author_text = textwrap.shorten(author_text, width=520, placeholder="…") + "\n[Full author commentary is retained in article.md.]"
    text(slide, .85, 2.45, 7.1, 3.4, author_text, size=18)
    macro = pack["macro"]
    text(slide, 8.8, 1.9, 3.8, .35, "SEPARATE MACRO CONTEXT", size=12, bold=True, ink="muted")
    macro_text = (display_number(macro["yield_pct_pa"]) + "% per year") if macro["yield_pct_pa"] is not None else "Unavailable"
    text(slide, 8.8, 2.5, 3.8, 2.3,
         f"13-week Treasury bill\n{macro_text}\nCoupon-equivalent quote\nDate: {macro['observation_date'] or 'unavailable'}\nNot stablecoin yield.", size=18)
    text(slide, 8.8, 5.1, 3.8, .9, f"Data warnings: {pack['quality']['warning_count']}\nReview quality.json before reuse.", size=16, ink="muted")
    slide.notes_slide.notes_text_frame.text = "Author commentary is supplied separately and is not validated by the software. Full text is in article.md. Macro flags: " + ", ".join(macro["quality_flags"])

    slide = new_slide("Sources, checks and limitations", "5 / Evidence for the discussion", 5)
    left = "\n".join("• " + item for item in LIMITATIONS[:5])
    text(slide, .6, 1.75, 6.2, 3.8, left, size=18)
    text(slide, 7.2, 1.75, 5.4, 2.2,
         "CoinMarketCap API / v3 latest quotes\nhttps://coinmarketcap.com/api/documentation/\n\nU.S. Treasury / daily bill-rate XML\n13-week coupon-equivalent series; calendar date only.", size=15)
    text(slide, 7.2, 4.35, 5.4, 1.7,
         "Trace values: snapshot.csv / snapshot.json\nTrace claims: findings.json\nInspect flags: quality.json\nReproduce: manifest.json", size=16)
    slide.notes_slide.notes_text_frame.text = "\n".join(LIMITATIONS + [item["message"] for item in warnings(pack)])
    presentation.save(path)
