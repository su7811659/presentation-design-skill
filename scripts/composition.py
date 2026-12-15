"""Presentation-only overrides. Both HTML views consume the same compiled rows."""

import re
from itertools import groupby


def short_code(lines):
    """Allow larger type for short examples without squeezing longer listings."""
    return len(lines) <= 4 and max(map(len, lines)) <= 42


def table_rows(lines):
    rows = [[cell.strip() for cell in line.split("|")] for line in lines]
    if not 2 <= len(rows[0]) <= 4 or any(len(row) != len(rows[0]) or not all(row) for row in rows):
        raise ValueError("table needs 2–4 consistent, nonempty columns separated by |")
    return rows


def apply_design(spec, design):
    if set(design) - {"style", "layouts"}:
        raise ValueError("design accepts only style and layouts. Edit content in the spec.")
    layouts = design.get("layouts", {})
    if set(layouts) - {s["id"] for s in spec["slides"]}:
        raise ValueError("unknown slide ID in design")
    return {
        **spec,
        "style": design.get("style", spec["style"]),
        "slides": [{**s, "layout": layouts.get(s["id"], s["layout"])} for s in spec["slides"]],
    }


def review(spec):
    """Check projected order, even when backup slides interrupt the source order."""
    warnings = []
    for route in ("main", "appendix"):
        pages = (s for s in spec["slides"] if s["role"] == route)
        for layout, items in groupby(pages, key=lambda s: s["layout"]):
            run = list(items)
            if len(run) >= 3:
                ids = [s["id"] for s in run]
                reason = next((s.get("layout_reason") for s in run if s.get("layout_reason")), "")
                warnings.append({"layout": layout, "ids": ids, "reason": reason})
                print(
                    "REVIEW consecutive layout",
                    layout,
                    ", ".join(ids),
                    reason or "record a reason or vary",
                )
    return {
        "layout_warnings": warnings,
        "pages": [
            {"id": s["id"], "layout": s["layout"], "observation": ""} for s in spec["slides"]
        ],
        "visual_review": "pending",
    }


def check_css(css):
    # A local author's CSS is trusted, but should never supply copy or fetch assets.
    clean = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)
    if (
        re.search(r"</|@import|@font-face|url\s*\(|(?:^|[;{])\s*content\s*:", clean, re.IGNORECASE)
        or "</" in css
    ):
        raise ValueError("bespoke CSS must be offline and contain no generated copy or markup")
    return css
