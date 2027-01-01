<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Harisankar S. Product and business analysis, backed by data.">
</picture>

Business analytics postgraduate at GIM, Goa, with two and a half years in software testing at TCS. I research the problem, run the numbers in SQL, Python and Power BI, and build a version people can try.

**Open to product management, business analyst and consulting roles.** [Message me on LinkedIn](https://www.linkedin.com/in/harisankar-s1/)

### What are you hiring for?

<details>
<summary><b>Product management</b></summary>
<br>

1. **[Soochana](#user-content-soochana)**: decides which customer problem to fix first. [Try it live](https://soochana.vercel.app/).
2. **[Kiwadoi](#user-content-kiwadoi)**: survey research turned into a product. [Try it live](https://kiwadoi.vercel.app/).

</details>

<details>
<summary><b>Business analysis</b></summary>
<br>

1. **[Credit risk scorecard](#user-content-credit-risk-scorecard)**: SQL, Python and Power BI, ending in a recommendation.
2. **[Soochana](#user-content-soochana)**: messy feedback turned into ranked issues and Jira tickets.

</details>

<details>
<summary><b>Consulting</b></summary>
<br>

1. **[Credit risk cut-off memo](https://github.com/harisankar-work/credit-risk-scorecard/blob/main/docs/CUTOFF_MEMO.md)**: the decision, the trade-off and the evidence.
2. **[Kiwadoi](#user-content-kiwadoi)**: 148 people surveyed on when ads go too far.
3. **[Optima](#user-content-optima)**: what happens to the best plan when things change.

</details>

## 01 / From question to decision

Three questions. In two of them, you make the call.

<a href="https://soochana.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-soochana-dark.svg"><img src="assets/case-soochana-light.svg" width="100%" alt="Case 01, Soochana. Which customer complaint should a product team fix first? Verdict: Shipped."></picture></a>

### Soochana

**Soochana** sorts reviews and support tickets into recurring issues, ranks them with a formula you can actually read, and drafts Jira tickets for the top ones.

<sub>SOLO BUILD · NEXT.JS · TRANSFORMERS.JS</sub><br>
[Live app](https://soochana.vercel.app/) · [Source](https://github.com/harisankar-work/soochana)

<details>
<summary><b>Open the case file</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/soochana-dark.jpg">
  <img src="assets/soochana-light.jpg" width="100%" alt="Soochana screenshot: discovered issues such as card payments failing at checkout, each linked to its supporting reviews">
</picture>
<sub>Synthetic demo data</sub>

**The evidence.** On a small set of app reviews, reading star ratings alongside the text took sentiment accuracy from 0.81 to 1.00.

**The full story.** The [case study](https://github.com/harisankar-work/soochana/blob/main/docs/case-study.md) covers how it was built and tested.

**The design choice.** Both AI models run in your browser, so the feedback never leaves your machine.

</details>

<br>

<a href="https://github.com/harisankar-work/credit-risk-scorecard"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-scorecard-dark.svg"><img src="assets/case-scorecard-light.svg" width="100%" alt="Case 02, Credit risk scorecard. Where should a lender draw the line? Verdict: Cuts loss by 20%."></picture></a>

### Credit risk scorecard

Approve everyone and you lose money. Decline too many and you lose customers. My cut-off **approves 89% of loans and cuts loss by 20%.**

<sub>SOLO BUILD · SQL (DUCKDB) · PYTHON · XGBOOST · POWER BI</sub><br>
[Cut-off memo](https://github.com/harisankar-work/credit-risk-scorecard/blob/main/docs/CUTOFF_MEMO.md) · [Source](https://github.com/harisankar-work/credit-risk-scorecard)

**Your call: where would you draw the line?** Pick one to see what happened on 284,972 later loans.

<details>
<summary><b>Play it safe: decline above 19% risk</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cut-19-dark.svg">
  <img src="assets/cut-19-light.svg" width="100%" alt="81% of loans approved, 32% of loss avoided.">
</picture>

You avoid the most loss, but turn away about one loan in five. Those loans would have earned interest, so return drops by 8.8% before funding costs.

</details>

<details>
<summary><b>Meet in the middle: decline above 22% risk</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cut-22-dark.svg">
  <img src="assets/cut-22-light.svg" width="100%" alt="89% of loans approved, 20% of loss avoided.">
</picture>

**This was my call too.** On the loans I tuned with, returns fell from about 9 cents per dollar lent just below 22% to about 5 cents between 23% and 25%. Return drops by 4.0%, so it pays off when funding and running costs are higher than what the declined loans would earn.

</details>

<details>
<summary><b>Keep more customers: decline above 25% risk</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cut-25-dark.svg">
  <img src="assets/cut-25-light.svg" width="100%" alt="94% of loans approved, 12% of loss avoided.">
</picture>

You turn away few customers and return drops by only 1.4%, but you avoid just 12% of the loss.

</details>

<details>
<summary><b>Open the case file</b></summary>
<br>

<img src="assets/scorecard.jpg" width="100%" alt="Power BI dashboard page titled Where should we draw the line: at a 22% cut-off the scorecard avoids 20.4% of loss, against 11.3% when declining the same number at random">
<sub>Power BI, decision page</sub>

**The verdict.** Decline at a 22% default risk. Turning away the same number at random cuts loss by only 11%.

**The evidence.** 477,610 LendingClub loans, with the latest 284,972 held back for testing.

**The full story.** The [validation note](https://github.com/harisankar-work/credit-risk-scorecard/blob/main/docs/VALIDATION_NOTE.md) covers the testing, including the comparison with the lender's own grade.

</details>

<br>

<a href="https://kiwadoi.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-kiwadoi-dark.svg"><img src="assets/case-kiwadoi-light.svg" width="100%" alt="Case 03, Kiwadoi. When does a helpful ad become a creepy one? Verdict: 148 people surveyed."></picture></a>

### Kiwadoi

In the Kiwadoi study, **stacking city, browsing and purchase data raised intrusion by 3.29 points on a 7-point scale**, with no clear gain in relevance.

<sub>TEAM OF THREE · I DID DEVELOPMENT, MODELLING AND RELEASE INTEGRATION · PYTHON</sub><br>
[Live app](https://kiwadoi.vercel.app/) · [Research](https://kiwadoi.vercel.app/research) · [Source](https://github.com/harisankar-work/personalised-threshold)

**Your call: which ad would you run?** Pick one to see how 148 people rated it, from 1 to 7.

<details>
<summary><b>Keep it generic</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/ad-generic-dark.svg">
  <img src="assets/ad-generic-light.svg" width="100%" alt="Generic ad: intrusion 2.18, relevance 4.57.">
</picture>

The least intrusive option, and about as relevant as the ad that used everything.

</details>

<details>
<summary><b>Use recent browsing</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/ad-browsing-dark.svg">
  <img src="assets/ad-browsing-light.svg" width="100%" alt="Recent browsing: intrusion 3.94, relevance 5.13.">
</picture>

**The highest relevance rating of the five levels tested.** It does feel more intrusive than a generic ad.

</details>

<details>
<summary><b>Use everything: city, browsing and purchases</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/ad-everything-dark.svg">
  <img src="assets/ad-everything-light.svg" width="100%" alt="City, browsing and purchases: intrusion 5.47, relevance 4.56.">
</picture>

The most intrusive by far, and no more relevant than the generic ad. More data didn't make a better ad here.

</details>

<details>
<summary><b>Open the case file</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/kiwadoi-dark.jpg">
  <img src="assets/kiwadoi-light.jpg" width="100%" alt="Kiwadoi screenshot: a retargeting ad scores 8 out of 10 on matched privacy cues, with the matched browsing and cart-history cues listed">
</picture>
<sub>Built-in example ad</sub>

**The evidence.** 148 people rated mock ads at five levels of targeting.

**The product.** A pre-launch check that flags privacy and pressure cues, and compares targeting options against budget and permissions.

**The full story.** The [research page](https://kiwadoi.vercel.app/research) explains the method and how to read the results.

</details>

<br>

## 02 / Tools I built

Three more cases, with more engineering in them.

<a href="https://optima-drab.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-optima-dark.svg"><img src="assets/case-optima-light.svg" width="100%" alt="Case 04, Optima. What if a solver showed its working? Verdict: Cross-checked."></picture></a>

### Optima

**Optima** is an operations research workspace in your browser. Build a model, solve it, then see the simplex steps, the feasible region and what happens when things change.

<sub>SOLO BUILD · REACT · TYPESCRIPT · HIGHS WASM</sub><br>
[Live app](https://optima-drab.vercel.app/) · [Algorithm guide](https://github.com/harisankar-work/Optima/blob/main/docs/ALGORITHMS.md) · [Source](https://github.com/harisankar-work/Optima)

<details>
<summary><b>Open the case file</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/optima-dark.jpg">
  <img src="assets/optima-light.jpg" width="100%" alt="Optima screenshot: the feasible region for a chairs-and-tables product-mix model, with machine and assembly constraints and the optimal point marked">
</picture>
<sub>Built-in product-mix example</sub>

**How it works.** I wrote the teaching solvers from scratch, then cross-checked the optimization results against HiGHS, a production solver.

**What it covers.** Linear, integer, transportation and assignment models, plus project scheduling, networks and the travelling salesman.

</details>

<br>

<a href="https://github.com/harisankar-work/SportIQ"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-sportiq-dark.svg"><img src="assets/case-sportiq-light.svg" width="100%" alt="Case 05, SportIQ. How much can football footage really tell you? Verdict: Runs on a normal CPU."></picture></a>

### SportIQ

**SportIQ** turns a clip into player tracks, activity maps and a shot timeline, plus a report of how much could actually be measured.

<sub>PYTHON · OPENCV · YOLOX · FASTAPI · NEXT.JS</sub><br>
[How it was tested](https://github.com/harisankar-work/SportIQ/blob/main/docs/EVALUATION.md) · [Source](https://github.com/harisankar-work/SportIQ)

<details>
<summary><b>Open the case file</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sportiq-dark.svg">
  <img src="assets/sportiq-light.svg" width="100%" alt="SportIQ test results: 90% of people found, a box on the person at 94% of checks, the same track number kept at 74% of checks">
</picture>
<sub>Small hand-marked test, three matches</sub>

**The evidence.** In a small hand-marked test, it found 90% of people.

**The design choice.** It reports only what the footage can support.

</details>

<br>

<a href="https://github.com/harisankar-work/lumen"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-lumen-dark.svg"><img src="assets/case-lumen-light.svg" width="100%" alt="Case 06, Lumen. Can Windows 11 feel lighter? Verdict: One 2 MB exe."></picture></a>

### Lumen

**Lumen** swaps the taskbar for a menu bar and a glass dock, then adds search, a task manager and Quick Look, in one exe of about 2 MB. It was accepted into Microsoft's [winget package repository](https://github.com/microsoft/winget-pkgs/pull/521857).

<sub>SOLO BUILD WITH CLAUDE CODE · RUST · WINDOWS 11</sub><br>
[Download](https://github.com/harisankar-work/lumen/releases/latest) · [45-second demo](https://github.com/harisankar-work/lumen/blob/main/docs/demo.webp) · [Source](https://github.com/harisankar-work/lumen)

<details>
<summary><b>Open the case file</b></summary>
<br>

<img src="assets/lumen.jpg" width="100%" alt="Lumen on a Windows 11 desktop: a menu bar along the top and a glass dock at the bottom, with the icon under the pointer enlarged">
<sub>Sample data</sub>

**The evidence.** It uses about 40 to 45 MB of memory when idle, and a small helper brings the Windows taskbar back if it crashes.

**The design choice.** One file, nothing to install, and it's open source.

</details>

<br>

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

## Where to next?

<p align="center">
<a href="https://www.linkedin.com/in/harisankar-s1/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/ticket-hiring-dark.svg"><img src="assets/ticket-hiring-light.svg" width="48%" alt="Hiring? Let's talk. Message me on LinkedIn."></picture></a>
<a href="https://flowers-for-you-lilies.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/ticket-curious-dark.svg"><img src="assets/ticket-curious-light.svg" width="48%" alt="Just curious? Take flowers. Pick a bouquet."></picture></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg">
  <img src="assets/footer-light.svg" width="100%" alt="More things in the making. Thanks for reading.">
</picture>

<!-- Assets: run scripts/build_assets.py. To add a project, copy a case above and add its scene to CASES. -->
