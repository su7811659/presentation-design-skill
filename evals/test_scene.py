"""Native and browser scenes share copy, ledger values, geometry and fonts."""

import contextlib
import importlib.util
import io
import runpy
import subprocess
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import deck
import scene
import webdeck

has_pptx = importlib.util.find_spec("pptx") is not None


class SceneTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)
        self.d = deck.read(ROOT / "examples/deck.json")
        self.graph = deck.read(ROOT / "examples/scene.json")

    def resolve(self):
        with contextlib.redirect_stdout(io.StringIO()):
            t, rows, _ = deck.compile_deck(self.d)
        pages, warnings = scene.resolve(self.d, self.graph, rows, t, self.out)
        return t, rows, pages, warnings

    def build(self):
        self.d["scene"] = self.graph
        deck.write(self.out / "spec.json", self.d)
        subprocess.run(
            [
                sys.executable,
                ROOT / "scripts/deck.py",
                self.out / "spec.json",
                "--out",
                self.out,
                "--pptx",
            ],
            check=True,
            capture_output=True,
        )
        from pptx import Presentation

        return Presentation(self.out / "bespoke.pptx")

    def test_coverage_and_input_guards(self):
        original = deepcopy(self.graph)
        for patch in (
            {"id": "page"},
            {"text": "99%"},
            {"color": "FC0000"},
            {"color": "canvas"},
            {"font": "Arial"},
            {"ref": "ledger.L2.label"},
            {"box": [940, 0, 32, 40]},
            {"box": [0, 0, 0, 1]},
            {"breaks": [0]},
        ):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                self.graph = deepcopy(original)
                self.graph["pages"]["P02"]["objects"][1].update(patch)
                self.resolve()
        self.graph = original
        self.graph["pages"]["P02"]["objects"].pop()
        with self.assertRaisesRegex(ValueError, "source"):
            self.resolve()
        self.graph["pages"].pop("A01")
        with self.assertRaisesRegex(ValueError, "IDs"):
            self.resolve()

    @unittest.skipUnless(importlib.util.find_spec("fitz"), "optional PyMuPDF")
    def test_pdf_detects_missing_or_displaced_text(self):
        import fitz

        check = runpy.run_path(str(ROOT / "scripts/audit-scene.py"))["check_pdf"]
        pdf = self.out / "slide.pdf"
        with fitz.open() as doc:
            page = doc.new_page(width=960, height=540)
            page.insert_text((50, 75), "26/26", fontsize=18)
            doc.save(pdf)
        obj = {"id": "passed", "type": "text", "text": "26/26", "box": [48, 48, 132, 40], "pt": 18}
        pages = [{"id": "P06", "objects": [obj]}]
        self.assertEqual(check(pdf, pages), 1)
        obj["text"] = "25/26"
        with self.assertRaisesRegex(ValueError, "P06/passed"):
            check(pdf, pages)
        obj.update(text="26/26", box=[400, 48, 132, 40])
        with self.assertRaisesRegex(ValueError, "displaced"):
            check(pdf, pages)

    def test_overflow_is_reported_without_shrinking(self):
        self.graph["pages"]["P01"]["objects"][0]["box"] = [48, 155, 18, 7]
        t, _, pages, warnings = self.resolve()
        self.assertEqual([(w["slide"], w["object"]) for w in warnings], [("P01", "title")])
        title = next(o for o in pages[0]["objects"] if o["id"] == "title")
        self.assertEqual(title["pt"], t["display"])

    def test_scene_uses_current_ledger_and_preserves_audit(self):
        self.d["ledger"]["L1"]["count"] = 7
        t, rows, pages, _ = self.resolve()
        html = webdeck.render(self.d, t, rows, scenes=pages)
        self.assertIn("7/12  58.3%", html)
        self.assertIn('data-seconds="40"', html)
        self.assertIn("先看上面", html)
        self.assertIn("首次使用者", html)
        self.d["slides"][1]["body"] = ["未對帳的 99%"]
        with self.assertRaises(ValueError):
            self.resolve()
        self.d["slides"][1]["body"] = ["限制"]
        self.d["slides"][1]["seconds"] = 1
        with self.assertRaises(ValueError):
            self.resolve()

    @unittest.skipUnless(has_pptx, "optional python-pptx")
    def test_native_editable_and_compiled_unchanged(self):
        prs = self.build()
        self.assertTrue((self.out / "deck.pptx").exists())
        self.assertEqual(deck.read(self.out / "scene-audit.json")["overflow_warnings"], [])
        self.assertIn("先看上面", prs.slides[1].notes_slide.notes_text_frame.text)
        self.assertIn("先看上面", (self.out / "speaker-pack.md").read_text())
        items = {s.name: s for s in prs.slides[1].shapes}
        self.assertEqual(items["first"].text, "自行完成  8/12  66.7%")
        self.assertAlmostEqual(items["shares"].chart.series[0].values[0], 8 / 12)
        self.assertEqual(items["shares"].left.pt, 416)
        self.assertIn('data-object="shares"', (self.out / "bespoke.html").read_text())
        self.assertNotIn('data-object="shares"', (self.out / "deck.html").read_text())

    @unittest.skipUnless(has_pptx, "optional python-pptx")
    def test_preset_switch_and_native_images(self):
        from PIL import Image
        from pptx.enum.shapes import MSO_SHAPE_TYPE

        Image.new("RGB", (6, 4), "blue").save(self.out / "example.png")
        self.d["images"] = {"local": {"path": "example.png", "alt": "測試色票"}}
        self.graph["pages"]["P01"]["objects"].append(
            {"id": "sample", "type": "image", "asset": "local", "box": [700, 80, 60, 40]}
        )
        for preset in ("swiss", "editorial"):
            self.d["style"] = {"preset": preset}
            prs = self.build()
            items = {s.name: s for s in prs.slides[0].shapes}
            t = deck.read(self.out / "tokens.json")
            self.assertEqual(items["title"].text_frame.paragraphs[0].runs[0].font.name, t["font"])
            self.assertEqual(str(items["line"].fill.fore_color.rgb), t["accent"])
            self.assertEqual(items["sample"].shape_type, MSO_SHAPE_TYPE.PICTURE)
            self.assertIn("data:image/png;base64,", (self.out / "bespoke.html").read_text())
        self.d["images"]["local"]["path"] = "../outside.png"
        with self.assertRaises(ValueError):
            self.resolve()

    @unittest.skipUnless(has_pptx, "optional python-pptx")
    def test_kpis_are_individual_native_ledger_fields(self):
        from pptx.enum.shapes import MSO_SHAPE_TYPE

        objects = self.graph["pages"]["P02"]["objects"]
        objects[:] = [o for o in objects if o["id"] not in {"first", "second", "shares"}]
        for i, key in enumerate(("L1", "L2")):
            for j, part in enumerate(("name", "fraction", "percent")):
                objects.append(
                    {
                        "id": part + key,
                        "type": "text",
                        "ref": f"ledger.{key}.{part}",
                        "box": [48 + i * 440, 184 + j * 68, 389, 64],
                        "size": "title" if j == 1 else "body",
                    }
                )
        prs = self.build()
        items = {s.name: s for s in prs.slides[1].shapes}
        for name, value in (("fractionL1", "8/12"), ("fractionL2", "4/12"), ("percentL2", "33.3%")):
            self.assertEqual(items[name].shape_type, MSO_SHAPE_TYPE.TEXT_BOX)
            self.assertEqual(items[name].text, value)
        objects.pop()
        with self.assertRaisesRegex(ValueError, "ledger.L2.percent"):
            self.resolve()

    @unittest.skipUnless(has_pptx, "optional python-pptx")
    def test_reopen_detects_edited_text_notes_or_data(self):
        from pptx import Presentation
        from pptx.chart.data import CategoryChartData

        self.build()
        for failure in ("visible text", "notes", "ledger", "geometry"):
            prs = Presentation(self.out / "bespoke.pptx")
            slide = prs.slides[1]
            items = {s.name: s for s in slide.shapes}
            if failure == "visible text":
                items["first"].text = "9/12"
            elif failure == "notes":
                slide.notes_slide.notes_text_frame.text = "changed"
            elif failure == "geometry":
                items["first"].left = 0
            else:
                data = CategoryChartData()
                data.categories = ["A", "B"]
                data.add_series("changed", [0.5, 0.5])
                items["shares"].chart.replace_data(data)
            prs.save(self.out / "edited.pptx")
            run = subprocess.run(
                [
                    sys.executable,
                    ROOT / "scripts/audit-scene.py",
                    self.out / "spec.json",
                    self.out / "edited.pptx",
                ],
                text=True,
                check=False,
                capture_output=True,
            )
            self.assertNotEqual(run.returncode, 0)
            self.assertIn(failure, run.stderr)
            self.assertNotIn("Traceback", run.stderr)
