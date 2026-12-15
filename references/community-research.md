# Community research and evidence-driven presentations

Use this workflow when a deck benefits from public user experiences, community reactions, real-world failure reports, or comparison with the presenter's own research. It is not mandatory for every presentation. The objective is to understand **what people actually experienced, in which circumstances, and whether our evidence supports their claims**, not to collect praise or maximize a comment counter.

## 1. Define the research question and sampling frame

- Name the exact product, feature, relevant versions, time window and language scope. Disambiguate similarly named features and unrelated product surfaces.
- Search varied neutral, favorable and unfavorable queries across accessible platforms: Reddit, GitHub issues/discussions, X, Threads, forums, public engineering blogs, and relevant communities. Do not restrict discovery to a single positive/negative keyword. A bug tracker is useful for failure modes but is not a representative sentiment sample.
- Prefer original posts, comment permalinks and primary hands-on reports. Open the actual text and relevant parent context. Search snippets, likes, reposts and thread comment counts are discovery signals, not verified experiences.
- A requested target (e.g. 200+ comments) is a collection goal, not a quota to satisfy by padding, copying comments, counting benchmark runs as users, or generating content. Record queries, platforms, date of collection, actual candidate counts, exclusions, and inaccessible sources. If only a smaller verified sample is available, report the shortfall and its impact. Do not promise later collection unless it is actually scheduled.
- Do not claim a probability sample, population satisfaction or majority opinion from convenience sampling. Authors may appear multiple times; note platform and author concentration when available.

## 2. Screen, deduplicate and preserve provenance

Define the analysis unit before counting: one unique substantive public contribution, normally a post or comment by an identifiable public account. Multiple messages repeating the same observation or cross-posted measurements are one evidence unit; link supporting copies. Different observations by one person may be distinct contributions but are not independent users. A study reporting many runs is still one contribution. Do not merge unrelated reports simply because they share a theme.

Assign each retained record one evidence type:
- **Measured comparison:** firsthand report with actual measurements and comparator; retain metric, baseline, workload, version, sample size and reported caveats.
- **Firsthand experience:** a described use case and observed outcome without comparable measurements.
- **Problem/compatibility report:** concrete behavior, failure or constraint, without an overall assessment of the feature's benefits. A bug report with a genuine comparative experience may qualify for the first two types; classify based on substance rather than the platform's issue label.
- **Implementation/configuration:** how to configure, reproduce or integrate a feature, without a substantive use outcome.
- **Question, request, speculation or unrelated:** normally excluded from user-experience statistics. A request containing direct experience may qualify if that experience is independently clear.

Keep the reason for inclusion/exclusion. Do not infer firsthand use from a headline, secondhand claim, agreement emoji or "please support this" request. For configuration-only comments, ask whether a non-expert listener learns anything about benefits or constraints. Move useful technical notes to the technical reference; omit the rest from the main feedback list.

For each included record preserve platform, public author/handle when available, publication date, permalink, source title, feature/version/environment where known, concise original excerpt or paraphrase, faithful target-language translation/summary, evidence type, primary conclusion, thematic tags, applicability, caveats and duplicate group. Respect source rights and privacy; keep excerpts short, preserve context, do not invent metadata, and link to originals. Make summaries explicitly distinguishable from direct translations. An English technical detail must be explained in everyday language before it is useful as a translated slide headline.

## 3. Classify along independent dimensions

Use a small, documented codebook and apply it consistently. Keep source, evidence type, conclusion and themes separate.

| Dimension | Cardinality | Example |
|---|---|---|
| Platform | One per original contribution | Reddit, GitHub, engineering blog |
| Evidence type | One per contribution | Measured comparison, firsthand experience, problem report, implementation |
| Primary conclusion | One per eligible experience | Overall favorable, mixed/conditional, overall unfavorable, no clear comparison |
| Themes / scenarios | Zero or more per contribution | Token reduction, lower cost, faster, slower, tool batching, local file operations, long sessions, output quality, compatibility |
| Applicability | Multiple if useful | Suitable, caution, context unknown; include the actual workload/condition |

Primary conclusion is not a synonym for the number of favorable tags. A contribution reporting lower cost but worse elapsed time is mixed unless the author clearly makes a qualified overall judgment; document borderline cases. Unknown is a valid outcome. Do not assume a complaint is a globally negative verdict. Keep polarity separate from topic and do not label a missing measurement as no effect.

Normalize synonyms (e.g. token saving and fewer tokens) but retain distinct metrics (token volume, billable cost, elapsed time, model requests, correctness). A single contribution can describe both speed improvement in one workload and slowdown in another. Give it both thematic tags, count it once in its primary conclusion. Each record counts at most once per tag. Record the context of each theme and do not infer a theme from a platform icon or author. Review ambiguous cases against source text; if possible double-code a subset and report actual agreement rather than claiming validation.

## 4. Compute statistics from the verified dataset

Create a machine-readable dataset (CSV or JSON) and generate aggregates from the same included records used in the list, not from independently typed chart values. Freeze the denominator and distinguish:
- candidates retrieved, unique substantive contributions retained, excluded/duplicate contributions;
- eligible user experiences (measured and firsthand) versus other technical reports;
- unique contributors where known versus contribution count; experiment run count is a separate measure.

Use a mutually exclusive, exhaustive primary-conclusion distribution for a donut, pie, or 100% bar; display the eligible n, category counts, percentages, and rounding. Do not put overlapping tags into a pie. Use horizontal bars for multi-label theme counts, with the correct denominator and a note that totals can exceed n or 100%. Show source breakdown and selection bias when relevant. Keep small-n or sparse groups in counts rather than overinterpreting precise percentages. Do not claim majority of users or market-wide sentiment.

When a filter is interactive, explicitly label whether charts reflect the filtered subset or full dataset; update denominator, counts, empty state, and caption together. Do not silently change the population when switching views. Reconcile row IDs, totals, label counts, chart series and published table before delivery.

## 5. Design a sequence the audience can follow

Place community voices after the motivation when that helps set up the research. A useful sequence is: release/claim → actual user experiences → synthesized observations → suitable/caution scenarios → technical explanation and own experiments → claim-by-claim comparison → practical advice. Adapt to the deck rather than forcing this sequence or a fixed page number.

### Live route

When community evidence is supporting context, plan one or two synthesis slides in total. Set a different budget if the talk itself is about community research. Show the eligible base, one finding and its limitation up front. Put the full list, filters, codebook and matrix on the reading route. The presenter must be able to explain the result without scrolling.

For featured examples, state the selection rule beside them. For example, “Two reports chosen to contrast reading and editing, from 12 firsthand accounts.” Explain any extremes and retain counterexamples. Do not claim these examples represent the balance of the sample. Rank examples only on comparable measures. A majority of mixed reports supports a conditional headline about those reports, never a majority approval claim.

### Reading route or appendix

**Voice list:** where readers need to inspect many entries in HTML, consider a dedicated, scrollable region with a fixed title/summary and visible caveat. Each entry needs a plain-language finding headline, concise translated content, source and date, evidence label, meaningful multiple tags, and a link or expandable original text when useful. Use authentic platform marks (or clearly named text fallback) beside source metadata to help distinguish Reddit, GitHub, X, Threads, etc.; keep them small and readable. This is functional source identification, not a reason to add icon grids to unrelated slides. Use controlled label colors, consistent tag wording, and distinguish interactive filters from static labels. Keep original language accessible without overwhelming the main view. For static formats, use a curated sample and source appendix rather than implying a scrollable list.

**Filters:** for a browsable archive, offer platform, evidence type, and topic filters when the collection is large enough. Specify multi-select semantics (e.g. OR within a dimension, AND across dimensions); show number matched, clear/reset, and a useful empty state. Clicking a tag may apply its filter. Test scrolling over list and keyboard focus, filter changes, original expansion, source links and slide navigation. The default state must remain coherent during the talk; avoid accidental slide changes while reading the list.

**Synthesis:** use one chart page or more where necessary to explain distribution and themes. Keep "what this sample says" separate from "what is actually true." Summarize suitable and caution scenarios with concrete conditions and direction of outcome, not a universal whitelist/blacklist. Link each scenario to contributing evidence and disclose contradictory cases.

## 6. Close the loop with the presenter's research

Extract a short list of testable claims before presenting own results. Phrase them precisely and separate explicit source claims from hypotheses inspired by the discussion. Connect each to a relevant experiment or explicitly identify a gap. If the experiment predates the community collection, call the comparison retrospective; do not imply preregistration or that the study was designed in response to posts discovered later.

Retain a claim-to-evidence matrix in the working record or appendix. Bring only decision-relevant rows back to the live conclusion.

| External claim / derived hypothesis | Relevant own test and metric | Observed result | Assessment | Scope/limit |
|---|---|---|---|---|
| A workload with many dependent tool calls may reduce elapsed time | Same inputs, compare time with and without batching | Report actual data | Directionally consistent / partially consistent / not supported / contradicted / not tested | Describe differences in baseline, sample, version and environment |

Use "directionally consistent" for similar directions under different conditions; reserve direct validation for genuinely comparable tests. "Not supported" means the available evidence did not establish the claim, not proof that the claim is false. "Contradicted" requires an opposing observation in a sufficiently comparable context; otherwise describe the difference. "Not tested" means there is no relevant experiment; it is not a failed test. Do not force every community claim into an existing experiment or invent additional tests. Do not pool incompatible external and internal metrics or imply that community reports independently reproduce an experiment unless conditions warrant that claim.

Conclude with recommendations grounded in the combined evidence and uncertainty. Keep quality, time, cost and compatibility distinct. Link back to the opening question so the research has a clear payoff.

## Deliverables and review

When doing substantial community research, retain the source dataset, codebook, search/screening summary, source links, computed aggregates and claim-to-evidence matrix with the deck. See [community evidence template](../templates/community-evidence.md). Review actual source text, relevance, translation, duplicate handling, count reconciliation, labels, chart denominators, sample bias, and links. Inspect rendered list/chart/conclusion slides and verify interactive states when used. Report only coverage and tests actually completed. No source scraping bypass, invented comments, unsupported platform coverage, or extrapolation from convenience samples.
