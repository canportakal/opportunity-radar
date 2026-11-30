"""Opportunity Radar helper commands. The scheduled Claude session (see TASK.md) calls these.

  python main.py feeds                     read RSS feeds, write new (unsent) items to work/candidates.json
  python main.py prepare work/picks.json   check the picks, write the email to work/email_*.txt/html
  python main.py mark-sent work/picks.json remember the picks as sent (run only after the email went out)
"""
import json
import sys
from pathlib import Path

import yaml

from radar import feeds, notify, state

ROOT = Path(__file__).resolve().parent
WORK = ROOT / "work"
REQUIRED = {"title", "organization", "location", "deadline", "eligibility", "why", "url"}


def cmd_feeds() -> int:
    sources = yaml.safe_load((ROOT / "config" / "sources.yaml").read_text())
    seen = state.load()
    items = [i for i in feeds.fetch_feeds(sources["feeds"]) if i["url"] and not state.is_seen(seen, i)]
    WORK.mkdir(exist_ok=True)
    (WORK / "candidates.json").write_text(json.dumps(items, indent=1, ensure_ascii=False))
    print(f"[feeds] {len(items)} new items written to work/candidates.json")
    return 0


def load_picks(path: str) -> list[dict]:
    picks = json.loads(Path(path).read_text())[:5]
    for p in picks:
        missing = REQUIRED - p.keys()
        if missing:
            raise SystemExit(f"pick '{p.get('title')}' is missing fields: {sorted(missing)}")
    seen = state.load()
    already = [p["title"] for p in picks if state.is_seen(seen, p)]
    if already:
        raise SystemExit(f"these picks were already sent before, replace them: {already}")
    return picks


def cmd_prepare(path: str) -> int:
    picks = load_picks(path)
    WORK.mkdir(exist_ok=True)
    (WORK / "email_subject.txt").write_text(notify.subject(picks))
    (WORK / "email_body.txt").write_text(notify.plain(picks))
    (WORK / "email_body.html").write_text(notify.html(picks))
    print(notify.subject(picks) + "\n\n" + notify.plain(picks))
    print("\n[prepare] wrote work/email_subject.txt, work/email_body.txt, work/email_body.html")
    return 0


def cmd_mark_sent(path: str) -> int:
    picks = load_picks(path)
    seen = state.load()
    state.mark_sent(seen, picks)
    print(f"[mark-sent] {len(picks)} picks saved to state/seen.json")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["feeds"]:
        sys.exit(cmd_feeds())
    if len(args) == 2 and args[0] == "prepare":
        sys.exit(cmd_prepare(args[1]))
    if len(args) == 2 and args[0] == "mark-sent":
        sys.exit(cmd_mark_sent(args[1]))
    print(__doc__)
    sys.exit(1)
