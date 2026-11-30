"""Remembers which postings were already sent, so you never get the same one twice."""
import hashlib
import json
import re
from datetime import date, timedelta
from pathlib import Path

STATE_FILE = Path(__file__).resolve().parent.parent / "state" / "seen.json"
KEEP_DAYS = 180


def _key(item: dict) -> str:
    # Same posting can appear with different URLs (tracking params), so key on title + organization.
    norm = re.sub(r"[^a-z0-9]", "", (item.get("title", "") + item.get("organization", "")).lower())
    return hashlib.sha1(norm.encode()).hexdigest()[:16]


def load() -> dict:
    try:
        return json.loads(STATE_FILE.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def is_seen(seen: dict, item: dict) -> bool:
    return _key(item) in seen or item.get("url", "") in seen.values()


def mark_sent(seen: dict, items: list[dict]) -> None:
    today = date.today().isoformat()
    for item in items:
        seen[_key(item)] = item.get("url", "")
        seen[f"date:{_key(item)}"] = today
    cutoff = (date.today() - timedelta(days=KEEP_DAYS)).isoformat()
    for k in [k for k, v in seen.items() if k.startswith("date:") and v < cutoff]:
        seen.pop(k, None)
        seen.pop(k[5:], None)
    STATE_FILE.write_text(json.dumps(seen, indent=1, sort_keys=True))


def seen_titles(seen: dict) -> int:
    return sum(1 for k in seen if not k.startswith("date:"))
