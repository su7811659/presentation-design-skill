# Presentation Design Skill

A reusable agent skill for creating professional slide decks and improving existing ones. The aim is to close the gap between a technically functioning deck and a visually persuasive, comprehensible presentation.

這套 Skill 把多輪技術簡報 Review 的經驗轉成實作規則：先做敘事、逐頁構圖，再製作、渲染、設計審查與功能驗收。不是固定模板，也不是 PPT 生成器；可用於 PPTX 或互動式 HTML。

## Use

Place the repository in a skill directory recognized by your agent (for example a project's `.agents/skills/presentation-design-skill` for Codex, or `.claude/skills/presentation-design-skill` for Claude Code, subject to the installed version's skill-discovery configuration). Alternatively, explicitly ask the agent to read `SKILL.md` and apply it. The repository root contains the skill entry point; keep the adjacent references and templates together.

Example request:

> Use presentation-design-skill to redesign this existing RD technical talk. Keep the study data and functional interactions. Start with audience-oriented storytelling and per-slide compositions. Render and self-review every slide before delivery; report concrete revisions and any unverified claims.

## Structure

- `SKILL.md` — core workflow and quality gates
- `references/visual-design.md` — typography, layout, color, imagery and icon decisions
- `references/storytelling.md` — narrative, experiment explanation and evidence
- [Technical talks](references/technical-talks.md) — evidence-led titles, metric checks, synthetic worked example, rehearsal and sources
- [HTML layout probe](references/interaction.md#checking-rendered-html) — optional browser check for content clipped inside a slide
- `references/asset-sourcing.md` — visual grounding, logos, screenshot capture, community evidence and provenance
- `references/community-research.md` — public user feedback collection, classification, statistics, applicable scenarios, and comparison with own research
- `references/interaction.md` — meaningful interactions for HTML presentations
- `references/review-gates.md` — visual review and separate engineering QA
- `templates/storyboard.md` — slide-by-slide planning
- `templates/community-evidence.md` — reusable source ledger, codebook and claim-to-evidence matrix
- `templates/review-report.md` — review log and release decision
- `examples/anti-patterns.md` — practical before/after examples (synthetic)

## Design references

- [科技產業中所學習到的簡報技巧](https://arhsien.medium.com/%E7%A7%91%E6%8A%80%E7%94%A2%E6%A5%AD%E4%B8%AD%E6%89%80%E5%AD%B8%E7%BF%92%E5%88%B0%E7%9A%84%E7%B0%A1%E5%A0%B1%E6%8A%80%E5%B7%A7-295324943f62)
- [BFA — 質感 PPT 設計原則](https://www.bfa.com.tw/blog/high-quality-ppt)

These are reference links, not reproduced article content. The skill's rules are a synthesis of practical iteration and review. No internal research slides, company data, original article images, or font files are included. This first version has not yet been evaluated across independent deck projects.
