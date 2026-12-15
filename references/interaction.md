# Audience participation

Infer the level from the actual session and record it on the assumption card. Honor an explicit choice. Apply the level to openings, examples, transitions and closing lines in every format. Keep the six intake groups. Separate reserved Q&A, rehearsal questions, on-screen headings and presenter-operated controls from requests for a live response.

| Level | When to infer | Script gate |
|---|---|---|
| `none` | Routine internal, RD or executive reports, recorded briefings | State the point directly or answer it immediately. No requests for a show of hands, responses, guesses, chat input or waiting for volunteers. |
| `rhetorical` | The speaker wants a question-led explanation without participation | Say the question and answer in the same beat. No response cue or polling time. |
| `real` | A workshop, poll, exercise or explicit audience discussion | Write the exact prompt, expected observable response, positive wait or activity seconds and a speakable fallback for silence. Include the full exchange in page and route budgets. |

For example, replace 「你會怎麼請 Claude 幫忙？」 in a routine RD report with 「我先把錯誤訊息交給 Claude，請它列出可能的原因。」 For a rhetorical delivery use 「第一步要給它什麼？我先給它錯誤訊息。」 For a workshop ask 「請各組說出一項要提供的資料。」 Expect an input such as a log, allow 15 seconds, then use 「我先示範，把這段錯誤訊息貼進去。」 if nobody answers.

Before delivery, read every spoken line and stage cue. Catch implicit invitations such as 「請大家猜一下」 even without a question mark. Keep the talk understandable if nobody responds. Rehearse each fallback, verify the waiting time and remove the interaction if the route cannot fit. See the [structured input](production.md#audience-interaction).

## Interaction design for HTML presentations

Interaction should support a speaker's narrative, not require the audience to discover a web app. The default slide should tell the story even if no controls are used.

| Content | Useful action | Why |
|---|---|---|
| Timeline | Click the timeline to unfold detailed milestones inline | Show the history at a glance, then expand context without leaving the slide |
| Tool workflow | Step through actual inputs, intermediate results, and outputs | Explain dependencies visibly |
| REPL/code | Execute a safe predefined demonstration in steps, reset it; label simulations | Show state and behavior rather than merely describing it |
| Data filtering | Toggle fields to change the returned JSON and visible volume | Make the mechanism observable |
| Results chart | Select a metric or sample; update graph, units and caption; hover/focus for values | Explore the evidence directly |
| Dense method details | Expand a clearly named region below the main visual | Preserve the main composition while enabling detail |

Avoid generic “learn more” drawers that appear on every slide, controls that only change an explanatory sentence, gratuitous animations, and hidden critical caveats. Do not add interaction to covers, transitions or conclusions by default. Use controls that are discoverable, accessible via keyboard, and do not hijack navigation. Test reset/state persistence, expanded scrolling, focus, speaker view and layout for every important state. Distinguish slide-level navigation and within-slide action. Keep interaction labels concise; don't make the deck look like a dashboard. For PPTX, use only interactions supported by the target format; do not pretend a live web demo works in a static file.

## Live time and reading mode

- **Live** — zero required scrolls, tab changes, hovers or reveals to understand a result or its caveats. Show the key comparison together. A demo can illustrate the mechanism. Provide a static state and fallback sentence covering the outcome. If the user requests an interactive workshop, budget participant activity explicitly.
- **Budget** — set the number of live demonstrations and total interaction seconds before building. In a conventional talk, start with at most one planned demo per ten minutes (round up) and 15% of available time for actions, waits and resets. These are planning defaults. Adapt to the user and record any exception. Count a multi-click sequence as one demo and budget every step. Move lower-value actions to the reading route if the estimate exceeds the cap.
- **Reading** — make complete tables, raw evidence, filters and long examples reachable without burdening the live route. Preserve requested controls and deep links. Test returning from details and advancing while a widget has focus.
- **Fallback** — exercise next and previous with arrow keys and Page Up / Page Down, plus the actual remote when available. Distinguish keyboard simulation from a hardware test. Check print preview or PDF for hidden panels, cropped figures, repeated controls and missing conclusions. Supply a printable summary when a live action carries meaning.

## Checking rendered HTML

After adding or moving slides, check every jump into and back out of the sequence. Prefer stable slide identifiers over numeric offsets. Confirm the footer, deep link, outline, presenter notes and “next” cue agree. Test a real sequence such as filter → reset → advance → return. Preserve native keys on sliders, text fields and selects. Provide a way to leave the control and resume navigation.

The optional [layout probe](../scripts/check-layout.js) checks text against the selected slide and nested clipping ancestors, including code blocks with a height limit. Evaluate it on a visible, settled slide. The following Node example assumes an existing Playwright page, with the current working directory at the skill root.

```js
const fs = require('node:fs');
const probe = fs.readFileSync('scripts/check-layout.js', 'utf8');
const options = { root: 'section.slide:not([hidden])' };
const result = await page.evaluate(probe + '(' + JSON.stringify(options) + ')');
console.log(result.checked, result.findings);
```

Adapt the selector to the deck. The probe reads the first match. Its inventory estimates visible text and controls. See [audit input and limitations](audit.md#plan-fields). Wait for transitions to finish and verify that the expected slide is active. Repeat at presentation size and a smaller size, then exercise alternate tabs and the longest labels. Set `ignore` to a CSS selector for an intentionally scrolling list only after checking it separately. The default tolerance is two viewport CSS pixels.

Treat findings as review candidates. Inspect the rendering and ensure the number of checked text nodes makes sense. A zero count provides no coverage. This checks text rectangles against axis-aligned bounding boxes. It can miss overlaps, clipped images, canvases, cross-frame content and some SVG or rotated text. Scrollable or intentionally masked text can trigger findings. Test scrolling, overlays, contrast, off-screen slide placement, focus and keyboard behavior separately.
