"""Build the profile's SVG assets in light and dark variants.

Run from the repository root:  python3 scripts/build_assets.py
Every SVG is self-contained (no external fonts, images or scripts) so GitHub
can serve it through its image proxy. Edit the copy or palette here, not in
the generated files.
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "light": dict(bg="#f4f1ea", panel="#ebe6da", ink="#1d1f1e", muted="#5f6661",
                  faint="#c9c3b5", sage="#5e7b6c", sage2="#9fb3a6", amber="#b97a32"),
    "dark": dict(bg="#1b1d1d", panel="#232626", ink="#ecebe6", muted="#a3aaa5",
                 faint="#3a3f3d", sage="#8fa89a", sage2="#5d7066", amber="#e0ad6b"),
}

SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"


def svg(w, h, title, desc, body, style=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">'
        f'<title id="t">{title}</title><desc id="d">{desc}</desc>'
        f"<style>{style}</style>{body}</svg>\n"
    )


def header(t):
    w, h = 1200, 440
    b = [f'<rect width="{w}" height="{h}" rx="20" fill="{t["bg"]}"/>']
    # Kicker and folio, editorial style
    b.append(f'<text x="64" y="76" font-family="{MONO}" font-size="15" letter-spacing="2.5" '
             f'fill="{t["muted"]}">HARISANKAR S  /  PRODUCT · DATA · INTERNET THINGS</text>')
    b.append(f'<text x="1136" y="76" text-anchor="end" font-family="{MONO}" font-size="15" '
             f'letter-spacing="2.5" fill="{t["muted"]}">GOA — Nº 01</text>')
    b.append(f'<line x1="64" y1="96" x2="1136" y2="96" stroke="{t["faint"]}" stroke-width="1"/>')
    # Headline
    b.append(f'<text x="60" y="188" font-family="{SANS}" font-size="78" font-weight="700" '
             f'letter-spacing="-2.5" fill="{t["ink"]}">Curiosity, shipped<tspan fill="{t["amber"]}">.</tspan></text>')
    b.append(f'<text x="64" y="236" font-family="{SERIF}" font-style="italic" font-size="23" '
             f'fill="{t["muted"]}">Tools for messy questions: what customers actually complain about,</text>')
    b.append(f'<text x="64" y="268" font-family="{SERIF}" font-style="italic" font-size="23" '
             f'fill="{t["muted"]}">when ads get too personal, and, occasionally, flowers.</text>')
    # A signal: thin carrier wave with dots riding on it
    y0, amp = 360, 34
    pts = []
    for i in range(0, 1073, 6):
        x = 64 + i
        pts.append(f"{x},{y0 + amp * math.sin(i / 1072 * 4 * math.pi):.1f}")
    b.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{t["faint"]}" stroke-width="1.5"/>')
    n = 38
    for k in range(n):
        x = 64 + k * (1072 / (n - 1))
        ph = (x - 64) / 1072 * 4 * math.pi
        y = y0 - amp * math.sin(ph + 0.9)
        r = 2.2 + 5.2 * (0.5 + 0.5 * math.cos(ph * 1.5)) ** 2
        col = t["amber"] if k % 9 == 4 else t["sage"]
        b.append(f'<circle class="p" style="animation-delay:{k * 0.11:.2f}s" cx="{x:.1f}" '
                 f'cy="{y:.1f}" r="{r:.1f}" fill="{col}"/>')
    # Easter egg: Morse for "HI" (.... ..), the only greeting on the page
    ex, ey = 1062, 424
    for j, gap in enumerate([0, 9, 18, 27, 45, 54]):
        b.append(f'<circle cx="{ex + gap}" cy="{ey}" r="2.2" fill="{t["amber"]}"/>')
    style = ("@keyframes pulse{0%,100%{opacity:1}50%{opacity:.35}}"
             ".p{animation:pulse 4.2s ease-in-out infinite}"
             "@media (prefers-reduced-motion:reduce){.p{animation:none}}")
    return svg(w, h, "Harisankar S — Curiosity, shipped.",
               "Editorial header. Headline: Curiosity, shipped. Subtitle: tools for messy questions — "
               "what customers actually complain about, when ads get too personal, and, occasionally, "
               "flowers. A row of dots rides a thin wave like a signal.", "".join(b), style)


def kiwadoi(t):
    """Thumbnail drawn from Kiwadoi's published survey means (1-7 scale, n=148)."""
    w, h = 1200, 750
    rel = [4.57, 4.68, 5.13, 4.79, 4.56]
    intr = [2.18, 2.98, 3.94, 4.45, 5.47]
    labels = ["Generic", "City", "Browsing", "Purchases", "All three"]
    x0, x1, yb, yt = 130, 1000, 600, 170  # plot area; y maps 1..7

    def X(i): return x0 + i * (x1 - x0) / 4
    def Y(v): return yb - (v - 1) / 6 * (yb - yt)

    b = [f'<rect width="{w}" height="{h}" fill="{t["panel"]}"/>']
    b.append(f'<text x="80" y="92" font-family="{MONO}" font-size="20" letter-spacing="2.5" '
             f'fill="{t["muted"]}">MEAN RATING, 1–7 · 148 PEOPLE · 740 RATINGS</text>')
    for v in range(1, 8):
        b.append(f'<line x1="{x0}" y1="{Y(v):.0f}" x2="{x1}" y2="{Y(v):.0f}" stroke="{t["faint"]}" stroke-width="1.5"/>')
        b.append(f'<text x="{x0 - 26}" y="{Y(v) + 7:.0f}" text-anchor="end" font-family="{MONO}" '
                 f'font-size="20" fill="{t["muted"]}">{v}</text>')
    for i, lab in enumerate(labels):
        b.append(f'<text x="{X(i):.0f}" y="{yb + 50}" text-anchor="middle" font-family="{SANS}" '
                 f'font-size="23" fill="{t["muted"]}">{lab}</text>')
        b.append(f'<text x="{X(i):.0f}" y="{yb + 82}" text-anchor="middle" font-family="{MONO}" '
                 f'font-size="18" fill="{t["muted"]}">L{i}</text>')
    for vals, col, name, dy in ((rel, t["sage"], "Relevance", -22), (intr, t["amber"], "Intrusion", 0)):
        pts = " ".join(f"{X(i):.0f},{Y(v):.0f}" for i, v in enumerate(vals))
        b.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="7" '
                 f'stroke-linejoin="round" stroke-linecap="round"/>')
        for i, v in enumerate(vals):
            b.append(f'<circle cx="{X(i):.0f}" cy="{Y(v):.0f}" r="11" fill="{col}"/>')
        b.append(f'<text x="{X(4) + 24:.0f}" y="{Y(vals[4]) + 8 + dy:.0f}" font-family="{SANS}" '
                 f'font-size="24" font-weight="700" fill="{col}">{name}</text>')
    xc, yc = X(3) + 0.27 * (X(4) - X(3)), Y(4.73)  # where the two lines cross
    b.append(f'<line x1="{xc:.0f}" y1="{Y(6.1):.0f}" x2="{xc:.0f}" y2="{yc - 18:.0f}" stroke="{t["muted"]}" '
             f'stroke-width="2" stroke-dasharray="3 6"/>')
    b.append(f'<text x="{xc:.0f}" y="{Y(6.1) - 14:.0f}" text-anchor="middle" font-family="{SERIF}" '
             f'font-style="italic" font-size="25" fill="{t["ink"]}">somewhere around here, it gets weird</text>')
    return svg(w, h, "Kiwadoi survey results",
               "Line chart of mean ratings across five ad personalization levels. Relevance stays near "
               "4.6 to 5.1 while intrusion climbs from 2.2 for generic ads to 5.5 when city, browsing "
               "and purchase data are combined.", "".join(b))


INTERESTS = [
    ("Product thinking", "Which problem deserves the next", "sprint, and how we'd know."),
    ("Applied AI", "Small models, run close to the", "data, limits written down."),
    ("Analytics", "Numbers that change a decision.", "The rest is decoration."),
    ("Consumer behaviour", "Why people click, and when they", "quietly stop trusting you."),
    ("Technology", "Ex-tester. I like breaking", "things before users do."),
    ("Creative experiments", "Built mostly to find out", "whether I could."),
]


def interests(t):
    w, h = 1200, 372
    b = [f'<rect width="{w}" height="{h}" rx="20" fill="{t["bg"]}"/>']
    cw, ch, ox, oy = (1072 + 28) / 3, 160, 64, 42
    for k, (name, l1, l2) in enumerate(INTERESTS):
        c, r = k % 3, k // 3
        x, y = ox + c * cw, oy + r * ch
        b.append(f'<line x1="{x:.0f}" y1="{y}" x2="{x + cw - 28:.0f}" y2="{y}" stroke="{t["ink"]}" stroke-width="2"/>')
        b.append(f'<text x="{x:.0f}" y="{y + 36}" font-family="{MONO}" font-size="15" '
                 f'fill="{t["amber"]}">{k + 1:02d}</text>')
        b.append(f'<text x="{x + 40:.0f}" y="{y + 37}" font-family="{SANS}" font-size="24" '
                 f'font-weight="700" letter-spacing="-0.4" fill="{t["ink"]}">{name}</text>')
        for j, line in enumerate((l1, l2)):
            b.append(f'<text x="{x + 40:.0f}" y="{y + 76 + j * 27}" font-family="{SERIF}" '
                     f'font-style="italic" font-size="19" fill="{t["muted"]}">{line}</text>')
    desc = "Six interests: " + "; ".join(f"{n} — {a} {b2}" for n, a, b2 in INTERESTS)
    return svg(w, h, "Currently overthinking", desc, "".join(b))


def footer(t):
    w, h = 1200, 200
    b = [f'<rect width="{w}" height="{h}" rx="20" fill="{t["bg"]}"/>']
    b.append(f'<text x="600" y="98" text-anchor="middle" font-family="{SANS}" font-size="38" '
             f'font-weight="700" letter-spacing="-1" fill="{t["ink"]}">No particular niche. '
             f'Just good problems<tspan fill="{t["amber"]}">.</tspan></text>')
    b.append(f'<text x="600" y="144" text-anchor="middle" font-family="{MONO}" font-size="15" '
             f'letter-spacing="2" fill="{t["muted"]}">END OF ISSUE Nº 01 · NEXT ISSUE WHEN SOMETHING ESCALATES</text>')
    return svg(w, h, "No particular niche. Just good problems.",
               "Closing line: No particular niche. Just good problems. End of issue number one; "
               "next issue when something escalates.", "".join(b))


def main():
    OUT.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        for name, fn in (("header", header), ("kiwadoi", kiwadoi), ("interests", interests), ("footer", footer)):
            (OUT / f"{name}-{mode}.svg").write_text(fn(t), encoding="utf-8")


if __name__ == "__main__":
    main()
