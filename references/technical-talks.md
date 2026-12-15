# Technical talks and research results

Use the relevant checks when a talk explains a mechanism, compares alternatives or recommends an engineering decision. Keep the evidence in the project. Use synthetic examples when improving a shared skill.

## Design the argument

1. **Write the decision in the audience's words.** Identify what they will choose, what they can observe and what would change that choice. Introduce a familiar task and the expected output before showing a benchmark.
2. **Try a spoken transition.** Read only the titles and the last sentence of each speaker note. At each jump, state the unanswered question. If two slides answer the same question, combine them or give the second one a different job. If a term appears before its explanation, show the input or output that motivates it.
3. **Make the evidence easy to point to.** For a disputed conclusion, try a short claim as the title. Underline its key verb, then identify the exact interval, data mark, code line or artifact that supports it. If the verb implies causation but the graphic only shows association, narrow the title. Use a question for genuine uncertainty and a topic heading when introducing a concept.
4. **Test the mechanism against behavior.** Show one actual dependency, including what enters and exits each step. Distinguish a capability from its use in a trace. Match the baseline fairly. A counterexample earns space when it changes a recommendation. Label its scope and show aggregate evidence separately.
5. **Resolve the opening.** Give one situation where the recommendation applies, one condition that changes it, and a practical way to check the outcome. Preserve uncertainty where the evidence runs out.

## Present a trace

Prefer one authentic execution excerpt that shows the dependency. Name the input, highlight only the lines currently being discussed and point to their output. Keep surrounding code readable at reduced emphasis. Preserve the original order and label omissions, simulations and reformatting. Make the result visible even if the speaker skips the animation. Supply the full excerpt or source reference for follow-up where permitted.

## Audit the numbers

Apply [quantitative communication](quantitative-communication.md) and maintain a [metric ledger](../templates/metric-ledger.md).

For each material result, retain a row in the working notes or build inputs. Use the [storyboard fields](../templates/storyboard.md) if helpful.

- Identify the underlying version, baseline, comparison, unit, inclusion rule, denominator, time boundaries and aggregation. Keep the planned outcome visible when a later analysis changes the decision. A new analysis needs its own label and a reason.
- Recompute from the most granular suitable records. Round once, at display time. A relative change is (comparison − baseline) / baseline. If improvement is defined with the opposite sign, name the direction. With a zero baseline, report absolute values. For rates, distinguish percentage points from relative change.
- Check whether a ratio of totals, an average of per-run ratios or a paired median answers the question. Call out different conclusions across defensible choices. Show the paired values when sample size is small. Label failures, retries, exclusions, missing values and incomplete observations. State whether a cost per success includes failed attempts.
- Share one data source across charts, labels, alternate tabs, summaries, notes and interactive recommendations where feasible. Otherwise search for every representation, including rounded forms, and reconcile it. If inputs are absent, flag the number as unverified and preserve its stated provenance.

### Worked example with synthetic data

A team needs to know whether to adopt a new build process for short jobs. Each row is one successful pair in seconds.

| Job | Old build | New build | Old setup | New setup |
|---|---:|---:|---:|---:|
| Small | 10 | 8 | 1 | 5 |
| Large | 90 | 81 | 1 | 15 |

Build time falls from 100 to 89 seconds in total (11%). An unweighted average of the two percentage savings yields 15%. Including setup, total time rises from 102 to 109 seconds (6.9%). The setup-inclusive comparison answers the team's question if setup recurs on each job.

- **Weak slide** — “Performance results” above a large “15% faster”.
- **Revised slide** — “Including setup, the two jobs take seven seconds longer.” Show both totals on the same zero-based scale with setup separately labeled. Keep the two-job limit beside the result.
- **Speaker bridge** — “We run setup for every job today. Would keeping a worker warm change the decision?” Label that scenario as untested until measured.

## Rehearse the delivery

Define the main route and mark optional evidence. For a critical interaction, give the speaker a starting state, a verb, the expected change and a fallback sentence. If skipping the interaction conceals a finding that changes the decision, put that finding on the default slide. Describe the meaningful change aloud with values or direction so a listener can follow without seeing a pointer. Budget for clicks and pauses. Separate estimated duration from a timed run.

## Sources and scope

- [Garner & Alley, International Journal of Engineering Education, 2013](https://writing.engr.psu.edu/ae_comprehension.pdf) compared two slide treatments with 110 engineering students. The assertion–evidence group showed better comprehension of a technical explanation. Several design features changed together. This supports trying the combined approach and cannot isolate the effect of a headline alone.
- [MIT Mechanical Engineering Communication Lab](https://mitcommlab.mit.edu/meche/commkit/technical-presentation/) describes orienting listeners with questions and meaningful titles. [MIT EECS Communication Lab](https://mitcommlab.mit.edu/eecs/commkit/slideshow/) discusses staged reveals and preparation for delivery.
- [UK Government Analysis Function chart checklist](https://analysisfunction.civilservice.gov.uk/policy-store/charts-a-checklist/) informs direct labels, scales and accessible alternatives. Adapt publishing guidance to the presentation medium.
- [W3C WAI presenter guidance](https://www.w3.org/WAI/teach-advocate/accessible-presentations/) informs spoken descriptions of visual evidence. Confirm accessibility in the actual delivery format.

The calculation checks and synthetic example are editorial procedures. The sources above inform teaching, visualization and delivery choices.
