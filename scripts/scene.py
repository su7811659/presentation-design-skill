"""Resolve a presentation-only scene into the same objects for both adapters."""

import math
import re
import unicodedata
from collections import Counter

from styles import contrast

WIDTH, HEIGHT = 960, 540
FACES = ("display", "body", "mono")
SIZES = ("hero", "display", "title", "code", "body", "label")
FIELDS = {
    "text": {"ref", "font", "size", "color", "bold", "align", "breaks"},
    "shape": {"kind", "fill"},
    "chart": {"fill"},
    "image": {"asset"},
}


def check_fields(obj, allowed):
    if not isinstance(obj, dict) or set(obj) - set(allowed):
        raise ValueError(f"scene expects only {sorted(allowed)}")


def palette(t, inverse):
    ink, paper = (t["canvas"], t["text"]) if inverse else (t["text"], t["canvas"])

    def mix(color, weight):
        return "".join(
            f"{round(int(color[i : i + 2], 16) * weight + int(paper[i : i + 2], 16) * (1 - weight)):02X}"
            for i in (0, 2, 4)
        )

    return {
        "canvas": paper,
        "text": ink,
        "accent": t["accent"],
        "rule": mix(ink, 0.22),
        "tint": mix(t["accent"], 0.09),
    }


def bindings(s, row, route):
    """Only these named fragments can supply text. No literals from the design file."""
    values = {"section": s["section"], "takeaway": s["takeaway"], "route": route, "id": s["id"]}
    for i, line in enumerate(s["body"]):
        values[f"body.{i}"] = line
        if s["layout"] in ("timeline", "flow"):
            values[f"step.{i}"] = f"{i + 1:02}"
    ms = row["metrics"]
    if ms:
        values["source"] = " · ".join(dict.fromkeys(m["source"] for m in ms))
    for key, m in zip(s.get("ledger", []), ms):
        prefix = f"ledger.{key}."
        values[prefix + "label"] = m["label"]
        if m["kind"] == "share":
            for name, value in zip(("name", "fraction", "percent"), m["label"].rsplit("  ", 2)):
                values[prefix + name] = value
        else:
            for i, (pair, old, new) in enumerate(m["pairs"]):
                values[prefix + f"pair.{i}"] = f"{pair} {old - new:+g}"
    return values


def fragments(s, row, route, objects):
    values = bindings(s, row, route)
    requested = Counter(o["ref"] for o in objects if o["type"] == "text")
    for i, line in enumerate(s["body"]):
        key = f"body.{i}"
        if key not in requested and "\n" in line:
            del values[key]
            values.update({f"{key}.{j}": v for j, v in enumerate(line.split("\n")) if v})
    for key, m in zip(s.get("ledger", []), row["metrics"]):
        prefix = f"ledger.{key}."
        if m["kind"] == "share":
            if prefix + "label" in requested:
                for part in ("name", "fraction", "percent"):
                    del values[prefix + part]
            else:
                del values[prefix + "label"]
    required = {key for key in values if not key.startswith("step.")}
    missing = required - requested.keys()
    bad = [key for key, count in requested.items() if key not in values or count != 1]
    if missing or bad:
        raise ValueError(
            f"{s['id']} scene text coverage: missing {sorted(missing)}, invalid or repeated {bad}"
        )
    return values


def line_width(line, mono):
    def units(c):
        if unicodedata.east_asian_width(c) in ("F", "W"):
            return 1
        if mono:
            return 0.61
        if c in " .,:;!'ijl|":
            return 0.3
        if c in "MW@%":
            return 0.9
        return 0.63 if c.isupper() or c.isdigit() else 0.55

    return sum(map(units, line))


def resolve_text(o, raw, values, t, colors, warnings, sid):
    ref = raw["ref"]
    value = values[ref]
    cuts = raw.get("breaks", [])
    if (
        not isinstance(cuts, list)
        or any(type(i) is not int or not 0 < i < len(value) for i in cuts)
        or cuts != sorted(set(cuts))
    ):
        raise ValueError(f"{sid}: invalid line breaks")
    for i in reversed(cuts):
        value = value[:i] + "\n" + value[i:]
    font = raw.get("font", "body")
    size = raw.get("size", "body")
    align = raw.get("align", "left")
    bold = raw.get("bold", False)
    color = raw.get("color", "text")
    if (
        font not in FACES
        or size not in SIZES
        or align not in ("left", "right", "center")
        or type(bold) is not bool
        or color not in ("text", "canvas", "accent")
    ):
        raise ValueError(f"{sid}: invalid text tokens")
    pt = t[size]
    o.update(text=value, font=font, pt=pt, ink=colors[color], align=align, bold=bold)
    lines = value.split("\n")
    width = max(line_width(v, font == "mono") for v in lines) * pt * (1.03 if bold else 1)
    height = 1.22 * pt * len(lines)
    if width > o["box"][2] or height > o["box"][3]:
        warnings.append(
            {
                "slide": sid,
                "object": o["id"],
                "estimated_pt": [round(width, 1), round(height, 1)],
                "available_pt": o["box"][2:],
            }
        )


def image_data(asset, base):
    check_fields(asset, {"path", "alt"})
    path = (base / asset["path"]).resolve()
    if not path.is_relative_to(base.resolve()) or not asset["alt"].strip():
        raise ValueError("scene images require a local path under the spec directory and alt text")
    data = path.read_bytes()
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png", data
    if data.startswith(b"\xff\xd8\xff"):
        return "jpeg", data
    raise ValueError("use a local PNG or JPEG")


def resolve(d, scene, rows, t, base):
    check_fields(scene, {"shared", "pages"})
    if set(scene["pages"]) != {s["id"] for s in d["slides"]}:
        raise ValueError("scene pages must match all spec IDs")
    pages = []
    warnings = []
    total = sum(s["role"] == "main" for s in rows)
    index = 0
    for s, row in zip(d["slides"], rows):
        sid = s["id"]
        index += s["role"] == "main"
        route = f"{index} / {total}" if s["role"] == "main" else "＋"
        page = scene["pages"][sid]
        check_fields(page, {"objects", "inverse"})
        if type(page.get("inverse", False)) is not bool:
            raise ValueError(f"{sid}: invalid inverse")
        colors = palette(t, page.get("inverse", False))
        if not isinstance(page["objects"], list) or not isinstance(scene.get("shared", []), list):
            raise TypeError(f"{sid}: expected object arrays")
        raw = scene.get("shared", []) + page["objects"]
        values = fragments(s, row, route, raw)
        seen = set()
        objects = []
        for item in raw:
            oid = item["id"]
            kind = item["type"]
            if not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]*", oid) or oid in seen:
                raise ValueError(f"{sid}: duplicate or invalid object ID {oid}")
            seen.add(oid)
            if kind not in FIELDS:
                raise ValueError(f"{sid}/{oid}: unknown object type {kind}")
            check_fields(item, FIELDS[kind] | {"id", "type", "box"})
            if not isinstance(item["box"], list):
                raise TypeError(f"{sid}/{oid}: expected box array")
            x, y, w, h = item["box"]
            if (
                not all(type(v) in (int, float) and math.isfinite(v) for v in (x, y, w, h))
                or min(x, y) < 0
                or min(w, h) <= 0
                or x + w > WIDTH
                or y + h > HEIGHT
            ):
                raise ValueError(f"{sid}/{oid}: invalid scene box")
            o = dict(item)
            if kind == "text":
                resolve_text(o, item, values, t, colors, warnings, sid)
            elif kind == "shape":
                if item["kind"] not in ("rect", "ellipse", "triangle", "parallelogram"):
                    raise ValueError(f"{sid}: invalid geometry")
                o["ink"] = colors[item["fill"]]
            elif kind == "image":
                asset = d["images"][item["asset"]]
                o["mime"], o["data"] = image_data(asset, base)
                o["alt"] = asset["alt"]
            else:
                if not row["metrics"] or any(m["kind"] != "share" for m in row["metrics"]):
                    raise ValueError(f"{sid}: scene chart requires audited shares")
                o.update(
                    ink=colors[item.get("fill", "accent")], alt=s["alt"], metrics=row["metrics"]
                )
            objects.append(o)
        # All decorative objects go behind the text, regardless of binding order.
        objects.sort(key=lambda o: o["type"] == "text")
        for o in objects:
            if o["type"] != "text":
                continue
            x, y, w, h = o["box"]
            background = colors["canvas"]
            for panel in objects:
                if panel["type"] == "shape" and panel["kind"] == "rect":
                    a, b, c, e = panel["box"]
                    if a <= x and b <= y and x + w <= a + c and y + h <= b + e:
                        background = panel["ink"]
            if contrast(o["ink"], background) < 4.5:
                raise ValueError(f"{sid}/{o['id']}: insufficient text contrast")
        pages.append({"id": sid, "canvas": colors["canvas"], "objects": objects})
    return pages, warnings
