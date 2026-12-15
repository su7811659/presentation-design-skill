"""Editable 16:9 adapter. All dimensions below are points."""

from lxml import etree
from pptx import Presentation
from pptx.chart.data import CategoryChartData, XyChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import (
    XL_CHART_TYPE,
    XL_MARKER_STYLE,
    XL_TICK_LABEL_POSITION,
    XL_TICK_MARK,
)
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.opc.constants import CONTENT_TYPE
from pptx.opc.package import XmlPart
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Pt

rgb = RGBColor.from_string


def apply_theme(prs, tokens, lang):
    """Keep the generated slide and notes masters consistent with direct formatting."""
    # The built-in master's clrMap maps tx1/2 to dk1/2 and bg1/2 to lt1/2.
    colors = {
        "dk1": tokens["text"],
        "dk2": tokens["text"],
        "lt1": tokens["canvas"],
        "lt2": tokens["canvas"],
        "hlink": tokens["accent"],
        "folHlink": tokens["text"],
    }
    chart = tokens["chart"]
    for index in range(6):
        colors[f"accent{index + 1}"] = chart[index % len(chart)]
    script = "Hans" if lang in ("zh-CN", "zh-Hans") else "Hant"
    for part in prs.part.package.iter_parts():
        if part.content_type != CONTENT_TYPE.OFC_THEME:
            continue
        root = part._element if isinstance(part, XmlPart) else etree.fromstring(part.blob)
        scheme = root.find(".//{*}clrScheme")
        fonts = root.find(".//{*}fontScheme")
        for node in (root, scheme, fonts):
            node.set("name", tokens["preset"])
        for role, color in colors.items():
            slot = scheme.find("{*}" + role)
            # Replace system colors as well, so the host OS cannot change the result.
            slot.clear()
            slot.append(OxmlElement("a:srgbClr"))
            slot[0].set("val", color)
        for family in ("majorFont", "minorFont"):
            face = fonts.find("{*}" + family)
            face.find("{*}latin").set("typeface", tokens["font"])
            face.find("{*}ea").set("typeface", tokens["cjk"])
            face.find(f"{{*}}font[@script='{script}']").set("typeface", tokens["cjk"])
        if not isinstance(part, XmlPart):
            part.blob = etree.tostring(
                root, encoding="UTF-8", xml_declaration=True, standalone=True
            )


def fill(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(color)


def chart(slide, s, ms, t, x, y, w, h):
    paired = ms[0]["kind"] == "saving"
    if paired:
        data = XyChartData()
        series = data.add_series(ms[0]["name"])
        for i, (_, old, new) in enumerate(ms[0]["pairs"], 1):
            series.add_data_point(i, old - new)
        kind = XL_CHART_TYPE.XY_SCATTER
    else:
        data = CategoryChartData()
        data.categories = [m["label"] for m in ms]
        data.add_series(ms[0]["scope"], [m["count"] / m["n"] for m in ms])
        kind = XL_CHART_TYPE.BAR_CLUSTERED
    shape = slide.shapes.add_chart(kind, Pt(x), Pt(y), Pt(w), Pt(h), data)
    shape._element.nvGraphicFramePr.cNvPr.set("descr", s["alt"])
    c = shape.chart
    c.has_legend = c.has_title = False
    fill(c.series[0].format, t["accent"])
    c.font.name = t["cjk"]
    c.font.size = Pt(t["label"])
    c.font.color.rgb = rgb(t["text"])
    c.value_axis.has_major_gridlines = False
    if paired:
        # Keep negative deltas clear of the horizontal labels and preserve each pair ID.
        c.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.NONE
        c.category_axis.minimum_scale = 0.5
        c.category_axis.maximum_scale = len(ms[0]["pairs"]) + 0.5
        c.category_axis.major_tick_mark = XL_TICK_MARK.NONE
        marker = c.series[0].marker
        marker.style = XL_MARKER_STYLE.CIRCLE
        marker.size = 10
        fill(marker.format, t["accent"])
        c.series[0].format.line.fill.background()
    else:
        c.value_axis.major_tick_mark = XL_TICK_MARK.NONE
        c.value_axis.format.line.fill.background()
        c.category_axis.reverse_order = True
        c.category_axis.tick_labels.offset = 50
        c.value_axis.minimum_scale = 0
        c.value_axis.maximum_scale = 1
        c.value_axis.tick_label_position = XL_TICK_LABEL_POSITION.NONE
        c.plots[0].gap_width = 100


def page(prs, s, row, t, route, notes):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    fill(slide.background, t["canvas"])
    x = t["margin"]
    w = 960 - 2 * x
    layout = s["layout"]

    def text(
        value, left, top, width, height, size="body", ink="text", align=PP_ALIGN.LEFT, mono=False
    ):
        box = slide.shapes.add_textbox(Pt(left), Pt(top), Pt(width), Pt(height))
        frame = box.text_frame
        frame.word_wrap = True
        frame.auto_size = MSO_AUTO_SIZE.NONE
        frame.margin_left = frame.margin_top = frame.margin_bottom = frame.margin_right = 0
        frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        frame.text = value
        for p in frame.paragraphs:
            p.alignment = align
            p.space_before = p.space_after = Pt(0)
            for run in p.runs:
                f = run.font
                f.name = "DejaVu Sans Mono" if mono else t["font"]
                f.size = Pt(t[size])
                f.bold = size in ("title", "display")
                f.color.rgb = rgb(t[ink])
                ea = OxmlElement("a:ea")
                ea.set("typeface", t["cjk"])
                run._r.get_or_add_rPr().append(ea)

    def rule(left, top, width, height=3):
        shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Pt(left), Pt(top), Pt(width), Pt(height)
        )
        fill(shape, t["accent"])
        shape.line.fill.background()
        shape.shadow.inherit = False

    rule(x, 32, w)
    text(s["section"], x, 42, w - 120, 30, "label", "accent")
    text(route, x + w - 120, 42, 120, 30, "label", "accent", PP_ALIGN.RIGHT)
    text(s["id"], x + w - 100, 474, 100, 36, "label", "accent", PP_ALIGN.RIGHT)
    sources = list(dict.fromkeys(m["source"] for m in row["metrics"]))
    if sources:
        text(" · ".join(sources), x, 474, w - 110, 36, "label")
    body = "\n".join(s["body"])
    if layout in ("cover", "closing"):
        align = PP_ALIGN.CENTER if layout == "closing" else PP_ALIGN.LEFT
        text(s["takeaway"], x, 125, w, 155, "display", "text", align)
        text(body, x, 290, w, 95, "body", "accent", align)
    elif layout in ("comparison", "timeline"):
        text(s["takeaway"], x, 100, w, 110, "title")
        col = w / len(s["body"])
        for i, value in enumerate(s["body"]):
            left = x + i * col
            if layout == "timeline":
                text(f"{i + 1:02}", left, 210, col, 55, "title", "accent")
            rule(left, 270, col - 20)
            text(value, left, 278, col - 20, 142)
    elif row["metrics"]:
        text(s["takeaway"], x, 78, w, 92, "title")
        ms = row["metrics"]
        paired = ms[0]["kind"] == "saving"
        if paired:
            text(ms[0]["label"], x, 170, w, 55)
        chart(slide, s, ms, t, x, 225 if paired else 170, w, 125 if paired else 210)
        if paired:
            pairs = ms[0]["pairs"]
            inset = t["label"] * 2
            col = (w - inset) / len(pairs)
            for i, (key, old, new) in enumerate(pairs):
                text(
                    f"{key} {old - new:+g}",
                    x + inset + i * col,
                    350,
                    col,
                    32,
                    "label",
                    "accent",
                    PP_ALIGN.CENTER,
                )
        text(body, x, 385, w, 80)
    elif layout == "code-walkthrough":
        text(s["takeaway"], x, 85, w, 88, "title")
        text(body, x, 175, w, 280, mono=True)
    else:
        rule(x, 155, 7, 220)
        text(s["takeaway"], x + 36, 120, w - 36, 120, "title")
        text(body, x + 36, 250, w - 36, 155)
    slide.notes_slide.notes_text_frame.text = notes


def export(d, t, rows, path, notes_text):
    prs = Presentation()
    prs.slide_width, prs.slide_height = Pt(960), Pt(540)
    prs.core_properties.title = d["title"]
    total = sum(r["role"] == "main" for r in rows)
    i = 0
    for s, row in zip(d["slides"], rows):
        i += s["role"] == "main"
        route = f"{i} / {total}" if s["role"] == "main" else "＋"
        page(prs, s, row, t, route, notes_text(s, row))
    # Accessing notes_slide above creates the second theme lazily.
    apply_theme(prs, t, d.get("lang", "zh-TW"))
    prs.save(path)
