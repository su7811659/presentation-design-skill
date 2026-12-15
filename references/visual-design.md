# Visual design

## Consistency is not repetition
Use a shared grid, margins, type system, and meaningful color mapping. Individual pages need different visual hierarchies: an editorial cover; a release note or real artifact with a question; a large technical diagram; an immersive code example; a focal metric; a scale chart; a reflective statement; a decision page. These are composition possibilities, not a template carousel. Adjacent comparable charts may deliberately share a layout. If three adjacent unrelated pages look alike in a contact sheet, reconsider them.

## Typography
- Choose one highly legible body family and at most one contrasting display family unless there is a clear need. A monospace face is justified for code; tabular numerals help aligned numeric comparisons. Use available CJK glyphs for the audience language and verify actual rendering.
- Use large type as a compositional element, not merely a label above cards. A key number may dominate a slide, and a technical example may dominate another. Avoid a uniform bold heading plus tiny captions.
- Aim for readable body type at projected size; for conventional 16:9 PPTX use roughly 30–44 pt titles and 20–28 pt body as starting points, not rigid limits. Validate at actual display size and consider room size, language and chart labels. Do not shrink content to make it fit; rewrite, split, or expand details.
- Control line lengths, wrapping, leading, baseline alignment and numerical formatting. Verify mixed CJK/Latin text and titles with long English terms. Do not rely on a font being installed; disclose fallback differences.

## Composition and color
Pick a focal point and organize secondary content around it. Use asymmetry, scale, whitespace and alignment to lead the eye. Avoid centering all pages, putting all content in the top half, or treating every section as a panel. Avoid arbitrary accent colors: neutral backgrounds and restrained accents are a starting point, not an aesthetic obligation. Use semantic colors consistently for data series, and direct labels or patterns so meaning does not depend on color alone. Use dark or high-impact pages only where they help the story and verify contrast.

## Images, icons, diagrams
A useful visual depicts the actual subject: a real or explicitly labeled simulated terminal, a document fragment, a concrete workflow, or a chart. Avoid decorative stock images for abstract technical material unless they carry a clear narrative function. Respect permissions; do not reproduce references without rights.

Icons may clarify navigation, actions, object types, or relationships. They may also be a meaningful visual device for a specific composition. They are not prohibited. The failure pattern is adding one to every label in identical position, with equal visual weight, across consecutive pages. Decide whether each icon helps recognition; remove or reposition unnecessary ones. Do not compensate for bland typography by adding more icons, and do not mechanically delete all icons to satisfy a critique.

## Charts
Prefer the chart that fits the data and question. Directly label units, series, comparisons and relevant baselines. Avoid misleading shared axes for incomparable studies. Highlight the main finding without hiding sample size, outcome definition or essential limitations. Use tables when exact values are the point. Avoid choosing a new chart type merely for aesthetic variety.

### Read a chart from the back row

Cover the legend or view the slide in grayscale. If the lines become ambiguous, label their ends directly, differentiate strokes or use markers. Leave space for endpoint text and check the state where two lines finish closest together. Give bars a common zero origin for length comparisons. If small changes disappear, compare differences on a clearly labeled scale. Put essential units, population and time boundaries in editable text. Offer an equivalent summary or table when a detailed figure needs one. See the [UK Government Analysis Function checklist](https://analysisfunction.civilservice.gov.uk/policy-store/charts-a-checklist/).

## Accessibility at presentation scale

Use the [WCAG text contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) as a minimum design target. Aim for at least 4.5:1 for normal text and 3:1 for large text (at least 18 pt regular or 14 pt bold, or equivalent). Use at least 3:1 against adjacent colors for [essential graphical objects and control indicators](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html). Measure actual foregrounds and backgrounds, including highlighted code, muted context and focus states. Check the weakest portion of gradients and image overlays. Projection may need stronger contrast.

Pair color with text, patterns or shapes, then verify in grayscale. Check keyboard order and focus, meaningful alternatives for charts, document reading order and a static equivalent for interactions. Record actual tests and untested devices. Contrast alone cannot establish accessibility compliance.
