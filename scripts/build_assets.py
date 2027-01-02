"""Draws the profile graphics as plain SVG, in light and dark. Run: python scripts/build_assets.py"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
THEMES = {
    "light": dict(bg="#f6f8fa", card="#ffffff", line="#d1d9e0", ink="#1f2328", dim="#59636e", a="#0969da", ok="#1a7f37", warn="#bc4c00"),
    "dark": dict(bg="#151b23", card="#0d1117", line="#3d444d", ink="#f0f6fc", dim="#9198a1", a="#4493f8", ok="#3fb950", warn="#f0883e"),
}


def text(x, y, s, fill, size=17, weight=500, anchor="middle", font=SANS):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" font-family="{font}">{s}</text>'


def box(x, y, w, h, t, stroke=None, fill=None, r=10):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill or t["card"]}" stroke="{stroke or t["line"]}" stroke-width="1.5"/>'


def node(x, y, w, label, t, color=None, h=50):
    return box(x, y, w, h, t, color) + text(x + w / 2, y + h / 2 + 6, label, color or t["ink"])


def path(d, t, color=None):
    return f'<path d="{d}" fill="none" stroke="{color or t["dim"]}" stroke-width="2" stroke-linecap="round"/>'


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
            f"<title>{title}</title>{body}</svg>\n")


def hero(t):
    """Name banner. The dots on the right are a wave, drawn as a halftone."""
    edge = t["line"] if t is THEMES["dark"] else "#0b2447"
    b = ('<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a1a33"/>'
         '<stop offset="0.6" stop-color="#0f2f5c"/><stop offset="1" stop-color="#15508f"/></linearGradient></defs>'
         f'<rect x="1" y="1" width="998" height="298" rx="18" fill="url(#g)" stroke="{edge}" stroke-width="1.5"/>')
    for col in range(25):
        for row in range(14):
            x, y = 560 + col * 17.5, 32 + row * 18
            crest = 150 - 70 * math.sin((24 - col) / 24 * math.pi * 1.7 - 0.9)
            near = math.exp(-((y - crest) / 48) ** 2)
            fade = min(1, col / 9)
            b += f'<circle cx="{x:.1f}" cy="{y}" r="{1.3 + 5.2 * near * fade:.1f}" fill="#7cc4ff" opacity="{(0.10 + 0.80 * near) * fade:.2f}"/>'
    b += text(48, 104, "Adwait Desai", "#ffffff", 62, 700, "start")
    b += text(50, 146, "Software and AI Engineer", "#7cc4ff", 27, 600, "start")
    b += text(50, 190, "I build AI systems that check their facts,", "#dbe9f9", 20, 400, "start")
    b += text(50, 217, "and the backends that keep them running.", "#dbe9f9", 20, 400, "start")
    x = 50
    for label in ("M.S. CS, CU Boulder", "Graduating May 2027"):
        w = len(label) * 8.3 + 30
        b += f'<rect x="{x}" y="241" width="{w:.0f}" height="32" rx="16" fill="#ffffff" fill-opacity="0.12"/>'
        b += text(x + w / 2, 262, label, "#ffffff", 15, 600)
        x += w + 10
    return svg(1000, 300, b, "Adwait Desai, Software and AI Engineer")


def frontdoor(t):
    return (path("M150 120H190 M310 120H335V75H360 M335 120V165H360", t)
            + node(30, 95, 120, "Caller", t) + node(190, 95, 120, "Verified?", t, t["a"])
            + node(360, 50, 140, "Offer a bed", t, t["ok"]) + node(360, 140, 140, "Get a person", t, t["warn"]))


def drift(t):
    b = path("M120 75H155 M265 75H300 M410 75H440", t)
    for x, w, s, c in [(30, 90, "API", None), (155, 110, "Pub/Sub", None), (300, 110, "Worker", t["a"]), (440, 70, "DB", None)]:
        b += node(x, 50, w, s, t, c)
    pts = [172, 168, 174, 166, 171, 165, 170, 158, 160, 146, 150, 138, 142, 130]
    d = "M" + " L".join(f"{30 + i * 36.9:.0f} {y + 14}" for i, y in enumerate(pts))
    return b + f'<path d="M30 162H510" stroke="{t["warn"]}" stroke-width="1.5" stroke-dasharray="5 5"/>' + path(d, t, t["a"])


def music(t):
    b = node(30, 95, 100, "song.mp3", t) + node(185, 95, 110, "Demucs", t, t["a"]) + path("M130 120H185 M295 120H325", t)
    amps = [6, 12, 20, 14, 24, 10, 18, 26, 12, 20, 8, 16]
    for r, (name, c) in enumerate([("vocals", t["a"]), ("drums", t["warn"]), ("bass", t["ok"]), ("other", t["dim"])]):
        y = 48 + r * 48
        b += path(f"M325 120V{y}H335", t, t["line"]) + text(345, y + 6, name, t["ink"], 16, 500, "start")
        for i in range(12):
            h = amps[(i * (r + 2) + r) % 12]
            b += f'<rect x="{408 + i * 9}" y="{y - h / 2}" width="5" height="{h}" rx="2.5" fill="{c}"/>'
    return b


def kanban(t):
    b = ""
    for i, (name, n) in enumerate([("To do", 3), ("Doing", 2), ("Review", 1), ("Done", 2)]):
        x = 30 + i * 123
        b += text(x + 2, 44, name, t["dim"], 16, 600, "start")
        for k in range(n):
            c = {0: t["line"], 1: t["a"], 2: t["warn"], 3: t["ok"]}[i]
            b += box(x, 58 + k * 54, 111, 44, t, c if k == 0 else None, r=8)
            b += f'<rect x="{x + 12}" y="{72 + k * 54}" width="{70 - k * 12}" height="6" rx="3" fill="{t["dim"]}"/><rect x="{x + 12}" y="{84 + k * 54}" width="36" height="6" rx="3" fill="{t["line"]}"/>'
    return b


def talent(t):
    b = ""
    for i, (score, label, c, tag) in enumerate([(92, "Shortlist", t["ok"], "skills match"), (64, "Review", t["a"], "one skill missing"), (38, "Reject", t["warn"], "low overall fit")]):
        y = 24 + i * 66
        b += box(30, y, 480, 58, t)
        b += f'<circle cx="60" cy="{y + 29}" r="13" fill="{t["line"]}"/>'
        b += f'<rect x="86" y="{y + 15}" width="190" height="8" rx="4" fill="{t["line"]}"/><rect x="86" y="{y + 15}" width="{190 * score / 100:.0f}" height="8" rx="4" fill="{c}"/>'
        b += text(86, y + 45, "Why: " + tag, t["dim"], 15, 400, "start") + text(310, y + 35, score, t["ink"], 20, 700)
        b += text(494, y + 35, label, c, 17, 600, "end")
    return b


def eurosat(t):
    names = ["Crop", "Forest", "Grass", "Highway", "Industry", "Pasture", "Orchard", "Homes", "River", "Sea"]
    cols = ["#d4a72c", "#1a7f37", "#7fb069", "#8b949e", "#a475f9", "#a3c76d", "#c69026", "#e16f24", "#218bff", "#0550ae"]
    b = ""
    for i, (n, c) in enumerate(zip(names, cols)):
        x, y = 30 + (i % 5) * 99, 30 + (i // 5) * 98
        for k in range(16):
            o = [1, .75, .9, .6, .8, .95, .65, .85][(k * 5 + i * 3 + k // 4) % 8]
            b += f'<rect x="{x + (k % 4) * 21}" y="{y + (k // 4) * 15}" width="21" height="15" fill="{c}" opacity="{o}"/>'
        b += text(x + 42, y + 80, n, t["dim"], 15)
    return b


# Days after Sept 2, 2026 on which each milestone was delivered, and which ones opened a new project.
DAYS = [1, 8, 8, 8, 9, 13, 15, 15, 20, 21, 23, 29, 30, 33, 34, 36, 40, 44, 46, 48, 51, 53, 54, 56, 58, 58, 61, 64, 64, 68, 68, 68]
STARTS = [1, 6, 12, 19, 27]


def milestones(t):
    """Running total of milestones, as a step line."""
    X = lambda day: 60 + day * 12.6
    Y = lambda n: 350 - n * 7.4
    b = text(20, 38, "32 milestones in 10 weeks, at least one every week", t["ink"], 27, 700, "start")
    b += text(20, 68, "Five projects, September to November 2026. Each one started by measuring, before any building.", t["dim"], 17, 400, "start")
    for n in (0, 10, 20, 30):
        b += f'<path d="M60 {Y(n):.1f}H960" stroke="{t["line"]}" stroke-width="1"/>' + text(48, Y(n) + 6, n, t["dim"], 16, 400, "end")
    d = f"M{X(0):.1f} {Y(0):.1f}"
    for n, day in enumerate(DAYS, 1):
        d += f"H{X(day):.1f}V{Y(n):.1f}"
    d += f"H{X(69):.1f}"
    b += f'<path d="{d}V{Y(0):.1f}Z" fill="{t["a"]}" opacity="0.10"/>'
    b += f'<path d="{d}" fill="none" stroke="{t["a"]}" stroke-width="3" stroke-linejoin="round"/>'
    for n, day in enumerate(DAYS, 1):
        new = n in STARTS
        b += f'<circle cx="{X(day):.1f}" cy="{Y(n):.1f}" r="{8 if new else 4.5}" fill="{t["warn"] if new else t["a"]}" stroke="{t["card"]}" stroke-width="2"/>'
    b += text(X(69) + 10, Y(32) + 9, "32", t["ink"], 26, 700, "start")
    for day, name in ((0, "September"), (29, "October"), (60, "November")):
        b += text(X(day), 378, name, t["dim"], 16, 400, "start")
    b += f'<circle cx="28" cy="409" r="8" fill="{t["warn"]}"/>' + text(44, 415, "New project: measure first", t["ink"], 16, 500, "start")
    b += f'<circle cx="270" cy="409" r="4.5" fill="{t["a"]}"/>' + text(284, 415, "Phase or deploy sent for review. Fixes and docs are not counted.", t["ink"], 16, 500, "start")
    return svg(1000, 430, b, "32 milestones delivered in 10 weeks, at least one every week, across five projects")


COVERS = dict(frontdoor=("Front Door: a caller's request is verified before a bed is offered", frontdoor),
              drift=("Drift detection: API to Pub/Sub to worker to database", drift),
              music=("Music separation: one song split into four stems", music),
              nextplay=("Next Play: a four-column task board", kanban),
              talent=("Talent screening: each candidate's score comes with a reason", talent),
              eurosat=("EuroSAT: ten land cover classes", eurosat))

OUT.mkdir(exist_ok=True)
for name, t in THEMES.items():
    (OUT / f"banner-{name}.svg").write_text(hero(t))
    (OUT / f"milestones-{name}.svg").write_text(milestones(t))
    for key, (title, fn) in COVERS.items():
        bg = f'<rect width="540" height="240" rx="14" fill="{t["bg"]}"/>'
        (OUT / f"{key}-{name}.svg").write_text(svg(540, 240, bg + fn(t), title))
