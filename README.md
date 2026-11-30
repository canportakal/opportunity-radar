# Opportunity Radar

Every morning: 5 new internships / predocs / RA jobs that fit my profile, sent by email.
Runs as a Claude Code **scheduled task** on my Claude subscription (no API key needed).

## How it works

```
RSS feeds (main.py feeds) ─┐
                           ├─> Claude picks top 5 ─> main.py prepare ─> Gmail
Claude web search ─────────┘   (config/profile.md)    (main.py mark-sent → state/seen.json)
```

- `TASK.md`: the instructions the scheduled Claude session follows every morning.
- `config/profile.md`: who I am, priorities, eligibility rules. Edit this to change what I get.
- `config/sources.yaml`: RSS feeds and web-search topics.
- `radar/feeds.py`: reads RSS feeds (a feed is a site's machine-readable list of new posts).
- `radar/notify.py`: formats the email (subject, plain text, HTML).
- `radar/state.py`: remembers sent postings so they never repeat.

Each run starts from a fresh copy of this GitHub repo, so the "already sent" list is saved by
committing `state/seen.json` back to `main`.

## One-time setup

1. **Gmail connector** connected to Claude (claude.ai → Settings → Connectors); the task sends with it.
2. **GitHub**: private repo with this folder pushed to `main`; connect GitHub to Claude.
3. **Scheduled task** (claude.ai/code/routines, or `/schedule` in Claude Code):
   repository = this repo, schedule = daily around 07:07 Vienna time,
   prompt = `Follow the instructions in TASK.md.`
4. Press **Run now** once and check that the email arrives.

## Local commands

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python main.py feeds                      # RSS step -> work/candidates.json
.venv/bin/python main.py prepare work/picks.json    # build the email from picks
```
