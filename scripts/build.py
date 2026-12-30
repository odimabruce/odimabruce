#!/usr/bin/env python3
"""Draws every picture used in README.md. Edit the details below, then run:

    python3 scripts/build.py
"""
import base64
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
ICONS = OUT.parent / "icons"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
RED = "#d5163f"

THEMES = {
    "dark": dict(card="#141a23", panel="#0d1117", line="#2b3341", ink="#f0f3f8", muted="#a5afbf", accent="#ff5c7c", ok="#56d364", wait="#e3b341"),
    "light": dict(card="#f7f8fa", panel="#ffffff", line="#d5dae1", ink="#14181f", muted="#535c6a", accent="#b80f35", ok="#116329", wait="#7d4e00"),
}

# what the typing line says, one after the other
TYPING = ["I build websites people can actually use.", "I untangle API integrations for developers.", "Next chapter: back end. In progress."]

# file name, title, status, one line, tools
PROJECTS = [
    ("portfolio", "My portfolio", "Live", "Who I am and what I build", "React · Vite"),
    ("yarn-and-loom", "Yarn & Loom", "Live", "A shop for handmade pieces", "Next.js · TypeScript"),
    ("notes", "Notes and docs", "Live", "Search, code tabs, zoom", "Next.js · Markdoc"),
    ("kanban", "Kanban board", "In progress", "Drag, drop, done", "Next.js · React"),
]

# group: (icon file in icons/, name). Logos come from Devicon, see icons/LICENSE.
# Groups on the same row sit side by side.
STACK = [
    [("Front end", [("javascript", "JavaScript"), ("typescript", "TypeScript"), ("html5", "HTML"), ("css3", "CSS"), ("react", "React"), ("nextjs", "Next.js"), ("angular", "Angular"), ("tailwindcss", "Tailwind")])],
    [("Data and content", [("postgresql", "PostgreSQL"), ("mysql", "MySQL"), ("wordpress", "WordPress")]),
     ("Tools", [("git", "Git"), ("github", "GitHub"), ("oauth", "OAuth 2.0")])],
    [("In progress", [("nodejs", "Node.js"), ("express", "Express")]),
     ("Familiar", [("docker", "Docker"), ("kubernetes", "Kubernetes")])],
]

STEPS = [("Ask", "What are you really", "trying to do?"), ("Sketch", "Show something", "small, early."), ("Build", "Keep it clear,", "fast and usable."), ("Write down", "So nobody has", "to guess later.")]

CALM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}.later{opacity:1!important}}"


def svg(width, height, label, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}">'
            f"<title>{escape(label)}</title><style>text{{font-family:{FONT}}}.mono{{font-family:{MONO}}}{style}{CALM}</style>{body}</svg>\n")


def box(x, y, w, h, fill, stroke="none", r=10, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" {extra}/>'


def text(x, y, words, size, fill, weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{escape(words)}</text>'


def mark(x, y, r):
    """My initial in a ring."""
    return (f'<g transform="translate({x} {y}) scale({r / 50})"><circle r="50" fill="none" stroke="{RED}" stroke-width="5"/>'
            f'<rect x="-19" y="-29" width="9" height="58" fill="{RED}"/>'
            f'<path d="M-4-29H6a15 15 0 0 1 4 29 15 15 0 0 1-4 29H-4Z" fill="{RED}"/></g>')


def hero(t, phone):
    slot, n = 4, len(TYPING)
    total, step = slot * n, 100 / n
    style = (f".line{{opacity:0;animation:show {total}s infinite}}.later{{opacity:1}}@keyframes show{{0%{{opacity:0;transform:translateY(8px)}}3%,{step - 3:.1f}%{{opacity:1;transform:none}}{step:.1f}%,100%{{opacity:0}}}}"
             ".ring{animation:turn 14s linear infinite;transform-origin:675px 110px}@keyframes turn{to{transform:rotate(360deg)}}")
    x, y, size = (24, 206, 14) if phone else (40, 207, 21)
    lines = "".join(f'<text class="line mono{" later" if i == 0 else ""}" style="animation-delay:{i * slot}s" x="{x}" y="{y}" font-size="{size}" fill="{t["accent"]}">&gt; {escape(s)}</text>' for i, s in enumerate(TYPING))
    label = "Bruce Odima, website developer in Nairobi, Kenya. " + " ".join(TYPING)
    if phone:
        body = (box(1, 1, 418, 228, t["card"], t["line"], 18) + mark(58, 56, 34)
                + text(24, 134, "Bruce Odima", 42, t["ink"], 800) + text(24, 166, "Website developer in Nairobi, Kenya", 19, t["muted"]) + lines)
        return svg(420, 230, label, body, style)
    body = (box(1, 1, 798, 248, t["card"], t["line"], 22)
            + text(40, 78, "Bruce Odima", 50, t["ink"], 800) + text(40, 118, "Website developer in Nairobi, Kenya", 25, t["muted"])
            + f'<path d="M40 150H560" stroke="{t["line"]}" stroke-width="2"/>{lines}'
            + f'<circle class="ring" cx="675" cy="110" r="82" fill="none" stroke="{t["line"]}" stroke-width="2" stroke-dasharray="4 12"/>' + mark(675, 110, 62))
    return svg(800, 250, label, body, style)


def sketch(t, slug):
    """A tiny drawing of each project, 352 wide and 130 tall."""
    a, line, muted = t["accent"], t["line"], t["muted"]
    out = box(0, 0, 352, 130, t["panel"], line, 12) + "".join(f'<circle cx="{16 + i * 13}" cy="14" r="4" fill="{line}"/>' for i in range(3))
    if slug == "portfolio":
        out += mark(62, 76, 30) + box(112, 50, 190, 14, t["ink"], r=4) + box(112, 74, 150, 9, line, r=4) + box(112, 92, 76, 20, a, r=10, extra='class="pulse"') + box(196, 92, 76, 20, "none", line, 10)
    elif slug == "yarn-and-loom":
        for i, colour in enumerate([a, t["wait"], t["ok"]]):
            x = 22 + i * 108
            out += box(x, 32, 92, 62, "none", line, 8) + "".join(f'<ellipse cx="{x + 46}" cy="63" rx="22" ry="9" fill="none" stroke="{colour}" stroke-width="2" transform="rotate({k * 36} {x + 46} 63)"/>' for k in range(5))
            out += box(x, 102, 60, 8, muted, r=4) + box(x, 116, 34, 7, line, r=3)
    elif slug == "notes":
        out += "".join(box(18, 34 + i * 17, 58 if i % 3 else 70, 8, a if i == 1 else line, r=4) for i in range(5)) + f'<path d="M94 28V122" stroke="{line}"/>'
        out += box(110, 34, 130, 12, t["ink"], r=4) + box(110, 54, 220, 7, line, r=3) + box(110, 70, 220, 50, t["card"], line, 8)
        out += box(122, 82, 90, 7, a, r=3) + box(122, 96, 150, 7, muted, r=3) + box(122, 108, 60, 5, t["ok"], r=2) + box(186, 106, 3, 10, t["ink"], r=1, extra='class="blink"')
    else:
        for i in range(3):
            x = 18 + i * 108
            out += box(x, 30, 100, 90, t["card"], line, 8) + box(x + 10, 40, 40, 6, muted, r=3)
        out += box(28, 54, 80, 24, "none", line, 6) + box(28, 84, 80, 24, "none", line, 6) + box(244, 54, 80, 24, "none", t["ok"], 6) + box(136, 84, 80, 24, "none", line, 6)
        out += box(136, 54, 80, 24, a, r=6, extra='class="move"')
    return out


def project(t, slug, title, status, about, tools, phone):
    colour = t["ok"] if status == "Live" else t["wait"]
    style = (".pulse{animation:pulse 2.4s ease-in-out infinite}@keyframes pulse{50%{opacity:.45}}.blink{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}"
             ".move{animation:move 5s ease-in-out infinite}@keyframes move{0%,20%{transform:translate(0,0)}50%,70%{transform:translate(108px,30px)}95%,100%{transform:translate(0,0)}}"
             ".dot{animation:pulse 2s infinite}")
    body = box(1, 1, 398, 298 if not phone else 278, t["card"], t["line"], 20) + f'<g transform="translate(24 22)">{sketch(t, slug)}</g>'
    dot = f'<circle class="dot" cx="{31}" cy="{{y}}" r="7" fill="{colour}"/>'
    if phone:  # shown at about half size, so only big words
        body += text(24, 202, title, 36, t["ink"], 800) + dot.format(y=238) + text(46, 248, status, 29, colour, 600) + text(344, 250, "→", 38, t["accent"])
        return svg(416, 296, f"{title}, {status}", f'<g transform="translate(8 8)">{body}</g>', style)
    body += (text(24, 192, title, 28, t["ink"], 800) + text(24, 222, about, 19, t["muted"]) + dot.format(y=264)
             + text(46, 270, status, 18, colour, 600) + f'<text class="mono" x="{360 - 30}" y="269" text-anchor="end" font-size="15" fill="{t["muted"]}">{escape(tools)}</text>'
             + text(350, 272, "→", 30, t["accent"]))
    return svg(416, 316, f"{title} ({status}): {about}. {tools}", f'<g transform="translate(8 8)">{body}</g>', style)


def icon(name, x, y, size):
    data = base64.b64encode((ICONS / f"{name}.svg").read_bytes()).decode()
    return f'<image x="{x}" y="{y}" width="{size}" height="{size}" href="data:image/svg+xml;base64,{data}"/>'


def stack(t, phone):
    width, pad, w, h, gap = (420, 24, 84, 100, 12) if phone else (800, 32, 82, 100, 11)
    y, body, i = pad, "", 0
    for row in STACK:
        groups = [[g] for g in row] if phone else [row]
        for line in groups:
            x, tallest = pad, 0
            for title, tools in line:
                columns = 4 if phone else len(tools)
                body += text(x, y + 16, title, 17, t["ink"], 700)
                for k, (file, name) in enumerate(tools):
                    tx, ty = x + (k % columns) * (w + gap), y + 32 + (k // columns) * (h + gap)
                    # white tiles in both themes, so every logo keeps its own colours
                    body += (f'<g class="tile" style="animation-delay:{i * 0.12:.2f}s">' + box(tx, ty, w, h, "#ffffff", "#d5dae1", 14)
                             + icon(file, tx + (w - 44) / 2, ty + 16, 44) + text(tx + w / 2, ty + 83, name, 13, "#14181f", 600, 'text-anchor="middle"') + "</g>")
                    i += 1
                lines = (len(tools) + columns - 1) // columns
                tallest = max(tallest, 32 + lines * (h + gap) - gap)
                x += columns * (w + gap) - gap + 70
            y += tallest + 34
    total = y - 34 + pad
    body = box(1, 1, width - 2, total - 2, t["card"], t["line"], 20) + body
    label = "Technologies. " + " ".join(f"{g}: {', '.join(n for _, n in tools)}." for row in STACK for g, tools in row)
    style = ".tile{animation:wave 8s ease-in-out infinite}@keyframes wave{0%,10%,100%{transform:translateY(0)}5%{transform:translateY(-5px)}}"
    return svg(width, total, label, body, style)


def debug(t, phone):
    """A made-up example of the kind of problem I help with."""
    width, size = (420, 13) if phone else (800, 17)
    rows = [
        ("POST /oauth/token", t["ink"]),
        ("← 401  invalid_client", t["wait"]),
        ("check: secret belongs to sandbox, URL is live", t["muted"]),
        ("fix: use the key and URL from the same place", t["muted"]),
        ("← 200  access_token received ✓", t["ok"]),
    ]
    body = box(1, 1, width - 2, 238, t["card"], t["line"], 20) + "".join(f'<circle cx="{24 + i * 18}" cy="26" r="5" fill="{c}"/>' for i, c in enumerate([t["accent"], t["wait"], t["ok"]]))
    body += text(90, 31, "Stuck on an integration? An example", size, t["muted"], 700) + f'<path d="M1 46H{width - 1}" stroke="{t["line"]}"/>'
    body += box(12, 61, width - 24, 32, t["accent"], r=8, extra='class="step" opacity="0.12"')
    for i, (words, colour) in enumerate(rows):
        body += f'<text class="mono" x="24" y="{82 + i * 34}" font-size="{size}" fill="{colour}">{escape(words)}</text>'
    style = ".step{animation:step 10s steps(1) infinite}@keyframes step{0%{transform:translateY(0)}20%{transform:translateY(34px)}40%{transform:translateY(68px)}60%{transform:translateY(102px)}80%{transform:translateY(136px)}}"
    return svg(width, 240, "Example of debugging an OAuth error: " + ". ".join(w for w, _ in rows), body, style)


def process(t, phone):
    cols, w, h = (2, 185, 122) if phone else (4, 185, 140)
    width = 420 if phone else 800
    rows = len(STEPS) // cols
    total = rows * h + (rows - 1) * 14 + 2
    body = ""
    for i, (name, one, two) in enumerate(STEPS):
        x, y = 1 + (i % cols) * (w + (48 if phone else 19)), 1 + (i // cols) * (h + 14)
        if phone:
            x = 1 + (i % 2) * 213
            w = 205
        body += box(x, y, w, h, t["card"], t["line"], 16) + box(x, y, w, h, "none", t["accent"], 16, f'class="glow" style="animation-delay:{i * 1.5}s" stroke-width="2"')
        body += text(x + 18, y + 34, f"0{i + 1}", 15, t["accent"], 700, 'class="mono"') + text(x + 18, y + 66, name, 22, t["ink"], 800)
        body += text(x + 18, y + 94, one, 15, t["muted"]) + text(x + 18, y + 114, two, 15, t["muted"])
    style = ".glow{opacity:0;animation:glow 6s infinite}@keyframes glow{0%,30%,100%{opacity:0}8%,20%{opacity:1}}"
    return svg(width, total, "How I work: " + " ".join(f"{n}: {a} {b}" for n, a, b in STEPS), body, style)


def hours(t, phone):
    """24 hours in East Africa Time; I am around from 14:00 to 06:00."""
    left, step, cell = (24, 15.6, 12) if phone else (40, 30, 26)
    cells = "".join(box(f"{left + h * step:.1f}", 78, cell, 40, t["accent"] if h >= 14 or h < 6 else t["line"], r=3 if phone else 5) for h in range(24))
    cells += "".join(text(f"{left + h * step:.1f}", 146, f"{h:02d}", 15 if phone else 19, t["muted"]) for h in range(0, 24, 4))
    label = "Available 2 PM to 6 AM East Africa Time, which is 6 AM to 10 PM US Eastern Standard Time"
    width = 420 if phone else 800
    body = box(1, 1, width - 2, 218 if phone else 208, t["card"], t["line"], 18) + text(left, 48, "When to reach me", 24 if phone else 27, t["ink"], 700) + cells
    if phone:
        body += text(24, 176, "2 PM to 6 AM in Nairobi (EAT)", 17, t["ink"]) + text(24, 200, "= 6 AM to 10 PM EST", 17, t["ink"])
    else:
        body += text(40, 185, "2:00 PM to 6:00 AM in Nairobi (EAT) = 6:00 AM to 10:00 PM EST", 22, t["ink"])
    return svg(width, 220 if phone else 210, label, body)


OUT.mkdir(exist_ok=True)
for theme_name, theme in THEMES.items():
    for phone in (False, True):
        tail = f"{'-phone' if phone else ''}-{theme_name}.svg"
        for name, draw in (("hero", hero), ("stack", stack), ("debug", debug), ("process", process), ("hours", hours)):
            (OUT / f"{name}{tail}").write_text(draw(theme, phone), encoding="utf-8")
        for slug, *details in PROJECTS:
            (OUT / f"{slug}{tail}").write_text(project(theme, slug, *details, phone), encoding="utf-8")
print(f"Wrote {len(list(OUT.glob('*.svg')))} pictures to {OUT.name}/")
