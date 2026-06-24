# TakeMeter - Planning

## Milestone 1: Community and Label Taxonomy

### Community

**r/leagueoflegends**: the League of Legends subreddit is an ideal community for this project because it generates a high volume of text-heavy posts where discourse quality varies dramatically: some posts cite champion win rates, pick/ban rates, and damage numbers to build structured arguments, others are confident balance opinions with no backing, many are purely emotional reactions to patches or esports events, and many are instructional guides or advice-seeking posts. These distinctions are culturally meaningful here - regulars actively distinguish "low-effort complaining" from "actual discussion", which means the labels are grounded in community norms, not imposed from outside.

---

### Label Taxonomy

#### Label 1: `analysis`
**Definition:** The post makes a structured argument backed by statistics, patch notes data, win/pick/ban rates, or tactical observations. The evidence is specific and verifiable; the claim could in principle be checked against real data (e.g., op.gg, u.gg, Riot's own patch notes).

**Clear examples:**
1. "Zeri's win rate dropped from 51.3% to 47.8% after the AS nerf, but her ban rate barely moved. That means people still think she's broken even though the data says she's now below average - classic perception lag." *(cites specific before/after stats to explain a community behavior)*
2. "Thresh's pick rate dropped from 17.3% to 8.9% since the support item rework, but his win rate climbed from 49.1% to 51.6% in the same patch window according to u.gg. That's not the rework hurting him - his casual player pool left and his mains stayed. The champion isn't weaker, the data just looks different because the sample changed." *(cites specific before/after pick rate and win rate stats and draws an inference about player pool composition)*

**Uncertain example:**
"Ahri has a 52% win rate so she's clearly broken and needs nerfs." This *cites* a stat, but uses it as a blunt assertion without examining context (elo range, sample size, whether 52% is actually high for her role). See edge case 1 below.

---

#### Label 2: `hot_take`
**Definition:** A bold, confident opinion stated without supporting evidence. The post asserts a strong general claim as fact, but the argument rests on framing and confidence rather than verifiable data or structured reasoning. The core claim is timeless - it is not anchored to a specific recent event and would make the same sense posted any week, even if the post itself was triggered by one.

**Clear examples:**
1. "Riot has no idea how to balance tanks. They've never understood the class and they never will. Every tank rework makes it worse." *(strong declarative verdict, no data, no specific examples, entirely assertion-based)*
2. "ADC is the worst role in the game and has been for three seasons. You do everything right and still lose because your jungler decides to run it down. The role has no agency." *(confident claim about role balance with no stats or patch context backing it)*

**Uncertain example:**
"I can't believe Riot buffed Yasuo again. This company has always hated ADC players." - triggered by a specific patch but the core claim ("Riot has always hated ADC players") is a general, timeless judgment. See edge case 2 below.

---

#### Label 3: `reaction`
**Definition:** An immediate emotional response to a specific recent patch, play, roster move, or esports result, where the primary payload is the feeling itself. The post loses most of its meaning without knowing the triggering event - it would not make sense or stand on its own a week later.

**Clear examples:**
1. "FAKER JUST DID THAT. I AM NOT OKAY. GOAT BEHAVIOR." *(pure emotional exclamation tied to a specific play in a live match, meaningless without the event context)*
2. "They actually nerfed Jinx into the ground in patch 14.9. I just got her to mastery 7 and now this. I hate this company." *(immediate personal frustration at a specific patch - the post is about the feeling, not a claim about Riot's balance philosophy)*

**Uncertain example:**
A post that reacts emotionally but also cites data about the triggering event (e.g., "unbelievable - they nerfed Caitlyn's headshot damage by 15% on the same patch they buffed Jinx, how does this make sense"). See edge case 3 below.

---

#### Label 4: `advice`
**Definition:** The post is primarily instructional or question-based - it provides gameplay tips, a champion/role guide, or asks how to improve at a specific skill. The post takes no opinion position; it is informational or instructional in intent rather than trying to convince the reader of a claim.

**Clear examples:**
1. "Here's a warding guide for support players in Platinum and below: always ward the river bush at 1:30, swap to deep wards after dragon spawns, and prioritize vision near the objective you plan to contest next." *(step-by-step instructional content, no opinion being argued)*
2. "What's the best champion to learn jungle on if I'm coming from top lane? I understand wave management but I have no idea how to track the enemy jungler." *(genuine question seeking information, not making a claim)*

**Uncertain example:**
"Jinx is the best ADC for climbing solo queue - she hyperscales and your team always peels for the fed carry." This starts to sound like advice but is really a claim about champion strength with no instructional content. Label `hot_take`. See edge case 4 below.

---

### Edge Case Decision Rules

**Edge case 1 - single stat used as a blunt assertion (analysis vs. hot_take):**
"Ahri has a 52% win rate so she's obviously broken and Riot is asleep."

This *cites* a stat but uses it as a hammer rather than evidence in a structured argument. No context is examined (elo, sample size, role average). Label `hot_take`. Rule: if the stat is decoration on top of an assertion rather than the foundation of a structured argument, label `hot_take`.

---

**Edge case 2 - event-triggered post with a general claim (reaction vs. hot_take):**
"I can't believe Riot buffed Yasuo again. This company has always hated ADC players."

The triggering event is a patch, but the primary claim ("Riot has always hated ADC players") is a general, timeless judgment that would make the same sense posted any week. Label `hot_take`.

Primary-claim test: strip away the event reference. If the remaining claim is still coherent and assertive, label based on that claim (`hot_take` or `analysis`). If stripping the event leaves nothing meaningful, label `reaction`.

---

**Edge case 3 - analytical post triggered by a specific event (reaction vs. analysis):**
"After today's Worlds match, T1's macro is clearly elite - their average time to first dragon across the tournament is 8.2 min vs. the 11.3 min tournament average. This isn't luck, it's systematic."

This was prompted by a match but the argument (tournament-wide stats, a causal claim) would stand on its own a week later without knowing which match triggered it. Label `analysis`.

Shelf-life test: would this post still be accurate and meaningful one week after the triggering event, without knowing that event? If yes, label `analysis`. If no, label `reaction`.

---

**Edge case 4 - recommendation framed as advice (`advice` vs. `hot_take`):**
"Jinx is the best ADC for climbing solo queue right now - she hyperscales and your team always peels for the fed carry."

This sounds like a recommendation but contains no instructions, no explanation of how to play her, and nothing actionable. The post is asserting a claim about champion strength. Label `hot_take`.

Rule: `advice` requires actionable instructions or genuine information-seeking. A champion recommendation with no "how" is a claim, not advice. If you could answer the post with "ok, how do I play her?" and that follow-up would be a completely different post, the original is `hot_take`.

---

**Edge case 5 - data-backed instructional post (`advice` vs. `analysis`):**
"I tracked 50 of my jungle games and found that every time I took dragon before 10 minutes, my win rate was 71% vs. 44% when I didn't. Here's how to set up the early drake: ..."

This cites data but the primary purpose is teaching the reader what to do. Label `advice`.

Rule: if the post uses data to motivate or justify instructions, label `advice`. If the post uses data to prove or argue a claim without telling the reader what to do, label `analysis`. Ask: is the reader supposed to walk away knowing something actionable (advice) or be convinced of something (analysis)?

---

### Label Distribution Goal

| Label | Target % |
|---|---|
| `analysis` | ~25% |
| `hot_take` | ~35% |
| `reaction` | ~25% |
| `advice` | ~15% |

All four labels are mutually exclusive. A post belongs to exactly one. At least 90% of r/leagueoflegends posts can be assigned without a catch-all bucket.

---

## Milestone 2: Intial Spec

### Data Collection Plan

**Source:** r/leagueoflegends on Reddit. Posts collected via Arctic Shift (a public Reddit archive) using a `requests` script with a custom `User-Agent` header - no credentials required. Three filters applied to every pull before annotation:
- `is_self: true` in the JSON response to exclude image and video posts (tier lists, clips) that have no usable text body
- Minimum 150 characters to remove one-liners that lack enough signal to train on
- Deduplication by `source_url` to handle overlap between flair and sort pulls

**Flair and sort strategy per label:**

| Label | Target | Flair(s) | Sort | Notes |
|---|---|---|---|---|
| `advice` | 30 | `Educational` | top (all time) | Cleanest signal; covers build guides, ability paths, "what am I doing wrong" posts |
| `reaction` | 50 | `Esports` | new | Pull within 2-6 hours of an LCS/Worlds match for peak reaction content |
| `analysis` | 50 | `Discussion`, `Esports` | top | Supplement with keyword search if short (see below) |
| `hot_take` | 70 | `Discussion` | controversial | Controversy correlates with confident unsupported opinions |

**Keyword search supplement for `analysis`:** if `analysis` is underrepresented after the flair pull, search r/leagueoflegends for `"win rate"`, `"pick rate"`, `"op.gg"`, `"u.gg"` to surface stat-heavy posts that appear outside `Discussion` flair.

**If a label is still underrepresented after 150 examples:**
- `analysis`: run the keyword search supplement above.
- `reaction`: pull top-level comments from the megathread for the most recent patch or LCS/Worlds match.
- `advice`: filter `Educational` flair sorted by new, or browse the weekly "Simple Questions" megathread.
- `hot_take`: unlikely; if needed, expand the `Discussion` controversial pull to a longer time window.

**Split:** 140 train / 30 validation / 30 test (70/15/15). Stratified by label so each split reflects the overall distribution.

**CSV format:** each collected example is one row with these columns:
- `text`: full post or comment text, no truncation
- `label`: one of `analysis`, `hot_take`, `reaction`, `advice`
- `source_url`: direct link to the Reddit post or comment
- `date_collected`: ISO format (YYYY-MM-DD)
- `prelabeled`: `yes` if Groq pre-labeled this example before human review, `no` if human-labeled first
- `split`: `train`, `val`, or `test` (assigned after all 200 examples are collected, stratified)

---

### Evaluation Metrics

**Primary metric: macro F1**, computed as `sklearn.metrics.f1_score(y_true, y_pred, average='macro', zero_division=0)`. Macro F1 averages per-class F1 scores without weighting by class frequency, so a model that learns to predict only `hot_take` (the most common class) does not get credit for ignoring `analysis` and `advice`. This is the right primary metric because the whole point of the classifier is to distinguish all four post types - a model that misses `analysis` posts entirely is useless for the intended purpose even if its overall accuracy looks acceptable. With four labels at roughly 35/25/25/15 distribution, a model that always predicts `hot_take` achieves ~35% accuracy but a macro F1 of ~0.13 (hot_take F1 ≈ 0.52, all other classes = 0, average = 0.13), which immediately reveals it has learned nothing.

**Secondary metrics:**
- **Per-class precision and recall for `analysis`, `hot_take`, and `reaction`** (the three classes with enough test examples to be interpretable). A low `analysis` recall means the model is calling analysis posts something else; a low `hot_take` precision means it is over-predicting that label on posts that aren't hot takes.
- **Confusion matrix** as the primary diagnostic tool. The expected failure modes are `analysis` confused with `hot_take` (single-stat posts) and `reaction` confused with `hot_take` (event-triggered general claims). The confusion matrix will confirm or refute this.
- **Overall accuracy** reported for completeness but not used for any model selection or pass/fail decision.

**Note on `advice`:** with ~15% of the test set, `advice` will have roughly 4-5 test examples. Per-class F1 on 4-5 examples is not interpretable - a single correct or incorrect prediction swings it dramatically. `advice` F1 will be reported but not used as a pass/fail criterion. If the model consistently misclassifies `advice` posts, the confusion matrix entry is the signal to act on, not the F1 number.

---

### Definition of Success

**Pass/fail criterion (single threshold, objectively determinable):**
- Fine-tuned model macro F1 >= 0.70 on the 30-example held-out test set, computed with `sklearn.metrics.f1_score(..., average='macro', zero_division=0)`
- Fine-tuned model macro F1 beats the zero-shot Groq baseline (`llama-3.3-70b-versatile`, same test set, same metric) by at least +0.05

Both conditions must be met. Either one failing = the model is not good enough and the evaluation report must explain why.

**What "good enough" looks like in practice:** at macro F1 ~0.70, the model is correct on roughly 7 in 10 posts across all four classes. That is sufficient for a community tool that uses the classifier to flag posts for human review - it surfaces the right signal most of the time without requiring the model to be the final decision-maker.

**What would indicate the labels need redesign (not just more data or more epochs):**
- `analysis` recall stays below 0.50 after fine-tuning - the `analysis`/`hot_take` boundary is not learnable from text features with the current definitions
- The confusion matrix shows `reaction` scattered across three labels roughly equally - the label definition is too broad or the annotation was inconsistent

---

### AI Tool Plan

**Label stress-testing (before annotation):**
I'll give Claude the four label definitions and all five edge case rules from this file and ask it to generate 5-8 posts that sit at each of the five hard boundaries: `analysis` vs. `hot_take`, `reaction` vs. `hot_take`, `reaction` vs. `analysis`, `advice` vs. `hot_take`, and `advice` vs. `analysis`. If I cannot cleanly label the generated posts using the current decision rules, the definitions need tightening before I annotate 200 real examples. I'll do this before collecting any data.

**Annotation assistance:**
I'll use Groq's `llama-3.3-70b-versatile` to pre-label a batch of ~60 examples (roughly 30% of the dataset) before reviewing them myself. The prompt will include all four label definitions and all five edge case rules verbatim. I'll track which examples were pre-labeled in a `prelabeled` column in the CSV (values: `yes`/`no`). I'll review every pre-labeled example and override where I disagree - the model's label is a starting point, not a final answer. This will be disclosed in the AI usage section of the README.

**Annotation assistance (executed):**
The optional LLM pre-labeling workflow was used. Groq's `llama-3.3-70b-versatile` was given all four label definitions and all five edge case rules verbatim (via `prelabel.py`) and asked to assign one label per post to the first 60 unlabeled candidates. Every pre-labeled example was then reviewed and corrected where needed; the model's label was a starting point, not a final answer. Examples processed this way are marked `prelabeled: yes` in `candidates.csv`. This is disclosed here and will be noted in the AI usage section of the README.

**Failure analysis:**
After generating test set predictions from the fine-tuned model, I'll give Claude the full list of wrong predictions (input text, true label, predicted label) and ask it to identify systematic patterns - e.g., "the model consistently predicts `hot_take` when the post contains the word 'Riot' even if it cites data" or "short posts are disproportionately labeled `reaction` regardless of content." I'll verify any identified pattern myself by filtering the error list manually before including it in the evaluation report.

---

## Milestone 3: Dataset Collection and Annotation

### Data Collection (Executed)

**Phase 1 - initial pull (collect.py):** Three flair-targeted pulls from Arctic Shift using `sort=desc` (most recent posts): `Educational` for advice candidates, `Esports` for reaction candidates, `Discussion` for analysis and hot_take candidates. Collected 300 posts after dedup and text-length filtering. After full annotation the distribution was heavily skewed: reaction 124, advice 106, hot_take 46, analysis 24. The `controversial` sort and keyword search supplements from the original plan were not available; Arctic Shift only supports `asc`/`desc` chronological sorts and does not expose a keyword search parameter.

**Phase 2 - gap fill (collect2.py):** Pulled an additional 250 Discussion posts from a one-month-earlier time window (before May 24, 2026) to avoid overlapping the Phase 1 batch. Pre-labeled with `llama-3.1-8b-instant` via `prelabel_remaining.py`. Distribution of the new batch: analysis 52, hot_take 61, reaction 78, advice 59. This confirmed the Discussion flair does contain sufficient analysis and hot_take signal - the Phase 1 shortfall was a volume problem, not a flair problem.

**Final selection (merge_new_rows.py):** Stratified sampling across the combined pool (550 total posts). Kept all needed analysis and hot_take rows; trimmed surplus reaction and advice by random sample (seed 42). Final dataset: 200 rows.

| Label | Count | % |
|---|---|---|
| `analysis` | 50 | 25.0% |
| `hot_take` | 70 | 35.0% |
| `reaction` | 50 | 25.0% |
| `advice` | 30 | 15.0% |

---

### Hard Annotation Cases

Five posts that required explicit application of the edge case rules. Each was genuinely ambiguous between two labels before the decision rule resolved it.

---

**Case 1 - event-triggered post with a timeless claim (`hot_take` vs. `reaction`)**

> "I think we can all agree, T1 right now are an incredibly strong team... So why in the fuck is T1 in playins again?"

The post was clearly triggered by a specific seeding announcement, which pulls toward `reaction`. Primary-claim test: strip the event reference. The remaining argument - that Riot systematically refuses to seed LCK/LPL teams appropriately and it destroys competitive integrity - is a timeless, assertive judgment that would make the same sense any week. Labeled **`hot_take`**.

Rule applied: edge case 2. If the core claim survives stripping the event, label based on the claim, not the trigger.

---

**Case 2 - structured recap with no verifiable stats (`reaction` vs. `analysis`)**

> Long post recapping EMEA Masters Spring Finals (Solary vs Gallion), with detailed breakdown of the bracket, match results, and regional performance history, framed as frustration about the tournament's low visibility.

The post has structural breadth that looks like analysis: bracket history, regional comparisons, match results. But no specific verifiable stats appear anywhere (no win rates, pick rates, or numbers at all), and the post would not stand on its own one week later without knowing which finals it describes. Labeled **`reaction`**.

Rule applied: edge case 3 shelf-life test. Structure alone does not make a post `analysis`; the argument must survive removal of the triggering event.

---

**Case 3 - "with some stats" but no cited numbers (`analysis` vs. `hot_take`)**

> "Vulcan denier here with some stats... he's been surrounded by talent his entire career... good player but not one who elevates teammates."

The author explicitly frames the post as stat-backed and does reference multi-org performance context across several seasons. But no specific numbers are cited - no win rates, no KDA figures, nothing checkable on op.gg or Leaguepedia. The argument rests on structured reasoning about org history, not on data. This is edge case 1 at the boundary: the "stats" framing is present but the stats themselves are not. Labeled **`analysis`** because the specificity and structure of the player-comparison reasoning crosses the threshold even without hard numbers - but this is a genuine judgment call.

Rule applied: edge case 1, applied loosely. A post that reasons structurally across specific career-spanning evidence sits closer to `analysis` than a post that just asserts a claim confidently.

---

**Case 4 - curious question with analytical structure (`advice` vs. `analysis`)**

> "This isn't a post about whether execution indicators should be in the game, but... why does Riot choose to add this to some things but not others?"

The post walks through multiple examples of Riot's inconsistency in applying execution indicators, which gives it analytical structure. But the author's intent is to understand the design logic, not to argue a position. The reader is expected to walk away with new information, not to be convinced of a claim. Labeled **`advice`** (genuine information-seeking).

Rule applied: edge case 5. The distinguishing question: is the reader supposed to know something actionable, or be convinced of something? Information-seeking with no opinion position = `advice`.

---

**Case 5 - structured multi-cause argument with no cited data (`hot_take` vs. `analysis`)**

> "Toplane in high elo has been in one of the worst states it has ever been partly due to the game being very heavily dependent on ADC scaling, objective damage... and the lane being very counterpick heavy."

This post makes a clearly structured, multi-cause argument with specific reasoning: ADC scaling dependence, objective damage meta, counterpick pressure, named champion examples. It reads like `analysis`. But not one specific verifiable stat appears - no win rates, no pick rates, no op.gg or u.gg figures. Per edge case 1, structure without data is still a confident assertion. Labeled **`hot_take`**.

Rule applied: edge case 1. If no specific verifiable stat is cited, label `hot_take` regardless of how organized the argument sounds. Structured opinion is still opinion.

---

## Milestone 4: Baseline and Fine-Tuning

### Baseline (llama-3.3-70b-versatile, zero-shot)

Prompt included all four label definitions, all five edge case decision rules, one concrete example per label, and an explicit instruction to output only the label name. All 30/30 test responses were parseable.

| Label | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| analysis | 1.00 | 0.62 | 0.77 | 8 |
| hot_take | 0.82 | 0.90 | 0.86 | 10 |
| reaction | 0.71 | 0.62 | 0.67 | 8 |
| advice | 0.43 | 0.75 | 0.55 | 4 |
| macro avg | 0.74 | 0.72 | 0.71 | 30 |

Overall accuracy: **0.733**

Where the baseline struggled: `analysis` recall (0.62) and `reaction` recall (0.62): both missed ~3 posts each, likely mislabeled as `hot_take`. `advice` precision (0.43): model over-predicted advice on question-phrased posts that were actually `hot_take`.

---

### Fine-Tuning (distilbert-base-uncased)

**Dataset:** 140 train / 30 val / 30 test, stratified 70/15/15.

**Hyperparameter iterations:**

| Run | Epochs | LR | Warmup | Weight decay | Best val acc | Test acc | Notes |
|---|---|---|---|---|---|---|---|
| 1 | 3 | 2e-5 | 50 steps | 0.01 | 0.37 | 0.37 | warmup_steps (50) > total steps (27); model never trained at full LR |
| 2 | 10 | 2e-5 | 10 steps | 0.01 | 0.63 | 0.57 | improved after fixing warmup; slight overfitting |
| 3 | 20 | 3e-5 | 10 steps | 0.01 | 0.67 | 0.53 | severe overfitting; training loss to 0.01, val loss rising from epoch 2 |
| 4 | 10 | 2e-5 | 20 steps | 0.10 | 0.63 | 0.567 | stronger regularization; best final run |

**Final results (run 4, best checkpoint by val accuracy):**

| Label | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| analysis | 1.00 | 0.50 | 0.67 | 8 |
| hot_take | 0.64 | 0.70 | 0.67 | 10 |
| reaction | 0.44 | 0.50 | 0.47 | 8 |
| advice | 0.33 | 0.50 | 0.40 | 4 |
| macro avg | 0.60 | 0.55 | 0.55 | 30 |

Overall accuracy: **0.567**; fails both success criteria (macro F1 >= 0.70 and +0.05 over baseline).

**Confusion matrix (rows = true, columns = predicted):**

|  | analysis | hot_take | reaction | advice |
|---|---|---|---|---|
| analysis | 4 | 0 | 3 | 1 |
| hot_take | 0 | 7 | 2 | 1 |
| reaction | 0 | 2 | 4 | 2 |
| advice | 0 | 2 | 0 | 2 |

**Root cause analysis:**

The predicted failure mode (analysis confused with hot_take) did not occur; zero analysis/hot_take cross-confusions. The actual failure was analysis confused with reaction (3 cases) and hot_take confused with reaction (2 cases). The model learned that named entity references (tournament names, patch numbers, player names) signal `reaction`, regardless of whether the post makes a durable argument. This is a surface-pattern problem: DistilBERT cannot learn "does this argument survive removal of the triggering event" from 140 training examples.

The `advice` class was severely underfit with only 21 training examples (15% of 140). Precision 0.33 and recall 0.50 confirm the model had insufficient signal to reliably distinguish advice from complaint-phrased hot takes.
