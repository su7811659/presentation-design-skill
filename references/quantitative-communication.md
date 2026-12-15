# Communicating measured results

Start with the decision. For each displayed number, record its source and definition in the [metric ledger](../templates/metric-ledger.md). Use synthetic examples only when explicitly labeled as such.

## Put the effect beside its scope

- For a relative change, show the baseline and comparison, absolute difference, denominator and a meaningful per-unit change in the same visual group. Lead with the unit the listener feels. If several labels compete, drop the headline percentage and keep it with the supporting breakdown. A footer alone cannot qualify a large number.
- For matched repetitions, default to **mean paired difference + wins out of comparable pairs**. Show the direction in words, including whether higher or lower is preferable. Keep ties in the denominator, record losses and ties, and disclose excluded or failed attempts. Pair by a stable task and repetition ID before calculating. A win count describes this sample. It gives no probability for the next run.
- For proportions, give the count and eligible base, e.g. “8 of 10 replies (80%).” For two rates show both fractions and the percentage-point change. A rise from 40% to 50% is 10 percentage points or a 25% relative increase. Overlapping tags need their own denominator and can exceed 100% in total.
- Use the appropriate statistic. A median, percentile, index or unpaired comparison cannot supply a paired mean or wins. A zero baseline has no defined relative change. With unequal exposure compare rates per appropriate unit and show both bases. If inputs are missing, report what is known and mark the gap. Never invent extra precision or observations to fill a format.
- Select display precision after calculating. Start with whole seconds for a long wait and one decimal for a small average. Use “about” or “約” where appropriate. Retain exact values in an accessible breakdown. If rounding masks the effect or makes the sign look wrong, use a finer unit or show the direct difference. Never derive a published percentage from already rounded labels.

## Worked example with invented data

A team times four matched exports, from starting the export until the file is ready.

| Export | Old, seconds | New, seconds | Seconds saved |
|---|---:|---:|---:|
| A | 30 | 25 | 5 |
| B | 30 | 31 | −1 |
| C | 30 | 24 | 6 |
| D | 30 | 24 | 6 |

**平均每次少等 4 秒，4 次有 3 次更快。** Four exports took 120 s before and 104 s after. The 16 s total saving is 13.3% of 120 s. One export took a second longer. This is a descriptive comparison under the measured conditions.

For lower-is-better durations, use baseline minus candidate as the saving. Compute the mean from the sum of paired differences divided by the matched count. Relative saving is the total saving divided by the baseline total. A mean of individual percentages answers a different question. State the formula and direction explicitly. Keep a single paired ordering through all charts.

## Guard against misleading summaries

1. Check what each cell estimates. Keep population, completion rule, baseline and timing boundaries consistent within a comparison. Split cells using different samples into separately labeled rows or panels. A row claiming a common base for completion-only time and all-attempt cost fails review. Label cost per successful delivery as all observed attempt costs divided by successful deliveries. Show the success count over attempts, and flag missing charges. With zero successes that ratio is undefined.
2. In a small sample show individual effects or their range and whether one run dominates. If gains are 1 s and 9 s, the second run accounts for 90% of the net 10 s. With offsetting signs show the individual differences and the result without the largest effect. A share of near-zero net savings would mislead. Avoid promising an effect size based on a few pairs.
3. Show how the answer changes with the timing window, quality threshold or startup cost. State which analysis was planned and which came later. Use an additional row for a different timing window. Keep the win count paired with its own window.
4. Match advice to evidence. If the difference is minor or unstable, “No need to switch for speed alone” may be justified. A claim of equivalence or a universal winner requires more evidence. Explain what would change the recommendation.
5. Recompute each percentage and displayed conversion from the linked exact inputs. Compare at display precision in slides, notes, fallbacks and exports. A mismatch, a hidden base change, a missing essential qualifier or a reversed direction blocks final sign-off. See [review gates](review-gates.md).
