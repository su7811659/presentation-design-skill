---
name: presentation-design-skill
description: Co-create, render, rehearse, revise or review presentations, including technical talks, quantitative results, speaker scripts, PowerPoint, Keynote-style slides and interactive HTML. Use for audience-friendly language, timing, visual design, research synthesis, rehearsal and rendered slide review.
---

# Presentation design and review

Preserve the requested output format, working interactions, audience and scope. For a critique, report findings. For a revision, change the requested artifacts and check related copies. Use the audience's language for all visible text and speech.

## Revise existing decks incrementally

Default to an incremental revision for **every existing deck**, even when many pages need corrections. A new visual style, structural reorganization or full rewrite requires explicit user approval for that change. A request to improve content or readability alone authorizes none of those. Propose content fixes separately from optional design changes. Proceed with the requested fixes in the existing style.

1. **Before editing**, save the original, render a baseline and [extract the existing style](references/ingestion.md). Lock the actual fonts and size hierarchy, color roles, master, grid, spacing and recurring layout patterns. Check direct formatting against the theme. Preserve the original design even if it differs from a built-in preset.
2. Edit the existing source or a faithful copy. Preserve IDs, order, page count, interactions and unaffected pages. Update only requested content and directly dependent charts, notes and exports. If an adapter would discard the original design, use a format-preserving editor. Obtain approval before any necessary change outside the agreed scope.
3. **Deliver every revision with a before/after contact sheet and a [page-by-page diff](templates/review-report.md)** keyed by stable ID. Compare matching views at the same scale, include affected neighbors and check for drift elsewhere. Record what changed, why, timing and dependent copies. Group unchanged IDs. For approved moves or deletions, align by ID and label missing sides. If rendering is blocked, provide the diff, identify the missing comparison and keep visual verification open.

## Start with the speaker

For a new deck or an explicitly authorized story rebuild, follow [collaboration](references/collaboration.md) first. Select quick, standard (default) or deep, infer the brief and type, and return one assumption card with competing conclusion-first spines. **Wait for the human to choose or confirm the claim and section order before making any slides**, even in quick mode. An explicitly approved spine in the brief counts. Never treat silence, a deadline or a saved style as approval. If the claim or recommendation changes materially, reopen that decision.

**Set audience interaction at intake.** Infer `interaction_level` and include it on the assumption card. Use `none` for routine internal reports, `rhetorical` for immediate self-answers and `real` for workshops or actual audience participation. With `none`, never solicit or wait for audience answers. With `real`, give every prompt an expected response, a spoken silence fallback and a time budget. [Check the script](references/interaction.md#audience-participation) independently of demo controls and reserved Q&A.

After approval, compare the same content in three styles, edit the timed storyboard, then compare three representative slides before scaling up. Show a contact sheet before locking the full deck. Use the mode's batching rules. For live work deliver the [speaker pack](templates/speaker-pack.md) alongside the requested files and run the rehearsal loop. Mark unfilled personal stories, untested timing and missing independent checks explicitly.

For critique, a local fix, a rehearsal of an existing talk or a requested intermediate artifact, enter at that step. Keep scope narrow. Preserve approved decisions and stable IDs. Reading-only work needs a reading path and no invented live slot or speaker homework.

## Choose the production route

**Bespoke first** is the default for new decks. Design the individual pages around the approved story, then produce the [compiled companion](references/production.md) from the same spec for validation, export and fallback. Preserve the design lock on revisions. Prioritize the bespoke tools for page screenshots, contact sheets and visual checks over adding template layouts.

Use the compiled route alone when the user explicitly prioritizes PowerPoint, is under time pressure or wants only a quick internal report. Internal audiences and portable delivery alone do not trigger the shortcut. Honor explicit output and design requests.

For matching bespoke HTML and editable PowerPoint, design a [shared scene](references/scene.md) with stable objects, text bindings and token roles. Use CSS-only composition for web-specific designs. Keep the compiled outputs as companions.

Keep **one spec** for page order, copy, evidence, ledger IDs, notes and seconds. Put any content change discovered during bespoke work back into that spec, rebuild both views and compare visible content, caveats and pointing cues. Never maintain a second script or edit generated output.

For each delivered format, capture screenshots and a contact sheet. Inspect every page including backup at full size. Log issues, corrections and retests by ID, or record why the page works unchanged. If screenshots are unavailable, mark the output as a review draft. Check layout variety, type roles, chart choice and whitespace rhythm separately. Explain every run of three or more matching layouts or revise it. A clean audit alone leaves [visual review](references/review-gates.md) pending.

## Choose the relevant guidance

| When | Read and use |
|---|---|
| Planning or changing a talk, including a script | [Story and time budget](references/storytelling.md) and [storyboard](templates/storyboard.md) |
| Drafting titles, labels, captions, translations or speech | [Plain language and Traditional Chinese](references/plain-language.md) |
| Any measured result, percentage, score or comparison | [Quantitative communication](references/quantitative-communication.md) and [metric ledger](templates/metric-ledger.md) |
| Mechanism, experiment, code or trace | [Technical talks](references/technical-talks.md) |
| Community experience is evidence for the question | [Community research](references/community-research.md) and [evidence ledger](templates/community-evidence.md) |
| Selecting a structure | [Outcome router](references/types.md) and only the chosen type files |
| Composition, accessibility, charts, type or color | [Visual design](references/visual-design.md) and [style library](references/styles.md) |
| Template, reference deck, guideline, CSS or image supplied | [Local ingestion](references/ingestion.md) |
| Building from JSON, previewing, exporting or timing | [Production commands and spec](references/production.md) |
| External examples, marks, screenshots or visual assets | [Asset sourcing](references/asset-sourcing.md) |
| Live demos or interactive HTML | [Interaction budgets and checks](references/interaction.md) |
| Before delivery or for a review | [Review gates](references/review-gates.md), [report](templates/review-report.md) and, where useful, [automated checks](references/audit.md) |

Read only applicable branches. [Before and after examples](examples/anti-patterns.md) illustrate common failures. Keep project evidence and working files with the project.

## Checks within each stage

1. **Set the brief.** Identify the audience's prior knowledge, decision, delivery mode (live, self-paced or both), available time, device, sources and fixed constraints. Reuse known answers. For a live talk with no timing information, ask for the slot and Q&A allowance early. If unavailable, label a provisional budget on the assumption card. A reading deck needs a clear reading path, without an invented speaking deadline.
2. **Choose the main route.** Before laying out slides, assign each a role, a sentence the audience should remember and, for live use, a duration. Reserve time for transitions and demos. Put optional evidence on a named appendix route. If page count is fixed, preserve it and mark skippable material. For a local edit, check the affected pages and their transitions.
3. **Write for the room.** Introduce a familiar task and expected output before benchmarking it. Define terms once. Give the audience one focal point per page. Use topic titles for orientation and direct findings for results. Keep critical caveats beside the claim. Match the spoken line to the visible evidence. Separate stage cues from speech.
4. **Verify the evidence.** Recalculate comparisons from unrounded source rows. Check unit, denominator, baseline, exclusions, variability and plausible alternative explanations. Keep community experiences distinct from issue reports and experiments. Explain the selection of featured examples. Calibrate advice to the effect and evidence.
5. **Build the requested artifact.** Choose composition for purpose, vary the reading path when appropriate and preserve a consistent visual system. Use authentic artifacts where helpful. Label simulations and redraws. Check assets, font fallbacks and rights. Make the default view sufficient for the main route. Keep optional controls and evidence reachable. Synchronize page IDs, outline, notes, presenter view and any static export.
6. **Test and revise.** Apply the review gates. Inspect every rendered slide and the sequence, check data and controls separately, and rehearse the main route. Before signing off a full build, use an authorized independent critic with fresh context. When unavailable, report the missing pass and supply a review draft. Fix failures and repeat affected checks. Distinguish estimates, actual observations, unverified checks and remaining blockers. State what was actually tested.

Use the user's constraints over planning defaults. Keep factual qualifications, accessibility and source traceability intact when cutting for time.
