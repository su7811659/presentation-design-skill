# Storytelling and evidence

## Audience model
Start with what the audience already understands. Explain new terms before using them as premises. Choose a familiar concrete example. A beginner-friendly explanation is not a simplistic or inaccurate one. Preserve engineering terms if useful, but translate internal experiment labels into natural speech (e.g. `second experiment` rather than `pair 2`; `20 tickets` rather than `A20`).

## Research talks
A useful narrative: why the topic matters → how the technology works → what we asked it to do → what we measured and why → what actually happened → what can and cannot be inferred → what the audience should do. The actual task and expected output must precede numbers. Explain why variants differ, what remains controlled, and what is counted. Put the most important result and its evidence on the default view; use notes, an appendix or an intentional expansion for secondary details.

A metric without a question is a distraction. For example, when testing two workloads, explain that the aim is to see whether benefits grow as tool work increases, and what counts as a required operation. For a result with fewer requests but similar elapsed time, show observed timing evidence, propose an explanation, and state what cannot be causally resolved. Do not use a cost decomposition to prove a timing cause.

Titles should be easily understood. Topic titles can be ideal for introducing a concept; clear takeaway titles are ideal where the conclusion is the point. Do not force one grammatical pattern on every slide.

## Evidence integrity
Distinguish real observations, illustrative examples, official capabilities, and your own hypotheses. Do not generalize one vendor example or small sample to every workload. Preserve relevant metric definitions (median vs total, successful samples vs all attempts, startup vs execution), quality outcomes, and counterexamples. If a chart uses fictional data, mark it on the slide. Cite sources in the artifact and speaker notes; preserve enough context for independent reading.

## Community feedback as a research thread
When relevant, introduce real user experiences after the motivation, group them into themes and concrete suitable/caution scenarios, then revisit those claims after the research results. A configuration trick is not automatically an experience worth explaining to the audience. Distinguish source claims from derived hypotheses, and call a comparison retrospective if the experiments preceded the collection. Use [community research](community-research.md) for source screening, multi-label classification, denominator-safe charts and the claim-to-evidence matrix. Distinguish directional agreement, partial agreement, unsupported claims, contradictions and untested conditions. Avoid a forced match between unrelated evidence.

## Ending
Summarize the most important observations, synthesize their implications and limitations, then provide practical guidance. Do not collapse these into a generic recommendation if the research merits a separate analysis. Do not add side studies that don't change the audience's understanding or action. Page count is an outcome, not a design target.

## Budget the route before designing pages

For a live talk, record the available slot, Q&A, setup and contingency in the [storyboard](../templates/storyboard.md). Separate the main route, optional details and appendix. Write a one-sentence spoken takeaway and a duration for every slide. Label appendix time separately and exclude it from the main total. For a dual-use deck, identify a reading route to the same evidence.

1. Estimate from the actual spoken text, including handoffs. Exclude stage directions. Count Han characters and spoken Latin words separately in mixed scripts. Expand symbols and numeric expressions as spoken. Prefer timing a representative minute with this speaker. If no sample exists, provisional planning values of 200 Han characters/minute and 130 English words/minute are editable assumptions. Use the appropriate speech units for other languages.
2. Add non-overlapping seconds for pauses, screen changes, actions, waits, reset and recovery. Do not count a narrated animation twice. Compare the larger of planned and estimated time on each main slide against the available total. Label estimates and later measured timings separately.
3. If over budget, first move raw transcripts, secondary metrics, lookup tables and duplicate examples into the appendix. Keep the decision, essential evidence, denominators and material caveats visible. Recheck transitions, numbering, notes and return links. Never solve a timing overrun by asking the speaker to rush.
4. Rehearse the route once with intended controls and once with optional steps skipped. Check actual time against the slot. For an untimed review give an estimate and name the missing rehearsal. A plan with missing time inputs is unverified.

For consecutive conclusion pages, give each a distinct question. A useful sequence is “Which tasks benefited?” → “What explains the difference?” → “How does this compare with earlier reports?” → “What should we try?” Merge or omit questions that add no decision value. A decision table can use **work situation | observed effect and scope | conditional advice**.
