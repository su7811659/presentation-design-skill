# Review gates

A build, a lint pass, a layout measurement, and a design review are different. All are useful; none substitutes for another.

## Gate A: story and factual integrity
- Does the audience know why this deck exists? Can each slide answer “why here?”
- Is each new technical term introduced before the audience needs it? Are experimental inputs, requested output, and reason for the comparison concrete?
- Are all results traceable to sources, units and sample definitions? Are limitations visible at the point of interpretation? Are hypotheses presented as hypotheses?
- Are tangents pruned and the ending sufficiently analytical before recommendations?

For measured comparisons, [recalculate the material claims](technical-talks.md#audit-the-numbers). Check the visible scope, any change from the original measurement plan, and whether the conclusion survives a change of denominator.

## Gate B: visual review (inspect actual renderings)
Render every slide, ideally at target presentation resolution and an alternate smaller one. Inspect each at full-slide size, then contact sheets (6–8 slides per sheet). Do not assess only HTML/CSS or only screenshots of selected slides.

For each slide: identify first glance focal point; assess whether the three-second takeaway is clear; check type hierarchy, actual font fallback, line breaks, contrast, whitespace, alignment, chart legibility, and decorative clutter. Test at a reduced scale to approximate audience distance, not as a substitute for real projection.

For the sequence: compare three consecutive pages at a time; look for repeated title/body/card layout, repetitive icon placement, equal visual weight and monotone pacing. Justify repeated layouts by comparable content. Cover, transitions, examples, charts and ending should have purposeful differences. If most pages have the same silhouette, revise compositions rather than simply recolor or remove borders.

Record concrete slide numbers, issues, repairs and re-render outcomes. Aesthetic assessment is subjective; don't invent a numerical score or claim independent reviewer approval. Re-run the visual checks on changed slides and neighboring contact sheets. If actual images cannot be rendered or inspected, report the gate as unverified.

After generating each contact sheet, look at every page again in sequence. Log a finding for **every ID**, including appendix pages, in a saved copy of `review.json` or the [report](../templates/review-report.md). For each output record four separate decisions with slide evidence.

- [ ] **Layout variety** — identify repeated silhouettes even across different layout names. Resolve each warning or explain the benefit to this audience.
- [ ] **Type roles** — compare actual display, body, mono and CJK faces with the intended hierarchy. Verify line breaks and sizes at the back-row scale.
- [ ] **Chart choice** — check that the marks fit the question, direct labels, denominator and caveat. Consider large fractions when all bars are full. Record N/A for no quantitative evidence.
- [ ] **Whitespace rhythm** — compare adjacent focal points, margins, dense sections and quieter transitions. Flag awkward voids, splits and collisions.

With two HTML views check visible text, units, order, pointing cues and notes against the same spec. Check each exported format independently. A pending report or unresolved visual failure prevents visual sign-off. The compiler warning itself is advisory.

## Gate B2: source assets and screenshots
Check whether real assets were used where they materially help (not by quota). Inspect every inserted visual at slide scale, including crop, readability, attribution, original URL, date/version, permissions and privacy. Confirm screenshots actually came from the stated page, excerpts and simulations are labeled, logos do not imply endorsement, and source assets/fallbacks render offline when claimed. For community feedback, inspect source links, translation accuracy, dates, sample caveats, deduplication, contrasting findings and scroll affordance. See [asset sourcing](asset-sourcing.md).

## Gate B3: community evidence (when applicable)
Verify relevance and firsthand status against original context; deduplicate cross-posts and distinguish contributions from unique people and benchmark runs. Check evidence types, primary conclusion denominator, multi-label tag counts, platform/author concentration, translation fidelity and selection bias. Reconcile dataset, list, chart and filter states; verify actual sample size versus target. Inspect platform icon provenance and text fallbacks, scannability, label semantics and scroll behavior. Confirm claim-to-own-evidence assessments cite the appropriate tests and acknowledge retrospective comparisons and untested conditions. See [community research](community-research.md).

## Gate C: engineering QA
Check slide count, footer/page numbering, navigation, sources, speaker notes and transitions. Measure clipping and overflow of actual content, including headers, chart labels, interactive alternate states and expansion. Test keyboard navigation, slide index, reset, click and accessibility states, presenter sync and offline behavior where applicable. Test at common resolutions; do not claim exhaustive interaction coverage if only representative states were exercised. An intentional inline expansion may scroll, but the default view and critical limits should not be clipped.

## Gate D — Rehearsal
Read the title sequence and speak the handoffs. Follow the main route once with the controls a presenter will actually use. Skip an optional reveal, revisit an earlier slide and check the closing cue. Record where a statement depends on hidden evidence or a control steals focus. Label pacing as planned or timed.

## Measured checks for live slides

Use a [review log](../templates/review-report.md). Inventory each default state separately from the appendix. Where appropriate use the [audit helper](audit.md) and verify the rendered page by eye.

| Check | Record | Disposition |
|---|---|---|
| Page purpose | One spoken sentence and planned time per live page, role for every page | Fill gaps before signing off the route |
| Visible density | Han characters, other words, buttons, tabs and disclosure controls by page | Inspect any live page above 100 Han characters, 50 words or 3 content controls. Adapt the thresholds to the format and justify exceptions. |
| Vocabulary | Alias search hits by slide, first definitions and differing labels in notes | Fix ambiguous names and unexplained changes in scope |
| Percentages | Every occurrence mapped to source, baseline, base, absolute effect and applicable per-unit effect | Block incorrect arithmetic or missing meaningful denominators. Document inapplicable conversions. |
| Comparisons | Matched IDs, eligible attempts, failures, timing boundaries, outliers and win counts | Split incompatible rows. Block claims that hide reversals or confuse association and cause. |
| Default view | Number of actions required for a conclusion or essential caveat | For a talk require zero. Supply a static alternative even for a planned demo. |
| Selection | Featured examples, visible selection rule and population | Fix cherry-picking or claims about users based only on selected posts |
| Timing | Speech, pauses, demo steps, reserve, planned slot and timed run if available | Trim a route over budget. Mark missing measurements unverified. |
| Access | Measured contrast, keyboard and remote checks, print or PDF result | Fix inaccessible essentials. Distinguish tested devices from simulations. |

## Independent first impression

For a full presentation review, plan a fresh first-impression pass separately from the author’s own checks. Withhold the author’s rationale and answer key. Where authorized, use a separate agent with fresh context or a person unfamiliar with the deck. Do not send private materials externally without permission.

1. Record the intended takeaway privately first. Provide only the audience, task and default renderings. Ask for the main point, first thing noticed and any confusing quantity after a brief exposure to each page. For an agenda ask for the route. For a comparison ask which option changed, in what direction and for whom.
2. For a timed three-second test, actually limit exposure to three seconds and hide the slide before recording the response. Record coverage and method. An untimed agent review is a separate qualitative check. Never label it a timed human test.
3. Compare answers with the intended takeaway after the first pass. Log wrong direction, missing denominator, unintended conclusion or distraction. Repair material mismatches and retest with a fresh view. Then supply source data for a separate factual check.
4. If independent review is unavailable, report self-review only and leave independent status unverified. Deliver the requested work with the gap disclosed. A script, another prompt in the same conversation or the author's own checklist cannot confer independent approval.

## Release decision
- Block delivery as a final design when factual errors, unreadable content, dominant repetitive layout, broken primary controls or missing requested content remain. If user requests a draft/review version, label it as such and identify blockers.
- If a pass cannot be performed due to tools or time, state the exact gap. Never claim physical projection, independent review, or font availability on an untested device.
- Record revisions and justified tradeoffs. Present files, concise change summary and actual test scope. See `../templates/review-report.md`.

## Full builds

Check the [approval record and rehearsal loop](collaboration.md) before marking a new talk ready. Compare the accepted spine, speaker pack and visible route after every material cut. Unresolved personal experiences, skipped human decisions or a missing independent pass keep the build at review-draft status. A scoped edit or critique does not require rebuilding a talk. Record the actual coverage.
