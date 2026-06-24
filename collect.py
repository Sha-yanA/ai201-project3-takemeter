"""Collect r/leagueoflegends posts via Arctic Shift (public Reddit archive) and save candidates to CSV."""

import requests
import time
import csv
from datetime import date

BASE = "https://arctic-shift.photon-reddit.com/api/posts/search"
HEADERS = {"User-Agent": "takemeter-collector/0.1"}
TODAY = date.today().isoformat()
OUTPUT = "candidates.csv"

PULLS = [
    {
        "hint": "advice",
        "params": {"subreddit": "leagueoflegends", "link_flair_text": "Educational", "sort": "desc", "limit": 100},
        "target": 60,
    },
    {
        "hint": "reaction",
        "params": {"subreddit": "leagueoflegends", "link_flair_text": "Esports", "sort": "desc", "limit": 100},
        "target": 100,
    },
    {
        "hint": "analysis",
        "params": {"subreddit": "leagueoflegends", "link_flair_text": "Discussion", "sort": "desc", "limit": 100},
        "target": 100,
    },
    # Paginate past the analysis pull's posts using small batches; dedup in main() removes overlap
    {
        "hint": "hot_take",
        "params": {"subreddit": "leagueoflegends", "link_flair_text": "Discussion", "sort": "desc", "limit": 25},
        "target": 140,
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
            r.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"  Request failed: {e}")
            break
        time.sleep(2)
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
                    "_hint": post.get("link_flair_text", ""),
                })
        before = data[-1]["created_utc"]
        if len(data) < params.get("limit", 100):
            break
    return collected[:target]


def main():
    """Run all pulls, deduplicate by URL, and write candidates to OUTPUT csv."""
    seen_urls = set()
    rows = []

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
            post["_pull_hint"] = pull["hint"]
            rows.append(post)
            added += 1
        print(f"  -> {added} new posts (total so far: {len(rows)})")

    fieldnames = ["text", "label", "source_url", "date_collected", "prelabeled", "notes", "split"]
    with open(OUTPUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nDone. {len(rows)} candidates saved to {OUTPUT}")

    from collections import Counter
    for hint, count in Counter(r["_pull_hint"] for r in rows).items():
        print(f"  flair={hint}: {count}")


if __name__ == "__main__":
    main()
