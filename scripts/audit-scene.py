"""Read back an existing native scene PPTX against its original spec. Never overwrite the deck."""

import argparse
import contextlib
import json
import sys
from pathlib import Path

import deck
from composition import apply_design
from dependencies import optional_import
from scene import resolve


def check_pdf(path, pages):
    """Check that text can be extracted at the intended position after conversion."""
    with optional_import("PyMuPDF"):
        import fitz

    def compact(value):
        return "".join(value.split())

    checked = 0
    with fitz.open(path) as pdf:
        if len(pdf) != len(pages):
            raise ValueError("PDF slide count mismatch")
        for slide, page in zip(pdf, pages):
            sx, sy = slide.rect.width / 960, slide.rect.height / 540
            for obj in page["objects"]:
                if obj["type"] != "text":
                    continue
                x, y, w, h = obj["box"]
                # Include font ascenders and descenders beyond the nominal line box.
                pad = obj["pt"] * 0.25
                clip = fitz.Rect(
                    (x - pad) * sx, (y - pad) * sy, (x + w + pad) * sx, (y + h + pad) * sy
                )
                if compact(obj["text"]) not in compact(slide.get_text(clip=clip)):
                    raise ValueError(f"{page['id']}/{obj['id']}: PDF text missing or displaced")
                checked += 1
    return checked


def audit(args):
    with optional_import("python-pptx"):
        from native_scene import verify
    spec = deck.read(args.spec)
    if args.design:
        spec = apply_design(spec, deck.read(args.design))
    if args.scene and "scene" in spec:
        raise ValueError("supply either --scene or spec.scene")
    graph = deck.read(args.scene) if args.scene else spec["scene"]
    with contextlib.redirect_stdout(sys.stderr):
        tokens, rows, _ = deck.compile_deck(spec)
    pages, warnings = resolve(spec, graph, rows, tokens, args.spec.parent)
    report = {
        "overflow_warnings": warnings,
        "pptx": verify(args.pptx, pages, spec, rows, deck.notes_text),
    }
    if args.pdf:
        report["pdf_text_boxes"] = check_pdf(args.pdf, pages)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path)
    parser.add_argument("pptx", type=Path)
    parser.add_argument("--scene", type=Path)
    parser.add_argument("--design", type=Path)
    parser.add_argument("--pdf", type=Path, help="check text in a matching slide PDF")
    try:
        print(json.dumps(audit(parser.parse_args()), ensure_ascii=False, indent=2))
    except (KeyError, TypeError, ValueError, OSError, AttributeError, ArithmeticError) as error:
        sys.exit(f"Scene audit failed: {error}")
