# Presentation Design Skill

先讓講者選定主張與段落順序，再比較實際畫面、安排時間、製作簡報。交付時附上能唸出口的講稿、縮時接話和問答索引。講者可以離線彩排，下載逐頁時間，再回來修正卡住的段落。

A presentation skill for planning a story with the speaker, producing editable slides and rehearsing the result. Existing decks can enter directly at review, rehearsal or a scoped revision.

## Use

Place the repository in a skill directory recognized by your agent (for example a project's `.agents/skills/presentation-design-skill` for Codex, or `.claude/skills/presentation-design-skill` for Claude Code, subject to the installed version's skill-discovery configuration). Alternatively, explicitly ask the agent to read `SKILL.md` and apply it. The repository root contains the skill entry point; keep the adjacent references and templates together.

Example request

> Use presentation-design-skill to revise a technical talk for 20 minutes including 3 minutes of Q&A. Keep real code and the existing interactions. Show the task, what changed per run and how often it improved. Write the script in Traditional Chinese. Move lookup material to an appendix. Report what you measured and what still needs a rehearsal.

## From brief to rehearsal

1. Start with [SKILL.md](SKILL.md) and the [collaboration stops](references/collaboration.md). Choose quick, standard or deep research. The human confirms a claim and section order before page production.
2. Select the [audience outcome](references/types.md), [preview styles](references/styles.md) and edit a [timed storyboard](templates/storyboard.md). Use [local inspection](references/ingestion.md) for brand inputs.
3. Compare samples, build from [one spec](references/production.md), check the whole sequence and use the [speaker pack](templates/speaker-pack.md). Keep [review evidence](templates/review-report.md) and [taste preferences](templates/taste-profile.md) in the project.

## Try the synthetic example

Run from the skill root with Python 3.9 or newer. These commands use a fictional library staffing decision. For a real talk, follow the human checkpoints between commands.

```sh
python3 -B scripts/deck.py examples/deck.json --out work --preview P02 --styles swiss editorial technical
python3 -B scripts/deck.py examples/deck.json --out work --samples P01 P02 P03
python3 -B scripts/deck.py examples/deck.json --out work
```

Open `work/gallery.html`, `work/samples.html` and `work/deck.html` locally. Press P for presenter view, I for search, Esc to return and R for reading. The full build also writes the speaker pack, resolved tokens and audit plan. Add `--pptx` with python-pptx installed. See [production](references/production.md) for optional PDF, handout, QA and timed-run commands. Never distribute internal notes or ledger data without checking the output.

The skill defaults to bespoke design with a compiled companion. For matching HTML and native PowerPoint, add `--scene examples/scene.json --pptx`. Review [scene authoring and verification](references/scene.md). For HTML-only customization add `--design examples/design.json --bespoke examples/bespoke.css` to the full example to compare compiled and individually composed HTML from one spec. See the [two-view workflow](references/production.md#two-views-of-one-spec). Inspect every page after generating the contact sheet, including font substitutions and the layout warnings in `review.json`.

## Checks and evaluation

```sh
python3 -B scripts/audit-talk.py evals/valid.json
python3 -B -m unittest discover -s evals -p 'test_*.py'
node evals/layout.cjs
node evals/deck.cjs
```

PowerPoint tests require python-pptx. Browser tests require Playwright with Chromium. Use [blind workflow exercises](evals/collaboration.md) and the [technical pilot](evals/review.md) separately from scripted checks. See the [change history](CHANGELOG.md) and [MIT license](LICENSE).

## Design references

- [科技產業中所學習到的簡報技巧](https://arhsien.medium.com/%E7%A7%91%E6%8A%80%E7%94%A2%E6%A5%AD%E4%B8%AD%E6%89%80%E5%AD%B8%E7%BF%92%E5%88%B0%E7%9A%84%E7%B0%A1%E5%A0%B1%E6%8A%80%E5%B7%A7-295324943f62)
- [BFA — 質感 PPT 設計原則](https://www.bfa.com.tw/blog/high-quality-ppt)

These are reference links, not reproduced article content. The skill's rules are a synthesis of practical iteration and review. No internal research slides, company data, original article images, or font files are included. Evaluation is limited to the documented checks and examples. General performance across projects remains unverified.
