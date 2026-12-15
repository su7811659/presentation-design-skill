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

## Gate B2: source assets and screenshots
Check whether real assets were used where they materially help (not by quota). Inspect every inserted visual at slide scale, including crop, readability, attribution, original URL, date/version, permissions and privacy. Confirm screenshots actually came from the stated page, excerpts and simulations are labeled, logos do not imply endorsement, and source assets/fallbacks render offline when claimed. For community feedback, inspect source links, translation accuracy, dates, sample caveats, deduplication, contrasting findings and scroll affordance. See [asset sourcing](asset-sourcing.md).

## Gate B3: community evidence (when applicable)
Verify relevance and firsthand status against original context; deduplicate cross-posts and distinguish contributions from unique people and benchmark runs. Check evidence types, primary conclusion denominator, multi-label tag counts, platform/author concentration, translation fidelity and selection bias. Reconcile dataset, list, chart and filter states; verify actual sample size versus target. Inspect platform icon provenance and text fallbacks, scannability, label semantics and scroll behavior. Confirm claim-to-own-evidence assessments cite the appropriate tests and acknowledge retrospective comparisons and untested conditions. See [community research](community-research.md).

## Gate C: engineering QA
Check slide count, footer/page numbering, navigation, sources, speaker notes and transitions. Measure clipping and overflow of actual content, including headers, chart labels, interactive alternate states and expansion. Test keyboard navigation, slide index, reset, click and accessibility states, presenter sync and offline behavior where applicable. Test at common resolutions; do not claim exhaustive interaction coverage if only representative states were exercised. An intentional inline expansion may scroll, but the default view and critical limits should not be clipped.

## Gate D — Rehearsal
Read the title sequence and speak the handoffs. Follow the main route once with the controls a presenter will actually use. Skip an optional reveal, revisit an earlier slide and check the closing cue. Record where a statement depends on hidden evidence or a control steals focus. Label pacing as planned or timed.

## Release decision
- Block delivery as a final design when factual errors, unreadable content, dominant repetitive layout, broken primary controls or missing requested content remain. If user requests a draft/review version, label it as such and identify blockers.
- If a pass cannot be performed due to tools or time, state the exact gap. Never claim physical projection, independent review, or font availability on an untested device.
- Record revisions and justified tradeoffs. Present files, concise change summary and actual test scope. See `../templates/review-report.md`.
