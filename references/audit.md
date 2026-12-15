# Optional live talk audit

For a [spec build](production.md), edit the deck JSON and regenerate the audit input. For an existing deck, reconcile the [storyboard](../templates/storyboard.md) and [metric ledger](../templates/metric-ledger.md) against the render. This helper checks a structured export, with no network or dependencies. Use equivalent manual checks for unsupported statistics, languages and reading-only decks. Do not alter a user's visible copy just to fit the parser.

From the skill root, run with Python 3.9 or newer.

```sh
python3 scripts/audit-talk.py evals/valid.json
python3 -m unittest discover -s evals -p 'test_*.py'
```

Copy [the synthetic example](../evals/valid.json) to a project work area and replace the data. The input is UTF-8 JSON. Keep raw data and plans private where required.

## Plan fields

- `slot_s` and `reserve_s` are seconds. Include Q&A, setup and contingency in the reserve. Optional `han_per_min`, `words_per_min`, `max_demos` and `max_action_s` override [planning defaults](storytelling.md#budget-the-route-before-designing-pages).
- Each object in `slides` has a unique string `id`, `role` (main or appendix), one `takeaway`, `visible` default text and non-overlapping counts of `buttons`, `tabs` and `disclosures`. Exclude global navigation. Inspect hidden content and exports separately. Use rendered text or an inspected transcription, including chart labels.
- Each main page has `speech` with numbers expanded as spoken, `planned_s` including actions, `action_s` for demo time without speech, `pause_s` including transitions, and `required_actions` to understand the core finding. One page with positive action time counts as one demo. Count multiple demos on a page separately in the manual budget. The route sums the greater of plan and estimate per main page. Counts split Han characters and other word tokens approximately. Inspect abbreviations, code and mixed-script speech manually.
- Optional `response_s` sums the positive wait or exercise times for real audience responses. The plan includes the prompt and fallback in speech. The audit checks that the page budget covers the whole exchange, separately from demos and Q&A.
- Optional `aliases` are literal, case-sensitive terms to flag in visible text or speech. Check false positives such as quoted labels and source code.
- For HTML, after the slide settles, the [layout probe](interaction.md#checking-rendered-html) returns `inventory` with text and native/ARIA control counts. A text node counts in full if any of its rectangles intersects the visible area. The separate `renderedText` field includes off-screen scroll content. Closed details need a second pass after opening. Copy only relevant fields locally. Check partially visible lines, occlusion, scrolling and generated content manually. The probe does not inspect slide notes, canvas text or hidden states.

## Supported numeric checks

Each supported percentage in `visible` needs a metric containing its exact local `label` with one percentage, a `source` pointer, a `group` ID for cells claiming a common comparison and a `scope` ID for the actual population and window. Use the same group for the same table row. Reconcile scopes against the ledger. These fields are author-supplied, so the tool cannot establish whether the grouping or raw data is honest.

- `share` uses integer `count` and positive `n`. Include the fraction as `count/n` beside its percentage.
- `saving` handles lower-is-better matched totals on nonnegative inputs. Use `pairs` of [unique identifier, baseline, candidate] in one unit and printed numbers as strings in `total` and `mean`. Put the saving, average and wins/base fraction in the label. The sign convention is positive for savings, negative for increases. Check the accompanying direction words yourself. Report ties and excluded attempts separately.
- Use plain decimal points and ungrouped digits. The helper expects signed or unsigned percentages ending in % or ％. Rounding is half away from zero to display precision. It checks numeric presence, not the meaning of surrounding text. Verify repeated values, units, baseline labels and any percentages shown in words manually. Never infer wins from totals.
- For other measures, retain the original label in the human audit, recompute independently and document the result. An unmapped percentage flags a gap in automated coverage. It does not itself establish a bad calculation.

Exit 0 means no detected hard failures in these checks. Resolve any REVIEW messages. Exit 1 means a required check failed or a percentage needs mapping. Exit 2 indicates invalid input. Inspect presentation quality, selection bias, links, accessibility and reviewer independence separately.
