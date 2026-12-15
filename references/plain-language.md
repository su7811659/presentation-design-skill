# Write for the listener

Apply this pass to titles, subtitles, axes, legends, controls, footnotes, speaker notes and accessible text. Review each slide in its default state with the previous and next spoken lines.

## Rewrite and test

1. Name the actor, the action and the outcome. Replace abstract noun chains with a verb. Translate experiment IDs, internal labels and interface descriptions into the question a colleague would ask. Keep code symbols exact.
2. Give each concept one public name. Record a short definition, unit and search aliases in the [metric ledger](../templates/metric-ledger.md). Define unfamiliar terms at first use with a concrete input and output. Separate genuinely different measures, even if their names sound similar.
3. Give the subtitle a job. Supply the scope, reason or consequence missing from the title. Delete duplicate summaries. Label each chart so someone can explain the direction and unit without the legend. Put the action on the button.
4. Make the spoken line perform the page's job. Introduce the actual agenda in order. On a chart, orient listeners, read one comparison and explain its consequence. On a demo, name what to watch before clicking. A conclusion should settle a decision. Match the [interaction level](interaction.md#audience-participation). For routine reports, replace audience prompts with statements or immediate self-answers, including in the opening and handoffs.
5. Read the script aloud with the slide. Mark where you pause to translate a label, lose the subject, repeat a number, or point to something absent. Rewrite and repeat. If only text inspection was possible, report that limitation. A silent read cannot establish speaking time.
6. Search all public copies for old names after editing. For example, run `rg -n '耗時總計|解題總時間|任務執行時間' deck notes` with real paths and the project's aliases. Verify matches in rendered text, including generated charts. Preserve literal quotes, field names and distinct timing windows.

## Traditional Chinese and mixed scripts

- Write the line as a colleague would say it in the target locale. In Taiwan, try 「這次誰等得比較久？」 for a timing question. Challenge phrases such as 「本批」「該輪」「另看」「呈現使用上的取捨」「未隔離」. Explain the actual scope or missing test. Use 「這次沒單獨測寫入」 when appropriate.
- Keep English names that the team uses. Introduce unfamiliar ones through an action, e.g. 「CI 會在每次提交後自動跑測試」 when that describes this team's setup. Avoid literal translations of English headings and unexplained acronyms.
- Use Chinese punctuation in prose and consistent spacing around Latin words and numbers, e.g. 「測了 8 次 API 查詢」. Keep identifiers, CLI flags, URLs, decimal points and technical punctuation intact. Keep a value with its unit, including a currency sign or percent sign. Check wraps with the actual fallback font.
- Inspect line breaks at projection size. Keep opening brackets off line ends and closing punctuation off line starts. Break long titles at a phrase boundary. Avoid a lone unit, an isolated final character and splitting a short product name. Adjust wording before reducing type. See [W3C Chinese layout requirements](https://www.w3.org/TR/clreq/).
- Preserve the evidence unit. 「收集到的 12 則心得裡，8 則說效果要看任務」 describes the reports. 「大部分人都滿意」 would generalize to people and change the meaning.

**Pass condition** — A listener can name what happened, to whom or what, under which condition, and why the slide is here. Flag unexplained jargon, alias changes, leading questions that imply an unsupported verdict and any required spoken claim with no visible anchor.
