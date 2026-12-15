# Select and lock a style

Use the [outcome](types.md), projection distance, brand and actual content. Recommend three compatible choices with reasons. Render the same representative slide in each before the human chooses. Keep wording, evidence, device and caveats fixed. Confirm the cover, result and most demanding page at real size before scaling. [Commands](production.md#previews) build both comparisons. Record what the speaker chose and rejected in the [taste profile](../templates/taste-profile.md).

## Starting points

| Preset | Good fit | Avoid | Treatment |
|---|---|---|---|
| editorial | Reflection, strategy, narrative research | Dense code, long labels squeezed into columns | Serif, warm paper, split headline and proof |
| swiss | Decision, incident, high contrast keynote | Soft shadow or rounded surfaces on strict Swiss | Square geometry, strong alignment, one red emphasis |
| technical | Live engineering, code and traces | Bright halls without testing, print in native dark | Monospace, dark background, side-by-side bar labels |
| corporate | Executive, status, product | Substituting it for a required company master | Restrained blue, intermediate margins, direct headings |
| data-report | Technical, academic, repeated metrics | Emotional opening or tiny dashboard panels | Compact scale, teal bars, no motion |
| playful | Informal training, reflection | Incident, executive, serious harm or bad news | Larger type, berry accent, rounded focal area |

Related presets inherit contracts from [styles.py](../scripts/styles.py). These are token variations. Names such as watercolor, glass or collage select color, depth, shape and typography cues. They do not add bitmap textures, translucent grids or generated assets.

| Family | Variants | Use / avoid |
|---|---|---|
| Order | minimal, flat, material, bento | Decision and status. Avoid decorative icons in minimal, unrelated tile walls in bento. |
| Editorial | newspaper, book, e-ink | Reading and reflection. Avoid multi-column fine print on stage. |
| Technical | terminal, blueprint, dashboard, engineering | Technical and academic. Avoid unlabelled simulation and unrelated metrics. |
| Expressive | neo-brutalism, memphis, bauhaus, collage | Keynote or product launch. Keep neo-brutalism free of soft gradients. |
| Soft | clay, kawaii, organic, earth, watercolor | Training and personal stories. Avoid infantilizing the audience. |
| Atmosphere | glass, aurora, synthwave, y2k, pixel, luxury | A short opening or keynote. Avoid low contrast, busy backgrounds and thin type. |

The renderer excludes the expressive, soft and atmosphere families from incident and executive defaults. Check the rest against audience and evidence manually. Reject meaningless gradients, decorative icon grids, glass card walls, an identical silhouette throughout, AI-generated fake screenshots and arbitrary per-page color, radius, shadow or type. Use authentic material with rights. Repeat the same layout only to support comparison.

## Token contract

Use a named preset and named modifiers only. The source records primitive palettes, grid, density and font options. The resolved `tokens.json` records semantic canvas, text, accent, chart colors, font and CJK fallback, scale, type sizes, margin, columns, density cap, radius, shadow, motion in ms, contrast and allowed layouts. Treat depth and texture as subordinate to readability. The built-in surface is solid. Differentiate series by direct labels and shape even in grayscale. Use a zero origin for share bars, signed individual differences for paired samples.

- Mix by changing one dimension per comparison. Example `{"preset":"swiss","rounded":true,"palette":"earth","density":"airy"}` is a separately named project mix. Do not call it strict Swiss. Save the selected style object alongside its preview for reuse. Never edit one slide's CSS to solve density.
- Modifiers are `font` (sans, human, serif, mono), `palette` (ink, signal, navy, ice, teal, berry, earth, mono), `rounded` (boolean), `density` (airy, normal, dense), `variant` (light, dark, print), and `safe` (boolean for a contrast-checked alternate accent). For a confirmed source see [brand ingestion](ingestion.md). Print is monochrome and motionless. Check non-text contrast and color vision separately.
- Body minimums for meeting, classroom and hall are 18, 22 and 26 pt respectively. Label floors are 16, 20 and 24 pt. Raise these if the back row needs it. On a 960 × 540 pt canvas, one inch is 72 pt. The HTML adapter expresses sizes as a fraction of slide width. A 1.26–1.33 modular ratio sets title and display levels. The active density limits are 72, 94 or 110 weighted units (one Han character or two per other word). Verify rendered fit separately.
- Use Noto Sans or Serif CJK TC for Traditional Chinese and SC for Simplified Chinese. Test punctuation and mixed Latin numerals, inspect actual browser and PDF fonts and report substitutions. Fonts are not embedded. Make one click advance one meaningful step. Keep caveats visible throughout and honor reduced motion.

## Named layouts

Every layout needs a section, a visible takeaway and a body array. This shared catalog is the allowed list for every preset. Use the tighter of the layout and preset limits. When blocked, split at a complete spoken thought or move secondary detail to an appendix, then regenerate, update the bridge and recheck time. Never silently alter the agreed route.

| Layout | Body | Ledger |
|---|---|---|
| cover | 1 opening promise | none |
| statement | 1–3 support lines | none |
| kpi | 1 scope or caveat line | 1 metric + alt |
| comparison | exactly 2 matched alternatives | none |
| timeline | 2–4 ordered stages | none |
| code-walkthrough | 1–7 real code lines, up to 54 characters each | none |
| data-headline | 1 interpretation or limit | 1–4 compatible shares or 1 paired series + alt |
| closing | 1–2 action lines | none |
| big-number | 1 qualification, with large count / denominator | 1–2 compatible shares + alt |
| dot-plot | 1 interpretation on a common 0–100% scale | 1–4 compatible shares + alt |
| quote | exact quote in takeaway, attribution in body line 1, optional context in line 2 | none |
| flow | 2–4 short steps in reading order | none |
| table | header and 1–5 rows, each a string with 2–4 nonempty cells separated by `\|` | none |

Use tables for textual comparisons. Percentages still need mapped ledger evidence. For comparison pages, separate a short column heading from its explanation with a newline.

## Type and components

Each preset resolves `fonts.display`, `fonts.body` and `fonts.mono` to ordered `latin` and `cjk` lists. Display drives headings and large results, body drives explanations, and mono drives progress, IDs and code. The serif option pairs serif headlines with sans body copy in both scripts. The older top-level `font` and `cjk` output fields alias the display primaries. Use the [ingestion contract](ingestion.md) for independent overrides. Local fonts only. Check the actual glyph report on the delivery machine.

Density controls gaps and padding in addition to copy limits. Material pairs a filled opener and a section badge with a two-column timeline and raised comparison panels. Swiss keeps straight rules and flat surfaces. In bespoke work arrange the same elements using grid, scale and alignment within the locked token system. Keep sources and caveats visible.
