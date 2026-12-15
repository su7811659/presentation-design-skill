"""Offline font stacks and presentation-scale type roles."""

import re

ROLES = ("display", "body", "mono")
LATIN = {
    "sans": ["Inter", "Arial", "Nimbus Sans", "DejaVu Sans"],
    "human": ["Trebuchet MS", "Cantarell", "Arial", "DejaVu Sans"],
    "serif": ["Georgia", "Times New Roman", "Nimbus Roman", "DejaVu Serif"],
    "mono": ["IBM Plex Mono", "Source Code Pro", "Consolas", "DejaVu Sans Mono"],
}


def script(lang):
    return "Hans" if lang in ("zh-CN", "zh-Hans") else "Hant"


def stacks(font, lang, brand):
    region = "SC" if script(lang) == "Hans" else "TC"
    sans = [
        f"Noto Sans CJK {region}",
        f"Noto Sans {region}",
        "Microsoft YaHei" if region == "SC" else "Microsoft JhengHei",
        f"PingFang {region}",
        "Droid Sans Fallback",
    ]
    serif = [
        f"Noto Serif CJK {region}",
        f"Noto Serif {region}",
        "SimSun" if region == "SC" else "PMingLiU",
        *sans,
    ]
    mono = [f"Noto Sans Mono CJK {region}", *sans]
    fonts = {}
    custom = brand.get("fonts", {})
    if set(custom) - set(ROLES):
        raise ValueError("unknown font role")
    for role, family in (
        ("display", font),
        ("body", "human" if font == "human" else "sans"),
        ("mono", "mono"),
    ):
        override = custom.get(role, {})
        fonts[role] = {}
        for key, fallback in (
            ("latin", LATIN[family]),
            ("cjk", serif if family == "serif" else mono if family == "mono" else sans),
        ):
            legacy = brand.get("font" if key == "latin" else "cjk") if role != "mono" else None
            names = override.get(key, [legacy] if legacy else [])
            if not isinstance(names, list) or not all(
                isinstance(n, str) and re.fullmatch(r"[\w .-]{1,64}", n) for n in names
            ):
                raise ValueError(f"invalid {role} {key} font stack")
            fonts[role][key] = list(dict.fromkeys([*names, *fallback]))
    return fonts


def sizes(brand, base, ratio, floor):
    override = brand.get("sizes_pt", {})
    if set(override) - {"label", "body", "title", "display"} or any(
        type(v) not in (int, float) or not 0 < v <= 150 for v in override.values()
    ):
        raise ValueError("invalid reference type sizes")
    label = max(16, floor - 2, override.get("label", 0))
    body = max(label, floor, override.get("body", base))
    title = max(body + 2, override.get("title", round(body * ratio**2)))
    display = max(title, override.get("display", round(body * ratio**3)))
    return {"label": label, "body": body, "title": title, "display": display}


# DrawingML provides major and minor fonts only. Keep the third role and fallbacks
# in a namespaced extension. Native font slots stay authoritative on reimport.
TYPE_NS = "urn:presentation-design-skill:typography:1"


def css_candidate(source, css):
    """Read simple author declarations only. Keep the result unconfirmed."""
    rules = {}
    for selector, block in re.findall(r"([^{}]+)\{([^{}]+)\}", css):
        for key in selector.split(","):
            rules.setdefault(key.strip(), {}).update(
                {
                    k.strip(): v.strip()
                    for part in block.split(";")
                    if ":" in part
                    for k, v in [part.split(":", 1)]
                }
            )
    variables = rules.get(":root", {})

    def value(raw):
        return re.sub(r"var\((--[\w-]+)\)", lambda m: variables.get(m[1], ""), raw)

    def prop(selectors, key, default=""):
        return value(next((rules[s][key] for s in selectors if key in rules.get(s, {})), default))

    def stack(raw):
        groups = {"latin": [], "cjk": []}
        for entry in raw.split(","):
            name = entry.strip().strip("\"'")
            if name.lower() in ("sans-serif", "serif", "system-ui", "monospace", "cursive"):
                continue
            if not re.fullmatch(r"[\w .-]{1,64}", name):
                continue
            asian = re.search(
                r"(?:CJK|[一-鿿]|JhengHei|YaHei|PingFang|MingLiU|SimSun| (?:TC|SC)$)",
                name,
                re.IGNORECASE,
            )
            groups["cjk" if asian else "latin"].append(name)
        return groups

    body = prop([".body", "body"], "font-family", "var(--sans)")
    display = prop([".header h1", "h1", "h2"], "font-family", body)
    mono = prop([".eyebrow", "pre", "code"], "font-family", "var(--mono)")
    fonts = {role: stack(raw) for role, raw in zip(ROLES, (display, body, mono))}
    palette = [
        prop([".slide", "#stage"], "background", "var(--canvas)") or value("var(--paper)"),
        prop([".slide", "body"], "color", "var(--text)") or value("var(--ink)"),
        value("var(--accent)") or prop(["a", ".eyebrow", "header"], "color"),
    ]
    palette = [{"white": "#FFFFFF", "black": "#000000"}.get(c.lower(), c) for c in palette]
    card = {"source": source, "confirmed": False, "fonts": fonts}
    if all(re.fullmatch(r"#(?:[a-fA-F\d]{3}|[a-fA-F\d]{6})", v) for v in palette):
        card["colors"] = {
            "light": [
                (v[1:] if len(v) == 7 else "".join(c * 2 for c in v[1:])).upper() for v in palette
            ]
        }
    stage = prop(["#stage", ".slide"], "width")
    factor = 960 / float(stage[:-2]) if re.fullmatch(r"[1-9]\d*px", stage) else 0.75
    sizes_pt = {}
    for role, selectors in [
        ("body", [".body", "body"]),
        ("title", [".header h1", "h1", "h2"]),
        ("display", [".cover .header h1", ".cover h1"]),
        ("label", [".eyebrow", "header"]),
    ]:
        size = prop(selectors, "font-size")
        if re.fullmatch(r"\d+(?:\.\d+)?(?:pt|px)", size):
            sizes_pt[role] = round(float(size[:-2]) * (factor if size.endswith("px") else 1), 1)
    card["sizes_pt"] = sizes_pt
    return card
