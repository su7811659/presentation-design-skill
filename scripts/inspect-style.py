"""Extract local style observations only. Never fetch URLs or execute supplied content."""

import argparse
import json
import re
import shutil
import subprocess
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from dependencies import optional_import
from typography import TYPE_NS, css_candidate


def pptx(path):
    themes, layouts, masters, sequence = [], [], [], []
    with ZipFile(path) as z:

        def members(group, name):
            items = [n for n in z.namelist() if re.fullmatch(f"ppt/{group}/{name}[0-9]+.xml", n)]
            return sorted(items, key=lambda n: int(re.search(r"(\d+)\.xml", n)[1]))

        for name in members("theme", "theme"):
            root = ET.fromstring(z.read(name))
            colors = {}
            for c in root.findall(".//{*}clrScheme/*"):
                if len(c):
                    colors[c.tag.split("}")[-1]] = c[0].get("lastClr", c[0].get("val"))
            fonts = {}
            for family in ("majorFont", "minorFont"):
                for node in root.findall(".//{*}" + family + "/*"):
                    script = node.get("script", node.tag.split("}")[-1])
                    if script in ("latin", "ea", "Hant", "Hans") and node.get("typeface"):
                        fonts[family + "." + script] = node.get("typeface")
            theme = {"file": name, "colors": colors, "fonts": fonts}
            meta = root.find(".//{" + TYPE_NS + "}roles")
            if meta is not None:
                theme["typography"] = json.loads(meta.text)
            themes.append(theme)
        for group, prefix, target in [
            ("slideMasters", "slideMaster", masters),
            ("slideLayouts", "slideLayout", layouts),
        ]:
            for name in members(group, prefix):
                root = ET.fromstring(z.read(name))
                target.append(
                    {
                        "file": name,
                        "type": root.get("type"),
                        "name": root.find("{*}cSld").get("name"),
                        "slots": [p.get("type", "obj") for p in root.findall(".//{*}ph")],
                    }
                )
        sizes, colors, fonts = Counter(), Counter(), Counter()
        for name in members("slides", "slide"):
            rels = "ppt/slides/_rels/" + Path(name).name + ".rels"
            if rels in z.namelist():
                sequence.extend(
                    Path(r.get("Target")).name
                    for r in ET.fromstring(z.read(rels))
                    if r.get("Type", "").endswith("/slideLayout")
                )
            root = ET.fromstring(z.read(name))
            sizes.update(int(r.get("sz")) / 100 for r in root.findall(".//{*}rPr[@sz]"))
            colors.update(c.get("val") for c in root.findall(".//{*}srgbClr"))
            fonts.update(f.get("typeface") for f in root.findall(".//{*}rPr/*[@typeface]"))
    return {
        "themes": themes,
        "masters": masters,
        "layouts": layouts,
        "layout_by_part_number": sequence,
        "explicit_pt": sizes,
        "explicit_colors": colors,
        "explicit_fonts": fonts,
    }


class StyleReader(HTMLParser):
    """Read author CSS and inline declarations without loading linked resources."""

    def __init__(self):
        super().__init__()
        self.blocks = []
        self.stylesheets = []
        self.in_style = False

    def handle_starttag(self, tag, attrs):
        self.in_style = tag == "style"
        for name, value in attrs:
            if name == "style" and value:
                self.blocks.append(value)

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = False

    def handle_data(self, data):
        if self.in_style:
            self.blocks.append(data)
            self.stylesheets.append(data)


def css(path):
    src = path.read_text(encoding="utf-8")
    base = src
    if path.suffix.lower() != ".css":
        reader = StyleReader()
        reader.feed(src)
        reader.close()
        src = ";\n".join(reader.blocks)
        base = next((css for css in reader.stylesheets if ":root" in css), src)
    src = re.sub(r"/\*.*?\*/", "", src, flags=re.DOTALL)
    return {
        "brand_candidate": css_candidate(
            path.name, re.sub(r"/\*.*?\*/", "", base, flags=re.DOTALL)
        ),
        "declarations": re.findall(
            r"(--[\w-]+|font-family|font-size|font|border-radius|box-shadow)\s*:\s*([^;{}]+)", src
        ),
        "colors": Counter(re.findall(r"#[\da-fA-F]{3,8}\b", src)),
    }


def pdf(path):
    with optional_import("PyMuPDF"):
        import fitz

    colors, fonts, sizes = Counter(), Counter(), Counter()
    with fitz.open(path) as doc:
        for page in doc:
            for block in page.get_text("dict", flags=0)["blocks"]:
                for line in block.get("lines", []):
                    for span in line["spans"]:
                        fonts[span["font"]] += 1
                        sizes[round(span["size"], 1)] += 1
                        colors[f"{span['color']:06X}"] += 1
            for shape in page.get_drawings():
                c = shape.get("fill")
                if c and len(c) == 3:
                    colors["".join(f"{round(x * 255):02X}" for x in c)] += 1
    return {"fonts": fonts, "pt": sizes, "colors": colors.most_common(24)}


def picture(path):
    with optional_import("Pillow"):
        from PIL import Image

    with Image.open(path) as im:
        im.thumbnail((320, 320))
        counts = Counter(im.convert("RGB").getdata())
    return {
        "inferred_palette": ["{:02X}{:02X}{:02X}".format(*rgb) for rgb, _ in counts.most_common(8)],
        "warning": "Inferred from pixels. Fonts, roles, grid and brand rules unknown.",
    }


def inspect(path):
    readers = {
        ".pptx": pptx,
        ".potx": pptx,
        ".pdf": pdf,
        ".css": css,
        ".html": css,
        ".htm": css,
        ".png": picture,
        ".jpg": picture,
        ".jpeg": picture,
        ".webp": picture,
    }
    reader = readers.get(path.suffix.lower())
    if reader is None:
        raise ValueError("unsupported input")
    data = reader(path)
    if data.get("themes"):
        theme = data["themes"][0]
        colors = theme["colors"]
        candidate = {"source": path.name, "confirmed": False}
        typography = theme.get("typography", {})
        if "sizes_pt" in typography:
            candidate["sizes_pt"] = typography["sizes_pt"]
        candidate["fonts"] = {
            role: dict(group) for role, group in typography.get("fonts", {}).items()
        }
        if all(k in colors for k in ("lt1", "dk1", "accent1")):
            candidate["colors"] = {"light": [colors[k] for k in ("lt1", "dk1", "accent1")]}
        roles = candidate["fonts"]
        for role, slot in (("display", "majorFont"), ("body", "minorFont")):
            for key, fields in (("latin", ["latin"]), ("cjk", ["ea", "Hant", "Hans"])):
                primary = next(
                    (
                        theme["fonts"][slot + "." + f]
                        for f in fields
                        if slot + "." + f in theme["fonts"]
                    ),
                    None,
                )
                if primary:
                    group = roles.setdefault(role, {})
                    group[key] = list(dict.fromkeys([primary, *group.get(key, [])]))
        data["brand_candidate"] = candidate
    fonts = set(data.get("explicit_fonts", {})) | set(data.get("fonts", {}))
    for theme in data.get("themes", []):
        fonts.update(theme["fonts"].values())
    fallback = {}
    if shutil.which("fc-match"):
        for font in sorted(fonts):
            fallback[font] = subprocess.check_output(
                ["fc-match", "-f", "%{family}", "--", font], text=True
            )
    return {
        "source": path.name,
        "confirmed": False,
        "observations": data,
        "font_matches": fallback,
        "hard_constraints": [],
        "extensions": [],
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", type=Path)
    args = p.parse_args()
    print(json.dumps(inspect(args.file), indent=2, ensure_ascii=False))
