# Interaction design for HTML presentations

Interaction should support a speaker's narrative, not require the audience to discover a web app. The default slide should tell the story even if no controls are used.

| Content | Useful action | Why |
|---|---|---|
| Timeline | Click the timeline to unfold detailed milestones inline | Show the history at a glance, then expand context without leaving the slide |
| Tool workflow | Step through actual inputs, intermediate results, and outputs | Explain dependencies visibly |
| REPL/code | Execute a safe predefined demonstration in steps, reset it; label simulations | Show state and behavior rather than merely describing it |
| Data filtering | Toggle fields to change the returned JSON and visible volume | Make the mechanism observable |
| Results chart | Select a metric or sample; update graph, units and caption; hover/focus for values | Explore the evidence directly |
| Dense method details | Expand a clearly named region below the main visual | Preserve the main composition while enabling detail |

Avoid generic “learn more” drawers that appear on every slide, controls that only change an explanatory sentence, gratuitous animations, and hidden critical caveats. Do not add interaction to covers, transitions or conclusions by default. Use controls that are discoverable, accessible via keyboard, and do not hijack navigation. Test reset/state persistence, expanded scrolling, focus, speaker view and layout for every important state. Distinguish slide-level navigation and within-slide action. Keep interaction labels concise; don't make the deck look like a dashboard. For PPTX, use only interactions supported by the target format; do not pretend a live web demo works in a static file.
