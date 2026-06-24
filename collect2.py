"""Collect additional r/leagueoflegends posts to fill analysis and hot_take gaps, appending to candidates.csv."""

import os
import requests
import time
import csv
from datetime import date

BASE = "https://arctic-shift.photon-reddit.com/api/posts/search"
HEADERS = {"User-Agent": "takemeter-collector/0.1"}
TODAY = date.today().isoformat()
# Resolve OUTPUT relative to this script's directory so it works from any cwd.
# Write to a separate file so the renamed labeled dataset is not affected.
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Load existing URLs from the main labeled dataset to avoid duplicates.
EXISTING = os.path.join(SCRIPT_DIR, "candidates.csv")
# Write newly collected posts to a separate file; merge manually after prelabeling.
OUTPUT = os.path.join(SCRIPT_DIR, "candidates_new.csv")

# Arctic Shift only queries recent posts efficiently. Unknown flairs cause a
# full-history scan and 422 timeout. Strategy: use Discussion (known to work)
# with a before= timestamp 1 month ago. The existing 100 Discussion posts span
# only a few days on this active subreddit, so 1-month-back is non-overlapping.
# BEFORE_1MONTH = May 24, 2026 Unix timestamp
BEFORE_1MONTH = 1779667200

PULLS = [
    {
        "hint": "discussion_older",
        "params": {
            "subreddit": "leagueoflegends",
            "link_flair_text": "Discussion",
            "sort": "desc",
            "limit": 25,
            "before": BEFORE_1MONTH,
        },
        "target": 250,
    },
]


def is_valid(post):
    """Return True if post is a text post with at least 150 characters of usable body."""
    text = post.get("selftext", "")
    return (
        post.get("is_self", False)
        and text not in ("", "[removed]", "[deleted]")
        and len(text) >= 150
    )


def load_existing_urls(path):
    """Return set of source_urls already in the CSV to avoid duplication."""
    try:
        with open(path, newline="", encoding="utf-8") as f:
            return {row["source_url"] for row in csv.DictReader(f)}
    except FileNotFoundError:
        return set()


def fetch(params, target):
    """Fetch up to target valid posts from Arctic Shift, paginating by created_utc."""
    collected = []
    before = None
    while len(collected) < target:
        p = {**params}
        if before:
            p["before"] = before
        try:
            r = requests.get(BASE, params=p, headers=HEADERS, timeout=30)
            if not r.ok:
                print(f"  HTTP {r.status_code}: {r.text[:300]}")
                break
        except requests.exceptions.RequestException as e:
            print(f"  Request failed: {e}")
            break
        time.sleep(3)
        payload = r.json()
        data = payload.get("data", [])
        if not data:
            break
        for post in data:
            if is_valid(post):
                collected.append({
                    "text": post["selftext"].replace("\n", " ").strip(),
                    "label": "",
                    "source_url": f"https://www.reddit.com{post['permalink']}",
                    "date_collected": TODAY,
                    "prelabeled": "no",
                    "notes": "",
                    "split": "",
                })
        before = data[-1]["created_utc"]
        if len(data) < params.get("limit", 100):
            break
    return collected[:target]


def main():
    """Pull new Discussion and Esports posts, skip duplicates, and append to OUTPUT."""
    seen_urls = load_existing_urls(EXISTING)
    print(f"Loaded {len(seen_urls)} existing URLs from {EXISTING}")

    new_rows = []
    for i, pull in enumerate(PULLS):
        if i > 0:
            time.sleep(3)
        print(f"Pulling {pull['hint']} (target {pull['target']})...")
        posts = fetch(pull["params"], pull["target"])
        added = 0
        for post in posts:
            url = post["source_url"]
            if url in seen_urls:
                continue
            seen_urls.add(url)
            new_rows.append(post)
            added += 1
        print(f"  -> {added} new posts (total new so far: {len(new_rows)})")

    if not new_rows:
        print("No new posts found.")
        return

    fieldnames = ["text", "label", "source_url", "date_collected", "prelabeled", "notes", "split"]
    with open(OUTPUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(new_rows)

    print(f"\nDone. Wrote {len(new_rows)} new posts to {OUTPUT}")
    print("Prelabel candidates_new.csv, review the labels, then merge the analysis/hot_take rows into your main dataset.")


if __name__ == "__main__":
    main()
