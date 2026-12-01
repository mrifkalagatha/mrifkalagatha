"""IDE + observability hero. Same dark "screen" in both page themes."""
import math
from html import escape

W, H = 1200, 560
SPLIT = 770          # editor | side panel
TOP, BOTTOM = 46, 522  # editor body between title bar and status bar

C = dict(
    bg="#0b0e14", bar="#0f131a", line="#1c2330", text="#c9d1d9", muted="#6e7681",
    kw="#ff7b54", ty="#79c0ff", st="#a5e3a0", fn="#d2a8ff", cm="#5c6773", pu="#8b949e",
    accent="#ff7b54", ok="#3fb950",
)
MONO = "ui-monospace,'SF Mono','JetBrains Mono','Cascadia Code',Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Inter','Helvetica Neue',Arial,sans-serif"

CODE = [
    [("package ", "kw"), ("pandoria", "text")],
    [],
    [("// Muhamad Rifkal Agata — backend engineer.", "cm")],
    [("// Building the engine behind Pandoria & KAZE.", "cm")],
    [],
    [("type ", "kw"), ("Engineer ", "ty"), ("struct ", "kw"), ("{", "pu")],
    [("    Name   ", "text"), ("string", "ty")],
    [("    Stack  ", "text"), ("[]string", "ty")],
    [("    Ships  ", "text"), ("[]string", "ty")],
    [("}", "pu")],
    [],
    [("func ", "kw"), ("main", "fn"), ("() {", "pu")],
    [("    me := ", "text"), ("Engineer", "ty"), ("{", "pu")],
    [("        Name:  ", "text"), ('"Rifkal Agata"', "st"), (",", "pu")],
    [("        Stack: ", "text"), ("[]string", "ty"), ("{", "pu"), ('"Go"', "st"), (", ", "pu"),
     ('"Postgres"', "st"), (", ", "pu"), ('"Redis"', "st"), (", ", "pu"), ('"Flutter"', "st"), ("},", "pu")],
    [("        Ships: ", "text"), ("[]string", "ty"), ("{", "pu"), ('"Pandoria"', "st"), (", ", "pu"),
     ('"KAZE"', "st"), (", ", "pu"), ('"AgathaVerse"', "st"), ("},", "pu")],
    [("    }", "pu")],
    [("    engine.", "text"), ("Serve", "fn"), ("(me, cache.", "text"), ("Tiered", "fn"),
     ("(L1, L2))", "text"), ("  // one binary, four realms", "cm")],
    [("}", "pu")],
]

LOGS = [
    ("ok", "anime ", "catalog warmed", "L1"),
    ("ok", "film  ", "stream resolved", "L2"),
    ("ok", "novel ", "chapter cached", "db"),
    ("ok", "drama ", "subtitle id-ID ready", "✓"),
    ("ok", "auth  ", "session refreshed", ""),
    ("ok", "image ", "avif optimized", "-71%"),
    ("ok", "anime ", "episode index synced", "L2"),
    ("ok", "kaze  ", "push delivered", "fcm"),
]


def ide_hero():
    css = [f"""
.m {{ font-family: {MONO}; }} .s {{ font-family: {SANS}; }}
.kw {{ fill: {C['kw']}; }} .ty {{ fill: {C['ty']}; }} .st {{ fill: {C['st']}; }} .fn {{ fill: {C['fn']}; }}
.cm {{ fill: {C['cm']}; font-style: italic; }} .pu {{ fill: {C['pu']}; }} .text {{ fill: {C['text']}; }}
.blink {{ animation: blink 1s steps(1) infinite; }} @keyframes blink {{ 50% {{ opacity: 0; }} }}
.pulse {{ animation: pulse 2s ease-in-out infinite; }} @keyframes pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .3; }} }}
.draw {{ stroke-dasharray: 1000; animation: draw 6s ease-in-out infinite; }}
@keyframes draw {{ 0% {{ stroke-dashoffset: 1000; }} 60%,100% {{ stroke-dashoffset: 0; }} }}
.logs {{ animation: scroll 16s linear infinite; }}
@keyframes scroll {{ from {{ transform: translateY(0); }} to {{ transform: translateY(-{len(LOGS) * 22}px); }} }}
.glitch {{ animation: glitch 7s steps(1) infinite; }}
@keyframes glitch {{ 0%,94%,100% {{ transform: none; opacity: 1; }} 95% {{ transform: translate(2px,-1px); opacity: .8; }} 96% {{ transform: translate(-2px,1px); }} }}
"""]
    parts = []

    # frame + glow
    parts.append(f"""
<defs>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="14"/></clipPath>
  <clipPath id="editor"><rect x="0" y="{TOP}" width="{SPLIT}" height="{BOTTOM - TOP}"/></clipPath>
  <clipPath id="logclip"><rect x="{SPLIT + 28}" y="432" width="{W - SPLIT - 56}" height="74"/></clipPath>
  <radialGradient id="glow" cx="85%" cy="10%" r="55%">
    <stop offset="0" stop-color="{C['accent']}" stop-opacity=".14"/><stop offset="1" stop-color="{C['accent']}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="area" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{C['accent']}" stop-opacity=".35"/><stop offset="1" stop-color="{C['accent']}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{C['bg']}"/><stop offset=".25" stop-color="{C['bg']}" stop-opacity="0"/>
    <stop offset=".75" stop-color="{C['bg']}" stop-opacity="0"/><stop offset="1" stop-color="{C['bg']}"/>
  </linearGradient>
  <pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#ffffff" fill-opacity=".04"/></pattern>
</defs>
<g clip-path="url(#frame)">
<rect width="{W}" height="{H}" fill="{C['bg']}"/>
<rect x="{SPLIT}" y="{TOP}" width="{W - SPLIT}" height="{BOTTOM - TOP}" fill="url(#dots)"/>
""")

    # title bar + tabs
    parts.append(f"""
<rect width="{W}" height="{TOP}" fill="{C['bar']}"/>
<line x1="0" y1="{TOP}" x2="{W}" y2="{TOP}" stroke="{C['line']}"/>
<circle cx="22" cy="23" r="6" fill="#ff5f57"/><circle cx="42" cy="23" r="6" fill="#febc2e"/><circle cx="62" cy="23" r="6" fill="#28c840"/>
<rect x="92" y="8" width="118" height="38" rx="8" fill="{C['bg']}"/><rect x="92" y="{TOP - 1}" width="118" height="2" fill="{C['bg']}"/>
<rect x="104" y="8" width="94" height="2" rx="1" fill="{C['accent']}"/>
<g class="m" font-size="12.5">
  <text x="151" y="31" text-anchor="middle" fill="{C['text']}">engine.go</text>
  <text x="248" y="31" text-anchor="middle" fill="{C['muted']}">cache.go</text>
  <text x="338" y="31" text-anchor="middle" fill="{C['muted']}">realms.go</text>
  <text x="{W - 22}" y="29" text-anchor="end" fill="{C['muted']}">rifkal@verse — ~/pandoria</text>
</g>
<line x1="{SPLIT}" y1="{TOP}" x2="{SPLIT}" y2="{BOTTOM}" stroke="{C['line']}"/>
""")

    # editor: code + typing masks
    y0, lh = 84, 23
    code, masks = [], []
    t = 0.5
    for i, toks in enumerate(CODE):
        y = y0 + i * lh
        code.append(f'<text x="46" y="{y}" text-anchor="end" fill="{C["muted"]}" fill-opacity=".6">{i + 1}</text>')
        if toks:
            spans = "".join(f'<tspan class="{cls}">{escape(txt)}</tspan>' for txt, cls in toks)
            code.append(f'<text x="66" y="{y}" xml:space="preserve">{spans}</text>')
            n = sum(len(txt) for txt, _ in toks)
            w = n * 8.6 + 12
            dur = max(0.18, n * 0.022)
            css.append(f".t{i} {{ transform: translateX({w:.0f}px); animation: t{i} {dur:.2f}s steps({max(n, 2)}) {t:.2f}s both; }}"
                       f" @keyframes t{i} {{ from {{ transform: translateX(0); }} to {{ transform: translateX({w:.0f}px); }} }}")
            masks.append(f'<rect class="t{i}" x="64" y="{y - 16}" width="{w:.0f}" height="{lh}" fill="{C["bg"]}"/>')
            t += dur + 0.06
        else:
            t += 0.08
    last_y = y0 + (len(CODE) - 1) * lh
    css.append(f".cur {{ animation: blink 1s steps(1) infinite, show .01s {t:.2f}s both; }}"
               f" @keyframes show {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}")
    parts.append(f'<g clip-path="url(#editor)"><g class="m" font-size="14">{"".join(code)}</g>{"".join(masks)}'
                 f'<rect x="{66 + 8.6 + 2}" y="{last_y - 14}" width="8" height="17" fill="{C["accent"]}" class="cur"/>'
                 f'<rect x="0" y="{y0 + 17 * lh - 17}" width="{SPLIT}" height="{lh}" fill="#ffffff" fill-opacity=".03"/></g>'
                 f'<rect width="{W}" height="{H}" fill="url(#glow)"/>')

    # side panel
    px, pr = SPLIT + 28, W - 28
    stats = [("04", "realms"), ("02", "products"), ("Go", "core")]
    colw = (pr - px) / 3
    stat_svg = "".join(
        f'<text x="{px + k * colw}" y="268" class="m" font-size="28" font-weight="700" fill="{C["text"]}">{v}</text>'
        f'<text x="{px + k * colw}" y="288" class="m" font-size="10.5" fill="{C["muted"]}" letter-spacing="2">{l.upper()}</text>'
        for k, (v, l) in enumerate(stats)
    )
    # signal sparkline
    sx0, sx1, sy0, sy1 = px, pr, 330, 392
    pts = []
    for k in range(41):
        x = sx0 + (sx1 - sx0) * k / 40
        v = 0.5 + 0.28 * math.sin(k * 0.45) + 0.14 * math.sin(k * 1.3 + 1) + 0.06 * math.sin(k * 2.7)
        pts.append((x, sy1 - (sy1 - sy0) * v))
    line = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    area = line + f" L{sx1} {sy1} L{sx0} {sy1} Z"
    # logs (duplicated for a seamless loop)
    log_rows = []
    for k, (lvl, mod, msg, tag) in enumerate(LOGS * 2):
        y = 450 + k * 22
        log_rows.append(
            f'<text x="{px}" y="{y}" xml:space="preserve"><tspan fill="{C["muted"]}">12:04:{k % 60:02d} </tspan>'
            f'<tspan fill="{C["ok"]}">{lvl} </tspan><tspan fill="{C["ty"]}">{mod}</tspan>'
            f'<tspan fill="{C["text"]}"> {escape(msg)}</tspan></text>'
            f'<text x="{pr}" y="{y}" text-anchor="end" fill="{C["muted"]}">{escape(tag)}</text>'
        )
    parts.append(f"""
<g class="m" font-size="11" fill="{C['muted']}" letter-spacing="1.5">
  <text x="{px}" y="86">// WHOAMI</text>
  <text x="{pr}" y="86" text-anchor="end"><tspan fill="{C['ok']}" class="pulse">●</tspan> ONLINE</text>
</g>
<g class="glitch">
  <text x="{px}" y="130" class="s" font-size="31" font-weight="700" letter-spacing="-.8" fill="#f0f6fc">Muhamad Rifkal Agata</text>
</g>
<text x="{px}" y="160" class="m" font-size="13.5" fill="{C['accent']}">backend engineer<tspan fill="{C['muted']}"> · </tspan>systems builder</text>
<text x="{px}" y="190" class="m" font-size="12" fill="{C['muted']}">shipping <tspan fill="{C['text']}">Pandoria</tspan> &amp; <tspan fill="{C['text']}">KAZE</tspan> from one Go engine</text>
<line x1="{px}" y1="218" x2="{pr}" y2="218" stroke="{C['line']}"/>
{stat_svg}
<line x1="{px}" y1="308" x2="{pr}" y2="308" stroke="{C['line']}"/>
<text x="{px}" y="326" class="m" font-size="11" fill="{C['muted']}" letter-spacing="1.5">// SIGNAL</text>
<path d="{area}" fill="url(#area)"/>
<path class="draw" d="{line}" fill="none" stroke="{C['accent']}" stroke-width="2" stroke-linejoin="round"/>
<circle r="4" fill="{C['accent']}"><animateMotion dur="6s" repeatCount="indefinite" path="{line}"/></circle>
<line x1="{px}" y1="410" x2="{pr}" y2="410" stroke="{C['line']}"/>
<text x="{px}" y="428" class="m" font-size="11" fill="{C['muted']}" letter-spacing="1.5">// TAIL -F ENGINE.LOG</text>
<g clip-path="url(#logclip)"><g class="logs m" font-size="11.5">{''.join(log_rows)}</g>
<rect x="{px}" y="432" width="{pr - px}" height="74" fill="url(#fade)"/></g>
""")

    # status bar
    parts.append(f"""
<rect x="0" y="{BOTTOM}" width="{W}" height="{H - BOTTOM}" fill="{C['bar']}"/>
<line x1="0" y1="{BOTTOM}" x2="{W}" y2="{BOTTOM}" stroke="{C['line']}"/>
<rect x="0" y="{BOTTOM}" width="92" height="{H - BOTTOM}" fill="{C['accent']}"/>
<g class="m" font-size="11.5">
  <text x="46" y="{BOTTOM + 24}" text-anchor="middle" fill="{C['bg']}" font-weight="700" letter-spacing="1.5">NORMAL</text>
  <text x="110" y="{BOTTOM + 24}" fill="{C['text']}">⎇ main</text>
  <text x="182" y="{BOTTOM + 24}" fill="{C['muted']}">engine.go · Ln 19, Col 2</text>
  <text x="{W - 20}" y="{BOTTOM + 24}" text-anchor="end" fill="{C['muted']}">Go · UTF-8 · LF   <tspan fill="{C['ok']}" class="pulse">●</tspan> <tspan fill="{C['text']}">pandoria.web.id</tspan></text>
</g>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{C['line']}"/>
""")

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="Muhamad Rifkal Agata — backend engineer building Pandoria and KAZE">'
        f'<style>{"".join(css)}</style>{"".join(parts)}</svg>\n'
    )
