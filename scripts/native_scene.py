"""Native drawing objects and post-export verification for scene decks."""

import io
import math

from powerpoint import chart, fill, rgb
from pptx import Presentation
from pptx.enum.chart import XL_TICK_LABEL_POSITION, XL_TICK_MARK
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Pt

SHAPES = {
    "rect": MSO_SHAPE.RECTANGLE,
    "ellipse": MSO_SHAPE.OVAL,
    "triangle": MSO_SHAPE.ISOSCELES_TRIANGLE,
    "parallelogram": MSO_SHAPE.PARALLELOGRAM,
}


def textbox(slide, o, t):
    shape = slide.shapes.add_textbox(*(Pt(v) for v in o["box"]))
    frame = shape.text_frame
    frame.auto_size = MSO_AUTO_SIZE.NONE
    frame.word_wrap = False
    frame.margin_top = frame.margin_bottom = frame.margin_left = frame.margin_right = 0
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.text = o["text"]
    stack = t["fonts"][o["font"]]
    for p in frame.paragraphs:
        p.alignment = getattr(PP_ALIGN, o["align"].upper())
        p.space_before = p.space_after = Pt(0)
        p.line_spacing = Pt(o["pt"] * 1.22)
        for run in p.runs:
            f = run.font
            f.name = stack["latin"][0]
            f.size = Pt(o["pt"])
            f.bold = o["bold"]
            f.color.rgb = rgb(o["ink"])
            ea = OxmlElement("a:ea")
            ea.set("typeface", stack["cjk"][0])
            run._r.get_or_add_rPr().append(ea)
    return shape


def draw(prs, page, t, notes):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    fill(slide.background, page["canvas"])
    for o in page["objects"]:
        box = [Pt(v) for v in o["box"]]
        if o["type"] == "text":
            shape = textbox(slide, o, t)
        elif o["type"] == "shape":
            shape = slide.shapes.add_shape(SHAPES[o["kind"]], *box)
            if o["kind"] == "parallelogram":
                shape.adjustments[0] = 0.25
            shape.line.fill.background()
            shape.shadow.inherit = False
            # Blank the default theme effect reference (some readers still draw a shadow).
            shape._element.find("./{*}style/{*}effectRef").set("idx", "0")
            fill(shape, o["ink"])
        elif o["type"] == "image":
            shape = slide.shapes.add_picture(io.BytesIO(o["data"]), *box)
            shape._element.nvPicPr.cNvPr.set("descr", o["alt"])
        else:
            shape = chart(
                slide,
                {"layout": "data-headline", "alt": o["alt"]},
                o["metrics"],
                {**t, "accent": o["ink"]},
                *o["box"],
            )
            axis = shape.chart.category_axis
            axis.tick_label_position = XL_TICK_LABEL_POSITION.NONE
            axis.major_tick_mark = XL_TICK_MARK.NONE
            axis.format.line.fill.background()
        shape.name = o["id"]
    slide.notes_slide.notes_text_frame.text = notes


def verify(path, pages, d, rows, notes_text):
    """Reopen the actual package. Reject drift in text, chart data, notes or geometry."""
    prs = Presentation(path)
    if len(prs.slides) != len(pages):
        raise ValueError("scene slide count mismatch")
    result = []
    for slide, page, s, row in zip(prs.slides, pages, d["slides"], rows):
        sid = page["id"]
        notes = slide.notes_slide.notes_text_frame.text
        if notes != notes_text(s, row):
            raise ValueError(f"{sid}: speaker notes mismatch")
        if len(slide.shapes) != len(page["objects"]):
            raise ValueError(f"{sid}: scene object count mismatch")
        refs = {}
        for obj, shape in zip(page["objects"], slide.shapes):
            key = f"{sid}/{obj['id']}"
            box = [shape.left, shape.top, shape.width, shape.height]
            if obj["id"] != shape.name or any(abs(a - Pt(b)) > 1 for a, b in zip(box, obj["box"])):
                raise ValueError(f"{key}: identity or geometry mismatch")
            if obj["type"] == "text":
                if shape.shape_type != MSO_SHAPE_TYPE.TEXT_BOX or shape.text != obj["text"]:
                    raise ValueError(f"{key}: visible text mismatch")
                refs[shape.name] = obj["ref"]
            elif obj["type"] == "chart":
                if not shape.has_chart or len(shape.chart.series) != 1:
                    raise ValueError(f"{key}: missing or extra series")
                values = shape.chart.series[0].values
                metrics = row["metrics"]
                if len(values) != len(metrics) or any(
                    not math.isclose(v, m["count"] / m["n"]) for v, m in zip(values, metrics)
                ):
                    raise ValueError(f"{key}: ledger mismatch")
            elif obj["type"] == "image":
                if shape.shape_type != MSO_SHAPE_TYPE.PICTURE or shape.image.blob != obj["data"]:
                    raise ValueError(f"{key}: image mismatch")
            elif (
                not shape.has_text_frame
                or shape.text
                or shape.auto_shape_type != SHAPES[obj["kind"]]
            ):
                raise ValueError(f"{key}: unexpected shape or text")
        result.append(
            {
                "id": sid,
                "objects": len(slide.shapes),
                "text_bindings": refs,
                "ledger": s.get("ledger", []),
                "notes_match": True,
            }
        )
    return result
