<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Harisankar S. Curiosity, shipped. Mostly tools for messy business questions. Occasionally, flowers.">
</picture>

Most of what I build starts with a mildly annoying question, like which customer complaint actually matters, which loans go bad, or when an ad stops being helpful and starts being creepy. I spent two and a half years testing software at TCS before a PGDM in Big Data Analytics at GIM, Goa, so my serious projects come with tests and a list of what they can't do. **[LinkedIn](https://www.linkedin.com/in/harisankar-s1/)**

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

An operations research workspace that runs in your browser. Build a model, solve it, then poke at the working: simplex steps, the feasible region, sensitivity and side-by-side scenarios. The teaching solvers are written from scratch. HiGHS, a production solver compiled to WebAssembly, cross-checks the optimization results, and the graph and scheduling methods get their own independent checks.

It started with linear, integer, transportation and assignment models. Version 0.2 added project scheduling, networks and the travelling salesman. Queueing, games and decision analysis are still on the list, and the docs say what each method can and can't handle.

<sub>SOLO BUILD · REACT · TYPESCRIPT · HIGHS WASM</sub><br>
[Live app](https://optima-drab.vercel.app/) · [Algorithm guide](https://github.com/harisankar-work/Optima/blob/main/docs/ALGORITHMS.md) · [Source](https://github.com/harisankar-work/Optima)

</td>
</tr>
<tr>
<td width="44%" valign="top">
<img src="assets/lumen.jpg" width="100%" alt="Lumen on a Windows 11 desktop: a menu bar along the top and a glass dock at the bottom, with the icon under the pointer enlarged">
<sub>Sample data</sub>
</td>
<td valign="top">

### Lumen

A lighter desktop for Windows 11. It swaps the taskbar for a menu bar and a glass dock, then adds search, a task manager, a music player and Quick Look for files. All of it fits in one exe of about 1.8 MB, with nothing to install.

It uses about 40 to 45 MB of memory when idle, and a small helper brings the Windows taskbar back if Lumen crashes. So far it's been tested on one laptop, with second screens only simulated. It isn't signed yet either, so Windows will warn you before it opens.

<sub>SOLO BUILD · RUST · WINDOWS 11</sub><br>
[Download](https://github.com/harisankar-work/lumen/releases/latest) · [45-second demo](https://github.com/harisankar-work/lumen/blob/main/docs/demo.webp) · [Source](https://github.com/harisankar-work/lumen)

</td>
</tr>
</table>

## 02 / Clone it and see

No live link for these two, but the setup steps are in each README.

<table>
<tr>
<td width="44%" valign="top">
<img src="assets/scorecard.jpg" width="100%" alt="Power BI dashboard page titled Where should we draw the line: at a 22% cut-off the scorecard avoids 20.4% of loss, against 11.3% when declining the same number at random">
<sub>Power BI, decision page</sub>
</td>
<td valign="top">

### Credit risk scorecard

Which personal loans will default, how much will be lost, and where should a lender draw the line? It uses 477,610 LendingClub loans, with the latest 284,972 held back for testing.

At a 22% default-risk cut-off it approves 89% of loans and cuts loss by 20%; declining the same number at random cuts 11%. It doesn't beat the lender's own rating, though. AUC is 0.663 against 0.664 for the grade and 0.673 for the finer sub-grade, and the [validation note](https://github.com/harisankar-work/credit-risk-scorecard/blob/main/docs/VALIDATION_NOTE.md) goes into where else it falls short.

<sub>SOLO BUILD · SQL (DUCKDB) · PYTHON · XGBOOST · POWER BI</sub><br>
[Cut-off memo](https://github.com/harisankar-work/credit-risk-scorecard/blob/main/docs/CUTOFF_MEMO.md) · [Source](https://github.com/harisankar-work/credit-risk-scorecard)

</td>
</tr>
<tr>
<td width="44%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sportiq-dark.svg">
  <img src="assets/sportiq-light.svg" width="100%" alt="SportIQ test results: 90% of people found, a box on the person at 94% of checks, the same track number kept at 74% of checks">
</picture>
<sub>Small hand-marked test, three matches</sub>
</td>
<td valign="top">

### SportIQ

Upload football footage and get player tracks, kit groups, activity maps and a shot timeline, plus a report of how much of the clip could actually be measured. Mark the pitch and it estimates running speeds too. It all runs on a normal CPU.

It finds people well and loses track of them in crowded penalty areas. It won't give you possession, passes or player ratings, because highlights can't support them. A separate page explores real matches through StatsBomb's open data.

<sub>PYTHON · OPENCV · YOLOX · FASTAPI · NEXT.JS</sub><br>
[How it was tested](https://github.com/harisankar-work/SportIQ/blob/main/docs/EVALUATION.md) · [Source](https://github.com/harisankar-work/SportIQ)

</td>
</tr>
</table>

## 03 / Side quests

Made to send to people. No KPIs were harmed.

<table>
<tr>
<td width="33%" valign="top"><img src="assets/stampsie.jpg" width="100%" alt="Stampsie landing page: a red stamp puncher over a book of illustrated postage stamps">

**Stampsie**<br>Turns photos into postage stamps, slambook pages, paper-and-paint collages and cartoon postcards you can write on. Photos stay on your device.<br>
<sub>REACT · WEBGL2 · CANVAS</sub><br>[Punch a stamp](https://stampsie.vercel.app/) · [Source](https://github.com/harisankar-work/stampsie)
</td>
<td width="33%" valign="top"><img src="assets/bouquet.jpg" width="100%" alt="Flowers for you: a bouquet of pink and violet lilies drawn from points of light on a dark card">

**Flowers for you**<br>Lilies, tulips or peonies made of light. Drag them around; they don't mind.<br>
<sub>WEBGL · JAVASCRIPT</sub><br>[Pick a bouquet](https://flowers-for-you-lilies.vercel.app/) · [Source](https://github.com/harisankar-work/bouquet)
</td>
<td width="33%" valign="top"><img src="assets/mixtape.jpg" width="100%" alt="mixtape.fm studio: 'A love letter, told through music' above a record sleeve, with a track picker and a live CD-player preview">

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
