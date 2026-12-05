<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Harisankar S. Curiosity, shipped. Tools for messy questions: what customers actually complain about, when ads get too personal, and, occasionally, flowers.">
</picture>

<br>

Civil engineer by degree, software tester by trade (about two and a half years at TCS), now doing a PGDM in Big Data Analytics at Goa Institute of Management. The plot is unclear, but the habit is consistent: keep asking *why* until something has to be built, then check whether it actually works.

<br>

## 01 / Things that made it to production

<table>
<tr>
<td width="50%" valign="top">

<a href="https://soochana.vercel.app/">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/soochana-dark.jpg">
  <img src="assets/soochana-light.jpg" width="100%" alt="Soochana home page: Turn customer feedback into clear product decisions">
</picture>
</a>

### Soochana
**Making customer complaints useful.**

Reviews and support tickets describe the same problem in a hundred different ways. Soochana groups them into issues, ranks them with a formula you can read, and exports tickets for Jira, Linear or Slack.

**The twist:** both AI models run in your browser. No upload, no account, no API bill.

**Checked:** sentiment accuracy on star-rated reviews went from 0.81 to 1.00 once ratings were used; 148/148 tests pass with no WCAG A/AA violations. The [case study](https://github.com/harisankar-work/soochana/blob/main/docs/case-study.md) also lists where it falls short.

<sub>SOLO BUILD · NEXT.JS · TRANSFORMERS.JS · APPLIED AI</sub>

[Live app](https://soochana.vercel.app/) · [Source](https://github.com/harisankar-work/soochana)

</td>
<td width="50%" valign="top">

<a href="https://kiwadoi.vercel.app/">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/kiwadoi-dark.svg">
  <img src="assets/kiwadoi-light.svg" width="100%" alt="Chart from the Kiwadoi survey: relevance stays near 4.6 to 5.1 out of 7 while intrusion climbs from 2.2 for generic ads to 5.5 when city, browsing and purchase data are combined">
</picture>
</a>

### Kiwadoi
**When does personalization get too personal?**

148 respondents rated mock ads at five levels of targeting. Kiwadoi turns that into a pre-launch check for marketers: screen the ad for privacy and pressure cues, then pick the least invasive option that still fits the budget and permissions.

**The twist:** stacking city, browsing and purchase data raised intrusion by 3.29 points on a 7-point scale versus generic ads, with no clear gain in relevance.

**Checked:** a model using consumer context cut relevance error by 26% (MAE 0.985 → 0.729) on people and ad families it never saw. Limits are on the [research page](https://kiwadoi.vercel.app/research).

<sub>TEAM OF THREE · MY PART: DEVELOPMENT, MODELLING, RELEASE · PYTHON</sub>

[Live app](https://kiwadoi.vercel.app/) · [Source](https://github.com/harisankar-work/personalised-threshold)

</td>
</tr>
</table>

<br>

## 02 / Side quests

Built for an audience of one. Kept public because the shaders were too much effort to hide.

<table>
<tr>
<td width="42%" valign="middle">
<a href="https://flowers-for-you-lilies.vercel.app/"><img src="assets/bouquet.jpg" width="100%" alt="Three bouquets of lilies, tulips and peonies drawn from glowing points of light"></a>
</td>
<td valign="middle">

**Flowers for you**<br>
Digital flowers, because not everything needs a business case. Lilies, tulips or peonies drawn from thousands of points of light in WebGL. Five palettes, drag to spin, and it sits still if your device asks for reduced motion. Inspired by Kenzamn's lily study.

<sub>CREATIVE CODING · WEBGL</sub><br>
[Pick a bouquet](https://flowers-for-you-lilies.vercel.app/) · [Source](https://github.com/harisankar-work/bouquet)

</td>
</tr>
<tr>
<td colspan="2">

**mixtape.fm** — a digital mixtape with a note, YouTube tracks and a player skin (CD, iPod, scrapbook or webcore). No database: the whole tape lives in the share link. &nbsp;<sub>PYTHON · STREAMLIT</sub> &nbsp;[Source](https://github.com/harisankar-work/mixtape-fm-python)

</td>
</tr>
</table>

<br>

## 03 / Currently overthinking

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/interests-dark.svg">
  <img src="assets/interests-light.svg" width="100%" alt="Six interests. Product thinking: which problem deserves the next sprint, and how we'd know. Applied AI: small models, run close to the data, limits written down. Analytics: numbers that change a decision; the rest is decoration. Consumer behaviour: why people click, and when they quietly stop trusting you. Technology: ex-tester, I like breaking things before users do. Creative experiments: built mostly to find out whether I could.">
</picture>

Looking for product, product analytics and business analysis work, ideally where AI is a means rather than the headline.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg">
  <img src="assets/footer-light.svg" width="100%" alt="No particular niche. Just good problems.">
</picture>

<p align="center">
  <a href="https://www.linkedin.com/in/harisankar-s1/">LinkedIn</a> &nbsp;·&nbsp;
  <a href="https://soochana.vercel.app/">Soochana</a> &nbsp;·&nbsp;
  <a href="https://kiwadoi.vercel.app/">Kiwadoi</a> &nbsp;·&nbsp;
  <a href="https://flowers-for-you-lilies.vercel.app/">Flowers</a>
</p>

<!-- Assets are generated by scripts/build_assets.py. To add a project, copy a <td> block above. -->
