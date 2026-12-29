#!/usr/bin/env python3
"""Draws the pictures used in README.md. Edit the details below, then run:

    python3 scripts/build.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
RED = "#d5163f"

THEMES = {
    "dark": dict(bg="#0d1117", card="#141a23", line="#2b3341", ink="#f0f3f8", muted="#a5afbf", accent="#ff5c7c", ok="#56d364", wait="#e3b341"),
    "light": dict(bg="#ffffff", card="#f7f8fa", line="#d5dae1", ink="#14181f", muted="#535c6a", accent="#b80f35", ok="#116329", wait="#7d4e00"),
}

# what the typing line says, one after the other
LINES = ["I build websites people can actually use.", "I untangle API integrations for developers.", "Next chapter: back end. In progress."]

PROJECTS = [
    # file name, title, status, two short lines, tools
    ("portfolio", "My portfolio", "Live", "Who I am, what I have built", "and how to reach me.", "React · Vite"),
    ("yarn-and-loom", "Yarn & Loom", "Live", "A shop for handmade woven", "and knitted pieces.", "Next.js · TypeScript"),
    ("notes", "Notes and docs site", "Live", "Search, code tabs, zoom and", "my own Markdown blocks.", "Next.js · Markdoc"),
    ("kanban", "Kanban board", "In progress", "Columns, cards, drag, drop,", "done. There is a demo.", "Next.js · React"),
]


def svg(width, height, label, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}">'
            f"<title>{escape(label)}</title><style>text{{font-family:{FONT}}}.mono{{font-family:{MONO}}}{style}</style>{body}</svg>\n")


def mark(x, y, r, colour):
    """My initial in a ring."""
    s = r / 50
    return (f'<g transform="translate({x} {y}) scale({s})"><circle r="50" fill="none" stroke="{colour}" stroke-width="5"/>'
            f'<rect x="-19" y="-29" width="9" height="58" fill="{colour}"/>'
            f'<path d="M-4-29H6a15 15 0 0 1 4 29 15 15 0 0 1-4 29H-4Z" fill="{colour}"/></g>')


def hero(t, narrow=False):
    """narrow=True is the phone version, so the words stay readable."""
    n, slot = len(LINES), 4
    total = n * slot
    step = 100 / n
    style = (f".line{{opacity:0;animation:show {total}s infinite}}@keyframes show{{0%{{opacity:0;transform:translateY(8px)}}3%,{step - 3:.1f}%{{opacity:1;transform:none}}{step:.1f}%,100%{{opacity:0}}}}"
             ".ring{animation:turn 14s linear infinite;transform-origin:675px 110px}@keyframes turn{to{transform:rotate(360deg)}}"
             "@media (prefers-reduced-motion:reduce){.line,.ring{animation:none}.first{opacity:1}}")
    x, y, size = (24, 206, 14) if narrow else (40, 207, 21)
    lines = "".join(f'<text class="line mono{" first" if i == 0 else ""}" style="animation-delay:{i * slot}s" x="{x}" y="{y}" font-size="{size}" fill="{t["accent"]}">&gt; {escape(s)}</text>' for i, s in enumerate(LINES))
    label = "Bruce Odima, website developer in Nairobi, Kenya. " + " ".join(LINES)
    if narrow:
        body = (f'<rect x="1" y="1" width="418" height="228" rx="18" fill="{t["card"]}" stroke="{t["line"]}"/>{mark(58, 58, 34, RED)}'
                f'<text x="24" y="134" font-size="42" font-weight="800" fill="{t["ink"]}">Bruce Odima</text>'
                f'<text x="24" y="166" font-size="19" fill="{t["muted"]}">Website developer in Nairobi, Kenya</text>{lines}')
        return svg(420, 230, label, body, style)
    body = (f'<rect x="1" y="1" width="798" height="248" rx="22" fill="{t["card"]}" stroke="{t["line"]}"/>'
            f'<text x="40" y="78" font-size="50" font-weight="800" fill="{t["ink"]}">Bruce Odima</text>'
            f'<text x="40" y="118" font-size="25" fill="{t["muted"]}">Website developer in Nairobi, Kenya</text>'
            f'<path d="M40 150H560" stroke="{t["line"]}" stroke-width="2"/>{lines}'
            f'<circle class="ring" cx="675" cy="110" r="82" fill="none" stroke="{t["line"]}" stroke-width="2" stroke-dasharray="4 12"/>{mark(675, 110, 62, RED)}')
    return svg(800, 250, label, body, style)


def hours(t, narrow=False):
    """24 hours in East Africa Time; I am around from 14:00 to 06:00."""
    left, step, cell = (24, 15.6, 12) if narrow else (40, 30, 26)
    cells = []
    for h in range(24):
        on = h >= 14 or h < 6
        cells.append(f'<rect x="{left + h * step:.1f}" y="78" width="{cell}" height="40" rx="{3 if narrow else 5}" fill="{t["accent"] if on else t["line"]}"/>')
    ticks = "".join(f'<text x="{left + h * step:.1f}" y="146" font-size="{15 if narrow else 19}" fill="{t["muted"]}">{h:02d}</text>' for h in range(0, 24, 4))
    label = "Available 2 PM to 6 AM East Africa Time, which is 6 AM to 10 PM US Eastern Standard Time"
    if narrow:
        body = (f'<rect x="1" y="1" width="418" height="218" rx="18" fill="{t["card"]}" stroke="{t["line"]}"/>'
                f'<text x="24" y="48" font-size="24" font-weight="700" fill="{t["ink"]}">When to reach me</text>{"".join(cells)}{ticks}'
                f'<text x="24" y="176" font-size="17" fill="{t["ink"]}">2 PM to 6 AM in Nairobi (EAT)</text>'
                f'<text x="24" y="200" font-size="17" fill="{t["ink"]}">= 6 AM to 10 PM EST</text>')
        return svg(420, 220, label, body)
    body = (f'<rect x="1" y="1" width="798" height="208" rx="18" fill="{t["card"]}" stroke="{t["line"]}"/>'
            f'<text x="40" y="48" font-size="27" font-weight="700" fill="{t["ink"]}">When to reach me</text>{"".join(cells)}{ticks}'
            f'<text x="40" y="185" font-size="22" fill="{t["ink"]}">2:00 PM to 6:00 AM in Nairobi (EAT) = 6:00 AM to 10:00 PM EST</text>')
    return svg(800, 210, label, body)


def project(t, title, status, one, two, tools):
    colour = t["ok"] if status == "Live" else t["wait"]
    pill = len(status) * 10 + 36
    body = (f'<rect x="1" y="1" width="398" height="208" rx="18" fill="{t["card"]}" stroke="{t["line"]}"/>'
            f'<rect x="24" y="24" width="{pill}" height="30" rx="15" fill="none" stroke="{colour}"/><circle cx="40" cy="39" r="5" fill="{colour}"/>'
            f'<text x="52" y="45" font-size="17" font-weight="600" fill="{colour}">{status}</text>'
            f'<text x="24" y="92" font-size="27" font-weight="700" fill="{t["ink"]}">{escape(title)}</text>'
            f'<text x="24" y="122" font-size="18" fill="{t["muted"]}">{escape(one)}</text><text x="24" y="146" font-size="18" fill="{t["muted"]}">{escape(two)}</text>'
            f'<text class="mono" x="24" y="184" font-size="16" fill="{t["accent"]}">{escape(tools)}</text>'
            f'<text x="350" y="186" font-size="26" fill="{t["accent"]}">→</text>')
    return svg(400, 210, f"{title} ({status}): {one} {two}", body)


OUT.mkdir(exist_ok=True)
for name, theme in THEMES.items():
    (OUT / f"hero-{name}.svg").write_text(hero(theme), encoding="utf-8")
    (OUT / f"hours-{name}.svg").write_text(hours(theme), encoding="utf-8")
    (OUT / f"hero-phone-{name}.svg").write_text(hero(theme, narrow=True), encoding="utf-8")
    (OUT / f"hours-phone-{name}.svg").write_text(hours(theme, narrow=True), encoding="utf-8")
    for slug, *details in PROJECTS:
        (OUT / f"{slug}-{name}.svg").write_text(project(theme, *details), encoding="utf-8")
print(f"Wrote {len(list(OUT.glob('*.svg')))} pictures to {OUT.name}/")
