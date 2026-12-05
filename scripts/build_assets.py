"""Build the profile's SVG assets in light and dark variants.

Run from the repository root:  python3 scripts/build_assets.py

Every SVG is self-contained (no external fonts, images or scripts) so GitHub
can serve it through its image proxy. Edit the copy or palette here, not in
the generated files. Canvases are deliberately narrow (900 px) with large type
so the text stays readable when GitHub shrinks them on a phone
(roughly 11-12 px for body text at a 300 px column).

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


def svg(w, h, title, desc, body, style=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">'
        f'<title id="t">{title}</title><desc id="d">{desc}</desc>'
        f"<style>{style}</style>{body}</svg>\n"
    )


def header(t):
    W, h = 840, 300
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="{t["bg"]}"/>']
    b.append(f'<text x="40" y="46" font-family="{MONO}" font-size="18" letter-spacing="2" '
             f'fill="{t["muted"]}">HARISANKAR S / THINGS I BUILT</text>')
    b.append(f'<text x="800" y="46" text-anchor="end" font-family="{MONO}" font-size="18" '
             f'letter-spacing="2" fill="{t["muted"]}">GOA / Nº 02</text>')
    b.append(f'<line x1="40" y1="64" x2="800" y2="64" stroke="{t["faint"]}" stroke-width="1"/>')
    b.append(f'<text x="36" y="150" font-family="{SANS}" font-size="86" font-weight="700" '
             f'letter-spacing="-3" fill="{t["ink"]}">Curiosity, shipped<tspan fill="{t["amber"]}">.</tspan></text>')
    for k, line in enumerate(("Mostly tools for messy business questions.", "Occasionally, flowers.")):
        b.append(f'<text x="40" y="{198 + k * 38}" font-family="{SERIF}" font-style="italic" '
                 f'font-size="32" fill="{t["muted"]}">{line}</text>')
    # A signal: dots riding a thin carrier wave
    y0, amp, x0, span = 272, 9, 40, 680
    pts = " ".join(f"{x0 + i},{y0 + amp * math.sin(i / span * 4 * math.pi):.1f}" for i in range(0, span + 1, 5))
    b.append(f'<polyline points="{pts}" fill="none" stroke="{t["faint"]}" stroke-width="1.5"/>')
    n = 28
    for k in range(n):
        x = x0 + k * span / (n - 1)
        ph = (x - x0) / span * 4 * math.pi
        y = y0 - amp * math.sin(ph + 0.9)
        r = 1.8 + 3.4 * (0.5 + 0.5 * math.cos(ph * 1.5)) ** 2
        col = t["amber"] if k % 7 == 3 else t["sage"]
        b.append(f'<circle class="p" style="animation-delay:{k * 0.13:.2f}s" cx="{x:.1f}" '
                 f'cy="{y:.1f}" r="{r:.1f}" fill="{col}"/>')
    # Easter egg: Morse for "HI" (.... ..), the only greeting on the page
    for gap in (0, 9, 18, 27, 45, 54):
        b.append(f'<circle cx="{746 + gap}" cy="{y0}" r="2.4" fill="{t["amber"]}"/>')
    style = ("@keyframes pulse{0%,100%{opacity:1}50%{opacity:.35}}"
             ".p{animation:pulse 4.2s ease-in-out infinite}"
             "@media (prefers-reduced-motion:reduce){.p{animation:none}}")
    return svg(W, h, "Harisankar S: Curiosity, shipped.",
               "Editorial header. Headline: Curiosity, shipped. Subtitle: Mostly tools for messy business "
               "questions. Occasionally, flowers. A row of dots rides a thin wave like a signal.",
               "".join(b), style)


def footer(t):
    W, h = 760, 138
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="{t["bg"]}"/>']
    b.append(f'<line x1="40" y1="24" x2="720" y2="24" stroke="{t["faint"]}" stroke-width="1"/>')
    b.append(f'<text x="40" y="74" font-family="{SANS}" font-size="36" font-weight="700" '
             f'letter-spacing="-0.8" fill="{t["ink"]}">More things in the making<tspan fill="{t["amber"]}">.</tspan></text>')
    b.append(f'<text x="40" y="112" font-family="{SERIF}" font-style="italic" font-size="28" '
             f'fill="{t["muted"]}">Subject to curiosity and available RAM.</text>')
    # three dots, the "loading" kind
    for k in range(3):
        b.append(f'<circle class="p" style="animation-delay:{k * 0.35:.2f}s" cx="{688 + k * 16}" cy="64" '
                 f'r="5" fill="{t["amber"] if k == 2 else t["sage"]}"/>')
    style = ("@keyframes pulse{0%,100%{opacity:1}50%{opacity:.25}}"
             ".p{animation:pulse 1.6s ease-in-out infinite}"
             "@media (prefers-reduced-motion:reduce){.p{animation:none}}")
    return svg(W, h, "More things in the making.",
               "Closing note: More things in the making. Subject to curiosity and available RAM.",
               "".join(b), style)


def main():
    OUT.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        for name, fn in (("header", header), ("footer", footer)):
            (OUT / f"{name}-{mode}.svg").write_text(fn(t), encoding="utf-8")


if __name__ == "__main__":
    main()
