# TakeMeter

TakeMeter is a fine-tuned text classifier that labels r/leagueoflegends posts into four discourse categories: **analysis**, **hot_take**, **reaction**, and **advice**. The project evaluates whether a 140-example fine-tuned DistilBERT model can outperform a zero-shot LLM baseline on a task where label boundaries are semantically nuanced and partially dependent on community norms.

---

## Community

**r/leagueoflegends** is the main subreddit for League of Legends, a competitive online game with over 100 million registered accounts. The subreddit generates a high volume of text-heavy posts where discourse quality varies dramatically: some posts cite champion win rates, pick/ban rates, and patch data to build structured arguments; others state bold balance opinions with no backing; many are immediate emotional reactions to patches or esports results; and many are instructional guides or advice-seeking questions.

These distinctions are culturally meaningful. Regulars actively distinguish "low-effort complaining" from "actual discussion." The labels are grounded in community norms rather than imposed from outside, which makes the classification task both tractable (the signal is real) and difficult (the boundary is often subtle).

---

## Label Taxonomy

| Label | Definition |
|---|---|
| `analysis` | A structured argument backed by statistics, patch notes data, win/pick/ban rates, or tactical observations. Evidence is specific and verifiable: cites numbers from op.gg, u.gg, or Riot patch notes. |
| `hot_take` | A bold, confident opinion stated without supporting evidence. The core claim is timeless and would make the same sense any week. Rests on framing rather than data. |
| `reaction` | An immediate emotional response to a specific recent patch, play, roster move, or esports result. The post loses meaning without the triggering event and would not stand alone a week later. |
| `advice` | Primarily instructional or question-based. Provides gameplay tips, a champion/role guide, or asks how to improve. No opinion position; informational or instructional in intent. |

**Examples per label:**

| Label | Example 1 | Example 2 |
|---|---|---|
| `analysis` | "Thresh's pick rate dropped from 17.3% to 8.9% since the support item rework, but his win rate climbed from 49.1% to 51.6% in the same patch window according to u.gg. That's not the rework hurting him; his casual player pool left and his mains stayed." | "Zeri's win rate dropped from 51.3% to 47.8% after the AS nerf, but her ban rate barely moved. That means people still think she's broken even though the data says she's now below average (classic perception lag)." |
| `hot_take` | "Riot has no idea how to balance tanks. They've never understood the class and they never will. Every tank rework makes it worse." | "ADC is the worst role in the game and has been for three seasons. You do everything right and still lose because your jungler decides to run it down. The role has no agency." |
| `reaction` | "FAKER JUST DID THAT. I AM NOT OKAY. GOAT BEHAVIOR." | "They actually nerfed Jinx into the ground in patch 14.9. I just got her to mastery 7 and now this. I hate this company." |
| `advice` | "Here's a warding guide for support players in Platinum and below: always ward the river bush at 1:30, swap to deep wards after dragon spawns, and prioritize vision near the objective you plan to contest next." | "What's the best champion to learn jungle on if I'm coming from top lane? I understand wave management but I have no idea how to track the enemy jungler." |

The four labels are mutually exclusive. Edge case rules govern the five hardest boundaries:

- A post citing a single stat as a blunt assertion with no structured argument is `hot_take`, not `analysis`
- A post triggered by a recent event whose core claim is a timeless general judgment is `hot_take`, not `reaction` (strip the event: if a confident claim remains, label based on that claim)
- A post with structured reasoning but no specific verifiable numbers is `hot_take`, not `analysis`
- A post that uses data to justify instructions is `advice`, not `analysis`
- A champion recommendation with no actionable instructions is `hot_take`, not `advice`

---

## Dataset

**Size:** 200 labeled posts: 140 train / 30 validation / 30 test (stratified 70/15/15)

**Source:** r/leagueoflegends via the Arctic Shift public Reddit archive API. Filters: text posts only (`is_self: true`), minimum 150 characters, deduplicated by URL.

**Collection, two phases:**

| Phase | Script | Posts | Flair | Time window |
|---|---|---|---|---|
| Phase 1 | `collect.py` | 300 | Educational, Esports, Discussion | June 2026 (most recent) |
| Phase 2 | `collect2.py` | 250 | Discussion | May 2026 (one month prior) |

Phase 1 produced a severely skewed distribution (reaction: 124, advice: 106, hot_take: 46, analysis: 24). Phase 2 targeted Discussion flair in a non-overlapping time window to fill the analysis and hot_take gap. The `controversial` sort and keyword search from the original collection plan were unavailable; Arctic Shift only supports chronological sort. Final 200 rows selected via stratified sampling (`merge_new_rows.py`, seed 42).

**Final label distribution:**

| Label | Count | % |
|---|---|---|
| `analysis` | 50 | 25% |
| `hot_take` | 70 | 35% |
| `reaction` | 50 | 25% |
| `advice` | 30 | 15% |

**Labeled dataset:** `candidates_merged.csv` (included in this repository)

**Difficult annotation cases:**

Three posts that required explicit application of the edge case rules before a label could be assigned:

**Case 1: event-triggered post with a timeless claim (`hot_take` vs. `reaction`)**
> "I think we can all agree, T1 right now are an incredibly strong team... So why in the fuck is T1 in playins again?"

Triggered by a specific seeding announcement, which pulls toward `reaction`. Primary-claim test: strip the event reference. The remaining argument (that Riot systematically refuses to seed LCK/LPL teams appropriately) is a timeless, assertive judgment that would make sense any week. Labeled **`hot_take`**. Rule applied: if the core claim survives stripping the event, label based on the claim, not the trigger.

**Case 2: structured recap with no verifiable stats (`reaction` vs. `analysis`)**
> Long post recapping EMEA Masters Spring Finals with detailed bracket breakdown, match results, and regional performance history, framed as frustration about low tournament visibility.

The structural breadth looks like analysis, but no specific verifiable numbers appear anywhere, and the post would not stand alone one week later without knowing which finals it describes. Labeled **`reaction`**. Rule applied: shelf-life test: structure alone does not make a post `analysis`; the argument must survive removal of the triggering event.

**Case 3: structured multi-cause argument with no cited data (`hot_take` vs. `analysis`)**
> "Toplane in high elo has been in one of the worst states it has ever been partly due to the game being very heavily dependent on ADC scaling, objective damage... and the lane being very counterpick heavy."

Clearly structured, multi-cause argument with specific reasoning. Reads like `analysis`. But no specific verifiable stat appears (no win rates, no pick rates, nothing on op.gg or u.gg). Labeled **`hot_take`**. Rule applied: structure without verifiable data is still a confident assertion, regardless of how organized the argument sounds.

**Annotation:** Posts were pre-labeled by a Groq LLM (`llama-3.3-70b-versatile` for the first 60 rows, `llama-3.1-8b-instant` for the remainder) using the full label definitions and all five edge case rules. Every pre-labeled example was reviewed and corrected by a human annotator. The `prelabeled` column in the CSV records which rows were LLM-pre-labeled (`yes`) vs. human-labeled first (`no`).

---

## Models

**Baseline:** `llama-3.3-70b-versatile` (Groq), zero-shot. Prompted with all four label definitions, all five edge case rules, one concrete example per label, and instructed to output only the label name. All 30 test responses were parseable.

**Fine-tuned:** `distilbert-base-uncased` with a 4-class classification head. Trained for 10 epochs, learning rate 2e-5, weight decay 0.1, batch size 16, 20 warmup steps. Best checkpoint selected by validation accuracy using `load_best_model_at_end=True`.

Key hyperparameter decision: the default `warmup_steps=50` exceeded the total training steps for this dataset size (140 examples / batch 16 = 9 steps/epoch x 3 epochs = 27 steps), meaning the learning rate was still ramping up when training ended and the model never trained at full LR. Fixed by reducing to `warmup_steps=20` and extending to 10 epochs (90 total steps). Weight decay was increased from 0.01 to 0.1 to reduce overfitting on the small training set; without it, training loss collapsed to near zero by epoch 3 while validation loss increased, indicating the model had memorized the 140 training examples rather than generalizing.

---

## Evaluation Report

### Baseline (llama-3.3-70b-versatile, zero-shot)

| Label | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| analysis | 1.00 | 0.62 | 0.77 | 8 |
| hot_take | 0.82 | 0.90 | 0.86 | 10 |
| reaction | 0.71 | 0.62 | 0.67 | 8 |
| advice | 0.43 | 0.75 | 0.55 | 4 |
| **macro avg** | **0.74** | **0.72** | **0.71** | **30** |

**Overall accuracy: 0.733**

### Fine-Tuned Model (DistilBERT)

| Label | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| analysis | 1.00 | 0.50 | 0.67 | 8 |
| hot_take | 0.64 | 0.70 | 0.67 | 10 |
| reaction | 0.44 | 0.50 | 0.47 | 8 |
| advice | 0.33 | 0.50 | 0.40 | 4 |
| **macro avg** | **0.60** | **0.55** | **0.55** | **30** |

**Overall accuracy: 0.567**

### Confusion Matrix (Fine-Tuned Model)

|  | Predicted: analysis | Predicted: hot_take | Predicted: reaction | Predicted: advice |
|---|---|---|---|---|
| **True: analysis** | **4** | 0 | 3 | 1 |
| **True: hot_take** | 0 | **7** | 2 | 1 |
| **True: reaction** | 0 | 2 | **4** | 2 |
| **True: advice** | 0 | 2 | 0 | **2** |

### Summary Comparison

| Model | Accuracy | Macro F1 |
|---|---|---|
| Zero-shot baseline (Groq llama-3.3-70b) | 0.733 | 0.71 |
| Fine-tuned DistilBERT | 0.567 | 0.55 |
| Delta | -0.167 | -0.16 |

The fine-tuned model fails both success criteria defined in planning.md: macro F1 did not reach 0.70, and it did not beat the baseline by +0.05; it regressed by 0.16.

---

## Sample Classifications

The following examples are from the fine-tuned model on the test set. Confidence is the softmax probability for the predicted class.

| Text (truncated) | True label | Predicted | Confidence | Correct? |
|---|---|---|---|---|
| "[sheepesports.com article] Mongolia makes historical qualification with Hong Kong to ENC 2026 LoL tournament..." | reaction | reaction | 0.96 | Yes |
| "Asides from the obvious Kayle and Trundle, what character can be very threatening in a 1v1 at lvl1 and 2? Aurelion sol's q at lvl1, when fully channeled, is approximately 300dps on a 3s cooldown..." | analysis | analysis | 0.84 | Yes |
| "League server has issues. Fails to join game like 10 times. Gets banned for not accepting games even tho did..." | reaction | hot_take | 0.99 | No |
| "Is there a list of banned words or phrases I can access so I know what exactly I cannot say. The language filter is pretty strict..." | advice | hot_take | 0.84 | No |
| "The top two teams from First Stand 2026 will be placed on opposite sides of the bracket..." | analysis | reaction | 0.97 | No |

**Why the correct predictions are reasonable:**

- The Mongolia qualification post (reaction, 0.96): sharing a news link about a specific regional qualifier is a textbook reaction case: the post has no meaning without knowing the triggering event and would be irrelevant a week later. The model assigns this confidently.
- The Aurelion Sol damage question (analysis, 0.84): the post cites a specific number (300dps on a 3s cooldown) and frames it as observable game data. The model correctly treats the presence of specific measurable stats as the analysis signal, even though the post is phrased as a question.

---

## Failure Case Analysis

### Failure 1: The model learned named entities = reaction, not argumentative durability = analysis

The confusion matrix shows 3 analysis posts misclassified as `reaction`, the largest single error type. All three posts reference specific tournament names, match results, or player names ("First Stand 2026," "G2 vs KC"). The model appears to key on named entity patterns rather than whether the argument survives removal of the triggering event.

This is a surface-feature failure. DistilBERT cannot reason about whether a claim is shelf-stable; it can only detect that text contains event-specific vocabulary. The zero-shot baseline handles these cases correctly because it applies the shelf-life rule directly from the prompt. The fine-tuned model had no mechanism to learn that rule from 140 examples.

**What would fix it:** Contrastive training pairs: analysis posts mentioning specific events alongside reaction posts mentioning the same events, with the label difference encoded by whether a durable claim is made.

### Failure 2: Complaint tone overrides event context

Hot_take predicted for a server outage post (confidence 0.99): "League server has issues. Fails to join game like 10 times. Gets banned for not accepting games even tho did. Server messages about issues in joining games. Still receives queue delay. Do better leagu..."

This post is clearly tied to a specific server outage event; without that event the post makes no sense, and it should be `reaction`. The model predicted `hot_take` with near-certainty. The aggressive short-sentence style and accusatory framing ("Do better") match the surface pattern of confident hot takes in the training data. The model learned tone as a proxy for label, not event-dependency.

**What would fix it:** More reaction examples written in short, angry register (the training data likely over-represented calm, narrative reaction posts about esports matches).

### Failure 3: The advice/hot_take boundary collapsed on complaint-framed questions

Advice predicted as hot_take (confidence 0.84): "Is there a list of banned words or phrases I can access so I know what exactly I cannot say. The language filter is pretty strict in this game so I would like to know."

This is a genuine information-seeking question about the game's language filter, clearly `advice`. The model predicted `hot_take` because the phrase "the language filter is pretty strict" matches the surface pattern of complaints about Riot's policies. The model did not learn the distinction between asserting a claim ("the filter is too strict") and seeking information ("what does the filter block?").

The advice class had only 21 training examples (15% of 140), which was insufficient to learn this subtle distinction against the much larger hot_take class (49 training examples).

---

## Reflection: Intended vs. Learned Behavior

**What the model captured:**

The model reliably learned that `analysis` requires specific verifiable markers: every post it predicted as analysis was actually analysis (precision 1.00). It also correctly identified most `hot_take` posts (recall 0.70), suggesting the Discussion flair training data gave it enough signal to recognize confident, assertion-heavy language patterns.

**What it missed:**

The model did not learn the two hardest boundaries: argumentative durability (analysis vs. reaction) and actionable intent (advice vs. hot_take). Both require understanding what a post is trying to accomplish, not just what vocabulary it uses. The zero-shot baseline outperforms the fine-tuned model on both dimensions because it reasons from definitions rather than generalizing from surface patterns.

**Gap between definitions and learned boundary:**

The label definitions are intent-based and time-based ("would this post make sense a week later?", "is the reader supposed to learn something or be convinced of something?"). DistilBERT's decision boundary is surface-based: vocabulary, named entities, sentence length. These align for clear cases but diverge precisely where the task is hard. The predicted failure mode from planning.md (analysis confused with hot_take) did not occur; the actual failure was a boundary the spec did not anticipate as the primary risk (analysis confused with reaction).

---

## Spec Reflection

**One way the spec helped:**

The five edge case decision rules in planning.md were the most valuable pre-implementation artifact. Having the rules written before annotation meant every ambiguous post was resolved by the same documented logic. When writing the baseline Groq prompt, the rules were copied verbatim; this is likely why the baseline performed well on `hot_take` (F1 0.86): the model had explicit disambiguation rules, not just label definitions. The rules also gave the failure analysis something to check against: the analysis/hot_take confusion the spec predicted did not occur, which is itself a finding.

**One way the implementation diverged:**

The data collection plan specified pulling Discussion flair with `controversial` sort and keyword search for `analysis` (terms like "win rate", "op.gg", "u.gg"). Neither was available: Arctic Shift only supports chronological sort, and the keyword search parameter caused 422 timeout errors. The fix was a second collection pass using a time-window offset (Phase 2, one month prior) rather than a sort or filter approach. This worked but was not in the original plan. The lesson: external API constraints can invalidate a collection strategy entirely, and it is worth verifying API capabilities against the actual plan before committing to it.

---

## AI Usage

**Instance 1: Data collection scripts**

I gave Claude the Arctic Shift API parameters (observed from a working request), the CSV schema, and the collection targets. Claude produced `collect.py` and `collect2.py` with pagination via `before=` timestamps, a 3-second rate-limit delay, and deduplication by source URL. I overrode the initial design in two places: the original script used `sort=asc` (which caused 422 timeouts by scanning from 2009), and it wrote Phase 2 output to the same `candidates.csv` file as Phase 1, which would have overwritten the labeled data. I corrected the sort to `sort=desc` with a cutoff timestamp, and directed Claude to write to a separate `candidates_new.csv` for Phase 2.

**Instance 2: Pre-labeling pipeline**

I gave Claude all four label definitions, all five edge case rules, and the CSV schema. I asked it to implement `prelabel.py`, a Groq-backed script that reads unlabeled rows, sends each to `llama-3.3-70b-versatile` with the full label definitions in the system prompt, and writes the predicted label back to the CSV. Claude produced a working script, but the initial version set `prelabeled="yes"` for every processed row regardless of whether the row had already been human-labeled. I corrected it to only update rows where `label` was empty before the script ran, and to preserve existing human labels.

**Instance 3: Hard annotation case resolution**

During annotation I used Claude to help resolve the five hard cases documented in planning.md. For each case I provided the full post text, the two candidate labels I was deciding between, the relevant edge case rule, and my tentative decision. Claude confirmed or challenged my reasoning. In Case 3 (the "Vulcan denier with some stats" post), Claude initially suggested `hot_take` because no specific numbers were cited. I overrode this to `analysis` based on the structured career-spanning reasoning, and noted it as a genuine judgment call; the edge case rule was applied loosely rather than mechanically.

**Instance 4: Baseline prompt engineering**

I gave Claude the full label taxonomy, all five edge case rules, and the concrete examples from planning.md. I asked it to write the Groq classification `SYSTEM_PROMPT` for Section 5 of the notebook. Claude produced a prompt with all four definitions, one example per label, and the five decision rules condensed into bullet points. I reviewed the examples to ensure they were from the "clear" category in planning.md (not the uncertain examples), and verified the output format instruction was explicit enough that the parser would not encounter unparseable responses.
