<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Harisankar S. Curiosity, shipped. Mostly tools for messy business questions. Occasionally, flowers.">
</picture>

<br>

I studied civil engineering, spent about two and a half years testing software at TCS, and I'm now doing a PGDM in Big Data Analytics at Goa Institute of Management. I'm not sure what the plot is either. I usually keep asking why until I end up building something, and then I test it properly, because QA does that to you.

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
**For when complaints pile up faster than anyone can read them.**

Customers describe the same problem a hundred different ways across reviews and support tickets. Soochana groups them into issues, ranks the issues with a formula shown on the page, and exports tickets for Jira or Linear, or a summary for Slack.

Both AI models run in your browser, so the feedback is never uploaded and there's no API bill to pay. On star-rated app reviews, reading the rating alongside the text lifted sentiment accuracy from 0.81 to 1.00. All 148 tests pass, and axe found no WCAG A/AA violations. The [case study](https://github.com/harisankar-work/soochana/blob/main/docs/case-study.md) is upfront about where it still struggles, mainly unrated support tickets and non-English text.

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

148 respondents rated mock ads at five levels of targeting, from generic up to city, browsing and purchase history combined. Kiwadoi turns those ratings into a pre-launch check for marketers. It flags privacy and pressure cues in the ad copy, then suggests the least invasive targeting option that fits the budget and the data permissions you actually have.

Combining all three data sources raised intrusion by 3.29 points on a 7-point scale compared with generic ads, and relevance didn't clearly improve. Adding consumer context to the model cut relevance error by 26% (MAE 0.985 to 0.729) on people and ad families it hadn't seen. The [research page](https://kiwadoi.vercel.app/research) spells out what the study can't claim.

<sub>TEAM OF THREE · MY PART: DEVELOPMENT, MODELLING, RELEASE · PYTHON</sub>

[Live app](https://kiwadoi.vercel.app/) · [Source](https://github.com/harisankar-work/personalised-threshold)

</td>
</tr>
</table>

<br>

## 02 / Side quests

Smaller things, mostly made to send to someone. They're public because the WebGL took too long to hide.

<table>
<tr>
<td width="42%" valign="middle">
<a href="https://flowers-for-you-lilies.vercel.app/"><img src="assets/bouquet.jpg" width="100%" alt="Three bouquets of lilies, tulips and peonies drawn from glowing points of light"></a>
</td>
<td valign="middle">

**Flowers for you**<br>
A shareable flower card. You pick lilies, tulips or peonies, choose a palette and drag to spin a bouquet drawn from thousands of points of light. If your device asks for reduced motion, it stays still. The point-cloud idea came from Kenzamn's lily study.

<sub>CREATIVE CODING · WEBGL</sub><br>
[Pick a bouquet](https://flowers-for-you-lilies.vercel.app/) · [Source](https://github.com/harisankar-work/bouquet)

</td>
</tr>
<tr>
<td colspan="2">

**mixtape.fm** lets you put YouTube tracks, a note and a player skin (CD, iPod, scrapbook or webcore) into a mixtape and send it as a link. There's no database; the whole tape is encoded in the URL. &nbsp;<sub>PYTHON · STREAMLIT</sub> &nbsp;[Source](https://github.com/harisankar-work/mixtape-fm-python)

</td>
</tr>
</table>

<br>

## 03 / Currently overthinking

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/interests-dark.svg">
  <img src="assets/interests-light.svg" width="100%" alt="Six interests. Product thinking: which problem deserves the next sprint, and how we'd know. Applied AI: small models that run near the data, with their limits written down. Analytics: asking what a number would change before anyone charts it. Consumer behaviour: why people click, and when they quietly stop trusting you. Technology: two and a half years of testing taught me to break things first. Creative experiments: built mostly to find out whether I could.">
</picture>

I'm looking for product, product analytics and business analysis roles, ideally on teams that use AI to get work done and don't lead with it.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg">
  <img src="assets/footer-light.svg" width="100%" alt="No niche yet, just problems I couldn't leave alone.">
</picture>

<p align="center">
  <a href="https://www.linkedin.com/in/harisankar-s1/">LinkedIn</a> &nbsp;·&nbsp;
  <a href="https://soochana.vercel.app/">Soochana</a> &nbsp;·&nbsp;
  <a href="https://kiwadoi.vercel.app/">Kiwadoi</a> &nbsp;·&nbsp;
  <a href="https://flowers-for-you-lilies.vercel.app/">Flowers</a>
</p>

<!-- Assets are generated by scripts/build_assets.py. To add a project, copy a <td> block above. -->
