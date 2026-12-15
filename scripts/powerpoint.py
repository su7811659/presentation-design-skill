"""Editable 16:9 adapter. All dimensions below are points."""

import json

from composition import short_code, table_rows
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
from pptx.opc.oxml import serialize_part_xml
from pptx.opc.package import XmlPart
from pptx.oxml import parse_xml
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Pt
from typography import TYPE_NS, script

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
    script_name = script(lang)
    for part in prs.part.package.iter_parts():
        if part.content_type != CONTENT_TYPE.OFC_THEME:
            continue
        root = part._element if isinstance(part, XmlPart) else parse_xml(part.blob)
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
        for family, role in (("majorFont", "display"), ("minorFont", "body")):
            stack = tokens["fonts"][role]
            face = fonts.find("{*}" + family)
            face.find("{*}latin").set("typeface", stack["latin"][0])
            face.find("{*}ea").set("typeface", stack["cjk"][0])
            face.find(f"{{*}}font[@script='{script_name}']").set("typeface", stack["cjk"][0])
        # Office has no third font slot. Store the stack, without embedding font files.
        extensions = fonts.find("{*}extLst")
        if extensions is None:
            extensions = OxmlElement("a:extLst")
            fonts.append(extensions)
        ext = OxmlElement("a:ext")
        ext.set("uri", TYPE_NS)
        roles = ext.makeelement("{" + TYPE_NS + "}roles")
        roles.text = json.dumps(
            {
                "fonts": tokens["fonts"],
                "sizes_pt": {name: tokens[name] for name in ("body", "title", "display", "label")},
            }
        )
        ext.append(roles)
        extensions.append(ext)
        if not isinstance(part, XmlPart):
            part.blob = serialize_part_xml(root)


def fill(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(color)


def chart(slide, s, ms, t, x, y, w, h):
    paired = ms[0]["kind"] == "saving"
    dots = s["layout"] == "dot-plot"
    if dots:
        data = XyChartData()
        series = data.add_series(ms[0]["scope"])
        for i, metric in enumerate(ms):
            series.add_data_point(metric["count"] / metric["n"], len(ms) - i)
        kind = XL_CHART_TYPE.XY_SCATTER
    elif paired:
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
    c.font.name = t["fonts"]["body"]["cjk"][0]
    c.font.size = Pt(t["label"])
    c.font.color.rgb = rgb(t["text"])
    c.value_axis.has_major_gridlines = False
    if paired or dots:
        # Keep negative deltas clear of the horizontal labels and preserve each pair ID.
        c.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.NONE
        if dots:
            c.category_axis.minimum_scale, c.category_axis.maximum_scale = -0.03, 1.03
            c.value_axis.minimum_scale, c.value_axis.maximum_scale = 0.5, len(ms) + 0.5
            c.value_axis.tick_label_position = XL_TICK_LABEL_POSITION.NONE
            c.value_axis.major_tick_mark = XL_TICK_MARK.NONE
            c.value_axis.major_unit = 1
        else:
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
    return shape


def page(prs, s, row, t, route, notes):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    inverse = t["preset"] == "material" and s["layout"] == "cover"
    if inverse:
        t = {**t, "canvas": t["accent"], "accent": t["canvas"], "text": t["canvas"]}
    fill(slide.background, t["canvas"])
    x = t["margin"]
    w = 960 - 2 * x
    layout = s["layout"]

    def text(
        value, left, top, width, height, size="body", ink="text", align=PP_ALIGN.LEFT, mono=False
    ):
        box = slide.shapes.add_textbox(Pt(left), Pt(top), Pt(width), Pt(height))
        frame = box.text_frame
        set_text(frame, value, size, ink, align, mono)

    def set_text(frame, value, size="body", ink="text", align=PP_ALIGN.LEFT, mono=False):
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
                role = (
                    "mono"
                    if mono
                    else "display"
                    if size in ("title", "display", "hero")
                    else "body"
                )
                stack = t["fonts"][role]
                f.name = stack["latin"][0]
                f.size = Pt(t[size])
                f.bold = size in ("title", "display", "hero")
                f.color.rgb = rgb(t[ink])
                ea = OxmlElement("a:ea")
                ea.set("typeface", stack["cjk"][0])
                run._r.get_or_add_rPr().append(ea)

    def panel(left, top, width, height, color="canvas"):
        kind = MSO_SHAPE.ROUNDED_RECTANGLE if t["radius"] else MSO_SHAPE.RECTANGLE
        shape = slide.shapes.add_shape(kind, Pt(left), Pt(top), Pt(width), Pt(height))
        if t["radius"]:
            shape.adjustments[0] = min(0.5, t["radius"] / min(width, height))
        shape.line.fill.background()
        shape.shadow.inherit = False
        fill(shape, t[color])
        return shape

    def rule(left, top, width, height=3):
        shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Pt(left), Pt(top), Pt(width), Pt(height)
        )
        fill(shape, t["accent"])
        shape.line.fill.background()
        shape.shadow.inherit = False

    rule(x, 32, w)
    text(s["section"], x, 42, w - 120, 30, "label", "accent", mono=True)
    text(route, x + w - 120, 42, 120, 30, "label", "accent", PP_ALIGN.RIGHT, mono=True)
    text(s["id"], x + w - 100, 474, 100, 36, "label", "accent", PP_ALIGN.RIGHT, mono=True)
    sources = list(dict.fromkeys(m["source"] for m in row["metrics"]))
    if sources:
        text(" · ".join(sources), x, 474, w - 110, 36, "label")
    body = "\n".join(s["body"])
    if layout in ("cover", "closing"):
        align = PP_ALIGN.CENTER if layout == "closing" else PP_ALIGN.LEFT
        text(s["takeaway"], x, 125, w, 155, "display", "text", align)
        text(body, x, 290, w, 95, "body", "accent", align)
    elif layout == "quote":
        text("“", x, 80, 88, 100, "hero", "accent")
        text(s["takeaway"], x + 64, 105, w - 64, 190, "display")
        text(body, x + 64, 310, w - 64, 140, "body", "accent")
    elif layout == "table":
        text(s["takeaway"], x, 85, w, 80, "title")
        rows = table_rows(s["body"])
        table = slide.shapes.add_table(
            len(rows), len(rows[0]), Pt(x), Pt(180), Pt(w), Pt(265)
        ).table
        for i, values in enumerate(rows):
            for j, value in enumerate(values):
                cell = table.cell(i, j)
                fill(cell, t["canvas" if i else "text"])
                set_text(cell.text_frame, value, "body", "canvas" if not i else "text")
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                cell.margin_left = cell.margin_right = Pt(t["gap"] * 0.45)
    elif layout == "flow":
        text(s["takeaway"], x, 96, w, 92, "title")
        gap = t["gap"] + 18
        width = (w + gap) / len(s["body"]) - gap
        for i, line in enumerate(s["body"]):
            left = x + i * (width + gap)
            shape = panel(left, 210, width, 168)
            shape.line.color.rgb = rgb(t["accent"])
            text(f"{i + 1:02}", left + 12, 220, width - 24, 32, "label", "accent", mono=True)
            text(line, left + 12, 256, width - 24, 112)
            if i:
                text("→", left - gap, 256, gap, 80, "body", "accent", PP_ALIGN.CENTER)
    elif layout == "big-number":
        text(s["takeaway"], x, 82, w, 90, "title")
        col = w / len(row["metrics"])
        for i, m in enumerate(row["metrics"]):
            left = x + col * i
            rule(left, 200, col - t["gap"])
            name, fraction, pct = m["label"].rsplit("  ", 2)
            text(name, left, 208, col, 44)
            text(fraction, left, 249, col, 93, "hero", "accent")
            text(pct, left, 350, col, 36, "label", mono=True)
        text(body, x, 395, w, 72)
    elif layout == "dot-plot":
        text(s["takeaway"], x, 82, w, 90, "title")
        metrics = row["metrics"]
        step = 200 / len(metrics)
        for i, m in enumerate(metrics):
            text(m["label"], x, 178 + i * step, w * 0.48, step, "label")
        chart(slide, s, metrics, t, x + w * 0.48, 178, w * 0.52, 200)
        text(body, x, 387, w, 80)
    elif layout == "timeline" and (t["preset"] == "material" or len(s["body"]) == 4):
        # Equal-width native columns can orphan the last character of a long step.
        text(s["takeaway"], x, 90, w, 96, "title")
        for i, line in enumerate(s["body"]):
            left = x + i % 2 * w / 2
            top = 200 + (i // 2) * 111
            text(f"{i + 1:02}", left, top, 65, 88, "title", "accent", mono=True)
            text(line, left + 70, top, w / 2 - 86, 88)
            rule(left, top + 95, w / 2 - 18, 1)
    elif layout in ("comparison", "timeline"):
        text(s["takeaway"], x, 100, w, 110, "title")
        col = w / len(s["body"])
        for i, value in enumerate(s["body"]):
            left = x + i * col
            if layout == "timeline":
                text(f"{i + 1:02}", left, 210, col, 55, "title", "accent", mono=True)
            if layout == "comparison":
                gap = t["gap"]
                if t["shadow"]:
                    panel(left + t["shadow"], 210 + t["shadow"], col - gap, 190, "accent")
                panel(left, 210, col - gap, 190).line.color.rgb = rgb(t["accent"])
                head, sep, detail = value.partition("\n")
                if sep:
                    text(head, left + gap, 222, col - 3 * gap, 55, "body", "accent")
                text(
                    detail if sep else value,
                    left + gap,
                    280 if sep else 225,
                    col - 3 * gap,
                    105 if sep else 155,
                )
            else:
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
        panel(x, 180, w, 252, "text")
        size = "code" if short_code(s["body"]) else "body"
        text(body, x + t["gap"], 186, w - t["gap"] * 2, 240, size, "canvas", mono=True)
    else:
        rule(x, 155, 7, 220)
        text(s["takeaway"], x + 36, 120, w - 36, 120, "title")
        text(body, x + 36, 250, w - 36, 155)
    slide.notes_slide.notes_text_frame.text = notes


def export(d, t, rows, path, notes_text, scenes=None):
    prs = Presentation()
    prs.slide_width, prs.slide_height = Pt(960), Pt(540)
    prs.core_properties.title = d["title"]
    total = sum(r["role"] == "main" for r in rows)
    i = 0
    for s, row in zip(d["slides"], rows):
        i += s["role"] == "main"
        route = f"{i} / {total}" if s["role"] == "main" else "＋"
        if scenes is None:
            page(prs, s, row, t, route, notes_text(s, row))
        else:
            from native_scene import draw

            draw(prs, scenes[len(prs.slides)], t, notes_text(s, row))
    # Accessing notes_slide above creates the second theme lazily.
    apply_theme(prs, t, d.get("lang", "zh-TW"))
    prs.save(path)
