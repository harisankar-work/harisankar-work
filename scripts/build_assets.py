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
  optima-light.jpg / optima-dark.jpg      local production build of Optima main, product-mix
                                          example solved, Visualize tab, theme set in settings
  bouquet.jpg                             local run of the bouquet repo (lilies),
                                          cropped to the card's title and flowers
  mixtape.jpg                             docs/screenshots/studio.jpg in the mixtape-fm-python
                                          repo (Next.js rebuild), top 1440 x 900 crop
  stampsie.jpg                            docs/landing-light.png in the stampsie repo
  lumen.jpg                               docs/desktop.png in the lumen repo
  scorecard.jpg                           reports/figures/dashboard_3_decision.png in the
                                          credit-risk-scorecard repo (1200 x 673)
The SportIQ card is generated here; its numbers come from that repo's README.
"""

import math
import random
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
    W, h = 840, 272
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="{t["bg"]}"/>']
    b.append(f'<text x="40" y="46" font-family="{MONO}" font-size="18" letter-spacing="2" '
             f'fill="{t["muted"]}">PORTFOLIO / CASE FILES</text>')
    b.append(f'<text x="800" y="46" text-anchor="end" font-family="{MONO}" font-size="18" '
             f'letter-spacing="2" fill="{t["muted"]}">GOA / Nº 03</text>')
    b.append(f'<line x1="40" y1="64" x2="800" y2="64" stroke="{t["faint"]}" stroke-width="1"/>')
    b.append(f'<text class="h" x="36" y="150" font-family="{SANS}" font-size="86" font-weight="700" '
             f'letter-spacing="-3" fill="{t["ink"]}">Harisankar S<tspan fill="{t["amber"]}">.</tspan></text>')
    for k, line in enumerate(("Product and business analysis, backed by data.",)):
        b.append(f'<text x="40" y="{198 + k * 38}" font-family="{SERIF}" font-style="italic" '
                 f'font-size="32" fill="{t["muted"]}">{line}</text>')
    # A signal: dots riding a thin carrier wave
    y0, amp, x0, span = 242, 9, 40, 680
    pts = " ".join(f"{x0 + i},{y0 + amp * math.sin(i / span * 4 * math.pi):.1f}" for i in range(0, span + 1, 5))
    b.append(f'<polyline points="{pts}" fill="none" stroke="{t["faint"]}" stroke-width="1.5"/>')
    n = 28
    rng = random.Random(7)  # fixed seed, so rebuilding gives the same file
    for k in range(n):
        x = x0 + k * span / (n - 1)
        ph = (x - x0) / span * 4 * math.pi
        y = y0 - amp * math.sin(ph + 0.9)
        r = 1.8 + 3.4 * (0.5 + 0.5 * math.cos(ph * 1.5)) ** 2
        col = t["amber"] if k % 7 == 3 else t["sage"]
        # Each dot starts somewhere in the mess and settles on the line
        dx, dy = rng.uniform(40, 800) - x, rng.uniform(84, 258) - y
        b.append(f'<circle class="p" style="--x:{dx:.0f}px;--y:{dy:.0f}px;'
                 f'animation-delay:{k * 0.03:.2f}s,{3 + k * 0.13:.2f}s" cx="{x:.1f}" '
                 f'cy="{y:.1f}" r="{r:.1f}" fill="{col}"/>')
    # Easter egg: Morse for "HI" (.... ..), the only greeting on the page
    for gap in (0, 9, 18, 27, 45, 54):
        b.append(f'<circle cx="{746 + gap}" cy="{y0}" r="2.4" fill="{t["amber"]}"/>')
    style = ("@keyframes settle{0%,18%{transform:translate(var(--x),var(--y))}100%{transform:none}}"
             "@keyframes pulse{0%,100%{opacity:1}50%{opacity:.35}}"
             "@keyframes rise{from{opacity:0}to{opacity:1}}"
             ".p{animation:settle 2.2s cubic-bezier(.3,.8,.3,1) backwards,pulse 4.2s ease-in-out infinite}"
             ".h{animation:rise 1.2s ease-out .5s backwards}"
             "@media (prefers-reduced-motion:reduce){.p,.h{animation:none}}")
    return svg(W, h, "Harisankar S: Product and business analysis, backed by data.",
               "Editorial header. Headline: Harisankar S. Subtitle: Product and business analysis, "
               "backed by data. Scattered dots settle onto a thin wave, like a signal found in noise.",
               "".join(b), style)


def footer(t):
    W, h = 760, 156
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="{t["bg"]}"/>']
    b.append(f'<text x="28" y="25" font-family="{MONO}" font-size="15" letter-spacing="1.3" fill="{t["muted"]}">END OF FILE</text>')
    b.append(f'<text x="732" y="25" text-anchor="end" font-family="{MONO}" font-size="15" letter-spacing="1.3" fill="{t["muted"]}">STATUS: ONGOING</text>')
    b.append(f'<line x1="28" y1="36" x2="732" y2="36" stroke="{t["faint"]}"/>')
    b.append(f'<text x="380" y="79" text-anchor="middle" font-family="{SANS}" font-size="34" font-weight="700" fill="{t["ink"]}">More things in the making<tspan fill="{t["amber"]}">.</tspan></text>')
    b.append(f'<text x="380" y="110" text-anchor="middle" font-family="Georgia, serif" font-size="23" font-style="italic" fill="{t["muted"]}">Thanks for reading.</text>')
    for i in range(45):
        b.append(f'<circle cx="{28 + i * 16}" cy="{136 + round(5 * math.sin(i * .35))}" r="{2.4 if i % 7 == 0 else 1.5}" fill="{t["amber"] if i % 7 == 0 else t["sage"]}"/>')
    return svg(W, h, "More things in the making.",
               "Thanks for reading.", "".join(b))


def sportiq(t):
    W, h = 800, 500
    rows = (("90%", "of people found"), ("94%", "of checks had a box on the person"),
            ("74%", "of checks kept the same track number"))
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="{t["bg"]}"/>']
    b.append(f'<text x="40" y="58" font-family="{MONO}" font-size="24" letter-spacing="2" '
             f'fill="{t["muted"]}">SPORTIQ / HOW WELL IT WORKS</text>')
    b.append(f'<line x1="40" y1="82" x2="760" y2="82" stroke="{t["faint"]}"/>')
    for k, (num, label) in enumerate(rows):
        y = 160 + k * 130
        col = t["amber"] if k == 2 else t["sage"]
        b.append(f'<text x="38" y="{y}" font-family="{SANS}" font-size="72" font-weight="700" '
                 f'letter-spacing="-2" fill="{t["ink"]}">{num}</text>')
        b.append(f'<text x="205" y="{y - 6}" font-family="{SERIF}" font-style="italic" '
                 f'font-size="31" fill="{t["muted"]}">{label}</text>')
        b.append(f'<rect x="40" y="{y + 22}" width="720" height="10" rx="5" fill="{t["faint"]}"/>')
        b.append(f'<rect x="40" y="{y + 22}" width="{7.2 * int(num[:-1]):.0f}" height="10" rx="5" fill="{col}"/>')
    return svg(W, h, "SportIQ test results", "90% of people found. A box on the person at 94% of checks. "
               "The same track number kept at 74% of checks.", "".join(b))


# Case scenes: question on the left, a small looping illustration on the right.
# The resting state of every drawing is the finished picture, so it still makes
# sense with animation turned off. The art area is x 530-800, y 84-270.
CASES = {
    "soochana": ("01", "Soochana", ("Which customer", "complaint should a", "product team fix first?"), "Shipped"),
    "scorecard": ("02", "Credit risk scorecard", ("Where should", "a lender draw", "the line?"), "Cuts loss by 20%"),
    "kiwadoi": ("03", "Kiwadoi", ("When does a helpful", "ad become a", "creepy one?"), "148 people surveyed"),
    "optima": ("04", "Optima", ("What if a solver", "showed its", "working?"), "Cross-checked"),
    "sportiq": ("05", "SportIQ", ("How much can", "football footage", "really tell you?"), "Runs on a normal CPU"),
    "lumen": ("06", "Lumen", ("Can Windows 11", "feel lighter?"), "One 1.8 MB exe"),
}


def label(t, x, y, text, anchor="start", size=17, fill=None):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{MONO}" font-size="{size}" '
            f'fill="{fill or t["muted"]}">{text}</text>')


def art_soochana(t):
    """Scattered reviews sort themselves into ranked issues."""
    rng, b = random.Random(4), []
    for row, count in enumerate((8, 6, 4, 2)):
        y = 116 + row * 42
        for k in range(count):
            x = 540 + k * 32
            dx, dy, a = rng.uniform(535, 770) - x, rng.uniform(90, 250) - y, rng.uniform(-50, 50)
            b.append(f'<path class="m" style="--x:{dx:.0f}px;--y:{dy:.0f}px;--a:{a:.0f}deg;animation-delay:{(row * 8 + k) * .025:.2f}s" '
                     f'd="M{x + 4} {y}h18a4 4 0 0 1 4 4v11a4 4 0 0 1-4 4h-11l-6 6v-6h-1a4 4 0 0 1-4-4v-11a4 4 0 0 1 4-4z" '
                     f'fill="{t["amber"] if row == 0 else t["sage"]}" opacity="{1 - row * .17:.2f}"/>')
    b.append(label(t, 540, 102, "FIX FIRST", fill=t["amber"]))
    return "".join(b), ("@keyframes sort{0%,12%,100%{transform:translate(var(--x),var(--y)) rotate(var(--a))}"
                        "34%,88%{transform:none}}.m{transform-box:fill-box;transform-origin:center;"
                        "animation:sort 10s cubic-bezier(.4,0,.2,1) infinite}")


def art_scorecard(t):
    """100 loans, sorted by risk. The line falls after the 89th."""
    b = []
    for k in range(100):
        col, row = divmod(k, 10)
        x, y, cut = 540 + col * 18 + (16 if k >= 89 else 0), 98 + row * 18, k >= 89
        b.append(f'<circle {"class=c " if cut else ""}cx="{x}" cy="{y}" r="6" '.replace("class=c", 'class="c"') +
                 f'fill="{t["amber"] if cut else t["sage"]}"/>')
    b.append(f'<path class="l" pathLength="1" d="M710 86V251H692V274" fill="none" stroke="{t["ink"]}" stroke-width="2.5"/>')
    b.append(f'<text x="746" y="136" font-family="{SANS}" font-size="30" font-weight="700" fill="{t["ink"]}">89%</text>')
    b.append(label(t, 746, 158, "approve", size=14))
    return "".join(b), ("@keyframes draw{0%,8%,100%{stroke-dashoffset:1}28%,90%{stroke-dashoffset:0}}"
                        "@keyframes cut{0%,24%,100%{transform:translateX(-16px)}40%,90%{transform:none}}"
                        ".l{stroke-dasharray:1;animation:draw 9s ease-in-out infinite}"
                        ".c{animation:cut 9s ease-in-out infinite}")


def art_kiwadoi(t):
    """The more an ad knows, the wider the eye opens."""
    b = [f'<g class="e"><path d="M545 158Q665 60 785 158Q665 256 545 158Z" fill="none" stroke="{t["ink"]}" stroke-width="4"/>'
         f'<g class="i"><circle cx="665" cy="158" r="38" fill="{t["amber"]}"/><circle cx="665" cy="158" r="17" fill="{t["bg"]}"/>'
         f'<circle cx="677" cy="146" r="6" fill="{t["ink"]}"/></g></g>']
    b.append(f'<line x1="565" y1="246" x2="765" y2="246" stroke="{t["faint"]}" stroke-width="2"/>')
    for k in range(5):
        x = 565 + k * 50
        b.append(f'<circle cx="{x}" cy="246" r="7" fill="{t["faint"]}"/>'
                 f'<circle class="k k{k}" cx="{x}" cy="246" r="7" fill="{t["amber"] if k == 4 else t["sage"]}"/>')
    b.append(label(t, 565, 274, "knows little", "middle", 13) + label(t, 757, 274, "knows a lot", "middle", 13))
    steps = "".join(f"@keyframes k{k}{{0%,{4 + k * 10}%{{opacity:0}}{8 + k * 10}%,92%{{opacity:1}}100%{{opacity:0}}}}"
                    f".k{k}{{animation:k{k} 9s linear infinite}}" for k in range(5))
    return "".join(b), (steps + "@keyframes open{0%,4%,100%{transform:scaleY(.14)}14%{transform:scaleY(.35)}"
                        "24%{transform:scaleY(.52)}34%{transform:scaleY(.7)}48%,92%{transform:none}}"
                        "@keyframes look{0%,52%,100%{transform:none}58%,66%{transform:translateX(-34px)}72%,82%{transform:translateX(34px)}88%{transform:none}}"
                        ".e{transform-origin:665px 158px;animation:open 9s ease-in-out infinite}.i{animation:look 9s ease-in-out infinite}")


def art_optima(t):
    """Simplex walks the corners of the chairs-and-tables model to the optimum (10, 20)."""
    X, Y = (lambda v: 550 + v * 10.5), (lambda v: 260 - v * 6.4)
    pt = lambda x, y: f"{X(x):.0f},{Y(y):.0f}"
    b = [f'<path d="M{X(0)} 88V260H800" fill="none" stroke="{t["muted"]}" stroke-width="2"/>',
         f'<polygon points="{pt(0, 0)} {pt(20, 0)} {pt(10, 20)} {pt(0, 25)}" fill="{t["sage"]}" fill-opacity=".28"/>',
         f'<path d="M{pt(20, 0)}L{pt(7.5, 25)}M{pt(0, 25)}L{pt(23, 13.5)}" stroke="{t["sage"]}" stroke-width="3"/>',
         f'<path class="w" pathLength="1" d="M{pt(0, 0)}L{pt(20, 0)}L{pt(10, 20)}" fill="none" stroke="{t["amber"]}" stroke-width="4"/>']
    for x, y in ((0, 0), (20, 0), (0, 25)):
        b.append(f'<circle cx="{X(x):.0f}" cy="{Y(y):.0f}" r="5" fill="{t["ink"]}"/>')
    b.append(f'<circle class="b" cx="{X(10):.0f}" cy="{Y(20):.0f}" r="10" fill="{t["amber"]}"/>')
    b.append(label(t, X(10) + 16, Y(20) - 10, "best", fill=t["amber"]))
    d = lambda x, y: f"translate({X(x) - X(10):.0f}px,{Y(y) - Y(20):.0f}px)"
    # 210 px along the base, then 166 px up the edge: the corner is 56% of the way
    return "".join(b), (f"@keyframes walk{{0%,8%,100%{{transform:{d(0, 0)}}}26%,34%{{transform:{d(20, 0)}}}52%,94%{{transform:none}}}}"
                        "@keyframes trail{0%,8%,100%{stroke-dashoffset:1}26%,34%{stroke-dashoffset:.44}52%,94%{stroke-dashoffset:0}}"
                        ".b{animation:walk 9s ease-in-out infinite}.w{stroke-dasharray:1;animation:trail 9s ease-in-out infinite}")


def art_sportiq(t):
    """Players leave trails across a pitch, each with a tracking box."""
    b = [f'<g fill="none" stroke="{t["sage"]}" stroke-width="2.5"><rect x="535" y="90" width="262" height="172" rx="4"/>'
         '<path d="M666 90V262M535 136H571V216H535M797 136H761V216H797"/><circle cx="666" cy="176" r="28"/></g>']
    for k, (d, x, y) in enumerate((("M556 238C600 250 620 190 642 150", 642, 150), ("M700 110C730 130 690 170 716 226", 716, 226),
                                   ("M780 236C776 190 750 160 748 122", 748, 122), ("M560 112C590 100 596 140 600 178", 600, 178))):
        c = t["amber"] if k % 2 == 0 else t["ink"]
        b.append(f'<path class="t" style="animation-delay:{k * .35:.2f}s" pathLength="1" d="{d}" fill="none" stroke="{c}" stroke-width="3"/>'
                 f'<g class="x" style="animation-delay:{k * .35:.2f}s"><circle cx="{x}" cy="{y}" r="5.5" fill="{c}"/>'
                 f'<rect x="{x - 12}" y="{y - 17}" width="24" height="34" fill="none" stroke="{c}" stroke-width="2"/></g>')
    return "".join(b), ("@keyframes run{0%,6%,100%{stroke-dashoffset:1}42%,92%{stroke-dashoffset:0}}"
                        "@keyframes box{0%,38%,100%{opacity:0}44%,92%{opacity:1}}"
                        ".t{stroke-dasharray:1;animation:run 9s ease-in-out infinite}.x{animation:box 9s linear infinite}")


def art_lumen(t):
    """A small desktop. The dock icons swell as a pointer passes."""
    b = [f'<rect x="535" y="88" width="262" height="176" rx="12" fill="none" stroke="{t["muted"]}" stroke-width="2.5"/>',
         f'<path d="M536 112H796" stroke="{t["muted"]}" stroke-width="2"/><circle cx="552" cy="100" r="4" fill="{t["amber"]}"/>',
         f'<path d="M736 100H748M756 100H768M776 100H786" stroke="{t["muted"]}" stroke-width="4" stroke-linecap="round"/>',
         f'<rect x="559" y="218" width="214" height="36" rx="11" fill="{t["faint"]}" fill-opacity=".55" stroke="{t["muted"]}"/>']
    for k in range(7):
        b.append(f'<rect class="d" style="animation-delay:{k * .16:.2f}s" x="{567 + k * 29}" y="225" width="22" height="22" rx="6" '
                 f'fill="{t["amber"] if k == 3 else t["sage"]}"/>')
    return "".join(b), ("@keyframes swell{0%,16%,100%{transform:none}8%{transform:translateY(-7px) scale(1.6)}}"
                        ".d{transform-box:fill-box;transform-origin:50% 100%;animation:swell 5s ease-in-out infinite}")


def case(t, key):
    num, name, lines, verdict = CASES[key]
    W, h = 840, 296
    drawing, style = globals()["art_" + key](t)
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="{t["bg"]}"/>', label(t, 40, 46, f"CASE {num} / {name.upper()}", size=18),
         f'<line x1="40" y1="64" x2="800" y2="64" stroke="{t["faint"]}"/>']
    for k, line in enumerate(lines):
        b.append(f'<text x="38" y="{114 + k * 43}" font-family="{SANS}" font-size="38" font-weight="700" letter-spacing="-1" '
                 f'fill="{t["ink"]}">{line}</text>')
    text = verdict.upper()
    tw = round(len(text) * 12)  # fixed text width, so any fallback font fits
    b.append(f'<g transform="rotate(-1.6 {40 + tw / 2} 248)" fill="none" stroke="{t["amber"]}">'
             f'<rect x="40" y="226" width="{tw + 44}" height="44" rx="6" stroke-width="3"/>'
             f'<rect x="45" y="231" width="{tw + 34}" height="34" rx="3" stroke-width="1"/>'
             f'<text x="62" y="255" textLength="{tw}" font-family="{MONO}" font-size="19" font-weight="700" stroke="none" '
             f'fill="{t["amber"]}">{text}</text></g>')
    return svg(W, h, f"Case {num}, {name}: {' '.join(lines)}", f"Verdict stamp: {verdict}.", "".join(b) + drawing,
               style + "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")


def ticket(t, kind):
    """The two links at the end of the page, drawn as tear-off tickets."""
    W, h = 410, 150
    top, big, small = {"hiring": ("HIRING?", "Let\u2019s talk", "Message me on LinkedIn"),
                       "curious": ("JUST CURIOUS?", "Take flowers", "Pick a bouquet")}[kind]
    b = [f'<path d="M14 2H396a12 12 0 0 1 12 12V60a15 15 0 0 0 0 30V136a12 12 0 0 1-12 12H14A12 12 0 0 1 2 136V90a15 15 0 0 0 0-30V14A12 12 0 0 1 14 2Z" '
         f'fill="{t["bg"]}" stroke="{t["faint"]}" stroke-width="2"/>',
         f'<path d="M292 14V136" stroke="{t["muted"]}" stroke-width="2" stroke-dasharray="3 7"/>', label(t, 34, 40, top, size=16),
         f'<text x="32" y="84" font-family="{SANS}" font-size="37" font-weight="700" letter-spacing="-1" fill="{t["ink"]}">{big}</text>',
         f'<text x="34" y="116" font-family="{SERIF}" font-style="italic" font-size="20" fill="{t["muted"]}">{small}</text>']
    if kind == "hiring":
        b.append(f'<g class="a" fill="none" stroke="{t["amber"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">'
                 '<path d="M322 75H374M354 53L376 75L354 97"/></g>')
        style = "@keyframes go{0%,100%{transform:none}50%{transform:translateX(7px)}}.a{animation:go 2.6s ease-in-out infinite}"
    else:
        petals = "".join(f'<ellipse cx="343" cy="54" rx="10" ry="18" transform="rotate({k * 60} 343 75)" '
                         f'fill="{t["sage"]}" fill-opacity=".8"/>' for k in range(6))
        b.append(f'<g class="f">{petals}<circle cx="343" cy="75" r="9" fill="{t["amber"]}"/></g>')
        style = "@keyframes spin{to{transform:rotate(360deg)}}.f{transform-origin:343px 75px;animation:spin 24s linear infinite}"
    return svg(W, h, f"{top} {big}", small, "".join(b), style + "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")


# "Your call" result cards. Numbers: docs/CUTOFF_MEMO.md in credit-risk-scorecard
# (later loans) and the five-options table in the personalised-threshold README.
CUTS = {"19": (81, 32), "22": (89, 20), "25": (94, 12)}  # approved %, loss avoided %
ADS = {"generic": ("Generic ad", 2.18, 4.57), "browsing": ("Recent browsing", 3.94, 5.13),
       "everything": ("City, browsing and purchases", 5.47, 4.56)}  # intrusion, relevance


def cut_card(t, key):
    approved, avoided = CUTS[key]
    W, h = 840, 170
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="{t["bg"]}"/>',
         label(t, 36, 42, f"DECLINE ABOVE {key}% RISK", size=18)]
    for x, num, what in ((34, approved, "loans approved"), (222, avoided, "loss avoided")):
        b.append(f'<text x="{x}" y="112" font-family="{SANS}" font-size="62" font-weight="700" letter-spacing="-2" fill="{t["ink"]}">{num}%</text>')
        b.append(f'<text x="{x + 2}" y="142" font-family="{SERIF}" font-style="italic" font-size="21" fill="{t["muted"]}">{what}</text>')
    for k in range(100):
        col, row = divmod(k, 5)
        no = k >= approved
        b.append(f'<circle cx="{436 + col * 19.4:.1f}" cy="{46 + row * 21}" r="6.6" fill="{"none" if no else t["sage"]}" '
                 f'stroke="{t["amber"] if no else t["sage"]}" stroke-width="2"/>')
    return svg(W, h, f"Decline above {key}% risk", f"{approved}% of loans approved, {avoided}% of loss avoided.", "".join(b))


def ad_card(t, key):
    name, intrusion, relevance = ADS[key]
    W, h = 840, 170
    o = 62 * (intrusion - 1) / 6 * 1.35  # eye opening follows the intrusion rating
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="{t["bg"]}"/>',
         f'<defs><clipPath id="e"><path d="M40 85Q130 {85 - o * 1.6:.0f} 220 85Q130 {85 + o * 1.6:.0f} 40 85Z"/></clipPath></defs>',
         f'<g clip-path="url(#e)"><circle cx="130" cy="85" r="36" fill="{t["amber"]}"/><circle cx="130" cy="85" r="16" fill="{t["bg"]}"/></g>',
         f'<path d="M40 85Q130 {85 - o * 1.6:.0f} 220 85Q130 {85 + o * 1.6:.0f} 40 85Z" fill="none" stroke="{t["ink"]}" stroke-width="4"/>',
         label(t, 270, 42, name.upper(), size=18)]
    for y, what, v, c in ((82, "Intrusive", intrusion, "amber"), (128, "Relevant", relevance, "sage")):
        b.append(f'<text x="270" y="{y + 7}" font-family="{SERIF}" font-style="italic" font-size="22" fill="{t["muted"]}">{what}</text>')
        b.append(f'<rect x="376" y="{y - 7}" width="330" height="14" rx="7" fill="{t["faint"]}"/>'
                 f'<rect x="376" y="{y - 7}" width="{330 * (v - 1) / 6:.0f}" height="14" rx="7" fill="{t[c]}"/>')
        b.append(f'<text x="800" y="{y + 10}" text-anchor="end" font-family="{SANS}" font-size="30" font-weight="700" fill="{t["ink"]}">{v:.2f}</text>')
    return svg(W, h, name, f"Rated {intrusion} for intrusion and {relevance} for relevance, on a scale from 1 to 7.", "".join(b))


def main():
    OUT.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        for name, fn in (("header", header), ("footer", footer), ("sportiq", sportiq)):
            (OUT / f"{name}-{mode}.svg").write_text(fn(t), encoding="utf-8")
        for key in CASES:
            (OUT / f"case-{key}-{mode}.svg").write_text(case(t, key), encoding="utf-8")
        for key in CUTS:
            (OUT / f"cut-{key}-{mode}.svg").write_text(cut_card(t, key), encoding="utf-8")
        for key in ADS:
            (OUT / f"ad-{key}-{mode}.svg").write_text(ad_card(t, key), encoding="utf-8")
        for kind in ("hiring", "curious"):
            (OUT / f"ticket-{kind}-{mode}.svg").write_text(ticket(t, kind), encoding="utf-8")


if __name__ == "__main__":
    main()
