# Shared bespoke composition

Use the [library example](../examples/scene.json) with [one approved spec](../examples/deck.json). Design at 960 × 540 points. Start with the takeaway, chart or demonstration, then place the supporting evidence and the navigation cues. Design each page directly. The browser and PowerPoint adapters both consume the resolved objects.

## Build and compare

```sh
python3 scripts/deck.py examples/deck.json --scene examples/scene.json --pptx --out work/native
python3 scripts/audit-talk.py work/native/audit.json
python3 scripts/audit-scene.py examples/deck.json work/native/bespoke.pptx --scene examples/scene.json
node scripts/render-qa.cjs work/native/bespoke.html work/native/html
python3 scripts/contact-sheet.py work/native/bespoke.pptx --compare work/native/html/slides.pdf --out work/native/compare
python3 scripts/audit-scene.py examples/deck.json work/native/bespoke.pptx --scene examples/scene.json --pdf work/native/compare/bespoke.pdf
```

The left column shows Chromium, the right shows the LibreOffice render. Inspect both, including the appendix and speaker notes. Record each correction and retest in the [review report](../templates/review-report.md). The static composition must explain the story on its own. These adapters emit no Morph transitions.

`bespoke.html` and `bespoke.pptx` are the individually composed versions. `deck.html` and `deck.pptx` preserve the compiled route. All use the same audit and speaker pack. Omitting `--pptx` keeps both HTML outputs available without Python Office dependencies. Supply the graph either as top-level `scene` in the spec or via `--scene` on a full build. Use the same `--design` file during verification if supplied at build time. CSS-only `--bespoke` is a separate mode. Build into a fresh directory.

## Author the graph

Use an optional `shared` array for recurring objects and a `pages` map keyed by every slide ID. Each page has an `objects` array. Set `inverse: true` on a page to exchange canvas and text. Every object has a stable `id` unique within the page, a `type` and a `box` of [left, top, width, height]. Use ASCII letters first, then letters, digits, underscore or hyphen. IDs become PowerPoint selection pane names and HTML `data-object` attributes. Draw shared objects first, then page objects, with all text in the foreground. Use meaningful reading order for text.

| Type | Fields and behavior |
|---|---|
| text | `ref` binds to approved content. `font` selects display, body or mono. `size` selects hero, display, title, body, code or label. `color` selects text, canvas or accent. Optional `bold` and `align` (left, center, right). |
| shape | `kind` is rect, ellipse, triangle or parallelogram. Use a thin rect for a divider. `fill` selects text, canvas, accent, rule or tint. Rule and tint follow the current palette. |
| chart | One native horizontal bar series for the slide's audited shares in ledger order. Optional `fill` defaults to accent. Place text labels in separate boxes aligned to the bars. The HTML reader includes an accessible table. Use the compiled adapter for paired scatter charts. |
| image | `asset` is an ID in the spec's `images` object. Each entry has a `path` relative to the spec directory and meaningful `alt`. Use approved local PNG or JPEG files, with a matching aspect ratio. The picture is independently movable in PowerPoint and embedded in HTML. Never flatten the slide into a picture. |

Bind each required field exactly once. Use `section`, `takeaway`, `route`, `id` and zero-based `body.0`, `body.1`, etc. To separate a heading and explanation in a multiline entry, bind all its nonempty lines as `body.0.0`, `body.0.1`, etc. Optional `step.0` etc. supply numbered timeline or flow markers.

For evidence pages bind `source` and every ledger row. For shares, choose a single `ledger.L1.label` or the three fields `ledger.L1.name`, `ledger.L1.fraction`, `ledger.L1.percent`. Paired results use the label plus `ledger.L1.pair.0` and subsequent pair IDs by index. Use the actual ledger keys. Change copy, values, notes and seconds in the spec only.

## Check the exported file

Full builds reopen the native file and write `scene-audit.json`. Re-run the read-only audit on an edited copy to detect differences in object identity, order, geometry, text, notes, picture bytes and chart series values. It compares exact generated objects and can flag harmless edits by other applications. The optional `--pdf` checks each box for the expected text near its original coordinates, allowing for whitespace and glyph bounds. Outlined text or broken font mappings can prevent extraction. Check appearance, occlusion and data sources separately.

Text boxes keep fixed type sizes. For deliberate line breaks set `breaks` to increasing character offsets, for example `[4]` inserts a newline after the fourth Unicode code point. Revisit these offsets after edits. Inspect `overflow_warnings` for the page and object, estimated width and height and available space in points. Allow room for font substitutions. Resize or reposition objects first. Rebuild after changing a preset. Width estimates and rectangular contrast checks cannot detect every overlap, image contrast problem or substitution. Inspect rendered text on the target device.
