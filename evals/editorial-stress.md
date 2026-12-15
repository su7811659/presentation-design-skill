# Editorial scene stress test

Manual regression case for the [shared scene adapters](../references/scene.md). The baseline used the six-page repair report and its appendix on `98639af`. Keep the source report and rendered artifacts in the local review bundle. For another deck, use comparable text lengths and preserve its own numbers and notes.

## Protocol

1. Freeze the content, ledger, IDs, interaction level and time budget. If a pointing cue contradicts the composition, correct the notes first and rebuild the control. Compare both audits and speaker packs byte for byte.
2. Use a single 960 × 540 pt scene for both formats. Use warm paper, dark ink, a vermilion accent, serif display, sans body and mono labels. Keep a record of the actual fonts in Chromium and the office PDF. Repeat without the designated fonts to isolate substitution.
3. Run the scene and speech audits. Require native text and shapes only for this case. Check every note against the pack, both theme parts for Latin, East Asian and Hant display fonts, and every text box in both PDFs. Compare object bounds by ID before diagnosing glyph drift.
4. Review each pair at slide size and in the contact sheet. Log overflow estimates, line wrapping, fallback, baseline differences and any manual approximations. Do not add a layout or special renderer branch to satisfy a case.

## Observations on the repair report

| Page | Stress case | Result |
|---|---|---|
| P01 | Left-aligned spanning title, heavy short rule and asymmetric open space | With the same serif family, the Latin word started 18.81 pt farther right in LibreOffice. The box matched. |
| P02 | Four columns with mono indices and fine rules | All four captions kept two lines. The speaker now points across the four items and returns to the second. |
| P03 | Narrow two-line heading and three wide rows | A square marker sat a little low in Chromium relative to the text. |
| P04 | Solid panel opposite a hollow one | The outline required four independent rectangles. Resizing requires editing all four. |
| P05 | Inverse page with three mono lines | Separate boxes at 62 pt intervals yielded 62.25 pt steps in Chromium and 61.99 to 62.03 pt in LibreOffice. |
| P06 | Large serif fractions with small mono percentages | Widening the first box from 296 to 300 pt cleared a 297.2 pt estimate. After changing faces and aligning boxes, rate minus fraction baselines went from +15.00 to −0.75 pt in Chromium and −5.53 to +0.96 pt in LibreOffice. |
| A01 | Tighter evidence rows with the same running head | Extra spacing between scripts in LibreOffice left both rows intact. |

All 57 text boxes and 40 shapes retained their native bounds. Both PDFs yielded 57 text matches. Removing the Noto CJK TC faces lost the serif hierarchy. These measurements describe this run only. Measure the PDF text origins again when fonts or rendering engines change.

The practical limits were missing baseline anchors, mixed runs, explicit leading, strokes and grouping. The test used manual text offsets, independent lines and filled shapes. Vertical text, rotation, gradients, shadows and clipping were outside the exercised compositions. No animation or desktop PowerPoint playback was evaluated.
