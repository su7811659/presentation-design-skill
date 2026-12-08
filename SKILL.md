---
name: presentation-design-skill
description: Design, improve, or self-review professional presentation decks (PowerPoint, Keynote-style slides, or interactive HTML). Use for slide redesign, technical talks, research summaries, executive reports, and when a user asks for better typography, visual variety, clearer storytelling, or audience-friendly explanations. Preserve the requested deliverable format and existing working interactions.
---

# Presentation design and review

A slide deck is a sequence of visual communication moments, not a document, dashboard, or repeated UI template. Design for the audience and the speaker, not for the convenience of generating slides.

## Workflow (required)

1. **Understand the brief.** Identify audience, prior knowledge, goal, speaking format, required sources and deliverables. Use established user preferences; do not ask again for known constraints. Page count follows the story unless explicitly fixed. Preserve factual claims and distinguish observations, inference, illustrative examples, and limitations. For revisions, identify what to retain and what actually needs redesign.
2. **Build the narrative.** Explain motivation, problem, mechanism, concrete example, evidence, interpretation, and action in an order appropriate to the audience. Technical novices need the task before the result. An executive deck may start with the answer. Give each slide one communication purpose and an intuitive title; do not force every title into a long conclusion sentence. Cut tangents; see [storytelling](references/storytelling.md). Don't discard important caveats for aesthetics.
3. **Plan individual compositions.** Before rendering, fill out [the storyboard](templates/storyboard.md). Choose one dominant focal point, a reading path, and typography hierarchy per slide. Across neighbors vary composition when the content warrants it, using consistent alignment and design language rather than identical templates. See [visual design](references/visual-design.md). Do not equate variety with random decoration or an arbitrary layout rotation.
4. **Select visuals and interactions by purpose.** Use a real relevant artifact, diagram, chart, or code when it explains more than text. Icons are allowed, but not mandatory on every page or repeated in the same position by default. Decide where real product marks, official visuals, screenshots, primary-source excerpts or community voices materially improve understanding. Follow [asset sourcing and screenshot grounding](references/asset-sourcing.md), including actual capture, provenance, rights, readability and offline fallbacks. Do not pass off recreated material as an actual screenshot. For interactive HTML use inline, meaningful actions such as unfolding a timeline, stepping through a tool call, or changing chart metrics. Avoid generic explanatory drawers and click-to-explain decoration. See [interaction design](references/interaction.md).
5. **Produce the actual artifact** in the requested format using the host's appropriate slide/HTML tools. Write speaker notes where requested. Maintain source traceability and synchronize page numbers, transitions, table of contents, and speaker view. For fixed slides, keep content readable at presentation scale; for HTML, only intentional detail expansion should require scrolling. Never invent a working interaction for a static deck.
6. **Review before delivery.** Render every slide, inspect at full slide size and as a contact sheet, then apply [the review gates](references/review-gates.md). Fix material failures and re-render affected slides, then review the sequence again. Independently test overflow, navigation, controls, and source/number integrity. Do not call successful browser tests a successful visual review. Record unresolved issues without pretending they passed. If rendering is unavailable, disclose this; do not claim a visual inspection.

## Non-negotiable checks

- The audience can tell what each page is about without the speaker translating internal names. Explain unfamiliar terms before relying on them. A concrete task comes before its benchmark numbers.
- Every major result has an interpretable baseline, scope and conclusion. Do not mistake correlation or cost accounting for a causal explanation of speed.
- Avoid same title/subtitle/three cards/footer composition for most slides; avoid equally weighted content, repeated icons, low-contrast text, arbitrary accents and tiny footnotes. A blank half-page is not automatically useful whitespace.
- Keep typography legible; use font size, weight, spacing, and contrast with intent. Validate actual fonts and fallbacks on the output environment; do not assume font availability. Do not distribute restricted font files.
- Default slide view stands alone. Expanded details remain on the same slide when appropriate; the speaker controls when to expose them.
- A final synthesis should interpret the evidence before making recommendations. Do not add every ancillary experiment simply because it exists.

For before/after patterns, see [examples](examples/anti-patterns.md). For final review, use [review report](templates/review-report.md). The user’s explicit design preferences override defaults where compatible with accessibility and factual accuracy.
