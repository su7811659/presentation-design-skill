# Anti-patterns and alternatives (illustrative)

These examples are invented; they do not contain internal project data.

## Same template on every slide
Before: every slide uses heading, subtitle, three equal cards, icon above text, and colored takeaway box.
After: the motivation page features a release announcement on one side and a large research question on the other. The next page is a full-width technical flow. The result page uses one oversized number and direct baseline labels. The ending is a concise statement. Shared margins and type maintain consistency without repetition.

## Jargon-first task description
Before: “A5 / A20, 14 vs 55 queries.”
After: “Can batching help when the amount of work grows? Ask an agent to trace a set of fictional tickets from requirements to commits to test results. Small and large sets require different numbers of operations.” Show one complete example, then reveal actual measured workload counts. If using numbers, make clear whether they are illustrative or actual.

## Click-to-explain decoration
Before: every icon opens a small explanation.
After: click the historical timeline itself to unfold relevant details; step through a terminal example; filter a JSON payload and see the output change. Static content remains static when no interaction is needed.

## Unsupported timing explanation
Before: “We spent less on cached input, therefore the system was faster.”
After: “Requests fell, but total elapsed time barely changed. In several samples each request took longer. This may offset the savings; our traces do not isolate all causes.” Keep cost accounting in its own analysis.

## Cosmetic redesign
Before: replace green with blue; delete every icon; keep the same layout and type sizes.
After: choose a focal point and reading path per slide, use icons where they clarify actual objects or actions, and establish strong typography with restrained accents. Review the full rendered sequence. Do not count icons as a design quality metric.

## Padding a requested community sample
Before: report 200 reviews by combining comments, likes, bug tickets, cross-posts and benchmark runs; put every topic tag into a pie chart.
After: report the actual verified sample, distinguish firsthand experiences from technical issues and feature requests, deduplicate repeated measurements, use exclusive conclusion categories for a distribution and separate bars for overlapping tags. Show scope and selection bias. A study with 200 runs is one contribution, not 200 reviewers.

## Platform logos as decoration or jargon as a headline
Before: identical icon cards on every slide, or a configuration-only comment with an unexplained API setting as a usage review.
After: small real platform marks identify the source of each entry, multiple meaningful tags enable browsing, and concise translated headlines explain what happened in a familiar task. Keep configuration-only details in technical notes if useful.

## Community observations without payoff
Before: present a positive testimonial at the start, show unrelated benchmark results, and conclude the community was correct.
After: extract specific claims and conditions, compare each to the appropriate own test and metric, label directional consistency or the actual evidence gap, and explicitly say when a comparison is retrospective. Retain opposing findings and untested scenarios.
