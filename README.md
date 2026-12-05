<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Harisankar S. Curiosity, shipped. Mostly tools for messy business questions. Occasionally, flowers.">
</picture>

I build small tools for questions businesses usually answer with a guess, then test them like the QA engineer I was for 2.5 years at TCS. Now: a PGDM in Big Data Analytics at GIM, Goa, and a search for product and analytics roles. **[LinkedIn](https://www.linkedin.com/in/harisankar-s1/)**

## 01 / Things that made it to production

<table>
<tr>
<td width="50%">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/soochana-dark.jpg">
  <img src="assets/soochana-light.jpg" width="100%" alt="Soochana screenshot: discovered issues such as card payments failing at checkout, each linked to its supporting reviews">
</picture>
<sub>SOOCHANA · ISSUES FROM 100 SYNTHETIC DEMO REVIEWS</sub>

</td>
<td width="50%">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/kiwadoi-dark.jpg">
  <img src="assets/kiwadoi-light.jpg" width="100%" alt="Kiwadoi screenshot: a retargeting ad scores 8 out of 10 on matched privacy cues, with the matched browsing and cart-history cues listed">
</picture>
<sub>KIWADOI · AD SCREENING RESULT</sub>

</td>
</tr>
</table>

### Soochana · *customer feedback in, ranked product issues out*

- **Problem:** the same complaint arrives a hundred ways, and nobody reads them all.
- **Fix:** groups feedback into issues, ranks them with a visible formula, exports Jira tickets.
- **Different:** both AI models run in your browser. Nothing gets uploaded.
- **Evidence:** star ratings lifted sentiment accuracy from 0.81 to 1.00; 148/148 tests pass; no WCAG A/AA violations. Weak on unrated tickets and non-English text.

<sub>SOLO BUILD · NEXT.JS · TRANSFORMERS.JS</sub> &nbsp; [Live app](https://soochana.vercel.app/) · [Case study](https://github.com/harisankar-work/soochana/blob/main/docs/case-study.md) · [Source](https://github.com/harisankar-work/soochana)

### Kiwadoi · *when does ad personalization get too personal?*

- **Problem:** more targeting data can make an ad more relevant, or just creepier.
- **Fix:** flags privacy and pressure cues in ad copy and compares five targeting levels against budget and permissions.
- **Different:** built on our own survey of 148 people and 740 ad ratings.
- **Evidence:** stacking city, browsing and purchase data raised intrusion by 3.29 points (1–7 scale) with no clear relevance gain. Consumer context cut relevance error by 26% on unseen people and ads.
- **Limits:** within-study results from mock ads, not causal; no stable personal threshold was found.

<sub>TEAM OF THREE · MY PART: DEVELOPMENT, MODELLING, RELEASE INTEGRATION · PYTHON</sub> &nbsp; [Live app](https://kiwadoi.vercel.app/) · [Research](https://kiwadoi.vercel.app/research) · [Source](https://github.com/harisankar-work/personalised-threshold)

## 02 / Side quests

Made to send to people. No KPIs were harmed.

<table>
<tr>
<td width="50%" valign="top">
<a href="https://flowers-for-you-lilies.vercel.app/"><img src="assets/bouquet.jpg" width="100%" alt="Flowers for you: a bouquet of pink and violet lilies drawn from points of light on a dark card"></a>

**Flowers for you**<br>
Lilies, tulips or peonies made of light. Drag them around; they don't mind.

<sub>WEBGL · JAVASCRIPT</sub><br>[Pick a bouquet](https://flowers-for-you-lilies.vercel.app/) · [Source](https://github.com/harisankar-work/bouquet)
</td>
<td width="50%" valign="top">
<a href="https://github.com/harisankar-work/mixtape-fm-python"><img src="assets/mixtape.jpg" width="100%" alt="mixtape.fm: 'Some things are better said in songs', with a form for the mixtape title and note beside a compact-disc preview"></a>

**mixtape.fm**<br>
Songs plus the note you can't quite say out loud, sent as one link.

<sub>PYTHON · STREAMLIT</sub><br>[Source](https://github.com/harisankar-work/mixtape-fm-python)
</td>
</tr>
</table>

## 03 / Currently overthinking

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/questions-dark.svg">
  <img src="assets/questions-light.svg" width="100%" alt="Four questions. Product: which complaint deserves the next sprint? Consumer behaviour: when does 'helpful' start to feel creepy? Applied AI: does this need a server, or will a browser do? Analytics: what would this number actually change?">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg">
  <img src="assets/footer-light.svg" width="100%" alt="No niche yet, just problems I couldn't leave alone.">
</picture>

<!-- Assets: run scripts/build_assets.py. To add a project, copy a ### block above. -->
