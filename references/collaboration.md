# Co-create a talk

The speaker should be able to tell the story while the pages are still cheap to change. Keep a small project record of the current checkpoint, approved option, open issues and affected IDs. Resume there on the next turn.

## Intake and routing

Choose a mode first from the request. Put the inferred mode on the card, so choosing a mode costs no extra question. Read supplied material and the project's [taste profile](../templates/taste-profile.md) locally. Ask only about missing constraints that change the work. Six question groups maximum across intake, including follow-ups.

1. Who is listening, what do they know and what should they do or decide on leaving, and is live participation intended?
2. How many minutes, including how much Q&A, setup and contingency?
3. Where are the allowed sources, raw rows, demos and personal material?
4. Which output and use (live, reading, both), language and device?
5. Which reference or style preference, if any?
6. Which hard constraints apply, including a mandatory master, confidentiality and fixed pages?

Infer [audience participation](interaction.md#audience-participation) from the setting unless specified. Include `interaction_level` on the card without adding a seventh question. Speaker-operated demos and Q&A after the talk do not imply audience participation during the talk. The chosen level takes precedence over type-specific suggestions such as votes or owner confirmation.

Infer evidence form from the sources. Use [outcome routing](types.md) for a primary and at most one secondary. If facts are missing, give a labeled assumption or mark the claim unresolved. Do not turn a research gap into a fact. Show one editable card together with the first comparison. Example in the speaker's language:

> **假設卡**　標準｜工程主管要決定是否試辦｜互動 none（主講不等回應，問答另計）｜決策＋技術，依據是配對測試｜15 分鐘含問答 3、緩衝 1，主講 11｜內部 CSV，限本機｜繁中 PPTX＋PDF，會議室，沿用公司母片。待確認的是失敗案例是否也列入分母。
>
> **A 小規模試辦**　先試一組，再決定是否擴大。成本門檻 → 配對結果 → 風險與停止條件。<br>
> **B 暫緩採用**　先補失敗樣本，再評估。資料缺口 → 影響 → 補測責任人。<br>
> 若分母未釐清，我建議 B。請選 A／B 或改一句主張及段落順序，並一次更正卡片。

If the inputs are raw rows, compare three supported angles (e.g. typical change, frequency of reversals, cost of exceptions). Compute each on the same eligible population, state what could reverse it and keep a null finding available. Never invent a disagreement to fill an option. Compare orders or emphasis when only one conclusion is justified.

## Modes and stops

| Mode | Research | Human comparisons |
|---|---|---|
| Quick, target a draft in 30 minutes | Provided evidence and essential reconciliation, flag gaps | 1 spine, 2 combine three style thumbnails and compact storyboard with a recommended route, 3 review draft sheet and short run. Internally test samples before expanding. |
| Standard | Check primary sources for key claims, limits and alternatives | 1–6 below separately. Combine 2–4 when reusing an explicitly accepted, matching design. |
| Deep research | Check provenance, contradictory evidence, exclusions and sensitivity. Include community material only if relevant. | Add an evidence comparison before locking 1 and a separate challenge pass before 6. Keep each design stop. |

1. **Spine.** Show the conclusion in one speakable sentence, ordered sections and the ending ask for each route. Recommend one with a reason. **Stop until the speaker explicitly accepts a route.** Never generate sample pages, storyboard or full script while waiting. If the human supplied an approved route, record it. A changed recommendation needs new approval.
2. **Style.** Render one representative page with identical words, evidence and limits in three compatible presets. Show the actual previews and explain tradeoffs. Offer a mix by token dimension. With a mandatory master compare only permitted variants. A single fixed design can skip this choice.
3. **Storyboard.** Use the [table](../templates/storyboard.md). Compare full and shorter orders with total speaking time, reserve, one spoken line, role and minutes per stable ID. Invite specific moves or deletions. Keep IDs through reordering, including appendix moves.
4. **Samples.** Compare cover, result and code/chart pages at projection scale against a leaner treatment or supplied reference. Substitute an analogous real page for missing content. For short decks use only available pages. Confirm density and type before full rendering in standard/deep.
5. **Full review.** Show labeled thumbnails in order, compare runs of similar pages and any changed neighbors. Ask which IDs to keep or revise. Check final renders with [review gates](review-gates.md), including an independent first impression before final sign-off.
6. **Rehearsal.** Compare planned and observed time, original and cut route, then practice. If the speaker cannot participate yet, deliver a clearly labeled rehearsal draft with the next exercise.

At each human stop give concrete options, a default and the consequence. Wait for the choice before dependent work. Keep the language of the room. Explicit user decisions already made need no second vote.

## Rehearsal loop

- Give the [speaker pack](../templates/speaker-pack.md). Read the opening and final line aloud. Mark any invented-sounding personal claim with `[你的經驗]` and let the speaker fill or remove it. Do not sign off an unresolved story.
- Use a timed run or authorized local recording with slide boundaries. Record seconds including silence, demo and recovery by ID. If only total duration is available, report only the total. Keep pauses separate from speech estimates. [Compare a run](production.md#rehearsal) and flag stalls even on short pages. Trim repetition or move examples before changing pace. Try the bridge aloud, retime changed sections and update the pack.
- Hide the notes. Ask the speaker for one sentence per section, in shuffled order. Mark each as recalled, rewrite or remove. Compare the revised route against the original with the speaker. Repeat the hard parts.
- Role-play one question at a time. A manager challenges the cost of delay, an engineer the denominator, failures and alternative explanation, a customer the boundary of the promise. Wait for the speaker's answer, have them jump to the mapped appendix ID and return, then compare to source and scope. Practice saying what is unknown and how to follow up. Never mark a simulated answer as human practice.

## Revision and memory

“P26 太擠” → shorten the second example within the locked layout. Offer a split or appendix move separately if needed and wait for approval before changing the structure. “P36 結論太強” → check the ledger and narrow both title and speech to the observed population. Report affected IDs, before → after, seconds changed, and checks repeated. Synchronize only affected copies and check adjacent transitions, index, cuts, notes and Q&A. Attach a [before/after contact sheet](production.md#rendered-qa) with the diff. Avoid unrelated edits.

Update project-local `taste-profile.md` with actual selections, rejected page types, density, scope and exceptions. Separate a one-off brand mandate from preference. Reuse matches as defaults and collapse redundant comparisons. Never skip the story decision. Keep evidence, personal anecdotes and confidential assets out of this file. Do not export it across projects without permission.
