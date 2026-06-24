"""Pre-label a sample of candidates using Groq's llama-3.3-70b-versatile before human review."""

import csv
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

INPUT = "candidates.csv"
PRELABEL_COUNT = 60
MODEL = "llama-3.3-70b-versatile"
VALID_LABELS = {"analysis", "hot_take", "reaction", "advice"}

SYSTEM_PROMPT = """You are a classifier for r/leagueoflegends Reddit posts. Assign exactly one label to the given post. Respond with only the label — no explanation, no punctuation, just the label word.

LABELS AND DEFINITIONS:

analysis: The post makes a structured argument backed by statistics, patch notes data, win/pick/ban rates, or tactical observations. The evidence is specific and verifiable; the claim could in principle be checked against real data (e.g., op.gg, u.gg, Riot's own patch notes).

hot_take: A bold, confident opinion stated without supporting evidence. The post asserts a strong general claim as fact, but the argument rests on framing and confidence rather than verifiable data or structured reasoning. The core claim is timeless - it is not anchored to a specific recent event and would make the same sense posted any week, even if the post itself was triggered by one.

reaction: An immediate emotional response to a specific recent patch, play, roster move, or esports result, where the primary payload is the feeling itself. The post loses most of its meaning without knowing the triggering event - it would not make sense or stand on its own a week later.

advice: The post is primarily instructional or question-based - it provides gameplay tips, a champion/role guide, or asks how to improve at a specific skill. The post takes no opinion position; it is informational or instructional in intent rather than trying to convince the reader of a claim.

EDGE CASE RULES:

Edge case 1 - single stat as blunt assertion (analysis vs. hot_take): if the stat is decoration on top of an assertion rather than the foundation of a structured argument, label hot_take.

Edge case 2 - event-triggered post with a general claim (reaction vs. hot_take): strip away the event reference. If the remaining claim is still coherent and assertive, label based on that claim (hot_take or analysis). If stripping the event leaves nothing meaningful, label reaction.

Edge case 3 - analytical post triggered by a specific event (reaction vs. analysis): shelf-life test: would this post still be accurate and meaningful one week after the triggering event, without knowing that event? If yes, label analysis. If no, label reaction.

Edge case 4 - recommendation framed as advice (advice vs. hot_take): advice requires actionable instructions or genuine information-seeking. A champion recommendation with no "how" is hot_take.

Edge case 5 - data-backed instructional post (advice vs. analysis): if the post uses data to motivate or justify instructions, label advice. If the post uses data to prove a claim without telling the reader what to do, label analysis.

Respond with exactly one word: analysis, hot_take, reaction, or advice."""


def classify(client, text):
    """Send a single post to Groq and return one of the four valid labels."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text[:3000]},
        ],
        temperature=0,
        max_tokens=10,
    )
    label = response.choices[0].message.content.strip().lower()
    return label if label in VALID_LABELS else "REVIEW"


def main():
    """Pre-label the first PRELABEL_COUNT unlabeled rows and write results back to INPUT."""
    client = Groq(api_key=os.environ["GROQ_API_KEY"])

    with open(INPUT, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    unlabeled = [r for r in rows if not r["label"]]
    to_label = unlabeled[:PRELABEL_COUNT]
    print(f"Pre-labeling {len(to_label)} of {len(unlabeled)} unlabeled rows...")

    labeled_count = 0
    invalid_count = 0
    for i, row in enumerate(to_label):
        label = classify(client, row["text"])
        row["label"] = label
        row["prelabeled"] = "yes"
        status = label if label in VALID_LABELS else f"INVALID({label})"
        print(f"  [{i+1}/{len(to_label)}] {status}")
        if label not in VALID_LABELS:
            invalid_count += 1
        else:
            labeled_count += 1

    fieldnames = list(rows[0].keys())
    with open(INPUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nDone. {labeled_count} labeled, {invalid_count} marked REVIEW (check manually).")


if __name__ == "__main__":
    main()
