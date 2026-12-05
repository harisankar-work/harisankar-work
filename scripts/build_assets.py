"""Build the profile's SVG assets in light and dark variants.

Run from the repository root:  python3 scripts/build_assets.py

Every SVG is self-contained (no external fonts, images or scripts) so GitHub
can serve it through its image proxy. Edit the copy or palette here, not in
the generated files. Canvases are deliberately narrow (900 px) with large type
so the text stays readable when GitHub shrinks them on a phone.

Screenshots in assets/ are not generated here. They are 1200 x 750 (16:10)
JPEGs captured from each app:
  soochana-light.jpg / soochana-dark.jpg  docs/screenshots/prioritization-light.png
                                          and issues-dark.png in the soochana repo
  kiwadoi-light.jpg / kiwadoi-dark.jpg    local run of personalised-threshold main,
                                          "Creepy retargeting ad" example analysed
  bouquet.jpg                             local run of the bouquet repo (lilies),
                                          cropped to the card's title and flowers
  mixtape.jpg                             local run of mixtape-fm-python (Streamlit),
                                          cropped to the heading, form and CD preview
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "light": dict(bg="#f4f1ea", ink="#1d1f1e", muted="#5f6661", faint="#c9c3b5",
                  sage="#5e7b6c", amber="#b97a32"),
    "dark": dict(bg="#1b1d1d", ink="#ecebe6", muted="#a3aaa5", faint="#3a3f3d",
                 sage="#8fa89a", amber="#e0ad6b"),
}

SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"
W = 900


def svg(h, title, desc, body, style=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" '
        f'viewBox="0 0 {W} {h}" role="img" aria-labelledby="t d">'
        f'<title id="t">{title}</title><desc id="d">{desc}</desc>'
        f"<style>{style}</style>{body}</svg>\n"
    )


def header(t):
    h = 262
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="{t["bg"]}"/>']
    b.append(f'<text x="44" y="46" font-family="{MONO}" font-size="16" letter-spacing="2" '
             f'fill="{t["muted"]}">HARISANKAR S / THINGS I BUILT</text>')
    b.append(f'<text x="856" y="46" text-anchor="end" font-family="{MONO}" font-size="16" '
             f'letter-spacing="2" fill="{t["muted"]}">GOA / Nº 02</text>')
    b.append(f'<line x1="44" y1="62" x2="856" y2="62" stroke="{t["faint"]}" stroke-width="1"/>')
    b.append(f'<text x="40" y="150" font-family="{SANS}" font-size="88" font-weight="700" '
             f'letter-spacing="-3" fill="{t["ink"]}">Curiosity, shipped<tspan fill="{t["amber"]}">.</tspan></text>')
    b.append(f'<text x="44" y="194" font-family="{SERIF}" font-style="italic" font-size="27" '
             f'fill="{t["muted"]}">Mostly tools for messy business questions. Occasionally, flowers.</text>')
    # A signal: dots riding a thin carrier wave
    y0, amp, x0, span = 232, 11, 44, 740
    pts = " ".join(f"{x0 + i},{y0 + amp * math.sin(i / span * 4 * math.pi):.1f}" for i in range(0, span + 1, 5))
    b.append(f'<polyline points="{pts}" fill="none" stroke="{t["faint"]}" stroke-width="1.5"/>')
    n = 30
    for k in range(n):
        x = x0 + k * span / (n - 1)
        ph = (x - x0) / span * 4 * math.pi
        y = y0 - amp * math.sin(ph + 0.9)
        r = 1.8 + 3.6 * (0.5 + 0.5 * math.cos(ph * 1.5)) ** 2
        col = t["amber"] if k % 7 == 3 else t["sage"]
        b.append(f'<circle class="p" style="animation-delay:{k * 0.13:.2f}s" cx="{x:.1f}" '
                 f'cy="{y:.1f}" r="{r:.1f}" fill="{col}"/>')
    # Easter egg: Morse for "HI" (.... ..), the only greeting on the page
    for gap in (0, 9, 18, 27, 45, 54):
        b.append(f'<circle cx="{802 + gap}" cy="{y0}" r="2.4" fill="{t["amber"]}"/>')
    style = ("@keyframes pulse{0%,100%{opacity:1}50%{opacity:.35}}"
             ".p{animation:pulse 4.2s ease-in-out infinite}"
             "@media (prefers-reduced-motion:reduce){.p{animation:none}}")
    return svg(h, "Harisankar S: Curiosity, shipped.",
               "Editorial header. Headline: Curiosity, shipped. Subtitle: Mostly tools for messy business "
               "questions. Occasionally, flowers. A row of dots rides a thin wave like a signal.",
               "".join(b), style)


QUESTIONS = [
    ("PRODUCT", "Which complaint deserves", "the next sprint?"),
    ("CONSUMER BEHAVIOUR", "When does “helpful”", "start to feel creepy?"),
    ("APPLIED AI", "Does this need a server,", "or will a browser do?"),
    ("ANALYTICS", "What would this number", "actually change?"),
]


def questions(t):
    h = 272
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="{t["bg"]}"/>']
    cw, ch, ox, oy = 416, 114, 44, 28
    for k, (tag, l1, l2) in enumerate(QUESTIONS):
        x, y = ox + (k % 2) * cw, oy + (k // 2) * (ch + 10)
        b.append(f'<line x1="{x}" y1="{y}" x2="{x + cw - 20}" y2="{y}" stroke="{t["ink"]}" stroke-width="2"/>')
        b.append(f'<text x="{x}" y="{y + 28}" font-family="{MONO}" font-size="15" letter-spacing="1.5" '
                 f'fill="{t["amber"]}">{k + 1:02d} / {tag}</text>')
        for j, line in enumerate((l1, l2)):
            b.append(f'<text x="{x}" y="{y + 64 + j * 33}" font-family="{SANS}" font-size="28" '
                     f'font-weight="700" letter-spacing="-0.5" fill="{t["ink"]}">{line}</text>')
    desc = "Four questions. " + " ".join(f"{tag.title()}: {a} {c}" for tag, a, c in QUESTIONS)
    return svg(h, "Currently overthinking", desc, "".join(b))


def footer(t):
    h = 112
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="{t["bg"]}"/>']
    b.append(f'<text x="450" y="58" text-anchor="middle" font-family="{SANS}" font-size="31" '
             f'font-weight="700" letter-spacing="-0.6" fill="{t["ink"]}">No niche yet, just problems '
             f'I couldn&#8217;t leave alone<tspan fill="{t["amber"]}">.</tspan></text>')
    b.append(f'<text x="450" y="88" text-anchor="middle" font-family="{MONO}" font-size="15" '
             f'letter-spacing="2" fill="{t["muted"]}">END OF ISSUE Nº 02 · NEXT ONE WHEN SOMETHING ESCALATES</text>')
    return svg(h, "No niche yet, just problems I couldn't leave alone.",
               "Closing line: No niche yet, just problems I couldn't leave alone. End of issue number two; "
               "next one when something escalates.", "".join(b))


def main():
    OUT.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        for name, fn in (("header", header), ("questions", questions), ("footer", footer)):
            (OUT / f"{name}-{mode}.svg").write_text(fn(t), encoding="utf-8")


if __name__ == "__main__":
    main()
