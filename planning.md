# TakeMeter - Planning

## Milestone 1: Community and Label Taxonomy

### Community

**r/leagueoflegends**: the League of Legends subreddit is an ideal community for this project because it generates a high volume of text-heavy posts where discourse quality varies dramatically: some posts cite champion win rates, pick/ban rates, and damage numbers to build structured arguments, others are confident balance opinions with no backing, many are purely emotional reactions to patches or esports events, and many are instructional guides or advice-seeking posts. These distinctions are culturally meaningful here - regulars actively distinguish "low-effort complaining" from "actual discussion" - which means the labels are grounded in community norms, not imposed from outside.

---

### Label Taxonomy

#### Label 1: `analysis`
**Definition:** The post makes a structured argument backed by statistics, patch notes data, win/pick/ban rates, or tactical observations. The evidence is specific and verifiable; the claim could in principle be checked against real data (e.g., op.gg, u.gg, Riot's own patch notes).

**Clear examples:**
1. "Zeri's win rate dropped from 51.3% to 47.8% after the AS nerf, but her ban rate barely moved. That means people still think she's broken even though the data says she's now below average - classic perception lag." *(cites specific before/after stats to explain a community behavior)*
2. "The reason assassins are dominant this meta isn't burst damage, it's objective bounties. With bounties inflated, one pick in the river = dragon or baron, so high-mobility champs that can create picks without committing to a fight have a structural advantage that doesn't show up in their damage stats." *(builds a causal argument from a game mechanic, grounded in observable match patterns)*

**Uncertain example:**
"Ahri has a 52% win rate so she's clearly broken and needs nerfs." This *cites* a stat, but uses it as a blunt assertion without examining context (elo range, sample size, whether 52% is actually high for her role). See edge case rule below.

---

#### Label 2: `hot_take`
**Definition:** A bold, confident opinion stated without supporting evidence. The post asserts a strong general claim as fact, but the argument rests on framing and confidence rather than verifiable data or structured reasoning. The claim is not tied to a specific recent event - it could have been posted at any time.

**Clear examples:**
1. "Riot has no idea how to balance tanks. They've never understood the class and they never will. Every tank rework makes it worse." *(strong declarative verdict, no data, no specific examples, entirely assertion-based)*
2. "ADC is the worst role in the game and has been for three seasons. You do everything right and still lose because your jungler decides to run it down. The role has no agency." *(confident claim about role balance with no stats or patch context backing it)*

**Uncertain example:**
"I can't believe Riot buffed Yasuo again. This company has always hated ADC players." - triggered by a specific patch but the core claim ("Riot has always hated ADC players") is a general, timeless judgment. See edge case rule below.

---

#### Label 3: `reaction`
**Definition:** An immediate emotional response to a specific recent patch, play, roster move, or esports result, where the primary payload is the feeling itself. The post loses most of its meaning without knowing the triggering event - it would not make sense or stand on its own a week later.

**Clear examples:**
1. "FAKER JUST DID THAT. I AM NOT OKAY. GOAT BEHAVIOR." *(pure emotional exclamation tied to a specific play in a live match, meaningless without the event context)*
2. "They actually nerfed Jinx into the ground in patch 14.9. I just got her to mastery 7 and now this. I hate this company." *(immediate personal frustration at a specific patch - the post is about the feeling, not a claim about Riot's balance philosophy)*

**Uncertain example:**
A post that reacts emotionally but also cites data about the triggering event (e.g., "unbelievable - they nerfed Caitlyn's headshot damage by 15% on the same patch they buffed Jinx, how does this make sense"). See edge case rule below.

---

#### Label 4: `advice`
**Definition:** The post is primarily instructional or question-based - it provides gameplay tips, a champion/role guide, or asks how to improve at a specific skill. There is no argument being made and no position being asserted; the post is informational.

**Clear examples:**
1. "Here's a warding guide for support players in Platinum and below: always ward the river bush at 1:30, swap to deep wards after dragon spawns, and prioritize vision near the objective you plan to contest next." *(step-by-step instructional content, no opinion being argued)*
2. "What's the best champion to learn jungle on if I'm coming from top lane? I understand wave management but I have no idea how to track the enemy jungler." *(genuine question seeking information, not making a claim)*

**Uncertain example:**
"Jinx is the best ADC for climbing solo queue - she hyperscales and your team always peels for the fed carry." This starts to sound like advice but is really a claim about champion strength with no instructional content. Label `hot_take`.

---

### Edge Case Decision Rules

**Edge case 1 - single stat used as a blunt assertion:**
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

### Label Distribution Goal

| Label | Target % |
|---|---|
| `analysis` | ~25% |
| `hot_take` | ~35% |
| `reaction` | ~25% |
| `advice` | ~15% |

All four labels are mutually exclusive. A post belongs to exactly one. At least 90% of r/leagueoflegends posts can be assigned without a catch-all bucket.
