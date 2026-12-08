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
