# Presentation Design Skill

A reusable agent skill for creating professional slide decks and improving existing ones. The aim is to close the gap between a technically functioning deck and a visually persuasive, comprehensible presentation.

先確認聽眾要做什麼決定、能講幾分鐘，再安排主講與附錄。數據頁會核對分母、每次差異和結果波動。交付前分開檢查畫面、講稿、操作和獨立審查的結果。

## Use

Place the repository in a skill directory recognized by your agent (for example a project's `.agents/skills/presentation-design-skill` for Codex, or `.claude/skills/presentation-design-skill` for Claude Code, subject to the installed version's skill-discovery configuration). Alternatively, explicitly ask the agent to read `SKILL.md` and apply it. The repository root contains the skill entry point; keep the adjacent references and templates together.

Example request

> Use presentation-design-skill to revise a technical talk for 20 minutes including 3 minutes of Q&A. Keep real code and the existing interactions. Show the task, what changed per run and how often it improved. Write the script in Traditional Chinese. Move lookup material to an appendix. Report what you measured and what still needs a rehearsal.

## Start here

[SKILL.md](SKILL.md) routes each task to the relevant references. Start a live talk with the [storyboard](templates/storyboard.md). Use the [language guide](references/plain-language.md) for titles, chart labels and speech. For comparison slides use the [number guide](references/quantitative-communication.md) and [metric ledger](templates/metric-ledger.md). Capture scope, failures, estimates and independent observations in the [review report](templates/review-report.md).

## Checks and evaluation

The optional [audit helper](references/audit.md) checks a structured plan. It does not open a deck automatically. Run from the repository root with Python 3.9 or newer.

```sh
python3 scripts/audit-talk.py evals/valid.json
python3 -B -m unittest discover -s evals -p 'test_*.py'
```

For HTML, see the [layout probe](references/interaction.md#checking-rendered-html). With Playwright and Chromium available, run `node evals/layout.cjs`. For a fresh-context test use the [synthetic talk and separate scoring guide](evals/review.md). Scripted checks do not establish visual comprehension.

## Revision history

- **0.2.0** — Live and reading routes, Traditional Chinese editing, quantitative comparison rules, metric ledger, accessible fallbacks, independent review and regression cases.
- **Earlier revisions** — Original presentation workflow, visual grounding and community evidence review.

## Design references

- [科技產業中所學習到的簡報技巧](https://arhsien.medium.com/%E7%A7%91%E6%8A%80%E7%94%A2%E6%A5%AD%E4%B8%AD%E6%89%80%E5%AD%B8%E7%BF%92%E5%88%B0%E7%9A%84%E7%B0%A1%E5%A0%B1%E6%8A%80%E5%B7%A7-295324943f62)
- [BFA — 質感 PPT 設計原則](https://www.bfa.com.tw/blog/high-quality-ppt)

These are reference links, not reproduced article content. The skill's rules are a synthesis of practical iteration and review. No internal research slides, company data, original article images, or font files are included. Evaluation is limited to the documented checks and examples. General performance across projects remains unverified.
