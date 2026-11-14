"""Build self-contained README SVGs with the Python standard library.

Run from any directory: python scripts/build_profile_assets.py
"""

from base64 import b64encode
from html import escape
from math import cos, pi, sin
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "profile"
BG, SURFACE, BLUE, CYAN = "#080C14", "#101827", "#2563FF", "#67D8FF"
WHITE, MUTED, BORDER = "#F3F6FF", "#A8B4CC", "#233149"
SANS = "Arial, Helvetica, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"


def text(x, y, value, size=24, color=WHITE, weight="400", family=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}" {extra}>{escape(value)}</text>')


def line(x1, y1, x2, y2, color=BORDER, width=1, extra=""):
    return f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{color}" stroke-width="{width}" {extra}/>'


def panel(name, width, height, title, content, defs=""):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">\n'
           f'<title id="title">{escape(title)}</title>\n'
           '<desc id="desc">Original portfolio artwork for Richard Pham. '
           'Essential information and links are also available in the README.</desc>\n'
           f'<defs>{defs}</defs>\n'
           f'<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="24" fill="{BG}" stroke="{BORDER}"/>\n'
           + "\n".join(content) + '\n</svg>\n')
    (OUT / name).write_text(svg, encoding="utf-8")


def sculpture(cx, cy, scale=1):
    """A projected toroidal signal field, drawn as continuous contour paths."""
    paths = []

    def point(u, v):
        radius = 112 + 39 * cos(v)
        x, y, z = radius * cos(u), radius * sin(u), 51 * sin(v)
        y, z = y * cos(.91) - z * sin(.91), y * sin(.91) + z * cos(.91)
        x, y = x * cos(-.56) - y * sin(-.56), x * sin(-.56) + y * cos(-.56)
        return cx + x * scale, cy + y * scale

    for j in range(32):
        pts = [point(2*pi*i/140, 2*pi*j/32) for i in range(141)]
        d = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        paths.append(f'<path d="{d}" fill="none" stroke="url(#signal)" stroke-width="{.9*scale:.2f}" opacity=".76"/>')
    for j in range(44):
        pts = [point(2*pi*j/44, 2*pi*i/44) for i in range(45)]
        d = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        paths.append(f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="{.7*scale:.2f}" opacity=".42"/>')
    return "\n".join(paths)


SIGNAL_DEFS = '''<linearGradient id="signal" x1="0" y1="1" x2="1" y2="0">
<stop stop-color="#1738AB"/><stop offset=".44" stop-color="#2563FF"/>
<stop offset=".76" stop-color="#67D8FF"/><stop offset="1" stop-color="#B5ECFF"/>
</linearGradient>
<radialGradient id="halo"><stop stop-color="#2563FF" stop-opacity=".17"/><stop offset="1" stop-color="#2563FF" stop-opacity="0"/></radialGradient>'''


def hero(mobile=False):
    if mobile:
        w, h = 480, 550
        c = [text(28, 43, "R1CH125 / SOFTWARE ENGINEERING", 20, MUTED),
             text(26, 126, "Richard", 74, weight="700", extra='letter-spacing="-4"'),
             text(27, 204, "Pham", 88, CYAN, family=SERIF, extra='font-style="italic" letter-spacing="-4"'),
             '<ellipse cx="300" cy="345" rx="173" ry="150" fill="url(#halo)"/>',
             sculpture(302, 342, .94), line(28, 463, 452, 463),
             text(28, 500, "Backend systems. AI workflows.", 22),
             text(28, 529, "Secure architecture.", 22, MUTED)]
    else:
        w, h = 960, 410
        c = [text(42, 51, "R1CH125 / SOFTWARE ENGINEERING", 21, MUTED),
             text(37, 159, "Richard", 110, weight="700", extra='letter-spacing="-6"'),
             text(39, 275, "Pham", 134, CYAN, family=SERIF, extra='font-style="italic" letter-spacing="-6"'),
             '<ellipse cx="731" cy="180" rx="208" ry="163" fill="url(#halo)"/>',
             sculpture(735, 180, 1.05), line(42, 327, 918, 327),
             text(42, 374, "Backend systems. AI workflows. Secure architecture.", 25)]
    panel("hero-mobile.svg" if mobile else "hero.svg", w, h,
          "Richard Pham — software engineering", c, SIGNAL_DEFS)


def crisis(mobile=False):
    screenshot = b64encode((OUT / "crisis-dashboard.png").read_bytes()).decode("ascii")
    w, h = (480, 286) if mobile else (960, 440)
    pad, label = (20, 20) if mobile else (28, 23)
    image_y = 88 if mobile else 90
    image_w = w - 2 * pad
    image_h = image_w * 555 / 1763
    c = [f'<rect x="{pad}" y="26" width="5" height="24" rx="2.5" fill="{BLUE}"/>',
         text(pad + 17, 45, "01 / CRISIS INTELLIGENCE", label, CYAN),
         f'<image x="{pad}" y="{image_y}" width="{image_w}" height="{image_h:.2f}" href="data:image/png;base64,{screenshot}"/>',
         text(pad, h - 25, "PROJECT SCREENSHOT / DEMO DATA", 20, MUTED)]
    panel("crisis-mobile.svg" if mobile else "crisis.svg", w, h,
          "Global Crisis Signal Agent — original dashboard screenshot in demo mode", c)


def service_layers(cx, cy, scale=1):
    c = []
    for i in range(3):
        y, a, b = cy + i * 47 * scale, 125 * scale, 45 * scale
        d = f'M{cx-a} {y}L{cx} {y-b}L{cx+a} {y}L{cx} {y+b}Z'
        c.append(f'<path d="{d}" fill="{SURFACE}" stroke="{CYAN if i == 0 else BLUE}" stroke-width="1.5"/>')
        if i < 2:
            c.append(line(cx-a, y, cx-a, y+47*scale, BLUE, 1, extra='stroke-dasharray="3 5"'))
            c.append(line(cx+a, y, cx+a, y+47*scale, BLUE, 1, extra='stroke-dasharray="3 5"'))
        for j in range(4):
            px = cx - 50 * scale + j * 32 * scale
            c.append(f'<circle cx="{px}" cy="{y}" r="{2.5*scale}" fill="{CYAN}"/>')
    return "\n".join(c)


def triage(cx, cy, scale=1):
    c = []
    for j in range(5):
        y = cy + (j - 2) * 28 * scale
        c.append(f'<path d="M{cx-140*scale} {y}C{cx-45*scale} {y} {cx-65*scale} {cy} {cx-10*scale} {cy}" fill="none" stroke="{BLUE}" stroke-width="1.4"/>')
        c.append(line(cx-162*scale, y, cx-147*scale, y, CYAN, 3))
    c.append(f'<path d="M{cx-10*scale} {cy-27*scale}L{cx+17*scale} {cy}L{cx-10*scale} {cy+27*scale}L{cx-37*scale} {cy}Z" fill="{BLUE}" stroke="{CYAN}"/>')
    for j, length in enumerate([92, 70, 47]):
        y = cy + (j - 1) * 32 * scale
        c.append(f'<path d="M{cx+17*scale} {cy}C{cx+40*scale} {cy} {cx+30*scale} {y} {cx+55*scale} {y}" fill="none" stroke="{BLUE}" stroke-width="1.4"/>')
        c.append(f'<rect x="{cx+55*scale}" y="{y-7*scale}" width="{length*scale}" height="{14*scale}" rx="{4*scale}" fill="{CYAN if j == 0 else BLUE}" opacity="{1-j*.22}"/>')
    return "\n".join(c)


def project(kind, mobile=False):
    secure = kind == "threadsafe"
    title = "ThreadSafe" if secure else "RapidRelief"
    label = "02 / SECURE SYSTEMS" if secure else "03 / AI APPLICATIONS"
    headline = ["Privacy begins", "with architecture."] if secure else ["Bring order", "to urgent signals."]
    if mobile:
        w, h = 480, 350
        c = [text(24, 40, label, 20, CYAN), text(24, 91, headline[0], 37, weight="700", extra='letter-spacing="-1"'),
             text(24, 135, headline[1], 37, weight="700", extra='letter-spacing="-1"'),
             service_layers(260, 204, .7) if secure else triage(245, 243, 1.05),
             text(24, 325, "ARCHITECTURE STUDY", 20, MUTED)]
    else:
        w, h = 960, 260
        c = [text(32, 43, label, 21, CYAN), text(32, 108, headline[0], 49, weight="700", extra='letter-spacing="-1.5"'),
             text(32, 165, headline[1], 49, weight="700", extra='letter-spacing="-1.5"'),
             text(32, 227, "ARCHITECTURE STUDY", 20, MUTED),
             service_layers(755, 83, 1) if secure else triage(745, 140, 1)]
    panel(f'{kind}{"-mobile" if mobile else ""}.svg', w, h, title + " — " + " ".join(headline), c)


def contact(mobile=False):
    w, h = (480, 195) if mobile else (960, 180)
    c = [line(28, 29, 84, 29, BLUE, 4),
         text(28, 85, "Let's build", 40 if mobile else 44, weight="700", extra='letter-spacing="-1"'),
         text(28, 136, "something thoughtful.", 36 if mobile else 44, CYAN, family=SERIF, extra='font-style="italic"')]
    if not mobile:
        c += [line(854, 116, 902, 68, CYAN, 2), line(870, 68, 902, 68, CYAN, 2), line(902, 68, 902, 100, CYAN, 2)]
    panel("contact-mobile.svg" if mobile else "contact.svg", w, h, "Connect with Richard Pham", c)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for mobile in (False, True):
        hero(mobile)
        crisis(mobile)
        project("threadsafe", mobile)
        project("rapidrelief", mobile)
        contact(mobile)
    print("Built 10 SVGs in assets/profile.")
