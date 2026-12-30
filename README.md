<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Harisankar S. Curiosity, shipped. Mostly tools for messy business questions. Occasionally, flowers.">
</picture>

I take messy business questions and work them through to a decision or a working product: which customer complaint to fix first, where a lender should draw the line, when an ad stops being helpful and starts being creepy.

I spent two and a half years testing software at TCS before a PGDM in Big Data Analytics at GIM, Goa. So my serious projects come with tests and a list of what they can't do.

**I'm looking for product management, business analyst and consulting roles.** I can do the research, run the numbers in SQL, Python and Power BI, and build a version people can actually try. **[Message me on LinkedIn](https://www.linkedin.com/in/harisankar-s1/)**

## 01 / From question to decision

What was the problem, what did the evidence say, and what should someone do about it?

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

Which customer problem should a product team fix first? Soochana sorts reviews and support tickets into recurring issues, ranks them with a formula you can actually read, and drafts Jira tickets for the top ones. Both AI models run in your browser, so the feedback never leaves your machine.

**Reading star ratings alongside the text took sentiment accuracy from 0.81 to 1.00** on a small set of app reviews. It's much weaker on unrated tickets (0.60) and non-English text (0.38), and the [case study](https://github.com/harisankar-work/soochana/blob/main/docs/case-study.md) says so.

<sub>SOLO BUILD · NEXT.JS · TRANSFORMERS.JS</sub><br>
[Live app](https://soochana.vercel.app/) · [Source](https://github.com/harisankar-work/soochana)

</td>
</tr>
<tr>
<td width="44%" valign="top">
<img src="assets/scorecard.jpg" width="100%" alt="Power BI dashboard page titled Where should we draw the line: at a 22% cut-off the scorecard avoids 20.4% of loss, against 11.3% when declining the same number at random">
<sub>Power BI, decision page</sub>
</td>
<td valign="top">

### Credit risk scorecard

Which personal loans will default, and where should a lender draw the line? Built on 477,610 LendingClub loans, with the latest 284,972 held back for testing.

**At a 22% default-risk cut-off, it approves 89% of loans and cuts loss by 20%.** Declining the same number at random cuts 11%. It doesn't beat the lender's own grade (AUC 0.663 against 0.664), and the [validation note](https://github.com/harisankar-work/credit-risk-scorecard/blob/main/docs/VALIDATION_NOTE.md) says where else it falls short.

<sub>SOLO BUILD · SQL (DUCKDB) · PYTHON · XGBOOST · POWER BI</sub><br>
[Cut-off memo](https://github.com/harisankar-work/credit-risk-scorecard/blob/main/docs/CUTOFF_MEMO.md) · [Source](https://github.com/harisankar-work/credit-risk-scorecard)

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

When does ad personalization go from useful to uncomfortable? We asked 148 people to rate mock ads, then built a pre-launch check that flags privacy and pressure cues.

**Stacking city, browsing and purchase data raised intrusion by 3.29 points on a 7-point scale, with no clear gain in relevance.** These are within-study results from mock ads, not causal effects.

<sub>TEAM OF THREE · I DID DEVELOPMENT, MODELLING AND RELEASE INTEGRATION · PYTHON</sub><br>
[Live app](https://kiwadoi.vercel.app/) · [Research](https://kiwadoi.vercel.app/research) · [Source](https://github.com/harisankar-work/personalised-threshold)

</td>
</tr>
</table>

## 02 / Tools I built

Same curiosity, more engineering.

<table>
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

An operations research workspace in your browser. Build a model, solve it, then see the working: simplex steps, the feasible region, sensitivity and scenarios.

I wrote the teaching solvers from scratch and cross-checked the optimization results against HiGHS, a production solver. Queueing, games and decision analysis are still on the list.

<sub>SOLO BUILD · REACT · TYPESCRIPT · HIGHS WASM</sub><br>
[Live app](https://optima-drab.vercel.app/) · [Algorithm guide](https://github.com/harisankar-work/Optima/blob/main/docs/ALGORITHMS.md) · [Source](https://github.com/harisankar-work/Optima)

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

Turns football footage into player tracks, activity maps and a shot timeline, plus a report of how much of the clip could actually be measured. It runs on a normal CPU.

It finds people well but loses track of them in crowded penalty areas. It won't give you possession, passes or player ratings, because highlights can't support them.

<sub>PYTHON · OPENCV · YOLOX · FASTAPI · NEXT.JS</sub><br>
[How it was tested](https://github.com/harisankar-work/SportIQ/blob/main/docs/EVALUATION.md) · [Source](https://github.com/harisankar-work/SportIQ)

</td>
</tr>
<tr>
<td width="44%" valign="top">
<img src="assets/lumen.jpg" width="100%" alt="Lumen on a Windows 11 desktop: a menu bar along the top and a glass dock at the bottom, with the icon under the pointer enlarged">
<sub>Sample data</sub>
</td>
<td valign="top">

### Lumen

A lighter desktop for Windows 11: a menu bar, a glass dock, search, a task manager and Quick Look, in one exe of about 1.8 MB.

It uses about 40 to 45 MB of memory when idle. So far it's been tested on one laptop, and it isn't signed yet, so Windows will warn you before it opens.

<sub>SOLO BUILD · RUST · WINDOWS 11</sub><br>
[Download](https://github.com/harisankar-work/lumen/releases/latest) · [45-second demo](https://github.com/harisankar-work/lumen/blob/main/docs/demo.webp) · [Source](https://github.com/harisankar-work/lumen)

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
