"""Builds the animated SVG artwork used by the GitHub profile README.

Run from the repository root:

    python scripts/build_profile_assets.py

Standard library only. Every SVG is self-contained: no scripts, no external fonts,
no remote images. Animation uses CSS keyframes and SMIL, which GitHub renders
inside <img>. Each file also honors prefers-reduced-motion.
"""

import base64
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "profile"
SRC = ROOT / "assets" / "source"

BG = "#070b14"
PANEL = "#0d1322"
LINE = "#1c2740"
TEXT = "#e8eefc"
MUTED = "#8b9bbd"
CYAN = "#38bdf8"
VIOLET = "#a78bfa"
AMBER = "#fbbf24"
GREEN = "#34d399"
PINK = "#f472b6"

SANS = "-apple-system, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"


def t(s: str) -> str:
    return escape(s)


def base_style(extra: str = "") -> str:
    return f"""<style>
  .sans {{ font-family: {SANS}; }}
  .mono {{ font-family: {MONO}; }}
  @keyframes drift1 {{ 0%,100% {{ transform: translate(0,0); }} 50% {{ transform: translate(60px,30px); }} }}
  @keyframes drift2 {{ 0%,100% {{ transform: translate(0,0); }} 50% {{ transform: translate(-70px,-25px); }} }}
  @keyframes drift3 {{ 0%,100% {{ transform: translate(0,0); }} 50% {{ transform: translate(40px,-40px); }} }}
  @keyframes pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .25; }} }}
  @keyframes ping {{ 0% {{ transform: scale(1); opacity: .8; }} 100% {{ transform: scale(3.2); opacity: 0; }} }}
  @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
  @keyframes spinr {{ to {{ transform: rotate(-360deg); }} }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: translateY(0); }} }}
  @keyframes scan {{ 0% {{ transform: translateY(-40px); opacity: 0; }} 10% {{ opacity: .5; }} 90% {{ opacity: .5; }} 100% {{ transform: translateY(var(--h, 400px)); opacity: 0; }} }}
  .b1 {{ animation: drift1 14s ease-in-out infinite; }}
  .b2 {{ animation: drift2 18s ease-in-out infinite; }}
  .b3 {{ animation: drift3 16s ease-in-out infinite; }}
  .blink {{ animation: pulse 1.6s ease-in-out infinite; }}
  .ping {{ transform-box: fill-box; transform-origin: center; animation: ping 1.8s ease-out infinite; }}
  .rise {{ opacity: 0; animation: rise .8s ease-out forwards; }}
{extra}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; opacity: 1 !important; }} }}
</style>"""


def gradient_defs(w: int, h: int) -> str:
    return f"""<linearGradient id="brand" x1="0" y1="0" x2="{w // 2}" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="reflect">
    <stop offset="0" stop-color="{CYAN}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{AMBER}"/>
    <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="{w} 0" dur="8s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{CYAN}" stop-opacity=".7"/><stop offset=".5" stop-color="{VIOLET}" stop-opacity=".25"/><stop offset="1" stop-color="{AMBER}" stop-opacity=".6"/>
  </linearGradient>
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="55"/></filter>
  <filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="3" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{TEXT}" stroke-opacity=".05"/></pattern>
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="22"/></clipPath>"""


def backdrop(w: int, h: int, blobs: list[tuple[int, int, int, str, str]]) -> str:
    blob_svg = "".join(
        f'<circle class="{cls}" cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".35" filter="url(#blur)"/>'
        for x, y, r, c, cls in blobs
    )
    return f"""<g clip-path="url(#frame)">
    <rect width="{w}" height="{h}" fill="{BG}"/>
    {blob_svg}
    <rect width="{w}" height="{h}" fill="url(#grid)"/>
    <rect class="scanline" x="0" y="0" width="{w}" height="2" fill="{CYAN}" opacity="0" style="--h:{h + 40}px; animation: scan 7s linear infinite;"/>
  </g>
  <rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="21.5" fill="none" stroke="url(#edge)" stroke-width="1.5"/>"""


def svg(w: int, h: int, label: str, body: str, extra_style: str = "") -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{t(label)}">
  <title>{t(label)}</title>
  <defs>
  {gradient_defs(w, h)}
  </defs>
  {base_style(extra_style)}
  {body}
</svg>
"""


# ---------------------------------------------------------------- hero

ROLES = [
    ("Project Manager · 4pointO", CYAN),
    ("Launching 4pointO for SJSU students", AMBER),
    ("Full-stack · Backend · AI workflows", VIOLET),
]

ROLE_STYLE = """
  @keyframes role { 0% { opacity: 0; transform: translateY(12px); } 4%, 30% { opacity: 1; transform: translateY(0); } 34%, 100% { opacity: 0; transform: translateY(-12px); } }
  .role { opacity: 0; animation: role 9s ease-in-out infinite; }
  .role2 { animation-delay: 3s; }
  .role3 { animation-delay: 6s; }
  .cursor { animation: pulse 1s steps(1) infinite; }
"""


def orbit(cx: int, cy: int, scale: float = 1.0) -> str:
    rings = [(70, 22, "spin", CYAN, [(0, CYAN), (180, GREEN)]),
             (112, 34, "spinr", VIOLET, [(60, VIOLET), (200, PINK), (300, CYAN)]),
             (154, 50, "spin", AMBER, [(30, AMBER), (150, CYAN), (260, VIOLET)])]
    out = []
    for r, dur, anim, col, nodes in rings:
        r = int(r * scale)
        dots = "".join(
            f'<g transform="rotate({a} {cx} {cy})"><circle cx="{cx + r}" cy="{cy}" r="{5 * scale:.1f}" fill="{c}" filter="url(#glow)"/></g>'
            for a, c in nodes
        )
        out.append(
            f'<g style="transform-origin:{cx}px {cy}px; animation:{anim} {dur}s linear infinite;">'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-opacity=".35" stroke-dasharray="2 7"/>{dots}</g>'
        )
    core = int(46 * scale)
    out.append(
        f'<circle cx="{cx}" cy="{cy}" r="{core + 10}" fill="{CYAN}" opacity=".12" class="blink"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{core}" fill="{PANEL}" stroke="url(#brand)" stroke-width="2.5"/>'
        f'<text x="{cx}" y="{cy + 12 * scale:.0f}" text-anchor="middle" class="sans" font-size="{int(34 * scale)}" font-weight="800" fill="url(#brand)">RP</text>'
    )
    return "\n  ".join(out)


def roles(x: int, y: int, size: int, anchor: str = "start") -> str:
    return "".join(
        f'<text class="sans role role{i + 1}" x="{x}" y="{y}" font-size="{size}" font-weight="600" fill="{c}" text-anchor="{anchor}">{s}</text>'
        for i, (s, c) in enumerate(ROLES)
    )


def chip(x: int, y: int, label: str, color: str, size: int = 14, delay: float = 0) -> tuple[str, int]:
    w = int(len(label) * size * 0.58) + 26
    return (
        f'<g class="rise" style="animation-delay:{delay}s"><rect x="{x}" y="{y}" width="{w}" height="{size + 16}" rx="{(size + 16) // 2}" fill="{color}" fill-opacity=".1" stroke="{color}" stroke-opacity=".45"/>'
        f'<text x="{x + w / 2:.0f}" y="{y + size + 3}" text-anchor="middle" class="sans" font-size="{size}" font-weight="600" fill="{color}">{t(label)}</text></g>',
        w,
    )


def typed(x: int, y: int, text: str, size: int, chars: int, anchor_mid: bool = False) -> str:
    width = int(chars * size * 0.62) + 4
    x0 = x - width // 2 if anchor_mid else x
    return f"""<clipPath id="type"><rect x="{x0}" y="{y - size}" width="0" height="{size + 8}">
      <animate attributeName="width" values="0;{width};{width};0" keyTimes="0;.35;.85;1" dur="7s" repeatCount="indefinite"/></rect></clipPath>
    <text x="{x0}" y="{y}" class="mono" font-size="{size}" fill="{GREEN}" clip-path="url(#type)">{t(text)}</text>"""


def hero_desktop() -> str:
    w, h = 960, 380
    chips, cx = [], 48
    for i, (label, col) in enumerate([("Software Engineering @ SJSU", CYAN), ("PM · 4pointO", AMBER), ("Tech Lead · CheckInn", VIOLET)]):
        s, cw = chip(cx, 262, label, col, 14, 0.3 + i * 0.15)
        chips.append(s)
        cx += cw + 10
    body = f"""{backdrop(w, h, [(120, 60, 180, CYAN, 'b1'), (820, 320, 200, VIOLET, 'b2'), (520, 380, 140, AMBER, 'b3')])}
  {typed(48, 86, "~/richard $ whoami", 17, 19)}
  <text x="48" y="164" class="sans" font-size="66" font-weight="800" letter-spacing="-1.5" fill="url(#brand)">Richard Pham</text>
  {roles(48, 214, 25)}
  {''.join(chips)}
  <g class="rise" style="animation-delay:.9s">
    <circle cx="56" cy="333" r="5" fill="{AMBER}"/><circle class="ping" cx="56" cy="333" r="5" fill="{AMBER}"/>
    <text x="72" y="338" class="mono" font-size="14" fill="{MUTED}">now: leading 4pointO to its public launch at <tspan fill="{TEXT}">4point-o.vercel.app</tspan></text>
  </g>
  {orbit(770, 190)}"""
    return svg(w, h, "Richard Pham. Project manager and full-stack engineer, Software Engineering at San José State University.", body, ROLE_STYLE)


def hero_mobile() -> str:
    w, h = 600, 640
    body = f"""{backdrop(w, h, [(80, 80, 160, CYAN, 'b1'), (540, 560, 180, VIOLET, 'b2'), (300, 330, 120, AMBER, 'b3')])}
  {orbit(300, 170, 0.78)}
  {typed(300, 350, "~/richard $ whoami", 18, 19, anchor_mid=True)}
  <text x="300" y="420" text-anchor="middle" class="sans" font-size="58" font-weight="800" letter-spacing="-1.2" fill="url(#brand)">Richard Pham</text>
  {roles(300, 468, 25, 'middle')}
  {chip(154, 500, "Software Engineering @ SJSU", CYAN, 17, .3)[0]}
  {chip(170, 548, "Project Manager · 4pointO", AMBER, 17, .45)[0]}
  <g class="rise" style="animation-delay:.9s">
    <circle cx="196" cy="612" r="5" fill="{AMBER}"/><circle class="ping" cx="196" cy="612" r="5" fill="{AMBER}"/>
    <text x="212" y="617" class="mono" font-size="15" fill="{MUTED}">4pointO <tspan fill="{TEXT}">launching soon</tspan></text>
  </g>"""
    return svg(w, h, "Richard Pham. Project manager and full-stack engineer, Software Engineering at San José State University.", body, ROLE_STYLE)


# ---------------------------------------------------------------- featured CheckInn

FLOW = ["Search", "Live rates", "Reserve", "Pay", "Confirmed"]

FEATURE_STYLE = """
  @keyframes shimmer { 0% { transform: translateX(-200px); } 100% { transform: translateX(420px); } }
  .shimmer { animation: shimmer 2.4s ease-in-out infinite; }
  @keyframes cardin { 0%, 8% { opacity: 0; transform: translateY(10px); } 18%, 88% { opacity: 1; transform: translateY(0); } 100% { opacity: 0; } }
  .card { opacity: 0; animation: cardin 7s ease-out infinite; }
  .c2 { animation-delay: .35s; } .c3 { animation-delay: .7s; }
  @keyframes bounce { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-7px); } }
  .pin { animation: bounce 1.4s ease-in-out infinite; }
  @keyframes node { 0%, 100% { fill-opacity: .08; stroke-opacity: .35; } 8%, 22% { fill-opacity: .9; stroke-opacity: 1; } }
  .node { animation: node 5s linear infinite; }
"""


def flow_row(x0: int, x1: int, y: int, size: int) -> str:
    n = len(FLOW)
    step = (x1 - x0) / (n - 1)
    parts = [f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{LINE}" stroke-width="3" stroke-linecap="round"/>',
             f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="url(#brand)" stroke-width="3" stroke-linecap="round" stroke-dasharray="6 10">'
             f'<animate attributeName="stroke-dashoffset" from="32" to="0" dur="1s" repeatCount="indefinite"/></line>']
    colors = [CYAN, CYAN, VIOLET, AMBER, GREEN]
    for i, (label, col) in enumerate(zip(FLOW, colors)):
        x = x0 + step * i
        parts.append(
            f'<circle class="node" style="animation-delay:{i}s" cx="{x:.0f}" cy="{y}" r="10" fill="{col}" stroke="{col}" stroke-width="2"/>'
            f'<text x="{x:.0f}" y="{y + 32}" text-anchor="middle" class="sans" font-size="{size}" font-weight="600" fill="{TEXT}">{label}</text>'
        )
    parts.append(
        f'<circle r="6" fill="#fff" filter="url(#glow)"><animate attributeName="cx" values="{x0};{x1}" dur="5s" repeatCount="indefinite"/>'
        f'<animate attributeName="cy" values="{y};{y}" dur="5s" repeatCount="indefinite"/></circle>'
    )
    return "".join(parts)


def browser(x: int, y: int, w: int, h: int) -> str:
    cards = []
    cw = (w - 48) / 3
    for i, col in enumerate([CYAN, AMBER, VIOLET]):
        cx = x + 16 + i * (cw + 8)
        cards.append(f"""<g class="card c{i + 1}">
      <rect x="{cx:.0f}" y="{y + 106}" width="{cw:.0f}" height="{h - 124}" rx="10" fill="{PANEL}" stroke="{LINE}"/>
      <rect x="{cx + 8:.0f}" y="{y + 114}" width="{cw - 16:.0f}" height="58" rx="6" fill="{col}" fill-opacity=".22"/>
      <rect x="{cx + 8:.0f}" y="{y + 182}" width="{cw * .7:.0f}" height="8" rx="4" fill="{TEXT}" fill-opacity=".7"/>
      <rect x="{cx + 8:.0f}" y="{y + 198}" width="{cw * .45:.0f}" height="7" rx="3.5" fill="{MUTED}" fill-opacity=".6"/>
      <text x="{cx + 8:.0f}" y="{y + h - 26}" class="sans" font-size="13" font-weight="700" fill="{AMBER}">${[189, 242, 158][i]}<tspan fill="{MUTED}" font-weight="400" font-size="11"> /night</tspan></text>
    </g>""")
    return f"""<g>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#0a1020" stroke="{LINE}"/>
    <circle cx="{x + 18}" cy="{y + 18}" r="4.5" fill="#f87171"/><circle cx="{x + 32}" cy="{y + 18}" r="4.5" fill="{AMBER}"/><circle cx="{x + 46}" cy="{y + 18}" r="4.5" fill="{GREEN}"/>
    <rect x="{x + 64}" y="{y + 9}" width="{w - 80}" height="18" rx="9" fill="{PANEL}"/>
    <text x="{x + 76}" y="{y + 22}" class="mono" font-size="11" fill="{MUTED}">likehome-cyan.vercel.app</text>
    <rect x="{x + 16}" y="{y + 44}" width="{w - 32}" height="44" rx="22" fill="#f8f5ec"/>
    <text x="{x + 38}" y="{y + 71}" class="sans" font-size="14" font-weight="700" fill="#0f1b33">Santorini · 2 guests</text>
    <circle cx="{x + w - 40}" cy="{y + 66}" r="16" fill="#1d5cff"/>
    <circle cx="{x + w - 42}" cy="{y + 64}" r="5" fill="none" stroke="#fff" stroke-width="2"/><line x1="{x + w - 38}" y1="{y + 68}" x2="{x + w - 34}" y2="{y + 72}" stroke="#fff" stroke-width="2"/>
    {''.join(cards)}
    <g class="pin" style="transform-box: fill-box;">
      <path d="M{x + w - 30} {y + 98} c-9 0 -15 7 -15 15 c0 11 15 24 15 24 s15 -13 15 -24 c0 -8 -6 -15 -15 -15z" fill="{PINK}" filter="url(#glow)"/>
      <circle cx="{x + w - 30}" cy="{y + 113}" r="5" fill="#fff"/>
    </g>
  </g>"""


def featured_desktop() -> str:
    w, h = 960, 470
    stack = ["Next.js", "React", "TypeScript", "Supabase", "Postgres", "Stripe", "LiteAPI", "Leaflet"]
    chips, cx, cy = [], 48, 236
    for i, s in enumerate(stack):
        c, cw = chip(cx, cy, s, [CYAN, CYAN, CYAN, GREEN, GREEN, VIOLET, AMBER, PINK][i], 13, .2 + i * .08)
        if cx + cw > 520:
            cx, cy = 48, cy + 38
            c, cw = chip(cx, cy, s, [CYAN, CYAN, CYAN, GREEN, GREEN, VIOLET, AMBER, PINK][i], 13, .2 + i * .08)
        chips.append(c)
        cx += cw + 8
    body = f"""{backdrop(w, h, [(100, 420, 170, AMBER, 'b1'), (860, 60, 190, CYAN, 'b2'), (480, 200, 120, VIOLET, 'b3')])}
  <g>
    <circle cx="56" cy="52" r="5" fill="{GREEN}"/><circle class="ping" cx="56" cy="52" r="5" fill="{GREEN}"/>
    <text x="70" y="57" class="mono" font-size="13" font-weight="700" letter-spacing="1.5" fill="{GREEN}">LIVE</text>
    <text x="122" y="57" class="mono" font-size="13" letter-spacing="1.5" fill="{MUTED}">SHIPPED · TECH LEAD &amp; FULL-STACK</text>
  </g>
  <text x="46" y="118" class="sans" font-size="54" font-weight="800" letter-spacing="-1.2" fill="url(#brand)">CheckInn</text>
  <text x="312" y="118" class="sans" font-size="20" font-weight="600" fill="{MUTED}">by team InnSight</text>
  <text x="48" y="160" class="sans" font-size="18" fill="{TEXT}">Hotel search and booking with live rates, maps,</text>
  <text x="48" y="186" class="sans" font-size="18" fill="{TEXT}">Stripe payments, cancellations and rewards.</text>
  <text x="48" y="218" class="sans" font-size="13" fill="{MUTED}">Led the team and worked across the whole stack.</text>
  {''.join(chips)}
  {browser(560, 40, 360, 300)}
  {flow_row(110, 850, 388, 15)}"""
    return svg(w, h, "CheckInn by team InnSight: a live hotel search and booking app. Richard was tech lead and full-stack developer. Built with Next.js, Supabase, Stripe and LiteAPI.", body, FEATURE_STYLE)


def featured_mobile() -> str:
    w, h = 600, 760
    body = f"""{backdrop(w, h, [(80, 700, 160, AMBER, 'b1'), (540, 60, 170, CYAN, 'b2'), (300, 380, 120, VIOLET, 'b3')])}
  <circle cx="40" cy="48" r="5" fill="{GREEN}"/><circle class="ping" cx="40" cy="48" r="5" fill="{GREEN}"/>
  <text x="54" y="53" class="mono" font-size="14" font-weight="700" letter-spacing="1.5" fill="{GREEN}">LIVE</text>
  <text x="110" y="53" class="mono" font-size="14" letter-spacing="1.2" fill="{MUTED}">TECH LEAD &amp; FULL-STACK</text>
  <text x="34" y="118" class="sans" font-size="56" font-weight="800" letter-spacing="-1.2" fill="url(#brand)">CheckInn</text>
  <text x="36" y="152" class="sans" font-size="20" font-weight="600" fill="{MUTED}">by team InnSight</text>
  <text x="36" y="192" class="sans" font-size="20" fill="{TEXT}">Live hotel search and booking with</text>
  <text x="36" y="220" class="sans" font-size="20" fill="{TEXT}">maps, Stripe payments and rewards.</text>
  {browser(36, 250, 528, 330)}
  {flow_row(70, 530, 640, 15)}
  <text x="300" y="730" text-anchor="middle" class="mono" font-size="15" fill="{MUTED}">Next.js · Supabase · Stripe · LiteAPI</text>"""
    return svg(w, h, "CheckInn by team InnSight: a live hotel search and booking app. Richard was tech lead and full-stack developer.", body, FEATURE_STYLE)


# ---------------------------------------------------------------- flagship 4pointO

SHOT_W, SHOT_H = 1280, 800      # assets/source/4pointo-desktop.jpg
PHONE_W, PHONE_H = 824, 1830    # assets/source/4pointo-phone.jpg

# Points on the desktop screenshot the cursor visits (screenshot pixels).
CLICKS = [(639, 27), (957, 645), (548, 748)]   # Academic tab, Start focus, Grades in the dock

FEATURES = [
    ("Installable app", CYAN), ("Canvas import", AMBER), ("Syllabus drop", VIOLET),
    ("Morning push reminders", GREEN), ("Movable widgets", PINK), ("Row-level security", CYAN),
    ("Offline-aware", AMBER), ("Playwright e2e in CI", VIOLET), ("Day and night desktop", GREEN),
    ("First-run tour", PINK),
]

STATS = [
    ("7", ["developers", "building it together"]),
]


def data_uri(name: str, mime: str) -> str:
    return f"data:{mime};base64," + base64.b64encode((SRC / name).read_bytes()).decode()


def flag_style(points: list[tuple[float, float]]) -> str:
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = points
    tr = lambda x, y: f"transform: translate({x:.0f}px, {y:.0f}px);"
    return f"""
  @keyframes roll {{ from {{ transform: translateY(0); }} }}
  .roll {{ animation: roll 2s cubic-bezier(.2,.8,.2,1) both; }}
  @keyframes marquee {{ to {{ transform: translateX(var(--mw)); }} }}
  .marquee {{ animation: marquee 30s linear infinite; }}
  @keyframes bob {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-8px); }} }}
  .bob {{ animation: bob 5s ease-in-out infinite; }}
  @keyframes toast {{ 0%, 30% {{ opacity: 0; transform: translateX(40px); }} 35%, 60% {{ opacity: 1; transform: translateX(0); }} 65%, 100% {{ opacity: 0; transform: translateX(40px); }} }}
  .toast {{ opacity: 0; animation: toast 10s ease-in-out infinite; }}
  @keyframes ripple {{ 0% {{ opacity: .9; transform: scale(.3); }} 8% {{ opacity: 0; transform: scale(1.8); }} 100% {{ opacity: 0; transform: scale(1.8); }} }}
  .ripple {{ transform-box: fill-box; transform-origin: center; opacity: 0; animation: ripple 10s ease-out infinite; }}
  @keyframes cursor {{ 0%, 100% {{ {tr(x0, y0)} }} 10%, 22% {{ {tr(x1, y1)} }} 32%, 46% {{ {tr(x2, y2)} }} 56%, 70% {{ {tr(x3, y3)} }} 85% {{ {tr(x0, y0)} }} }}
  .cursor {{ {tr(x0, y0)} animation: cursor 10s ease-in-out infinite; }}
  @media (prefers-reduced-motion: reduce) {{ .ripple, .cursor {{ opacity: 0 !important; }} }}
"""


def browser_shot(x: int, y: int, w: int, url: str) -> tuple[str, callable]:
    bar = 28
    s = w / SHOT_W
    sh = SHOT_H * s
    top = y + bar
    to_panel = lambda sx, sy: (x + sx * s, top + sy * s)
    out = f"""<g>
    <rect x="{x - 6}" y="{y - 6}" width="{w + 12}" height="{bar + sh + 12:.0f}" rx="18" fill="{CYAN}" opacity=".08" filter="url(#glow)"/>
    <rect x="{x}" y="{y}" width="{w}" height="{bar + sh:.0f}" rx="12" fill="#0a1020" stroke="{LINE}"/>
    <circle cx="{x + 16}" cy="{y + 14}" r="4.5" fill="#f87171"/><circle cx="{x + 30}" cy="{y + 14}" r="4.5" fill="{AMBER}"/><circle cx="{x + 44}" cy="{y + 14}" r="4.5" fill="{GREEN}"/>
    <rect x="{x + 62}" y="{y + 6}" width="{w - 78}" height="16" rx="8" fill="{PANEL}"/>
    <text x="{x + 74}" y="{y + 18}" class="mono" font-size="10.5" fill="{MUTED}">{url}</text>
    <clipPath id="shotclip"><rect x="{x}" y="{top - 14}" width="{w}" height="{sh + 14:.1f}" rx="12"/></clipPath>
    <image href="{data_uri('4pointo-desktop.jpg', 'image/jpeg')}" x="{x}" y="{top}" width="{w}" height="{sh:.1f}" clip-path="url(#shotclip)" preserveAspectRatio="xMidYMid slice"/>
  </g>"""
    return out, to_panel


def phone_shot(x: int, y: int, w: int, h: int) -> str:
    pad = 6
    iw, ih = w - 2 * pad, h - 2 * pad
    ph = PHONE_H * iw / PHONE_W
    return f"""<g class="bob" style="animation-delay:.6s">
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#05070d" stroke="{LINE}" stroke-width="1.5"/>
    <clipPath id="phoneclip"><rect x="{x + pad}" y="{y + pad}" width="{iw}" height="{ih}" rx="17"/></clipPath>
    <image href="{data_uri('4pointo-phone.jpg', 'image/jpeg')}" x="{x + pad}" y="{y + pad}" width="{iw}" height="{ph:.1f}" clip-path="url(#phoneclip)" preserveAspectRatio="xMidYMin slice"/>
    <rect x="{x + w / 2 - 18:.0f}" y="{y + 11}" width="36" height="9" rx="4.5" fill="#05070d"/>
  </g>"""


def toast(x: int, y: int, w: int) -> str:
    return f"""<g class="toast">
    <rect x="{x}" y="{y}" width="{w}" height="52" rx="14" fill="{PANEL}" fill-opacity=".96" stroke="{AMBER}" stroke-opacity=".55"/>
    <path d="M{x + 22} {y + 32} h14 l-2 -3 v-6 a5 5 0 0 0 -10 0 v6 z M{x + 26} {y + 34} a3 3 0 0 0 6 0" fill="{AMBER}"/>
    <text x="{x + 48}" y="{y + 23}" class="sans" font-size="12.5" font-weight="700" fill="{TEXT}">Morning reminder</text>
    <text x="{x + 48}" y="{y + 40}" class="sans" font-size="11.5" fill="{MUTED}">3 assignments due today · 8:00 AM</text>
  </g>"""


def cursor_layer(points: list[tuple[float, float]]) -> str:
    ripples = "".join(
        f'<circle class="ripple" style="animation-delay:{d}s" cx="{px:.0f}" cy="{py:.0f}" r="16" fill="none" stroke="#fff" stroke-width="2.5"/>'
        for (px, py), d in zip(points[1:], [1.2, 3.5, 5.9])
    )
    arrow = '<path d="M0 0 L0 19 L5 14.5 L8.5 22 L12 20.5 L8.5 13 L15 13 Z" fill="#fff" stroke="#05070d" stroke-width="1.4" stroke-linejoin="round"/>'
    return f'{ripples}<g class="cursor">{arrow}</g>'


def stat(x: int, y: int, value: str, label: list[str], size: int, idx: int, label_size: int = 13) -> str:
    dw, lh = size * 0.62, size * 1.2
    cols = []
    for i, ch in enumerate(value):
        d = int(ch)
        digits = "".join(f'<text x="{x + i * dw:.1f}" y="{y + k * lh:.1f}" class="sans" font-size="{size}" font-weight="800" fill="url(#brand)" style="font-variant-numeric: tabular-nums">{k}</text>' for k in range(10))
        cols.append(f'<g class="roll" style="transform: translateY(-{d * lh:.1f}px); animation-delay:{.3 + idx * .25 + i * .15:.2f}s">{digits}</g>')
    labels = "".join(f'<text x="{x}" y="{y + 26 + j * 18}" class="sans" font-size="{label_size}" fill="{MUTED}">{t(l)}</text>' for j, l in enumerate(label))
    return f"""<clipPath id="stat{idx}"><rect x="{x - 4}" y="{y - size * .95:.1f}" width="{len(value) * dw + 8:.1f}" height="{size * 1.15:.1f}"/></clipPath>
    <g clip-path="url(#stat{idx})">{''.join(cols)}</g>{labels}"""


def ci_row(x: int, y: int, size: int = 13) -> str:
    out = [f'<text x="{x}" y="{y}" class="mono" font-size="{size}" fill="{MUTED}">CI on every PR</text>']
    cx = x + int(size * 0.62 * 14) + 14
    for i, label in enumerate(["lint", "types", "unit", "e2e"]):
        w = int(len(label) * size * 0.62) + 38
        out.append(
            f'<g class="rise" style="animation-delay:{1.4 + i * .3:.1f}s"><rect x="{cx}" y="{y - size - 5}" width="{w}" height="{size + 12}" rx="{(size + 12) // 2}" fill="{GREEN}" fill-opacity=".1" stroke="{GREEN}" stroke-opacity=".45"/>'
            f'<path d="M{cx + 10} {y - size / 2 + 1:.0f} l4 4 l7 -8" fill="none" stroke="{GREEN}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="{cx + 28}" y="{y}" class="mono" font-size="{size}" fill="{GREEN}">{label}</text></g>'
        )
        cx += w + 8
    return "".join(out)


def marquee(x: int, y: int, w: int, size: int = 13) -> str:
    chips, cx = [], 0
    for label, col in FEATURES:
        cw = int(len(label) * size * 0.58) + 26
        chips.append(
            f'<rect x="{cx}" y="0" width="{cw}" height="{size + 16}" rx="{(size + 16) // 2}" fill="{col}" fill-opacity=".1" stroke="{col}" stroke-opacity=".45"/>'
            f'<text x="{cx + cw / 2:.0f}" y="{size + 3}" text-anchor="middle" class="sans" font-size="{size}" font-weight="600" fill="{col}">{t(label)}</text>'
        )
        cx += cw + 10
    row = "".join(chips)
    return f"""<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <mask id="mq" maskUnits="userSpaceOnUse" x="{x}" y="{y - 4}" width="{w}" height="{size + 24}"><rect x="{x}" y="{y - 4}" width="{w}" height="{size + 24}" fill="url(#fade)"/></mask>
    <g mask="url(#mq)"><g transform="translate({x} {y})"><g class="marquee" style="--mw:-{cx}px">{row}<g transform="translate({cx} 0)">{row}</g></g></g></g>"""


def flagship_desktop() -> str:
    w, h = 960, 560
    shot, to_panel = browser_shot(478, 40, 440, "4point-o.vercel.app")
    pts = [(560, 430)] + [to_panel(*p) for p in CLICKS]
    stats = "".join(stat(48 + i * 170, 304, v, l, 46, i) for i, (v, l) in enumerate(STATS))
    body = f"""{backdrop(w, h, [(120, 80, 170, CYAN, 'b1'), (860, 500, 190, VIOLET, 'b2'), (460, 300, 130, AMBER, 'b3')])}
  <g>
    <circle cx="56" cy="50" r="5" fill="{AMBER}"/><circle class="ping" cx="56" cy="50" r="5" fill="{AMBER}"/>
    <text x="70" y="55" class="mono" font-size="13" font-weight="700" letter-spacing="1.5" fill="{AMBER}">LAUNCHING SOON</text>
    <text x="210" y="55" class="mono" font-size="13" letter-spacing="1.5" fill="{MUTED}">· FLAGSHIP</text>
  </g>
  <image href="{data_uri('4pointo-icon.png', 'image/png')}" x="44" y="76" width="56" height="56"/>
  <text x="110" y="124" class="sans" font-size="58" font-weight="800" letter-spacing="-1.4" fill="url(#brand)">4pointO</text>
  <text x="48" y="160" class="sans" font-size="15" font-weight="600" fill="{CYAN}">Project Manager · SJSU Applied Software Engineering</text>
  <text x="48" y="200" class="sans" font-size="17" fill="{TEXT}">A webOS for SJSU students: grades, classes,</text>
  <text x="48" y="224" class="sans" font-size="17" fill="{TEXT}">professor reviews and syllabi on one desktop.</text>
  {stats}
  {ci_row(48, 412)}
  {shot}
  {toast(640, 84, 256)}
  {phone_shot(826, 186, 118, 240)}
  {cursor_layer(pts)}
  {marquee(24, 462, w - 48)}
  <text x="{w // 2}" y="532" text-anchor="middle" class="mono" font-size="13" fill="{MUTED}">Next.js 16 · React 19 · TypeScript · Supabase · Postgres RLS · Tailwind 4 · Vitest · Playwright</text>"""
    return svg(w, h, "4pointO: a webOS for SJSU students, launching soon, built by a team of 7 developers in SJSU's Applied Software Engineering Club. Richard is the project manager.", body, flag_style(pts))


def flagship_mobile() -> str:
    w, h = 600, 1000
    shot, to_panel = browser_shot(30, 250, 540, "4point-o.vercel.app")
    pts = [(300, 700)] + [to_panel(*p) for p in CLICKS]
    stats = "".join(stat(40 + i * 230, 790, v, l, 50, i, 15) for i, (v, l) in enumerate(STATS))
    body = f"""{backdrop(w, h, [(80, 80, 160, CYAN, 'b1'), (540, 900, 180, VIOLET, 'b2'), (300, 520, 130, AMBER, 'b3')])}
  <circle cx="40" cy="44" r="5" fill="{AMBER}"/><circle class="ping" cx="40" cy="44" r="5" fill="{AMBER}"/>
  <text x="54" y="49" class="mono" font-size="14" font-weight="700" letter-spacing="1.5" fill="{AMBER}">LAUNCHING SOON</text>
  <text x="206" y="49" class="mono" font-size="14" letter-spacing="1.5" fill="{MUTED}">· FLAGSHIP</text>
  <image href="{data_uri('4pointo-icon.png', 'image/png')}" x="32" y="74" width="58" height="58"/>
  <text x="102" y="123" class="sans" font-size="58" font-weight="800" letter-spacing="-1.4" fill="url(#brand)">4pointO</text>
  <text x="34" y="164" class="sans" font-size="17" font-weight="600" fill="{CYAN}">Project Manager · SJSU Applied Software Engineering</text>
  <text x="34" y="204" class="sans" font-size="20" fill="{TEXT}">A webOS for SJSU students: grades, classes,</text>
  <text x="34" y="232" class="sans" font-size="20" fill="{TEXT}">professor reviews and syllabi on one desktop.</text>
  {shot}
  {toast(300, 300, 256)}
  {phone_shot(448, 470, 128, 250)}
  {cursor_layer(pts)}
  {stats}
  {ci_row(40, 900, 15)}
  {marquee(20, 940, w - 40, 14)}"""
    return svg(w, h, "4pointO: a webOS for SJSU students, launching soon, built by a team of 7 developers in SJSU's Applied Software Engineering Club. Richard is the project manager.", body, flag_style(pts))



# ---------------------------------------------------------------- project cards

CARD_STYLE = """
  @keyframes sweep { to { transform: rotate(360deg); } }
  @keyframes blip { 0%, 100% { opacity: 0; } 10%, 40% { opacity: 1; } }
  .blip { opacity: 0; animation: blip 4s ease-in-out infinite; }
  @keyframes hop { 0% { transform: translateX(0); opacity: 0; } 10% { opacity: 1; } 90% { opacity: 1; } 100% { transform: translateX(var(--d)); opacity: 0; } }
  .pkt { animation: hop 2.4s ease-in-out infinite; }
  @keyframes fall { 0% { transform: translateY(-30px); opacity: 0; } 20%, 70% { opacity: 1; } 100% { transform: translateY(var(--d)); opacity: 0; } }
  .msg { animation: fall 3s ease-in infinite; }
  @keyframes grow { 0%, 100% { transform: scaleX(.35); } 50% { transform: scaleX(1); } }
  .bar { transform-box: fill-box; transform-origin: left; animation: grow 3s ease-in-out infinite; }
  @keyframes pop { 0%, 10% { opacity: 0; transform: scale(.85); } 20%, 80% { opacity: 1; transform: scale(1); } 90%, 100% { opacity: 0; transform: scale(.95); } }
  .win { transform-box: fill-box; transform-origin: center; opacity: 0; animation: pop 6s ease-out infinite; }
"""


def radar(cx: int, cy: int) -> str:
    rings = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GREEN}" stroke-opacity=".25"/>' for r in (20, 39, 58))
    blips = "".join(
        f'<circle class="blip" style="animation-delay:{d}s" cx="{cx + dx}" cy="{cy + dy}" r="5" fill="{c}" filter="url(#glow)"/>'
        for dx, dy, d, c in [(24, -32, 0, AMBER), (-42, 14, 1.3, "#f87171"), (32, 30, 2.6, AMBER), (-16, -46, 3.2, GREEN)]
    )
    return f"""{rings}<line x1="{cx - 58}" y1="{cy}" x2="{cx + 58}" y2="{cy}" stroke="{GREEN}" stroke-opacity=".15"/><line x1="{cx}" y1="{cy - 58}" x2="{cx}" y2="{cy + 58}" stroke="{GREEN}" stroke-opacity=".15"/>
    <g style="transform-origin:{cx}px {cy}px; animation: sweep 4s linear infinite;"><path d="M{cx} {cy} L{cx + 58} {cy} A58 58 0 0 0 {cx + 41} {cy - 41} Z" fill="{GREEN}" fill-opacity=".28"/></g>{blips}"""


def servers(cx: int, cy: int) -> str:
    xs = [cx - 46, cx, cx + 46]
    labels = ["AUTH", "ROUTE", "KEYS"]
    boxes = "".join(
        f'<rect x="{x - 19}" y="{cy - 34}" width="38" height="68" rx="8" fill="{PANEL}" stroke="{VIOLET}" stroke-opacity=".6"/>'
        f'<rect x="{x - 11}" y="{cy - 22}" width="22" height="4" rx="2" fill="{VIOLET}" opacity=".7"/><rect x="{x - 11}" y="{cy - 12}" width="22" height="4" rx="2" fill="{VIOLET}" opacity=".4"/>'
        f'<circle cx="{x + 9}" cy="{cy + 20}" r="3" fill="{GREEN}" class="blink" style="animation-delay:{i * .4}s"/>'
        f'<text x="{x}" y="{cy + 54}" text-anchor="middle" class="mono" font-size="10" fill="{MUTED}">{labels[i]}</text>'
        for i, x in enumerate(xs)
    )
    pk = "".join(
        f'<g class="pkt" style="--d:{46}px; animation-delay:{d}s"><rect x="{x0 + 13}" y="{cy - 6}" width="20" height="12" rx="3" fill="{CYAN}"/><path d="M{x0 + 19} {cy - 6} v-3 a4 4 0 0 1 8 0 v3" fill="none" stroke="{CYAN}" stroke-width="1.6"/></g>'
        for x0, d in [(xs[0], 0), (xs[1], 1.2)]
    )
    return boxes + pk


def triage(cx: int, cy: int) -> str:
    msgs = "".join(
        f'<g class="msg" style="--d:70px; animation-delay:{d}s"><rect x="{cx - 52 + o}" y="{cy - 62}" width="28" height="16" rx="5" fill="{c}" fill-opacity=".85"/></g>'
        for o, d, c in [(0, 0, "#f87171"), (38, 1, AMBER), (76, 2, CYAN)]
    )
    bars = "".join(
        f'<rect x="{cx - 52}" y="{cy + 14 + i * 20}" width="104" height="12" rx="6" fill="{LINE}"/>'
        f'<rect class="bar" style="animation-delay:{i * .5}s" x="{cx - 52}" y="{cy + 14 + i * 20}" width="{104 - i * 22}" height="12" rx="6" fill="{c}"/>'
        for i, c in enumerate(["#f87171", AMBER, CYAN])
    )
    return f'{msgs}<path d="M{cx - 40} {cy - 8} h80 l-18 16 h-44 z" fill="{AMBER}" fill-opacity=".18" stroke="{AMBER}" stroke-opacity=".6"/>{bars}'


def webos(cx: int, cy: int) -> str:
    desk = f'<rect x="{cx - 66}" y="{cy - 66}" width="132" height="132" rx="12" fill="#0a1020" stroke="{LINE}"/>'
    icons = "".join(
        f'<rect x="{cx - 56 + i * 30}" y="{cy + 38}" width="22" height="18" rx="6" fill="{c}" fill-opacity=".8"/>'
        for i, c in enumerate([CYAN, AMBER, VIOLET, GREEN])
    )
    wins = "".join(
        f'<g class="win" style="animation-delay:{d}s"><rect x="{x}" y="{y}" width="74" height="54" rx="7" fill="{PANEL}" stroke="{c}"/>'
        f'<rect x="{x}" y="{y}" width="74" height="12" rx="6" fill="{c}" fill-opacity=".5"/>'
        f'<text x="{x + 37}" y="{y + 40}" text-anchor="middle" class="sans" font-size="15" font-weight="800" fill="{c}">{lbl}</text></g>'
        for x, y, d, c, lbl in [(cx - 58, cy - 58, 0, CYAN, "4.0"), (cx - 16, cy - 44, 1.5, AMBER, "A+"), (cx - 40, cy - 24, 3, VIOLET, "4.8/5")]
    )
    return desk + icons + wins


CARDS = {
    "crisis": dict(tag="HACKATHON · AI · NVIDIA @ SJSU", title="Crisis Signal Agent", short="Crisis Signal", lines=["Early warnings from social,", "news and climate signals."], role="Backend ingestion + scoring", accent=GREEN, art=radar, label="Global Crisis Signal Agent: humanitarian early-warning prototype. Richard co-developed backend ingestion and scoring."),
    "threadsafe": dict(tag="SECURITY · ARCHITECTURE", title="ThreadSafe", lines=["End-to-end encrypted", "messaging, three servers."], role="System architecture", accent=VIOLET, art=servers, label="ThreadSafe: end-to-end encrypted messaging. Richard designed the three-server architecture."),
    "rapidrelief": dict(tag="AI · EMERGENCY TRIAGE", title="RapidRelief", lines=["Ranks emergency messages", "by urgency for dispatchers."], role="Data flow + AI pipeline design", accent=AMBER, art=triage, label="RapidRelief: emergency message triage. Richard designed the processing and classification data flow."),
    "4pointo": dict(tag="SJSU APPLIED SOFTWARE ENGINEERING", title="4pointO", lines=["A webOS for SJSU students:", "GPA, planner, prof reviews."], role="Project Manager", accent=CYAN, art=webos, label="4pointO: a webOS for SJSU students, built by the Applied Software Engineering club. Richard is the project manager."),
}


def project_card(key: str) -> str:
    c = CARDS[key]
    w, h = 470, 250
    lines = "".join(f'<text x="28" y="{118 + i * 24}" class="sans" font-size="17" fill="{TEXT}">{t(s)}</text>' for i, s in enumerate(c["lines"]))
    body = f"""{backdrop(w, h, [(60, 240, 110, c['accent'], 'b1'), (440, 20, 110, VIOLET, 'b2')])}
  <text x="28" y="44" class="mono" font-size="11" letter-spacing="1.2" fill="{c['accent']}">{t(c['tag'])}</text>
  <text x="28" y="84" class="sans" font-size="28" font-weight="800" letter-spacing="-.6" fill="{TEXT}">{t(c['title'])}</text>
  {lines}
  <rect x="28" y="184" width="{int(len(c['role']) * 7.6) + 24}" height="28" rx="14" fill="{c['accent']}" fill-opacity=".12" stroke="{c['accent']}" stroke-opacity=".5"/>
  <text x="40" y="203" class="sans" font-size="13" font-weight="600" fill="{c['accent']}">{t(c['role'])}</text>
  <text x="28" y="236" class="mono" font-size="11" fill="{MUTED}">open project →</text>
  {c['art'](392, 124)}"""
    return svg(w, h, c["label"], body, CARD_STYLE)


COMPACT_STYLE = CARD_STYLE + """
  @keyframes nudge { 0%,100% { transform: translate(0,0); } 50% { transform: translate(4px,-4px); } }
  .go { animation: nudge 1.6s ease-in-out infinite; }
"""


def project_card_compact(key: str) -> str:
    """Taller, narrower card so three fit across the README."""
    c = CARDS[key]
    w, h = 310, 340
    title = c.get("short", c["title"])
    lines = "".join(f'<text x="24" y="{262 + i * 22}" class="sans" font-size="15" fill="{TEXT}">{t(s)}</text>' for i, s in enumerate(c["lines"]))
    body = f"""{backdrop(w, h, [(40, 330, 100, c['accent'], 'b1'), (290, 20, 100, VIOLET, 'b2')])}
  {c['art'](155, 104)}
  <g class="go"><text x="{w - 26}" y="38" text-anchor="end" class="sans" font-size="20" font-weight="700" fill="{c['accent']}">↗</text></g>
  <text x="24" y="200" class="mono" font-size="10.5" letter-spacing="1.1" fill="{c['accent']}">{t(c['tag'])}</text>
  <text x="24" y="234" class="sans" font-size="24" font-weight="800" letter-spacing="-.5" fill="{TEXT}">{t(title)}</text>
  {lines}
  <rect x="24" y="298" width="{int(len(c['role']) * 7.1) + 24}" height="26" rx="13" fill="{c['accent']}" fill-opacity=".12" stroke="{c['accent']}" stroke-opacity=".5"/>
  <text x="36" y="315.5" class="sans" font-size="12.5" font-weight="600" fill="{c['accent']}">{t(c['role'])}</text>"""
    return svg(w, h, c["label"], body, COMPACT_STYLE)


# ---------------------------------------------------------------- footer

FOOTER_STYLE = """
  @keyframes slide { 0%,100% { transform: translateX(0); } 50% { transform: translateX(10px); } }
  .arrow { animation: slide 1.4s ease-in-out infinite; }
  @keyframes underline { 0% { stroke-dashoffset: 420; } 60%, 100% { stroke-dashoffset: 0; } }
  .ul { stroke-dasharray: 420; animation: underline 3.5s ease-out infinite; }
"""


def footer(w: int, h: int, size: int) -> str:
    mid = w // 2
    body = f"""{backdrop(w, h, [(120, h, 140, CYAN, 'b1'), (w - 120, 0, 140, AMBER, 'b2')])}
  <text x="{mid}" y="{h // 2 - 4}" text-anchor="middle" class="sans" font-size="{size}" font-weight="800" letter-spacing="-.8" fill="url(#brand)">Let's build something.</text>
  <path class="ul" d="M{mid - 200} {h // 2 + 12} q200 14 400 0" fill="none" stroke="url(#brand)" stroke-width="3" stroke-linecap="round"/>
  <g class="arrow"><text x="{mid}" y="{h // 2 + 48}" text-anchor="middle" class="sans" font-size="{size * .42:.0f}" font-weight="600" fill="{TEXT}">Connect on LinkedIn  →</text></g>"""
    return svg(w, h, "Let's build something. Connect with Richard Pham on LinkedIn.", body, FOOTER_STYLE)


# ---------------------------------------------------------------- buttons

BTN_STYLE = """
  @keyframes sheen { 0% { transform: translateX(-120px); } 60%, 100% { transform: translateX(var(--w)); } }
  .sheen { animation: sheen 3.2s ease-in-out infinite; }
"""


def button(label: str, color: str, icon: str, w: int, delay: float = 0) -> str:
    h = 44
    icons = {
        "live": f'<circle cx="24" cy="22" r="5" fill="{color}"/><circle class="ping" cx="24" cy="22" r="5" fill="{color}"/>',
        "in": f'<rect x="15" y="13" width="18" height="18" rx="4" fill="{color}"/><text x="24" y="27" text-anchor="middle" class="sans" font-size="12" font-weight="800" fill="{BG}">in</text>',
        "cap": f'<path d="M14 19 L24 14 L34 19 L24 24 Z" fill="{color}"/><path d="M18 21 v5 c0 2 12 2 12 0 v-5" fill="none" stroke="{color}" stroke-width="2"/>',
    }
    body = f"""<defs><clipPath id="pill"><rect width="{w}" height="{h}" rx="{h // 2}"/></clipPath>
    <linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
  <g clip-path="url(#pill)">
    <rect width="{w}" height="{h}" fill="{PANEL}"/>
    <rect width="{w}" height="{h}" fill="{color}" fill-opacity=".1"/>
    <rect class="sheen" style="--w:{w + 40}px; animation-delay:{delay}s" x="0" y="0" width="80" height="{h}" fill="url(#sh)" transform="skewX(-20)"/>
  </g>
  <rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="{h // 2 - 1}" fill="none" stroke="{color}" stroke-opacity=".55" stroke-width="1.5"/>
  {icons[icon]}
  <text x="44" y="28" class="sans" font-size="15" font-weight="600" fill="{TEXT}">{label}</text>"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{t(label)}">
  <title>{t(label)}</title>
  {base_style(BTN_STYLE)}
  {body}
</svg>
"""


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    files = {
        "intro-v3.svg": hero_desktop(),
        "intro-mobile-v3.svg": hero_mobile(),
        "4pointo.svg": flagship_desktop(),
        "4pointo-mobile.svg": flagship_mobile(),
        "checkinn.svg": featured_desktop(),
        "checkinn-mobile.svg": featured_mobile(),
        "connect.svg": footer(960, 200, 44),
        "connect-mobile.svg": footer(600, 220, 40),
    }
    files["btn-4pointo.svg"] = button("Try 4pointO", CYAN, "live", 152, 0)
    files["btn-live.svg"] = button("CheckInn live demo", GREEN, "live", 212, .4)
    files["btn-linkedin.svg"] = button("LinkedIn", CYAN, "in", 134, .8)
    files["btn-sjsu.svg"] = button("SJSU Software Engineering", AMBER, "cap", 264, 1.6)
    for key in ("crisis", "threadsafe", "rapidrelief"):
        files[f"card-{key}-v3.svg"] = project_card_compact(key)
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
        print("wrote", name)


if __name__ == "__main__":
    main()
