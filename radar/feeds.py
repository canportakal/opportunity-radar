"""Step 1: read RSS feeds and return their items as plain dicts."""
import feedparser
import requests


def fetch_feeds(feeds: list[dict], max_per_feed: int = 40) -> list[dict]:
    items = []
    for feed in feeds:
        try:
            resp = requests.get(feed["url"], timeout=30, headers={"User-Agent": "opportunity-radar/1.0"})
            resp.raise_for_status()
        except requests.RequestException as e:
            print(f"[feeds] could not download {feed['name']}: {e}")
            continue
        parsed = feedparser.parse(resp.content)
        if parsed.bozo and not parsed.entries:
            print(f"[feeds] could not read {feed['name']}: {parsed.bozo_exception}")
            continue
        keywords = [k.lower() for k in feed.get("keywords", [])]
        kept = 0
        for entry in parsed.entries[:max_per_feed]:
            title = entry.get("title", "").strip()
            summary = entry.get("summary", "")[:600]
            text = f"{title} {summary}".lower()
            if keywords and not any(k in text for k in keywords):
                continue
            items.append({
                "source": feed["name"],
                "title": title,
                "url": entry.get("link", ""),
                "summary": summary,
                "published": entry.get("published", ""),
            })
            kept += 1
        print(f"[feeds] {feed['name']}: {kept} items kept")
    return items
