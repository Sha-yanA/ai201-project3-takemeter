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

**Source:** r/leagueoflegends on Reddit. Posts and top-level comments collected via PRAW (Python Reddit API Wrapper) using a registered script-type app (free tier is sufficient for ~500 candidate pulls). Three filters applied to every pull before annotation:
- `submission.is_self = True` to exclude image and video posts (tier lists, clips) that have no usable text body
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

**Failure analysis:**
After generating test set predictions from the fine-tuned model, I'll give Claude the full list of wrong predictions (input text, true label, predicted label) and ask it to identify systematic patterns - e.g., "the model consistently predicts `hot_take` when the post contains the word 'Riot' even if it cites data" or "short posts are disproportionately labeled `reaction` regardless of content." I'll verify any identified pattern myself by filtering the error list manually before including it in the evaluation report.
