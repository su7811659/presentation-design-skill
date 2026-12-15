"""Render escaped content as static, offline slides. No data is executed as JS."""

from base64 import b64encode
from html import escape as esc
from pathlib import Path
from string import Template

from composition import short_code, table_rows
from speaker import note_lines

TEMPLATES = Path(__file__).resolve().parents[1] / "templates"


def font_stack(t, role):
    stack = t["fonts"][role]
    names = list(dict.fromkeys([*stack["latin"], *stack["cjk"]]))
    generic = (
        "monospace" if role == "mono" else "serif" if "Georgia" in stack["latin"] else "sans-serif"
    )
    return ",".join([*(f'"{name}"' for name in names), generic])


def variables(t):
    units = {
        k: f"{t[k] / 9.6:g}cqw"
        for k in (
            "body",
            "title",
            "display",
            "label",
            "margin",
            "radius",
            "shadow",
            "gap",
            "hero",
            "code",
        )
    }
    colors = {k: "#" + t[k] for k in ("canvas", "accent", "text")}
    css = dict(
        **units,
        **colors,
        font=font_stack(t, "body"),
        heading=font_stack(t, "display"),
        mono=font_stack(t, "mono"),
        motion=f"{t['motion']}ms",
        columns=t["columns"],
    )
    return esc(";".join(f"--{k}:{v}" for k, v in css.items()))


def frame(s, r, t, route):
    layout = s["layout"]
    lines = [esc(x) for x in s["body"]]
    body = "".join(f"<p>{line}</p>" for line in lines)
    if layout == "code-walkthrough":
        modifier = ' class="compact-code"' if short_code(s["body"]) else ""
        body = f"<pre{modifier}><code>" + "\n".join(lines) + "</code></pre>"
    elif layout == "comparison":
        body = "".join(
            "<p>" + (f"<strong>{first}</strong>{sep}<span>{rest}</span>" if sep else first) + "</p>"
            for first, sep, rest in (line.partition("\n") for line in lines)
        )
    elif layout == "quote":
        body = f"<cite>{lines[0]}</cite>" + "".join(f"<p>{line}</p>" for line in lines[1:])
    elif layout == "table":
        rows = table_rows(s["body"])
        head = "".join(f'<th scope="col">{esc(cell)}</th>' for cell in rows[0])
        cells = "".join(
            "<tr>" + "".join(f"<td>{esc(cell)}</td>" for cell in row) + "</tr>" for row in rows[1:]
        )
        body = f"<table><thead><tr>{head}</tr></thead><tbody>{cells}</tbody></table>"
    elif layout in ("timeline", "flow"):
        body = "<ol>" + "".join(f"<li>{line}</li>" for line in lines) + "</ol>"
    if r["metrics"]:
        bars = []
        for m in r["metrics"]:
            label = esc(m["label"])
            bar = ""
            if m["kind"] == "share":
                width = m["count"] * 100 / m["n"]
                if layout == "big-number":
                    name, fraction, pct = label.rsplit("  ", 2)
                    label = (
                        f"<span>{name}</span>  <strong>{fraction}</strong>  <small>{pct}</small>"
                    )
                elif layout == "dot-plot":
                    bar = f'<i><b style="left:{width}%"></b></i>'
                else:
                    bar = f'<i><b style="width:{width}%"></b></i>'
            else:
                diffs = [old - new for _, old, new in m["pairs"]]
                peak = max(map(abs, diffs)) or 1
                dots = []
                for (key, _, _), v in zip(m["pairs"], diffs):
                    dots.append(
                        f'<span>{esc(str(key))} {v:+g}<i><b style="left:{50 + 46 * v / peak}%"></b></i></span>'
                    )
                bar = '<div class="dots">' + "".join(dots) + "</div>"
            bars.append(f'<div class="bar">{label}{bar}</div>')
        alt = esc(s["alt"])
        body = f'<figure role="img" aria-label="{alt}">' + "".join(bars) + "</figure>" + body
    sources = list(dict.fromkeys(esc(m["source"]) for m in r["metrics"]))
    source = " · ".join(sources)
    return f'''<div class="frame" data-page="{s["id"]}" data-route="{s["role"]}" data-preset="{t["preset"]}" style="{variables(t)}">
<section class="slide {layout} {t["family"]}">
<header><span class="badge">{esc(s["section"])}</span><span>{route}</span></header>
<div class="content"><h2>{esc(s["takeaway"])}</h2><div class="body">{body}</div></div>
<footer><span>{source}</span><strong>{s["id"]}</strong></footer>
</section></div>'''


def scene_frame(s, t, scene):
    nodes = []
    for o in scene["objects"]:
        coords = ";".join(f"--{k}:{v / 9.6:g}cqw" for k, v in zip("xywh", o["box"]))
        style = coords + ";--ink:#" + o.get("ink", t["text"])
        ident = f'data-object="{o["id"]}"'
        if o["type"] == "text":
            face = {"display": "heading", "body": "font", "mono": "mono"}[o["font"]]
            style += f";--face:var(--{face});--align:{o['align']};--weight:{700 if o['bold'] else 400};--pt:{o['pt'] / 9.6:g}cqw"
            tag = "h2" if o["ref"] == "takeaway" else "div"
            nodes.append(
                f'<{tag} {ident} class="node copy" data-font="{o["font"]}" style="{style}">{esc(o["text"])}</{tag}>'
            )
        elif o["type"] == "shape":
            nodes.append(
                f'<div {ident} class="node geometry {o["kind"]}" aria-hidden="true" style="{style}"></div>'
            )
        elif o["type"] == "image":
            src = f"data:image/{o['mime']};base64," + b64encode(o["data"]).decode("ascii")
            nodes.append(
                f'<img {ident} class="node" alt="{esc(o["alt"])}" src="{src}" style="{style}">'
            )
        else:
            ms = o["metrics"]
            bars = "".join(
                f'<i style="width:{m["count"] / m["n"] * 100:g}%;height:{50 / len(ms):g}%"></i>'
                for m in ms
            )
            nodes.append(
                f'<div {ident} class="node plot" role="img" aria-label="{esc(o["alt"])}" style="{style}">{bars}</div>'
            )
    return f'''<div class="frame" data-page="{s["id"]}" data-route="{s["role"]}" data-preset="{t["preset"]}" style="{variables(t)}">
<section class="slide scene" style="--paper:#{scene["canvas"]}">{"".join(nodes)}</section></div>'''


def slide(s, r, t, route, scene=None):
    table = ""
    if r["metrics"]:
        cells = []
        for m in r["metrics"]:
            cells.append(f"<tr><th>{esc(m['scope'])}</th><td>{esc(m['label'])}</td></tr>")
            for key, old, new in m.get("pairs", []):
                cells.append(
                    f"<tr><th>{esc(str(key))}</th><td>{old} → {new} ({old - new:+g})</td></tr>"
                )
        table = f"<table><caption>{esc(s['alt'])}</caption>" + "".join(cells) + "</table>"
    evidence = esc(s.get("evidence", ""))
    details = (
        f"<details><summary>＋ {s['id']}</summary>{table}{evidence}</details>"
        if table or evidence
        else ""
    )
    n = s.get("notes", {})
    notes = "".join(f"<p>{esc(line)}</p>" for line in note_lines(n))
    return f'''<article id="{s["id"]}" data-role="{s["role"]}" data-seconds="{r["planned_s"]}" tabindex="-1">
{scene_frame(s, t, scene) if scene is not None else frame(s, r, t, route)}
{details}<aside>{notes}</aside></article>'''


def page(d, content, mode, css=""):
    return Template((TEMPLATES / "deck.html").read_text(encoding="utf-8")).substitute(
        lang=esc(d.get("lang", "zh-TW")),
        title=esc(d["title"]),
        content=content,
        mode=mode,
        css=(TEMPLATES / "deck.css").read_text(encoding="utf-8") + "\n" + css,
        js=(TEMPLATES / "deck.js").read_text(encoding="utf-8") if mode == "live" else "",
    )


def gallery(d, previews):
    items = []
    for t, s, r in previews:
        preview = frame(s, r, t, t["preset"])
        items.append(f"<div><h2>{t['preset']} · {s['id']}</h2>{preview}</div>")
    return page(d, "".join(items), "gallery")


def render(d, t, rows, css="", scenes=None):
    if scenes is not None:
        css = (TEMPLATES / "scene.css").read_text(encoding="utf-8")
    total = sum(s["role"] == "main" for s in rows)
    index = 0
    pages = []
    for s, r in zip(d["slides"], rows):
        index += s["role"] == "main"
        route = f"{index} / {total}" if s["role"] == "main" else "＋"
        pages.append(slide(s, r, t, route, scenes[len(pages)] if scenes else None))
    return page(d, "".join(pages), "live", css)
