"""End-to-end and adapter contracts on synthetic data only."""

import contextlib
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import deck
import styles
import webdeck


class DeckTests(unittest.TestCase):
    def setUp(self):
        self.d = json.loads((ROOT / "examples/deck.json").read_text(encoding="utf-8"))
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)

    def compile(self):
        with contextlib.redirect_stdout(io.StringIO()):
            return deck.compile_deck(self.d)

    def cli(self, *args, ok=True):
        spec = self.out / "input.json"
        deck.write(spec, self.d)
        result = subprocess.run(
            [
                sys.executable,
                "-B",
                str(ROOT / "scripts/deck.py"),
                str(spec),
                "--out",
                str(self.out),
                *args,
            ],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout + result.stderr

    def test_full(self):
        self.cli()
        audit = deck.read(self.out / "audit.json")
        self.assertEqual(len(audit["slides"]), 5)
        self.assertEqual(audit["slides"][1]["metrics"][0]["label"], "自行完成  8/12  66.7%")
        self.assertIn("4/12", audit["slides"][1]["visible"])
        self.assertNotIn("指向一樓", audit["slides"][0]["speech"])
        self.assertIn("指向一樓", (self.out / "speaker-pack.md").read_text(encoding="utf-8"))
        self.assertEqual(sum(s["planned_s"] for s in audit["slides"] if s["role"] == "main"), 145)

    def test_no_unrelated_work_at_preview(self):
        s = self.d["slides"][1]
        del s["notes"]
        del self.d["slot_s"]
        self.cli("--preview", "P02", "--styles", "swiss", "technical", "editorial")
        html = (self.out / "gallery.html").read_text(encoding="utf-8")
        self.assertEqual(html.count("8/12"), 3)
        self.assertNotIn("留在一樓", html)
        self.assertFalse((self.out / "deck.html").exists())
        self.cli("--samples", "P01", "P02", "P03")
        self.assertTrue((self.out / "samples.html").exists())
        self.cli("--samples", "P01", "P02", "P03", "P04", ok=False)

    def test_fails_closed(self):
        original = deepcopy(self.d)
        for slide, fields in [
            (0, {"id": "P02"}),
            (0, {"layout": "made-up"}),
            (0, {"notes": {}}),
            (1, {"ledger": ["missing"]}),
            (1, {"alt": ""}),
            (1, {"ledger": ["L1", "L1"]}),
            (0, {"body": ["字" * 180]}),
            (0, {"seconds": 999}),
            (0, {"takeaway": "50%"}),
            (2, {"body": ["one side"]}),
        ]:
            with self.subTest(fields=fields):
                self.d = deepcopy(original)
                self.d["slides"][slide].update(fields)
                self.cli(ok=False)

    def test_numerical_and_route_errors(self):
        original = deepcopy(self.d)
        for field, value in [("n", 0), ("count", 13), ("scope", "other"), ("source", "")]:
            self.d = deepcopy(original)
            self.d["ledger"]["L1"][field] = value
            self.cli(ok=False)
        self.d = deepcopy(original)
        self.d["cuts"][0]["save_s"] = 300
        self.cli(ok=False)
        self.d = deepcopy(original)
        self.d["questions"][0]["target"] = "P01"
        self.cli(ok=False)

    def test_escape_and_markup(self):
        self.d["slides"][0]["body"] = ["</style><script>alert(1)</script>"]
        self.d["slides"][0]["notes"]["say"] = "[你的經驗]"
        self.assertIn("draft only", self.cli())
        html = (self.out / "deck.html").read_text(encoding="utf-8")
        self.assertNotIn("<script>alert", html)
        self.assertIn("&lt;script&gt;", html)
        self.assertIn('aria-label="首次使用', html)
        self.assertIn("<table>", html)

    def test_paired(self):
        m = deck.read(ROOT / "evals/valid.json")["slides"][0]["metrics"][0]
        self.d["ledger"]["L1"] = dict(m, name="秒", source="A-D")
        self.d["slides"][1].update(
            ledger=["L1"], takeaway="四次匯出", body=["秒數差"], alt="一次變慢"
        )
        t, rows, _ = self.compile()
        self.assertIn("B -1", webdeck.render(self.d, t, rows))
        self.d["ledger"]["L1"]["pairs"][0][2] = 30
        self.cli(ok=False)

    def test_rehearsal(self):
        _, rows, _ = self.compile()
        run = {"seconds": {"P01": 35, "P03": 41}, "stalls": {"P03": "找不到第二欄"}}
        pack = deck.speaker_pack(self.d, rows, run)
        self.assertIn("0:41 | — | +6", pack)
        self.assertIn("找不到第二欄", pack)
        run["seconds"].update(P02=85, P04=30)
        self.assertIn("超出預算 11 秒", deck.speaker_pack(self.d, rows, run))
        run["seconds"]["A01"] = 10
        with self.assertRaises(ValueError):
            deck.speaker_pack(self.d, rows, run)

    def test_routine_and_rhetorical(self):
        self.d.pop("interaction_level")
        _, rows, plan = self.compile()
        self.assertEqual(plan["interaction_level"], "none")
        self.assertFalse(any(r["response_s"] for r in rows))
        self.d["slides"][1]["notes"]["open"] = "誰需要協助？四位新讀者。"
        self.assertIn("verify immediate self-answer", self.cli())
        self.d["interaction_level"] = "rhetorical"
        self.assertNotIn("verify immediate self-answer", self.cli())
        self.d["interaction_level"] = "sometimes"
        self.cli(ok=False)

    def test_workshop(self):
        self.d["interaction_level"] = "real"
        self.assertIn("requires at least one", self.cli(ok=False))
        turns = [
            {
                "prompt": "請每組選一項。",
                "expected": "一個地點",
                "fallback": "我先選一樓。",
                "wait_s": 6,
            },
            {
                "prompt": "說說理由。",
                "expected": "一句理由",
                "fallback": "櫃檯就在旁邊。",
                "wait_s": 5,
            },
        ]
        page = self.d["slides"][2]
        page["seconds"] = 55
        page["notes"]["interactions"] = turns
        self.cli()
        row = deck.read(self.out / "audit.json")["slides"][2]
        self.assertEqual(row["response_s"], 11)
        self.assertEqual(row["action_s"], 0)
        for turn in turns:
            self.assertIn(turn["prompt"], row["speech"])
            self.assertNotIn(turn["expected"], row["speech"])
            self.assertIn(turn["fallback"], row["speech"])
            for name in ("deck.html", "speaker-pack.md"):
                result = (self.out / name).read_text(encoding="utf-8")
                for key in ("prompt", "expected", "fallback"):
                    self.assertIn(turn[key], result)
        if importlib.util.find_spec("pptx"):
            self.cli("--pptx")
            with ZipFile(self.out / "deck.pptx") as z:
                notes = z.read("ppt/notesSlides/notesSlide3.xml").decode()
                self.assertIn(turns[1]["fallback"], notes)
                self.assertIn(turns[0]["expected"], notes)
        page["seconds"] = 35
        self.assertIn("exceed page budget", self.cli(ok=False))
        page["seconds"] = 55
        for key in ("expected", "fallback", "prompt", "wait_s"):
            with self.subTest(key=key):
                value = turns[1].pop(key)
                self.cli(ok=False)
                turns[1][key] = value
        for level in ("none", "rhetorical"):
            self.d["interaction_level"] = level
            self.assertIn("interaction_level real", self.cli(ok=False))

    def test_presets(self):
        for name in styles.PRESETS:
            for variant in ["light", "dark", "print"]:
                for safe in (False, True):
                    t = styles.tokens({"preset": name, "variant": variant, "safe": safe}, "hall")
                    self.assertGreaterEqual(min(t["contrast"]), 4.5)
                    self.assertGreaterEqual(t["body"], 26)
        for name, kind in [("kawaii", "incident"), ("memphis", "executive")]:
            with self.assertRaises(ValueError):
                styles.tokens({"preset": name}, kind=kind)
        for extra in [
            {"accent": "010203"},
            {"brand": {"source": "x", "confirmed": False}},
            {
                "brand": {
                    "source": "x",
                    "confirmed": True,
                    "font": "A",
                    "cjk": "B",
                    "colors": {"light": ["FFFFFF", "AAAAAA", "000000"]},
                }
            },
        ]:
            with self.assertRaises(ValueError):
                styles.tokens(dict(preset="swiss", **extra))

    def test_brand_round_trip(self):
        brand = {
            "source": "synthetic",
            "confirmed": True,
            "font": "Example",
            "cjk": "Test TC",
            "colors": {"light": ["FFFFFF", "181818", "133685"]},
            "layouts": ["cover", "statement", "closing", "data-headline"],
        }
        self.d["style"]["brand"] = brand
        self.assertIn("unavailable for this style", self.cli(ok=False))
        brand["layouts"].append("comparison")
        self.cli()
        card = json.loads(
            subprocess.check_output(
                [
                    sys.executable,
                    str(ROOT / "scripts/inspect-style.py"),
                    str(self.out / "deck.html"),
                ]
            )
        )
        self.assertIn(["--accent", "#133685"], card["observations"]["declarations"])
        self.assertFalse(card["confirmed"])

    def test_all_named_layouts(self):
        for name, (low, _, metrics) in styles.LAYOUTS.items():
            with self.subTest(layout=name):
                s = self.d["slides"][1]
                s.update(layout=name, body=["一段話"] * low, ledger=["L1"] if metrics else [])
                t, rows, _ = self.compile()
                html = webdeck.render(self.d, t, rows)
                self.assertIn('class="slide ' + name + " ", html)

    @unittest.skipUnless(importlib.util.find_spec("pptx"), "optional python-pptx")
    def test_pptx_theme_round_trip(self):
        for preset, lang, script in [
            ("corporate", "zh-TW", "Hant"),
            ("technical", "zh-CN", "Hans"),
            ("editorial", "zh-TW", "Hant"),
        ]:
            with self.subTest(preset=preset, lang=lang):
                self.d.update(style={"preset": preset}, lang=lang)
                self.cli("--pptx")
                tokens = deck.read(self.out / "tokens.json")
                card = json.loads(
                    subprocess.check_output(
                        [
                            sys.executable,
                            str(ROOT / "scripts/inspect-style.py"),
                            str(self.out / "deck.pptx"),
                        ]
                    )
                )
                obs = card["observations"]
                self.assertTrue(obs["themes"])
                for theme in obs["themes"]:
                    for role, key in (
                        ("lt1", "canvas"),
                        ("dk1", "text"),
                        ("dk2", "text"),
                        ("accent1", "accent"),
                    ):
                        self.assertEqual(theme["colors"][role], tokens[key])
                        self.assertIn(tokens[key], obs["explicit_colors"])
                    self.assertEqual(
                        [theme["colors"]["accent1"], theme["colors"]["accent2"]], tokens["chart"]
                    )
                    for face in ("majorFont", "minorFont"):
                        for slot, key in (("latin", "font"), ("ea", "cjk"), (script, "cjk")):
                            self.assertEqual(theme["fonts"][face + "." + slot], tokens[key])
                            self.assertIn(tokens[key], obs["explicit_fonts"])

    @unittest.skipUnless(importlib.util.find_spec("pptx"), "optional python-pptx")
    def test_pptx_and_ingestion(self):
        self.cli("--pptx")
        pptx = self.out / "deck.pptx"
        with ZipFile(pptx) as z:
            self.assertIn("ppt/charts/chart1.xml", z.namelist())
            self.assertIn("8/12", z.read("ppt/charts/chart1.xml").decode())
            self.assertIn("先看上面", z.read("ppt/notesSlides/notesSlide2.xml").decode())
            self.assertIn("十二人中有四人", z.read("ppt/slides/slide2.xml").decode())
        card = json.loads(
            subprocess.check_output(
                [sys.executable, str(ROOT / "scripts/inspect-style.py"), str(pptx)]
            )
        )
        self.assertFalse(card["confirmed"])
        self.assertTrue(card["observations"]["masters"])
        self.assertTrue(card["observations"]["layouts"])
        self.assertEqual(len(card["observations"]["layout_by_part_number"]), 5)
        self.assertNotIn("先看上面", json.dumps(card, ensure_ascii=False))
