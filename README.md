<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Harisankar S. Curiosity, shipped. Mostly tools for messy business questions. Occasionally, flowers.">
</picture>

Most of what I build starts with a mildly annoying question, like which customer complaint actually matters, or when an ad stops being helpful and starts being creepy. I spent two and a half years testing software at TCS before a PGDM in Big Data Analytics at GIM, Goa, so my serious projects come with tests and a list of what they can't do. **[LinkedIn](https://www.linkedin.com/in/harisankar-s1/)**

## 01 / Things that made it to production

<table>
<tr>
<td width="44%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/soochana-dark.jpg">
  <img src="assets/soochana-light.jpg" width="100%" alt="Soochana screenshot: discovered issues such as card payments failing at checkout, each linked to its supporting reviews">
</picture>
<sub>Synthetic demo data</sub>
</td>
<td valign="top">

### Soochana

Give it a pile of reviews and support tickets, and it sorts them into recurring issues, ranks them with a formula you can actually read, and drafts Jira tickets for the top ones. Both AI models run in your browser, so the feedback never leaves your machine.

On a small set of star-rated app reviews, reading the stars alongside the text took sentiment accuracy from 0.81 to 1.00. It's much weaker on unrated support tickets (0.60) and non-English text (0.38), and the [case study](https://github.com/harisankar-work/soochana/blob/main/docs/case-study.md) says so. All 148 tests pass.

<sub>SOLO BUILD · NEXT.JS · TRANSFORMERS.JS</sub><br>
[Live app](https://soochana.vercel.app/) · [Source](https://github.com/harisankar-work/soochana)

</td>
</tr>
<tr>
<td width="44%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/kiwadoi-dark.jpg">
  <img src="assets/kiwadoi-light.jpg" width="100%" alt="Kiwadoi screenshot: a retargeting ad scores 8 out of 10 on matched privacy cues, with the matched browsing and cart-history cues listed">
</picture>
<sub>Built-in example ad</sub>
</td>
<td valign="top">

### Kiwadoi

When does ad personalization go from useful to uncomfortable? 148 survey respondents rated mock ads at five levels of targeting, and we built a pre-launch check that flags privacy and pressure cues and compares targeting options against budget and permissions.

Stacking city, browsing and purchase data raised intrusion by 3.29 points on a 7-point scale, with no clear gain in relevance. Adding consumer context cut relevance prediction error by 26% on held-out people and ad families. These are within-study results from mock ads, not causal effects, and they don't support a fixed personal threshold for anyone.

<sub>TEAM OF THREE · I DID DEVELOPMENT, MODELLING AND RELEASE INTEGRATION · PYTHON</sub><br>
[Live app](https://kiwadoi.vercel.app/) · [Research](https://kiwadoi.vercel.app/research) · [Source](https://github.com/harisankar-work/personalised-threshold)

</td>
</tr>
<tr>
<td width="44%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/optima-dark.jpg">
  <img src="assets/optima-light.jpg" width="100%" alt="Optima screenshot: the feasible region for a chairs-and-tables product-mix model, with machine and assembly constraints and the optimal point marked">
</picture>
<sub>Built-in product-mix example</sub>
</td>
<td valign="top">

### Optima

An operations research workspace that runs in your browser. Build a linear, integer, transportation or assignment model, solve it, then poke at the working: simplex steps, the feasible region, sensitivity and side-by-side scenarios. The teaching solvers are written from scratch, and HiGHS, a production solver compiled to WebAssembly, checks every answer independently.

Four model families so far. Network, scheduling, queueing and the rest are still on the list, and the docs say which methods cover what.

<sub>SOLO BUILD · REACT · TYPESCRIPT · HIGHS WASM</sub><br>
[Live app](https://optima-drab.vercel.app/) · [Algorithm guide](https://github.com/harisankar-work/Optima/blob/main/docs/ALGORITHMS.md) · [Source](https://github.com/harisankar-work/Optima)

</td>
</tr>
</table>

## 02 / Side quests

Made to send to people. No KPIs were harmed.

<table>
<tr>
<td width="50%" valign="top"><img src="assets/bouquet.jpg" width="100%" alt="Flowers for you: a bouquet of pink and violet lilies drawn from points of light on a dark card">

**Flowers for you**<br>Lilies, tulips or peonies made of light. Drag them around; they don't mind.<br>
<sub>WEBGL · JAVASCRIPT</sub><br>[Pick a bouquet](https://flowers-for-you-lilies.vercel.app/) · [Source](https://github.com/harisankar-work/bouquet)
</td>
<td width="50%" valign="top"><img src="assets/mixtape.jpg" width="100%" alt="mixtape.fm studio: 'A love letter, told through music' above a record sleeve, with a track picker and a live CD-player preview">

**mixtape.fm**<br>YouTube songs, a dedication and a CD, cassette or iPod player, sent as one link.<br>
<sub>NEXT.JS · TYPESCRIPT</sub><br>[Make a mixtape](https://mixtape-fm.vercel.app/) · [Source](https://github.com/harisankar-work/mixtape-fm-python)
</td>
</tr>
</table>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg">
  <img src="assets/footer-light.svg" width="100%" alt="More things in the making. Subject to curiosity and available RAM.">
</picture>

<!-- Assets: run scripts/build_assets.py. To add a project, copy a <tr> block above. -->
