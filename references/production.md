# Build and rehearse a deck

Use the [collaboration stops](collaboration.md) before running the corresponding commands. Commands assume the skill root and write to an example project directory `work/`. Use a fresh, private output directory per revision so stale PDFs and thumbnails cannot be mistaken for current results. Keep the spec with the project. Never edit rendered copies independently.

Python 3.9+ standard library suffices for validation, previews, standalone HTML and the speaker pack. Optional adapters use `python-pptx` 1.x, PyMuPDF and Pillow. Chromium QA uses Node with Playwright and its Chromium installation. The generated HTML has no runtime packages or external requests. The templates use Traditional Chinese controls and speaker prompts. Localize those strings when delivering in another language.

Install only the adapters needed, in a local project environment. For example, in an activated Python environment and a Node workspace with the scripts on its module search path:

```sh
python3 -m pip install 'python-pptx>=1,<2' 'Pillow>=10' 'PyMuPDF>=1.23'
npm install --no-save playwright
npx playwright install chromium
```

## Previews

Only after story approval, create a minimal JSON with title, type, representative slide and its cited rows. See [the synthetic example](../examples/deck.json). Samples need a selected style. Slot and notes can wait until the full build. For unrestricted style browsing omit `--styles`. The gallery skips incompatible combinations and reports them. A requested incompatible trio fails so the choice can be corrected.

```sh
python3 scripts/deck.py examples/deck.json --out work --preview P02 --styles swiss editorial technical
node scripts/render-qa.cjs work/gallery.html work/style-review
python3 scripts/deck.py examples/deck.json --out work --samples P01 P02 P03
node scripts/render-qa.cjs work/samples.html work/sample-review
```

Show actual renderings. Select styles without changing the evidence. Review the timed [storyboard](../templates/storyboard.md) before the sample stop. For mandatory templates, follow [ingestion](ingestion.md). The gallery renders responsive thumbnails. Browser QA also exports full-size PNGs and a previews.pdf for aligned comparisons. Check samples at full slide size before locking type.

## Spec and full build

```sh
python3 scripts/deck.py examples/deck.json --out work --pptx
python3 scripts/audit-talk.py work/audit.json
```

Omit `--pptx` for a standard-library build. Output includes `deck.html`, optional `deck.pptx`, `speaker-pack.md`, `tokens.json` and `audit.json`. The PPTX adapter uses native editable text boxes, charts with embedded data and speaker notes. It adapts geometry for PowerPoint. HTML interaction, motion, shadows and exact type wrapping do not carry over. Audit is mandatory on full builds. A successful build is still a review draft until [release checks](review-gates.md) pass.

### Two views of one spec

Start with bespoke composition and generate its compiled companion from the same spec. Use the standalone compiled build above for a PowerPoint-first request, a tight deadline or a quick internal report. For a shared composition across editable PowerPoint and HTML, use the [scene workflow](scene.md). It also produces the compiled outputs. Use the following CSS alternative for web-specific composition. It has no effect on native PowerPoint geometry.

```sh
python3 scripts/deck.py examples/deck.json --out work/dual --design examples/design.json --bespoke examples/bespoke.css --pptx
node scripts/render-qa.cjs work/dual/deck.html work/dual/compiled
node scripts/render-qa.cjs work/dual/bespoke.html work/dual/custom
python3 scripts/contact-sheet.py work/dual/custom/slides.pdf --compare work/dual/compiled/slides.pdf --out work/dual/pairs
```

`--design` accepts only a replacement `style` and/or a `layouts` map from page ID to named layout. Both views and PPTX use the resulting selection. The same density, ledger and timing checks apply. `--bespoke` adds a second HTML file with identical page markup. Use trusted, offline CSS scoped to `[data-page=P02]` inside the cloned presenter frame. Recompose the headline, body, figure and individual items with selectors. Preserve mobile reading, notes, visible copy, order and caveats. The CSS guard catches common copy and asset mistakes, and cannot sandbox untrusted stylesheets. Change copy only in the spec. Rebuild into a fresh directory and review both views.

Every full build writes a fresh `review.json`. Keep completed review notes separately. Three or more identical layouts in succession on the same route produce a console warning and an entry with IDs. Explain purposeful repetition in `layout_reason` on a slide in the run or in the report. Inspect every page and fill in the four visual decisions in [Gate B](review-gates.md).

### Input fields

| Field | Contract |
|---|---|
| title, lang, type, venue, style | Nonempty title, language tag, primary [type](types.md), meeting / classroom / hall and a [style object](styles.md). Language defaults to zh-TW and venue to meeting. |
| slot_s, reserve_s | Live slot and all reserves in seconds. Use the [audit options](audit.md#plan-fields) to set rates, aliases and demo limits. Use the existing manual reading workflow for reading-only work without a speaking budget. |
| slides | Ordered array, first page main. Each has a unique stable id beginning with an ASCII letter then letters, digits, hyphens or underscores, role main / appendix, section, takeaway, layout and body array. The takeaway is the visible headline. Optional evidence opens in reading mode. |
| seconds, action_s, notes | Per slide including appendix. Positive plan including pauses and optional silent action time. Notes contain open, say, point, pause_s and bridge. Use the last main bridge as the closing line. The optional deck opening overrides the first spoken page (or its opening sentence for pages over 35 seconds). Check its actual 30-second duration. Use separate point cues. |
| ledger, alt | Deck ledger maps IDs to rows. A chart page lists corresponding IDs in its ledger array and requires meaningful alt text. Reading mode adds the table. The source is visible in the footer, so use a short, non-sensitive reference. Keep the full provenance in the [metric ledger](../templates/metric-ledger.md). |
| questions, unknown | Array of ask, answer, target appendix ID and return main ID. Use a truthful unknown-answer line. Rehearse returning from the actual question. |
| cuts | Array of save_s, skip (distinct interior main IDs) and bridge. Plan 300 and 600 seconds where feasible. The tool checks the sum of skipped budgets. Subtract the spoken bridge cost and rehearse each shorter version. |

Use one time unit in JSON, seconds. Convert the storyboard minutes once. Each chart row has name, kind, source, scope and group. A share requires count and n. The renderer generates the fraction and one-decimal percentage. A saving uses [matched rows and a checked label](audit.md#supported-numeric-checks) with total and mean. Small-sample points show baseline minus candidate in pair order, up to eight pairs. Name the unit, sign convention and order on the page. For larger studies or unsupported metrics use a suitable separate adapter and the manual review path. Never discard inconvenient rows to fit. The audit compares visible percentages with mapped rows and excludes appendix time. Verify intended meaning, source accuracy, spoken values and actual rendered text separately.

## Audience interaction

Write the inferred or confirmed `interaction_level` from the [assumption card](collaboration.md) into the spec. Use `none`, `rhetorical` or `real`. Legacy JSON defaults to `none`. Check all lines for [audience participation](interaction.md#audience-participation). Punctuation alone cannot distinguish a quoted question or self-answer from a request for responses. Review any flagged question and check implicit requests manually.

For `real`, add a nonempty `notes.interactions` array on each participating page. The compiler requires at least one main-route prompt. Each prompt follows the main explanation and precedes the bridge. A single example entry follows.

```json
{"prompt":"請各組說出一項要提供的資料。","expected":"一項輸入，例如錯誤訊息","wait_s":15,"fallback":"我先示範，把這段錯誤訊息貼進去。"}
```

Budget for the prompt, wait or exercise, and spoken fallback. Keep this time within the page's `seconds`. The audit counts the fallback conservatively and excludes the expected answer from speaker text. Never duplicate the wait in `pause_s`, `action_s` or the Q&A reserve. Rehearse the actual exchange.

## Live and reading controls

Open the HTML locally in a modern browser. Arrow keys, Page Up and Page Down follow the main route. I opens searchable navigation, Esc closes it or returns from backup. P opens a synchronized presenter window with current and next previews, notes, timer and private search. Allow popups for that local file. B blanks the audience display, D toggles drawing, C clears ink. R toggles a phone-friendly reading route with searchable pages, notes and expandable evidence. Use a URL fragment such as `#A01` for direct access. If the presenter display fails, use the separate speaker pack. For slow hardware or unavailable browser features, switch to the tested PDF.

HTML and handouts contain notes and optional evidence. PPTX can contain workbook data. Check all three before distributing anything to readers. Share a cleared static export if notes are private.

## Rehearsal

Start the timer on the first page, advance normally and pause at the end. Appendix detours pause the main clock. Revisits accumulate. Download `run.json` in the presenter window before resetting. For manual timing use the same shape, e.g. `{"seconds":{"P01":34,"P02":52},"stalls":{"P02":"分母念錯，重來一次"}}`. Only include measured main pages. A partial run has no inferred total.

```sh
python3 scripts/deck.py examples/deck.json --out work/timed --run work/run.json
```

The new pack compares observed and planned cumulative times and flags overrun by section. Keep the original plan for comparison. Move or trim secondary material, replace the affected seconds in the spec after confirming the run and regenerate all requested outputs. Run the recall and adversarial Q&A exercises in [collaboration](collaboration.md#rehearsal-loop). A timing file alone cannot establish readiness.

## Rendered QA

```sh
node scripts/render-qa.cjs work/deck.html work/browser
python3 scripts/contact-sheet.py work/browser/slides.pdf --out work/html-review
python3 scripts/contact-sheet.py work/deck.pptx --out work/office-review
```

The browser pass runs offline at 1440 × 900 and 1024 × 650 with reduced motion. Inspect `layout.json`, individual PNGs, the slide PDF and the A4 handout with expanded evidence. The [probe](interaction.md#checking-rendered-html) can miss overlaps. Compare each thumbnail with the full slide at projection size. The PPTX pass needs local LibreOffice (`libreoffice` or `soffice`, alternatively the LibreOfficeKit `dsoffice` CLI). If unavailable, pass a locally exported PDF. Inspect six-up sheets, fonts, native notes, chart editing and page count. For side-by-side comparison add `--compare reference.pdf` to the contact sheet command with equal page counts in matching order. Use only trusted files.

The browser pass writes `fonts.json` beside `layout.json`. Compare requested stacks with the families Chromium used for rendered glyphs in each page's text roles at 1440 px. A role may need multiple fonts or contain no text. Report substitutions. For a PowerPoint export also run `python3 scripts/inspect-style.py work/office-review/deck.pdf` to see actual exported PDF faces. Substitution depends on the host.

Inspect changed pages and neighbors again after every revision. Record which machines, fonts and controls were exercised. Keep self-review, an independent critic and an actual timed human test distinct.
