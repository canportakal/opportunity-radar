"""Formats the daily digest as an email (subject, plain text, HTML)."""
from datetime import date
from html import escape

ICONS = {"eligible": "✅", "check permit": "🟡", "needs work permit": "🟠", "visa sponsorship unclear": "🟠"}


def subject(picks: list[dict]) -> str:
    n = len(picks)
    return f"🎓 Opportunity Radar, {date.today():%d %b %Y}: {n} new posting{'s' if n != 1 else ''}"


def plain(picks: list[dict]) -> str:
    if not picks:
        return "No new matching postings today."
    lines = []
    for i, p in enumerate(picks, 1):
        lines += [
            f"{i}. {p['title']}",
            f"   {p['organization']} · {p['location']}",
            f"   Deadline: {p['deadline']}   {ICONS.get(p['eligibility'], '')} {p['eligibility']}",
            f"   {p['why']}",
            f"   {p['url']}",
            "",
        ]
    return "\n".join(lines).strip()


def html(picks: list[dict]) -> str:
    if not picks:
        return "<p>No new matching postings today.</p>"
    rows = []
    for i, p in enumerate(picks, 1):
        e = {k: escape(str(v)) for k, v in p.items()}
        rows.append(
            f'<div style="margin:0 0 18px 0">'
            f'<div style="font-size:16px;font-weight:bold"><a href="{e["url"]}">{i}. {e["title"]}</a></div>'
            f'<div style="color:#555">{e["organization"]} · {e["location"]}</div>'
            f'<div>⏰ Deadline: <b>{e["deadline"]}</b> &nbsp; {ICONS.get(p["eligibility"], "")} {e["eligibility"]}</div>'
            f'<div style="color:#333">💡 {e["why"]}</div>'
            f"</div>"
        )
    legend = ('<p style="color:#888;font-size:12px">✅ eligible · 🟡 check Austrian permit conditions · '
              "🟠 needs a work permit or visa sponsorship</p>")
    return '<div style="font-family:Arial,sans-serif">' + "".join(rows) + legend + "</div>"
