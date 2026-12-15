"""Render a local PDF or PPTX and create page PNGs and numbered contact sheets."""

import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path

from dependencies import optional_import


def convert(path, out):
    office = shutil.which("libreoffice") or shutil.which("soffice")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        pdf = work / (path.stem + ".pdf")
        if office:
            cmd = [
                office,
                "-env:UserInstallation=" + (work / "profile").as_uri(),
                "--headless",
                "--convert-to",
                "pdf",
                "--outdir",
                str(work),
                str(path),
            ]
        elif shutil.which("dsoffice"):
            cmd = ["dsoffice", "convert", "--input", str(path), "--output", str(pdf)]
        else:
            raise SystemExit(
                "Install LibreOffice or pass a local PDF export. See references/production.md."
            )
        subprocess.run(cmd, check=True, timeout=150)
        dest = out / pdf.name
        shutil.copyfile(pdf, dest)
        return dest


def sheets(path, out, compare=None):
    with optional_import("PyMuPDF"):
        import fitz
    with optional_import("Pillow"):
        from PIL import Image, ImageDraw

    out.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(convert(path, out) if path.suffix.lower() == ".pptx" else path)
    ref = fitz.open(compare) if compare else None
    if ref is not None and len(ref) != len(doc):
        raise ValueError("pair references and samples in matching order with equal page counts")
    per_sheet = 3 if ref is not None else 6
    for first in range(0, len(doc), per_sheet):
        sheet = Image.new("RGB", (1190, 1100), "#e2e8f0")
        draw = ImageDraw.Draw(sheet)
        for i in range(first, min(first + per_sheet, len(doc))):
            for j, deck in enumerate([ref, doc] if ref is not None else [doc]):
                page = deck[i]
                scale = 1600 / page.rect.width
                pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=False)
                thumb = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
                prefix = "reference" if deck is ref else "page"
                thumb.save(out / f"{prefix}-{i + 1:03}.png")
                thumb.thumbnail((575, 324), Image.Resampling.LANCZOS)
                cell = (i - first) * 2 + j if ref is not None else i - first
                x, y = 14 + (cell % 2) * 590, 12 + (cell // 2) * 362
                draw.text((x, y), f"{prefix} {i + 1}", fill="#0f2238")
                sheet.paste(thumb, (x, y + 20))
        sheet.save(out / f"sheet-{first // per_sheet + 1:02}.png")
    print(f"{len(doc)} pages rendered in {out}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--compare", type=Path, help="aligned reference PDF")
    args = p.parse_args()
    sheets(args.input.resolve(), args.out.resolve(), args.compare)
