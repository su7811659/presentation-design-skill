"""Bounded presentation tokens. Dimensions use points on a 960 x 540 pt canvas."""

import re

# Required body lines (or code lines), maximum, maximum ledger rows.
LAYOUTS = {
    "cover": (1, 1, 0),
    "statement": (1, 3, 0),
    "kpi": (1, 1, 1),
    "comparison": (2, 2, 0),
    "timeline": (2, 4, 0),
    "code-walkthrough": (1, 7, 0),
    "data-headline": (1, 1, 4),
    "closing": (1, 2, 0),
}
# family, typography, palette, grid, rhythm, radius, shadow, motion ms, native tone
PRESETS = {
    "editorial": ("editorial", "serif", "ink", "wide", "airy", 0, 0, 240, "light"),
    "swiss": ("order", "sans", "signal", "grid", "normal", 0, 0, 0, "light"),
    "technical": ("technical", "mono", "ice", "grid", "dense", 0, 0, 120, "dark"),
    "corporate": ("order", "sans", "navy", "standard", "normal", 4, 0, 160, "light"),
    "data-report": ("technical", "sans", "teal", "standard", "dense", 0, 0, 0, "light"),
    "playful": ("soft", "human", "berry", "wide", "airy", 20, 4, 260, "light"),
}
# Related presets inherit layout contracts and replace only named dimensions.
RELATED = {
    "minimal": ("swiss", "sans", "ink", 0, 0, "airy"),
    "flat": ("corporate", "human", "teal", 0, 0, "normal"),
    "material": ("corporate", "sans", "ice", 10, 4, "normal"),
    "bento": ("corporate", "sans", "navy", 16, 0, "dense"),
    "newspaper": ("editorial", "serif", "mono", 0, 0, "dense"),
    "book": ("editorial", "serif", "earth", 0, 0, "normal"),
    "e-ink": ("editorial", "sans", "mono", 0, 0, "normal"),
    "terminal": ("technical", "mono", "teal", 0, 0, "normal"),
    "blueprint": ("technical", "sans", "navy", 0, 0, "normal"),
    "dashboard": ("data-report", "human", "ice", 6, 0, "dense"),
    "engineering": ("data-report", "mono", "mono", 0, 0, "dense"),
    "neo-brutalism": ("swiss", "mono", "signal", 0, 6, "normal"),
    "memphis": ("playful", "sans", "berry", 10, 6, "normal"),
    "bauhaus": ("swiss", "sans", "signal", 20, 0, "airy"),
    "collage": ("editorial", "human", "signal", 0, 6, "normal"),
    "clay": ("playful", "human", "earth", 20, 6, "normal"),
    "kawaii": ("playful", "human", "berry", 24, 6, "airy"),
    "organic": ("playful", "serif", "teal", 24, 0, "normal"),
    "earth": ("editorial", "human", "earth", 10, 0, "normal"),
    "watercolor": ("editorial", "serif", "teal", 16, 0, "airy"),
    "glass": ("technical", "sans", "ice", 16, 4, "normal"),
    "aurora": ("technical", "human", "teal", 10, 0, "airy"),
    "synthwave": ("technical", "mono", "berry", 0, 6, "normal"),
    "y2k": ("technical", "human", "ice", 20, 6, "normal"),
    "pixel": ("technical", "mono", "signal", 0, 0, "airy"),
    "luxury": ("technical", "serif", "earth", 0, 0, "airy"),
}
for name, (parent, font, color, radius, shadow, rhythm) in RELATED.items():
    family, _, _, grid, _, _, _, motion, tone = PRESETS[parent]
    if name in ("neo-brutalism", "memphis", "bauhaus", "collage"):
        family = "expressive"
    elif name in ("glass", "aurora", "synthwave", "y2k", "pixel", "luxury"):
        family = "atmosphere"
    elif name in ("earth", "watercolor"):
        family = "soft"
    PRESETS[name] = (family, font, color, grid, rhythm, radius, shadow, motion, tone)

PALETTES = {  # light canvas, ink, accent, dark canvas, dark accent
    "ink": ("FAF6EC", "24211C", "97381B", "251E18", "FFB488"),
    "signal": ("FFFFFF", "151515", "B41F15", "181819", "FF9581"),
    "navy": ("F6F8FD", "132544", "174EB0", "0D2242", "9DC6FF"),
    "ice": ("F0F8FF", "0D2030", "005692", "0C1726", "7AD9FF"),
    "teal": ("F3FAF7", "162E2C", "006759", "092928", "67E8CF"),
    "berry": ("FFF4F7", "391832", "982166", "311329", "FFA6CD"),
    "earth": ("F9F5E9", "352B1B", "735114", "252013", "F0CF88"),
    "mono": ("FFFFFF", "111111", "333333", "111111", "E4E4E4"),
}
FONTS = {"serif": "Georgia", "mono": "DejaVu Sans Mono", "sans": "Arial", "human": "Trebuchet MS"}
GRIDS = {"wide": (6, 72), "grid": (12, 48), "standard": (8, 60)}
DENSITY = {"airy": (26, 1.33, 72), "normal": (23, 1.30, 94), "dense": (21, 1.26, 110)}
VENUES = {"meeting": 18, "classroom": 22, "hall": 26}


def contrast(a, b):
    def luminance(rgb):
        channels = [int(rgb[i : i + 2], 16) / 255 for i in (0, 2, 4)]
        return sum(
            w * (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
            for w, c in zip((0.2126, 0.7152, 0.0722), channels)
        )

    lo, hi = sorted([luminance(a), luminance(b)])
    return round((hi + 0.05) / (lo + 0.05), 3)


def tokens(style, venue="meeting", kind="", lang="zh-TW"):
    allowed = {"preset", "palette", "density", "font", "rounded", "variant", "safe", "brand"}
    if set(style) - allowed:
        raise ValueError("unknown style modifier")
    if any(type(style.get(k, False)) is not bool for k in ("rounded", "safe")):
        raise ValueError("safe and rounded must be booleans")
    name = style["preset"]
    family, font, palette, grid, density, radius, shadow, motion, tone = PRESETS[name]
    if kind in ("incident", "executive") and family in ("expressive", "soft", "atmosphere"):
        raise ValueError(f"{name} incompatible with {kind}")
    palette = style.get("palette", palette)
    font = style.get("font", font)
    density = style.get("density", density)
    tone = style.get("variant", tone)
    if tone not in ("light", "dark", "print"):
        raise ValueError("unknown variant")
    if "rounded" in style:
        radius = 12 if style["rounded"] else 0
    canvas, text, accent, night, bright = PALETTES[palette]
    cjk = ("Noto Serif CJK " if font == "serif" else "Noto Sans CJK ") + (
        "SC" if lang in ("zh-CN", "zh-Hans") else "TC"
    )
    face = FONTS[font]
    if tone == "dark":
        canvas, text, accent = night, "F7FAFF", bright
    if "brand" in style:
        brand = style["brand"]
        if not brand["source"].strip() or brand["confirmed"] is not True:
            raise ValueError("unconfirmed brand")
        if tone != "print":
            canvas, text, accent = brand["colors"][tone]
        if style.get("safe") and tone != "print":
            # Brand variants must come from the same approved source.
            accent = brand["safe_accent"][tone]
        if not all(re.fullmatch("[a-fA-F0-9]{6}", c) for c in (canvas, text, accent)):
            raise ValueError("bad brand colors")
        face, cjk = brand["font"], brand["cjk"]
        if not all(re.fullmatch(r"[\w .-]{1,64}", f) for f in (face, cjk)):
            raise ValueError("bad font name")
    if tone == "print":
        canvas, text, accent, shadow, motion = "FFFFFF", "111111", "222222", 0, 0
    if style.get("safe") and tone != "print" and "brand" not in style:
        accent = "FFCC55" if tone == "dark" else "005694"
    colors = [accent, text]
    ratios = [contrast(c, canvas) for c in colors]
    if min(ratios) < 4.5:
        raise ValueError(f"insufficient text contrast {ratios}")
    base, scale, limit = DENSITY[density]
    body = max(base, VENUES[venue])
    columns, margin = GRIDS[grid]
    layouts = style.get("brand", {}).get("layouts", list(LAYOUTS))
    if not isinstance(layouts, list) or not layouts or not set(layouts) <= LAYOUTS.keys():
        raise ValueError("invalid brand layout list")
    return {
        "preset": name,
        "family": family,
        "variant": tone,
        "palette": palette,
        "canvas": canvas,
        "text": text,
        "accent": accent,
        "chart": colors,
        "contrast": ratios,
        "font": face,
        "cjk": cjk,
        "scale": scale,
        "body": body,
        "title": round(body * scale**2),
        "display": round(body * scale**3),
        "label": max(16, VENUES[venue] - 2),
        "columns": columns,
        "margin": margin,
        "density": density,
        "limit": limit,
        "radius": radius,
        "shadow": shadow,
        "motion": motion,
        "layouts": layouts,
    }
