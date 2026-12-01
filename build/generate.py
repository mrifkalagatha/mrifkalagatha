"""Generates the profile SVGs (light + dark) into ../assets.

Run:  python build/generate.py
"""
import math
from pathlib import Path

from hero import ide_hero

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

THEMES = {
    "dark": dict(text="#e6edf3", muted="#7d8590", line="#30363d", soft="#21262d", accent="#ff6b4a", card="#ffffff05"),
    "light": dict(text="#1f2328", muted="#656d76", line="#d0d7de", soft="#eaeef2", accent="#e5532d", card="#00000003"),
}

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Inter','Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,'SF Mono','JetBrains Mono','Cascadia Code',Consolas,monospace"

BASE_CSS = f"""
.s {{ font-family: {SANS}; }}
.m {{ font-family: {MONO}; text-transform: uppercase; letter-spacing: 2px; }}
.pulse {{ animation: pulse 2s ease-in-out infinite; }}
@keyframes pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .25; }} }}
"""


def svg(w, h, label, css, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{label}"><style>{BASE_CSS}{css}</style>{body}</svg>\n'
    )


def write(name, theme, content):
    (OUT / f"{name}-{theme}.svg").write_text(content, encoding="utf-8")


# ---------------------------------------------------------------- hero
def hero(t):
    c = THEMES[t]
    bars = []
    n, x0, step = 148, 12, 8
    for i in range(n):
        v = abs(0.55 * math.sin(i * 0.21) + 0.3 * math.sin(i * 0.067 + 1.3) + 0.15 * math.sin(i * 0.53))
        h = 6 + 58 * v
        dur = 1.4 + (i % 7) * 0.22
        delay = -(i * 0.083) % dur
        bars.append(
            f'<rect class="bar" x="{x0 + i * step}" y="{388 - h / 2:.1f}" width="3" height="{h:.1f}" rx="1.5" '
            f'style="animation-duration:{dur:.2f}s;animation-delay:{delay:.2f}s"/>'
        )
    css = f"""
.bar {{ fill: {c['muted']}; opacity: .55; transform-box: fill-box; transform-origin: center; animation: eq ease-in-out infinite; }}
@keyframes eq {{ 0%,100% {{ transform: scaleY(1); }} 50% {{ transform: scaleY(.3); }} }}
.head {{ animation: head 14s linear infinite; }}
@keyframes head {{ from {{ transform: translateX(0); }} to {{ transform: translateX(1176px); }} }}
.rise {{ animation: rise 1s cubic-bezier(.2,.7,.2,1) both; }}
@keyframes rise {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
"""
    body = f"""
<g class="m" font-size="12" fill="{c['muted']}">
  <text x="10" y="52">Muhamad Rifkal Agata — Portfolio</text>
  <text x="1190" y="52" text-anchor="end"><tspan fill="{c['accent']}" class="pulse">●</tspan>  Now shipping  <tspan fill="{c['text']}">pandoria.web.id</tspan></text>
</g>
<line x1="10" y1="76" x2="1190" y2="76" stroke="{c['line']}"/>

<g class="s rise" fill="{c['text']}" font-weight="700" letter-spacing="-3">
  <text x="11" y="186" font-size="100">Muhamad Rifkal</text>
  <text x="11" y="290" font-size="100">Agata<tspan fill="{c['accent']}">.</tspan></text>
</g>

<g class="s rise" font-size="19" fill="{c['muted']}" style="animation-delay:.25s">
  <text x="700" y="236">Backend engineer building the engine behind</text>
  <text x="700" y="263"><tspan fill="{c['text']}" font-weight="600">Pandoria</tspan> and <tspan fill="{c['text']}" font-weight="600">KAZE</tspan> — one Go service for anime,</text>
  <text x="700" y="290">film, drama and novels.</text>
</g>

<line x1="10" y1="330" x2="1190" y2="330" stroke="{c['line']}"/>
<g>{''.join(bars)}</g>
<g class="head">
  <line x1="12" y1="346" x2="12" y2="430" stroke="{c['accent']}" stroke-width="1.5"/>
  <circle cx="12" cy="346" r="3.5" fill="{c['accent']}"/>
</g>
<line x1="10" y1="446" x2="1190" y2="446" stroke="{c['line']}"/>

<g class="m" font-size="12" fill="{c['muted']}">
  <text x="10" y="476">Backend · Systems · Product</text>
  <text x="1190" y="476" text-anchor="end">Go / PostgreSQL / Redis / Flutter</text>
</g>
"""
    return svg(1200, 500, "Muhamad Rifkal Agata — backend engineer building Pandoria and KAZE", css, body)


# ---------------------------------------------------------------- section header
def header(t, num, title):
    c = THEMES[t]
    body = f"""
<g class="m" font-size="13">
  <text x="10" y="44" fill="{c['accent']}">{num}</text>
  <text x="50" y="44" fill="{c['text']}">{title}</text>
</g>
<line x1="{58 + len(title) * 10}" y1="40" x2="1190" y2="40" stroke="{c['line']}"/>
"""
    return svg(1200, 72, title, "", body)


# ---------------------------------------------------------------- project cards
def mark(kind, c):
    cx, cy = 452, 142
    if kind == "grid":
        cells = []
        for k, (dx, dy) in enumerate([(-46, -46), (4, -46), (4, 4), (-46, 4)]):
            cells.append(
                f'<rect x="{cx + dx}" y="{cy + dy}" width="42" height="42" rx="6" fill="none" stroke="{c["line"]}"/>'
                f'<rect class="cell" x="{cx + dx}" y="{cy + dy}" width="42" height="42" rx="6" fill="{c["accent"]}" '
                f'style="animation-delay:{k}s"/>'
            )
        css = ".cell { opacity: 0; animation: cell 4s steps(1) infinite; } @keyframes cell { 0% { opacity: .9; } 25%,100% { opacity: 0; } }"
        return css, "".join(cells)
    if kind == "wind":
        paths = []
        for k, (y, w) in enumerate([(-30, 96), (0, 120), (30, 80)]):
            x = cx - w / 2
            d = f"M{x} {cy + y} C{x + w * .3} {cy + y - 14},{x + w * .6} {cy + y + 14},{x + w} {cy + y}"
            paths.append(
                f'<path d="{d}" fill="none" stroke="{c["line"]}" stroke-width="2.5" stroke-linecap="round"/>'
                f'<path class="wind" d="{d}" fill="none" stroke="{c["accent"] if k == 1 else c["text"]}" stroke-width="2.5" '
                f'stroke-linecap="round" pathLength="100" style="animation-delay:{-k * .7}s"/>'
            )
        css = ".wind { stroke-dasharray: 35 65; animation: wind 2.2s linear infinite; } @keyframes wind { from { stroke-dashoffset: 100; } to { stroke-dashoffset: 0; } }"
        return css, "".join(paths)
    if kind == "orbit":
        body = (
            f'<circle cx="{cx}" cy="{cy}" r="52" fill="none" stroke="{c["line"]}"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="52" ry="18" fill="none" stroke="{c["line"]}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="7" fill="{c["text"]}"/>'
            f'<circle r="4.5" fill="{c["accent"]}"><animateMotion dur="5s" repeatCount="indefinite" '
            f'path="M{cx - 52} {cy} A52 18 0 1 0 {cx + 52} {cy} A52 18 0 1 0 {cx - 52} {cy}"/></circle>'
        )
        return "", body
    if kind == "stack":
        rows = []
        for k, label in enumerate(["HTTP", "CACHE", "STORE"]):
            y = cy - 50 + k * 36
            hot = k == 1
            rows.append(
                f'<rect {"class=\"hot\" " if hot else ""}x="{cx - 62}" y="{y}" width="124" height="28" rx="6" '
                f'fill="{c["accent"] if hot else "none"}" fill-opacity="{.14 if hot else 0}" stroke="{c["accent"] if hot else c["line"]}"/>'
                f'<text class="m" x="{cx}" y="{y + 18.5}" font-size="10" text-anchor="middle" fill="{c["accent"] if hot else c["muted"]}">{label}</text>'
            )
        css = ".hot { animation: pulse 2.4s ease-in-out infinite; }"
        return css, "".join(rows)
    return "", ""


CARDS = [
    ("pandoria", "01 — Product", "Pandoria", ("Streaming home for anime, film,", "drama and novels. Mobile-first."), "Web · Go API · Redis", "Live", "grid"),
    ("kaze", "02 — App", "KAZE", ("The official client. Watch and", "read everything in one place."), "Flutter · Android · iOS · Web", "v1.0.6", "wind"),
    ("agathaverse", "03 — Showcase", "AgathaVerse", ("Architecture and story of the", "engine behind both products."), "Docs · Design · Diagrams", "Public", "orbit"),
    ("engine", "04 — Source", "Engine Core", ("Source-available Go core with", "tiered cache and contract tests."), "Go · PostgreSQL · Redis", "Source-available", "stack"),
]


def card(t, idx, name, lines, tags, status, kind):
    c = THEMES[t]
    mcss, mbody = mark(kind, c)
    live = status == "Live"
    status_txt = (f'<tspan class="pulse" fill="{c["accent"]}">●</tspan> ' if live else "") + status
    body = f"""
<rect x=".5" y=".5" width="579" height="279" rx="14" fill="{c['card']}" stroke="{c['line']}"/>
<g class="m" font-size="11" fill="{c['muted']}">
  <text x="32" y="44">{idx}</text>
  <text x="548" y="44" text-anchor="end">{status_txt}</text>
</g>
<text class="s" x="30" y="124" font-size="40" font-weight="700" letter-spacing="-1.5" fill="{c['text']}">{name}</text>
<g class="s" font-size="16" fill="{c['muted']}">
  <text x="32" y="164">{lines[0]}</text>
  <text x="32" y="188">{lines[1]}</text>
</g>
<line x1="32" y1="222" x2="548" y2="222" stroke="{c['soft']}"/>
<text class="m" x="32" y="250" font-size="11" fill="{c['muted']}">{tags}</text>
<text class="m" x="548" y="250" font-size="11" fill="{c['text']}" text-anchor="end">Open ↗</text>
{mbody}
"""
    return svg(580, 280, f"{name} — {lines[0]} {lines[1]}", mcss, body)


# ---------------------------------------------------------------- toolkit
TOOLKIT = [
    ("Backend", ["Go", "Gin · GORM", "REST · OpenAPI"]),
    ("Data", ["PostgreSQL", "Redis", "Tiered caching"]),
    ("Client", ["Flutter", "React", "PWA"]),
    ("Ops", ["Docker", "Linux", "Caddy"]),
    ("Automation", ["Python", "AI pipelines", "Workers"]),
]


def toolkit(t):
    c = THEMES[t]
    col = 1180 / len(TOOLKIT)
    parts = []
    for i, (label, items) in enumerate(TOOLKIT):
        x = 10 + i * col
        parts.append(f'<text class="m" x="{x}" y="34" font-size="11" fill="{c["muted"]}">{label}</text>')
        for j, it in enumerate(items):
            parts.append(
                f'<text class="s" x="{x}" y="{74 + j * 30}" font-size="19" fill="{c["text"]}" '
                f'font-weight="{600 if j == 0 else 400}">{it}</text>'
            )
        if i:
            parts.append(f'<line x1="{x - 20}" y1="20" x2="{x - 20}" y2="140" stroke="{c["soft"]}"/>')
    return svg(1200, 160, "Toolkit: " + "; ".join(f"{l}: {', '.join(i)}" for l, i in TOOLKIT), "", "".join(parts))


# ---------------------------------------------------------------- footer
def footer(t):
    c = THEMES[t]
    body = f"""
<line x1="10" y1="24" x2="1190" y2="24" stroke="{c['line']}"/>
<g class="m" font-size="11" fill="{c['muted']}">
  <text x="10" y="58">© 2026 Muhamad Rifkal Agata</text>
  <text x="600" y="58" text-anchor="middle">Designed &amp; engineered in-house</text>
  <text x="1190" y="58" text-anchor="end"><tspan fill="{c['accent']}">→</tspan> <tspan fill="{c['text']}">pandoria.web.id</tspan></text>
</g>
"""
    return svg(1200, 84, "footer", "", body)


for theme in THEMES:
    write("hero", theme, ide_hero())
    write("h-work", theme, header(theme, "01", "Selected work"))
    write("h-toolkit", theme, header(theme, "02", "Toolkit"))
    for slug, idx, name, lines, tags, status, kind in CARDS:
        write(f"card-{slug}", theme, card(theme, idx, name, lines, tags, status, kind))
    write("toolkit", theme, toolkit(theme))
    write("footer", theme, footer(theme))

print("generated", len(list(OUT.glob("*-*.svg"))), "files")
