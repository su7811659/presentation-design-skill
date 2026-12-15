"""Compile one UTF-8 deck spec into local rehearsal and delivery artifacts."""

import argparse
import json
import re
import runpy
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

from composition import apply_design, check_css, review, table_rows
from dependencies import optional_import
from speaker import note_lines
from styles import LAYOUTS, PRESETS, tokens

ROOT = Path(__file__).resolve().parents[1]
audit = runpy.run_path(str(ROOT / "scripts/audit-talk.py"))
number = audit["number"]


def require(obj, *keys):
    for key in keys:
        if not isinstance(obj.get(key), str) or not obj[key].strip():
            raise ValueError(f"{obj.get('id', 'record')}: missing {key}")


def percentage(m):
    count = number(m["count"], integer=True)
    n = number(m["n"], positive=True, integer=True)
    if count > n:
        raise ValueError("count exceeds denominator")
    value = Decimal(count) * 100 / Decimal(n)
    return value.quantize(Decimal(".1"), rounding=ROUND_HALF_UP)


def metric(raw):
    m = raw.copy()
    require(m, "name", "source", "group", "scope")
    if m["kind"] == "share":
        m["label"] = f"{m['name']}  {m['count']}/{m['n']}  {percentage(m)}%"
    else:
        require(m, "label")
    return m


def compile_slide(s, ledger, t, preview, level):
    sid = s["id"]
    require(s, "id", "section", "takeaway", "layout")
    if not re.fullmatch("[A-Za-z][A-Za-z0-9_-]*", sid) or s["role"] not in ("main", "appendix"):
        raise ValueError(f"invalid ID or role: {sid}")
    layout = s["layout"]
    if layout not in t["layouts"]:
        raise ValueError(f"{sid}: layout {layout!r} unavailable for this style")
    low, high, cap = LAYOUTS[layout]
    lines = s["body"]
    if (
        not isinstance(lines, list)
        or not low <= len(lines) <= high
        or not all(isinstance(line, str) and line.strip() for line in lines)
    ):
        raise ValueError(f"{sid}: {layout} requires {low}–{high} body lines")
    if layout == "table":
        table_rows(lines)
    refs = s.get("ledger", [])
    if not isinstance(refs, list) or len(set(refs)) != len(refs):
        raise ValueError(f"{sid}: use unique ledger IDs")
    ms = [metric(ledger[k]) for k in refs]
    if len(ms) > cap or bool(ms) != bool(cap):
        raise ValueError(f"{sid}: wrong number of ledger rows for {layout}")
    if ms:
        require(s, "alt")
        if layout in ("big-number", "dot-plot") and any(m["kind"] != "share" for m in ms):
            raise ValueError(f"{sid}: {layout} needs share metrics")
        if len({(m["kind"], m["scope"], m["group"]) for m in ms}) > 1:
            raise ValueError(f"{sid}: split incompatible metrics")
        if ms[0]["kind"] == "saving" and (len(ms) != 1 or len(ms[0]["pairs"]) > 8):
            raise ValueError(f"{sid}: split paired results")
    sources = list(dict.fromkeys(m["source"] for m in ms))
    paired_labels = []
    if ms and ms[0]["kind"] == "saving":
        for key, old, new in ms[0]["pairs"]:
            paired_labels.append(f"{key} {old - new:+g}")
    visible = " ".join(
        [s["section"], s["takeaway"], *lines, *(m["label"] for m in ms), *paired_labels, *sources]
    )
    h, w = audit["counts"](visible)
    if h + 2 * w > t["limit"] or (layout == "code-walkthrough" and max(map(len, lines)) > 54):
        raise ValueError(
            f"{sid}: density exceeds {t['density']} limit, split or move detail to appendix"
        )
    notes = s.get("notes", {})
    if not preview:
        require(notes, "open", "say", "point", "bridge")
    turns = notes.get("interactions", [])
    if not isinstance(turns, list) or (turns and level != "real"):
        raise ValueError(f"{sid}: notes.interactions requires a list and interaction_level real")
    spoken = [notes.get("open", ""), notes.get("say", "")]
    response_s = 0
    for turn in turns:
        require(turn, "prompt", "expected", "fallback")
        response_s += number(turn["wait_s"], positive=True)
        # Budget the silence path. The expected answer is a cue, not speaker copy.
        spoken.extend([turn["prompt"], turn["fallback"]])
    speech = " ".join([*spoken, notes.get("bridge", "")])
    if not preview and level == "none" and re.search(r"[?？]", speech):
        print(f"REVIEW {sid}: none — verify immediate self-answer or rewrite as a statement")
    plan = {
        "id": sid,
        "role": s["role"],
        "takeaway": s["takeaway"],
        "visible": visible,
        "speech": speech,
        "response_s": response_s,
        "metrics": ms,
        "buttons": 0,
        "tabs": 0,
        "disclosures": 0,
        "required_actions": 0,
        "planned_s": number(s.get("seconds", 0), positive=not preview),
        "action_s": number(s.get("action_s", 0)),
        "pause_s": number(notes.get("pause_s", 0) if preview else notes["pause_s"]),
    }
    if not preview and plan["planned_s"] <= plan["action_s"] + plan["pause_s"] + response_s:
        raise ValueError(f"{sid}: no time to speak")
    if "[你的經驗]" in visible + speech:
        print(f"REVIEW {sid}: [你的經驗] unresolved, draft only")
    return plan


def compile_deck(d, preview=False):
    require(d, "title")
    t = tokens(d["style"], d.get("venue", "meeting"), d.get("type", ""), d.get("lang", "zh-TW"))
    ids = [s["id"] for s in d["slides"]]
    if not ids or len(ids) != len(set(ids)):
        raise ValueError("empty deck or duplicate ID")
    level = d.get("interaction_level", "none")
    if level not in ("none", "rhetorical", "real"):
        raise ValueError("interaction_level must be none, rhetorical or real")
    rows = [compile_slide(s, d.get("ledger", {}), t, preview, level) for s in d["slides"]]
    if preview:
        # Arithmetic must hold even on the first sample.
        for row in rows:
            unmatched = audit["PCT"].findall(row["visible"])
            errors = []
            for m in row["metrics"]:
                audit["audit_metric"](m, row["visible"], unmatched, errors.append)
            if unmatched or errors:
                raise ValueError(f"{row['id']}: {unmatched} {errors}")
        return t, rows, None
    plan = {
        k: d[k]
        for k in (
            "slot_s",
            "reserve_s",
            "han_per_min",
            "words_per_min",
            "aliases",
            "max_demos",
            "max_action_s",
        )
        if k in d
    }
    if level == "real" and not any(r["response_s"] for r in rows if r["role"] == "main"):
        raise ValueError("real participation requires at least one main slide interaction")
    plan["interaction_level"] = level
    plan["slides"] = rows
    if audit["audit"](plan):
        raise ValueError("fix the audit failures before rendering")
    main = [s["id"] for s in rows if s["role"] == "main"]
    if ids[0] != main[0]:
        raise ValueError("start on a main page")
    for q in d.get("questions", []):
        require(q, "ask", "answer")
        if q["target"] not in set(ids) - set(main) or q["return"] not in main:
            raise ValueError("Q&A requires an appendix target and a main return")
    for cut in d.get("cuts", []):
        require(cut, "bridge")
        skip = cut["skip"]
        if (
            not isinstance(skip, list)
            or not skip
            or len(set(skip)) != len(skip)
            or not set(skip) <= set(main[1:-1])
        ):
            raise ValueError("cut only distinct interior main slides")
        if sum(r["planned_s"] for r in rows if r["id"] in skip) < number(
            cut["save_s"], positive=True
        ):
            raise ValueError("cut saves less than promised")
    return t, rows, plan


def notes_text(s, row):
    sources = list(dict.fromkeys(m["source"] for m in row["metrics"]))
    return "\n\n".join([*note_lines(s["notes"]), *sources])


def clock(seconds):
    m, s = divmod(round(seconds), 60)
    return f"{m}:{s:02d}"


def speaker_pack(d, rows, run):
    measured = run.get("seconds", {})
    stalls = run.get("stalls", {})
    main = [s for s in d["slides"] if s["role"] == "main"]
    ids = {s["id"] for s in main}
    if not isinstance(measured, dict) or not isinstance(stalls, dict):
        raise TypeError("run seconds and stalls must be objects keyed by page ID")
    if not set(measured).union(stalls) <= ids:
        raise ValueError("run must use main slide IDs only")
    out = [
        "# " + d["title"],
        f"主講互動程度 {d.get('interaction_level', 'none')}，問答另計。",
        "## 開場約 30 秒與結尾 · 建議背下來",
        d.get(
            "opening",
            rows[0]["speech"]
            if main[0]["seconds"] <= 35 and not rows[0]["response_s"]
            else main[0]["notes"]["open"],
        ),
        main[-1]["notes"]["bridge"],
        "## 時間地圖 · 分:秒",
        "| ID | 段落 | 預估 | 累計 | 實測 | 累計 | 差異（秒） | 卡點 |",
        "|---|---|---:|---:|---:|---:|---:|---|",
    ]
    planned = actual = 0
    complete = True
    sections = {}
    for s in main:
        sid, secs, name = s["id"], s["seconds"], s["section"]
        planned += secs
        diff = timed = elapsed = "—"
        complete = complete and sid in measured
        if sid in measured:
            v = number(measured[sid], positive=True)
            actual += v
            timed, diff = clock(v), f"{v - secs:+g}"
            if complete:
                elapsed = clock(actual)
            sections[name] = sections.get(name, 0) + v - secs
        out.append(
            f"| {sid} | {name} | {clock(secs)} | {clock(planned)} | {timed} | {elapsed} | {diff} | {stalls.get(sid, '')} |"
        )
    budget = d["slot_s"] - d["reserve_s"]
    out += ["", f"可講 {clock(budget)}，預估 {clock(planned)}。"]
    if complete:
        out.append(f"實測 {clock(actual)}，超出預算 {max(0, actual - budget):g} 秒。")
    else:
        out.append("尚未完整實測。未測頁不計為零。")
    for name, delta in sections.items():
        if delta > 0:
            out.append(f"「{name}」已測頁超時 {delta:g} 秒。先移走重複例子，保留限制，再試講。")
    out += ["## 逐頁講稿"]
    for s, row in zip(d["slides"], rows):
        out += [
            f"### {s['id']} · {s['role']} · {s['takeaway']} · {clock(s['seconds'])}",
            notes_text(s, row),
        ]
    out.append("## 臨時縮時")
    for cut in d.get("cuts", []):
        out.append(f"少 {clock(cut['save_s'])}，跳過 {', '.join(cut['skip'])}。{cut['bridge']}")
        if all(k in measured for k in cut["skip"]):
            out.append(
                "這些頁實測合計 "
                + clock(sum(measured[k] for k in cut["skip"]))
                + "，請另計接話時間。"
            )
    for v in (300, 600):
        if not any(c["save_s"] == v for c in d.get("cuts", [])):
            out.append(
                f"少 {v // 60} 分鐘 "
                + ("需另講一句主張、限制與請求。" if planned <= v else "尚缺跳頁與接話計畫。")
            )
    out.append("## Q&A")
    for q in d.get("questions", []):
        out.append(f"{q['ask']} → {q['target']}　{q['answer']} → 返回 {q['return']}")
    out += [
        d.get("unknown", "目前的資料回答不了這一點。我會先確認資料範圍，再跟你約定回覆方式。"),
        "## 不看稿測試",
        "請講者每段說一句，標記保留、重寫或刪除，再練一次。",
    ]
    out.extend("- [ ] " + name for name in dict.fromkeys(s["section"] for s in main))
    return "\n\n".join(out).replace("|\n\n|", "|\n|") + "\n"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, obj):
    if not isinstance(obj, str):
        obj = json.dumps(obj, ensure_ascii=False, indent=2) + "\n"
    path.write_text(obj, encoding="utf-8")


def build(args):
    from webdeck import gallery, render

    if args.pptx:
        with optional_import("python-pptx"):
            from powerpoint import export

    d = read(args.spec)
    if args.design:
        d = apply_design(d, read(args.design))
    css = check_css(args.bespoke.read_text(encoding="utf-8")) if args.bespoke else None
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    if args.preview:
        slide = next((s for s in d["slides"] if s["id"] == args.preview), None)
        if not slide:
            raise ValueError("unknown preview ID")
        d["slides"] = [slide]
        previews = []
        for name in args.styles or PRESETS:
            candidate = dict(
                d,
                style={
                    "preset": name,
                    **{
                        k: v
                        for k, v in d.get("style", {}).items()
                        if k in ("brand", "safe", "variant")
                    },
                },
            )
            try:
                t, rows, _ = compile_deck(candidate, True)
            except ValueError as e:
                if args.styles:
                    raise
                print(f"SKIP {name}: {e}")
                continue
            previews.append((t, slide, rows[0]))
        if not previews:
            raise ValueError("no compatible previews")
        write(out / "gallery.html", gallery(d, previews))
        return
    if args.samples:
        by_id = {s["id"]: s for s in d["slides"]}
        if len(args.samples) > 3:
            raise ValueError("use up to three representative pages")
        d["slides"] = [by_id[k] for k in args.samples]
    t, rows, plan = compile_deck(d, bool(args.samples))
    if args.samples:
        write(out / "samples.html", gallery(d, [(t, s, r) for s, r in zip(d["slides"], rows)]))
        return
    run = read(args.run) if args.run else {}
    if not d.get("questions"):
        print("REVIEW missing Q&A map")
    for secs in (300, 600):
        if sum(r["planned_s"] for r in rows if r["role"] == "main") > secs and not any(
            c["save_s"] == secs for c in d.get("cuts", [])
        ):
            print(f"REVIEW missing {secs}s cut plan")
    if args.scene and "scene" in d:
        raise ValueError("supply either --scene or spec.scene")
    scene = read(args.scene) if args.scene else d.get("scene")
    scenes = None
    if scene is not None:
        from scene import resolve

        if css is not None:
            raise ValueError("choose scene or CSS bespoke mode")
        scenes, warnings = resolve(d, scene, rows, t, args.spec.parent)
        for warning in warnings:
            print("REVIEW possible text overflow", warning)
    pack = speaker_pack(d, rows, run)
    write(out / "review.json", review(d))
    write(out / "audit.json", plan)
    write(out / "tokens.json", t)
    write(out / "speaker-pack.md", pack)
    write(out / "deck.html", render(d, t, rows))
    if css is not None:
        write(out / "bespoke.html", render(d, t, rows, css))
    if args.pptx:
        export(d, t, rows, out / "deck.pptx", notes_text)
    if scenes is not None:
        report = {"overflow_warnings": warnings, "pptx": None}
        write(out / "bespoke.html", render(d, t, rows, scenes=scenes))
        if args.pptx:
            from native_scene import verify

            path = out / "bespoke.pptx"
            export(d, t, rows, path, notes_text, scenes)
            report["pptx"] = verify(path, scenes, d, rows, notes_text)
        write(out / "scene-audit.json", report)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("spec", type=Path)
    p.add_argument("--out", type=Path, required=True)
    modes = p.add_mutually_exclusive_group()
    modes.add_argument("--preview", metavar="ID")
    modes.add_argument("--samples", nargs="+", metavar="ID")
    p.add_argument("--styles", nargs="+", choices=PRESETS)
    p.add_argument(
        "--design", type=Path, help="presentation-only JSON with style and/or layouts by ID"
    )
    p.add_argument("--scene", type=Path, help="shared bespoke HTML and native PPTX geometry")
    p.add_argument("--bespoke", type=Path, help="additional local CSS for a second HTML view")
    p.add_argument("--pptx", action="store_true")
    p.add_argument("--run", type=Path)
    args = p.parse_args()
    if (
        args.styles
        and not args.preview
        or (args.preview or args.samples)
        and (args.pptx or args.run or args.bespoke or args.scene)
    ):
        p.error(
            "use --styles with --preview and --pptx/--run/--bespoke/--scene only on full builds"
        )
    try:
        build(args)
    except (
        KeyError,
        ValueError,
        TypeError,
        ArithmeticError,
        AttributeError,
        OSError,
        ImportError,
    ) as e:
        sys.exit(f"Invalid input or unavailable resource: {e}")
