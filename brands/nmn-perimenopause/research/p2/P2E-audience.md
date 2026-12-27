# P2E — Audience size and who she is (lane E)

**Scope:** ONE problem, no product: US women in perimenopause who are exhausted. All rows read **27 Dec 2026**. US only unless marked "not US".
**Labels:** VERBATIM = page, file or abstract opened and copied · SNIPPET = search-result text only · DATA = official table or tool figure · INFERENCE = my arithmetic or reading.
**Kept separate throughout:** perimenopause (stated or staged) · suspects perimenopause · menopause/post · general tired adults.
**Reused rows** from the earlier pass (`../E-audience.md`) are marked "reused"; those a decision rests on were re-opened today and are marked "re-checked".
**Raw:** `/tmp/claude-0/s/723280983650/scratchpad/peri2/raw/E/web/`, `…/pubmed/`; Census file in `/tmp/claude-0/s/723280983650/scratchpad/peri/raw/E/census/`.

---

## 1. The funnel: US women 35–54 → in perimenopause → fatigued → moderate/severe or work-affecting

| # | Step | Figure | Source and what it really measures | Label |
|---|---|---|---|---|
| 1 | US women 35–54 | **43,251,368** (35–39: 11,622,452 · 40–44: 11,182,143 · 45–49: 10,342,933 · 50–54: 10,103,840). Women 40–54: 31,628,916 | Census Vintage 2025 national estimates, female, by single year of age | DATA (official file), reused [S1] |
| 2a | In perimenopause — society estimate | "approximately two million women begin perimenopause each year in the United States and remain in this phase for roughly 4 to 8 years" → 2M × 4–8 yrs = **8–16 million** at any time | The Menopause Society press release, 15 Jul 2026. A statement ("It is estimated"), not a count; no source given for the two million | VERBATIM quote, re-checked; multiplication INFERENCE [S2] |
| 2b | In perimenopause — age proxy | Women aged 47–51 = **9,957,267** | Census, using median onset 47.5 (Massachusetts Women's Health Study, 1992) and average menopause ~51–52 (NIA). Age is a proxy, not a diagnosis | INFERENCE, reused [S1][S4][S5] |
| 2c | In perimenopause — CDC survey definition | 3.7% of women 40–59 → 3.7% × 41,964,597 = **1.55 million** | NHIS 2015: "74.2% of women are premenopausal, 3.7% are perimenopausal, and 22.1% are postmenopausal". Perimenopausal here = last period ≤1 year ago and stopped — far narrower than everyday use | VERBATIM share, reused; count INFERENCE [S7] |
| 2 | **Step-2 verdict** | **NOT PROVEN as a single count.** Working range 8–16M (society estimate); ~10M by age proxy; 1.55M on the narrow CDC definition | No population survey counts women in perimenopause as women use the word. SWAN measured the transition lasting 4.37–8.57 years (median by onset quartile), which supports the 4–8 year span, not the 2M inflow | [S2][S6][S7] |
| 3a | Fatigued — best US cohort figure | "Feeling tired 620 (26.63)" · "Feeling worn out 562 (24.16)" · "Having energy 1,168 (50.24)" · "Full of pep 1,163 (50.02)" — % answering "all of the time, most of the time, or a good bit of the time" | SWAN, N = 2,329 women at first follow-up, mean age 47.3 (SD 2.6), 7 US sites; 50.5% White, 23.7% Black, 10.9% Japanese, 9.5% Chinese, 5.4% Hispanic. Community cohort from 1997, **not nationally representative; mixes pre-, early- and late-perimenopausal women**. SF-36 items; paper's table says past 4 weeks, its text says past 2 weeks. Funder NIH | VERBATIM (full paper) [S9] |
| 3b | Fatigued — national survey, all women by age | "felt very tired or exhausted most days or every day in the past 3 months": women 18–44 **20.3%**, 45–64 **15.3%** | CDC NHIS 2022, nationally representative. **Not split by menopause stage**; note the younger band is higher | VERBATIM, reused [S8] |
| 3c | Unrested — national survey, by stage | Did not wake rested 4+ days in past week: premenopausal 47.0%, **perimenopausal 49.9%**, postmenopausal 55.1%. Sleeps <7 h: perimenopausal 56.0% | CDC NHIS 2015, narrow definition (2c). Measures unrefreshing sleep, not fatigue | VERBATIM, reused [S7] |
| 3 | **Step-3 verdict** | Population-anchored: **~24–27% of midlife women** are tired/worn out a good bit of the time or more (SWAN); nationally 15–20% of women are very tired most days (NHIS). Applied to step 2: 8–16M × 24.2–26.6% = **1.9–4.3 million**; × 15.3–20.3% = **1.2–3.2 million** | Rates are not perimenopause-only (3a mixes stages; 3b has no stage), and the base is an estimate. A direct US count of "perimenopausal and fatigued" is **NOT PROVEN** | INFERENCE |
| 3d | Fatigued — self-selected, shown separately | **52%** report fatigue new or worse since their mid-30s (50% late-reproductive stage, 55% menopausal transition); fatigue "the most burdensome symptom in both LRS and MT+ groups" | Women Living Better online survey, 2020, convenience sample, 1,529 staged women aged 35–55, 70% US. "Sources of Funding: None reported"; lead author runs Women Living Better | VERBATIM (full paper) [S10] |
| 3e | Fatigued — self-selected app users, **not US-only** | Women 35+: "fatigue (83%), physical and mental exhaustion (83%)"; those saying they are in perimenopause: exhaustion 95%, fatigue 93% | Flo app survey with Mayo Clinic, 17,494 women in 158 countries. Any severity. Several authors are Flo employees with equity | Abstract VERBATIM; 95%/93% SNIPPET; reused [S11] |
| 3f | If self-selected rates were applied (do **not** use as the size) | 52% → 4.2–8.3M; 83–93% → 6.6–14.9M | Shown only to mark the gap between survey volunteers and population data | INFERENCE |
| 4 | Moderate/severe, or affecting work | **NOT PROVEN for perimenopausal fatigue.** Searched PubMed (fatigue/tired/"lack of energy" + perimenopause + severity/prevalence/work + United States; SWAN fatigue; Seattle Midlife Women's Health Study), AARP, Mayo, CDC | The SWAN threshold in 3a ("a good bit of the time" or more) is the nearest population-anchored severity cut: 24–27% | – |
| 4a | Best work figure — all menopause symptoms, not fatigue, not perimenopause-only | "597 women (13.4%) reported at least one adverse work outcome due to menopause symptoms; 480 women (10.8%) reported missing work in the preceding 12 months (median, 3 days missed)" | 4,440 employed women aged 45–60 in Mayo Clinic primary care (four sites), mean age 53.9, **93.0% White, 16.1% response rate** | VERBATIM (abstract) [S14] |
| 4b | Best severity figure — whole symptom scale, self-selected | Among women 30–35, 55.4% "moderate" or "severe" on the Menopause Rating Scale; 36–40: 64.3% | UVA Health + Flo, >4,400 US women 30+, online survey and Flo app. Scale total, not the fatigue item. Journal page (npj Women's Health) returned 503; figures from the university release | VERBATIM (press release) [S16] |
| 4c | Daily-life interference, self-selected | "Sixty-three percent (63.3%) of participants reported NFLM ['not feeling like myself'] 50% of the time or more over the previous 3 months"; strongest correlate "fatigue (r = 0.491)" | Women Living Better survey, 1,263–1,320 women, 2020 | VERBATIM (full paper) [S39] |

**Evidence against "perimenopause is why she is tired" (reported as fully as the evidence for):**
- SWAN, 3,302 US women: "Menopause status was unrelated to bodily pain, vitality, role-emotional, or social functioning." "The menopausal transition showed little impact on HRQL when adjusted for symptoms, medical conditions, and stress." VERBATIM (abstract), reused [S13].
- National data: very-tired-most-days is **higher at 18–44 (20.3%) than at 45–64 (15.3%)** [S8]; unrested mornings are nearly as common before perimenopause (47.0%) as in it (49.9%) [S7].
- SWAN 2025: fatigue tracks heavy bleeding — any heavy bleeding, tired OR 1.33 (1.10–1.62); ≥3 episodes OR 1.62 (1.11–2.38), fully adjusted [S9]. Tiredness in this group has more than one driver.
- Women Living Better: fatigue was as common **before** cycle changes (50%) as in the transition (55%) [S10].

**So What → do this:** Size the core buyer at **roughly 2–4 million US women** (range 1.2–4.3M), stated as an estimate built from a society figure × a cohort rate — and never as a census of "perimenopausal women with fatigue", which does not exist. Volunteer-survey figures (52–93%) show how central tiredness is to women who already identify with perimenopause; they are not the market size. The lead should not claim the tiredness is caused by perimenopause — the best US cohort did not find that.

---

## 2. Who she is

| # | Trait | Figure | Applies to | Label |
|---|---|---|---|---|
| 5 | In paid work | Employed share of population: 75.9% (40–44), 76.2% (45–49), 73.8% (50–54); 23,786 thousand of 31,570 thousand = **75.3% of women 40–54** | US women, BLS Current Population Survey, 2025 annual averages. Not re-opened today (bls.gov returned 403) | VERBATIM table, reused; 75.3% INFERENCE [S17] |
| 6 | Household income | Median household income, householder aged 45–54: **$116,800** in 2024 (all households $83,730) | US households, Census P60-286; householder of either sex | SNIPPET, reused [S18] |
| 7 | Education | **NOT PROVEN (population-based).** Census API now requires a key (not requested); CPS attainment table URLs returned 404 | Volunteer samples skew educated: Women Living Better "34% having completed college, and 39% having earned a graduate degree" — do not read that as the population | VERBATIM for the sample only [S10] |
| 8 | Has had children | Childlessness among women 45–50: "from 16.7% in 2014 to 14.9% in 2024" → ~85% have had a child | US women, Census CPS Fertility Supplement | VERBATIM [S19] |
| 9 | Children at home | "Four in Five Family Households With a Householder Ages 35-39 Included a Child Under 18 in 2024"; "Children of the householder (of any age) were most common in family households where the householder was 40 to 44 years old (84%)" | Family households by age of householder (either sex), CPS 2024. Share of *women* 40–54 with a child under 18 at home: NOT PROVEN | VERBATIM [S19] |
| 10 | Squeezed between children and parents | "More than half in this age group (54%)" of adults in their 40s are in the sandwich generation; ages 50–59: 45% | US adults of both sexes, Pew survey 2–8 Sep 2025. "Has a parent 65+" is not the same as giving care | VERBATIM, re-checked [S22] |
| 11 | Gives unpaid eldercare | Women 45–54: **20.4%** provided unpaid eldercare in 2023–24 (men 17.1%) | BLS American Time Use Survey. bls.gov returned 403; search-result text only | SNIPPET [S21] |
| 12 | Caregiver profile | 63 million family caregivers; "Three in 5 caregivers are women, and on average, caregivers are 51 years old"; "29 percent of caregivers fall into the sandwich generation… Among caregivers under age 50, that number rises to 47 percent" | AARP + National Alliance for Caregiving, Caregiving in the U.S. 2025 | VERBATIM [S20] |
| 13 | Caregiving costs women more | Caring for an aging parent has hurt emotional well-being for women 47% vs men 30%, physical health 38% vs 26% | US adults caring for a parent 65+, Pew, Feb 2026 | VERBATIM [S22b] |
| 14 | Does not know her stage | "34% (95% CI: 33%-35%) of participants reported being unsure of their reproductive stage… peaking at 42%… among those aged 40-44"; drivers: "Symptom confusion and attribution were the most common (56%)", knowledge gaps 28%, barriers to care 16% | 7,640 US women 35+, cross-sectional survey by Flo Health with Mayo Clinic co-authors (recruitment route not stated in the abstract; Flo-employed authors hold equity). Not shown to be a population sample | VERBATIM (abstract) [S3] |
| 15 | Supplement use — government | Women 40–59: 64.4% used any dietary supplement in past 30 days | NHANES 2017–18 | SNIPPET, reused [S27] |
| 16 | Supplement use — current polls | "78% of U.S. adults are currently taking supplements"; ages 30–49: 76% any, 63% vitamins/minerals, 35% protein, 28% omega oils, 23% herbals | Pew, 3,554 US adults, 6–12 Jul 2026. Not split by sex × age on the page | VERBATIM [S28] |
| 17 | | "75% currently use dietary supplements, including 46% who use them regularly"; "Thirty-one percent of adults say supplements being too expensive has discouraged them" | CRN (industry trade body) / Morning Consult, 3,005 US adults, Sept 2026 | VERBATIM [S29] |
| 18 | Seeking menopause supplements | "54% of women aged 35–49 are actively seeking supplements to ease symptoms associated with menopause"; "64% of women research treatment options independently before consulting a healthcare provider" | NielsenIQ report page, 2025; sample and method not stated | VERBATIM [S30] |
| 19 | What symptomatic women take | 61.1% take any supplement; 28.9% take one *for* menopause symptoms; among users: multivitamin 55.8%, vitamin D 52.9%, magnesium 51.4%, probiotics 41.3%; "48 (42.5%) identified personal research as the main factor" | 226 peri/postmenopausal women aged 45–65, **self-selected** online sample, July–Aug 2024, Frontiers in Global Women's Health 2026 | VERBATIM [S31] |
| 20 | What treatment she uses | "Only 7.2% of respondents reported using MHT prescription medication… Supplements were the most common option, with 8.1% relying on nonprescription remedies" | GoodRx Research survey, 1,500 respondents, Feb 2025 (goodrx.com returned 403; read in Stacker's republication). Sample definition not shown | VERBATIM (republication) [S32] |
| 21 | Where she is online | Facebook: 78% of ages 30–49, 71% of 50–64, 77% of women. Instagram: 64% / 41% / 56%. TikTok: 45% / 31% / 43% | US adults, Pew Social Media Fact Sheet, survey Jan–Jun 2026. Age and sex are separate cuts — do not multiply | VERBATIM table, reused [S33] |
| 22 | Reddit as her symptom-checker | "the subreddit r/perimenopause nearly quadrupled from Jan. 1 to June 30, 2025, compared to the same period in 2024"; "70% of women felt more prepared for healthcare conversations after using Reddit" (April 2026 Reddit survey) | News article citing Weber Shandwick and Reddit's own data. Subreddit and Facebook-group **member counts: NOT PROVEN** (search returned none; Reddit pages not opened, per the brief) | VERBATIM (secondary) [S34] |
| 23 | Health information habits | "55% of women in their 30s and 40s said they get health information from influencers" (Pew, as quoted) | Same article quoting Pew; Pew page not opened | VERBATIM (secondary) [S34] |
| 24 | Search geography | Per-capita interest highest in Vermont, Maine, New Hampshire, Oregon, Montana, Wyoming; lowest in Nevada, Texas, Florida, DC | Google Trends "perimenopause", US, 5 years (see P2E-demand §1g) | DATA |

### 2b. What she already spends

| # | Measure | Figure | Applies to | Label |
|---|---|---|---|---|
| 25 | Total yearly spend, all US women with symptoms | "women spend over $13 billion annually on treating their menopause symptoms — over $10 billion on nonmedical treatments, over $4.5 million on copays, and over $2.7 billion on hormone replacement therapy (HRT)" | AARP survey, Sept 2023, 1,510 US women 35+ with ≥1 symptom, working or previously employed. Page gives no per-woman figure | VERBATIM [S15] |
| 26 | Monthly spend on supplements | "23% between $50 and $100 and another 5% spending over $100" → about 72% under $50 a month | GoodRx survey, 1,500 respondents, Feb 2025; among supplement users | VERBATIM (republication); 72% INFERENCE [S32] |
| 27 | Monthly spend on OTC / prescriptions | OTC: "84% of women spend less than $50, but 14% spend up to $100 per month". Prescriptions: "76% of women spend less than $50 per month, while nearly 19% pay between $50 and $100… (5.4%) spend over $100" | same | VERBATIM (republication) [S32] |
| 28 | Cost strain | "42% found [OTC treatments and supplements] at least somewhat difficult to afford"; "Nearly 1 in 5 women (21%) have put off or avoided menopause treatment due to financial concerns" | same | VERBATIM (republication) [S32] |
| 29 | Shelf prices she sees | Median page-1 price $21–25 on Amazon and Walmart for perimenopause queries; premium listings $36–64 | P2E-demand §2 | INFERENCE from VERBATIM cards |
| 30 | Average yearly spend per perimenopausal woman | **NOT PROVEN.** AARP gives a national total only; GoodRx gives bands, not a mean; an older MEPS estimate ($248 mean annual direct cost, 2010–12 dollars) was seen as search text only and predates this market | – | SNIPPET for MEPS [S41] |

### 2c. Race and ethnicity — onset and symptom burden (SWAN, US)

| # | Finding | Figure | Study | Label |
|---|---|---|---|---|
| 31 | Age at menopause, Black vs White | "Black women had a statistically significant 8.5 months earlier median age at menopause than did White women (52.17 years vs 52.88 years)"; after adjustment "3.1 months, with the difference no longer statistically significant" | SWAN review, Harlow et al. 2022 (NIH-funded) | VERBATIM (full paper) [S23] |
| 32 | Age at menopause, all five groups | "Median age at the FMP was 52.54 years (n = 1,483…). Controlling for sociodemographic, lifestyle, and health factors, we found that racial/ethnic groups did not differ in age at the FMP." | SWAN, 3,302 women, 7 US sites, 1996–2007 | VERBATIM (abstract) [S25] |
| 33 | Surgical menopause | "Black women were twice as likely as White women to have undergone hysterectomy/oophorectomy (30% vs 15%)" | SWAN screening survey | VERBATIM [S23] |
| 34 | How long hot flashes last | "The median total VMS duration was 7.4 years… African American women reported the longest total VMS duration (median, 10.1 years)" | SWAN, 1,449 women with frequent VMS | VERBATIM (abstract) [S24] |
| 35 | Quality of life at entry | "Black women began SWAN with less favorable HRQL than did White women: ~ 30% vs. ~ 20% scored in the worst quartiles of social function and pain" | SWAN | VERBATIM [S23] |
| 36 | Depression | Incident depression over 7 years: Black women 20% vs White 13% | SWAN Mental Health study | VERBATIM [S23] |
| 37 | Hormone-therapy use | 2020: Hispanic 2.6%, non-Hispanic Black 0.5%, non-Hispanic White 5.8% of postmenopausal women | NHANES, 13,048 women, JAMA Health Forum 2024 | VERBATIM (abstract) [S26] |
| 38 | Fatigue by race/ethnicity | **NOT PROVEN.** The SWAN fatigue paper reports prevalence for the whole sample only (in what I read); it cites an earlier SWAN symptom-cluster analysis in which fatigue ran through all clusters and the most symptomatic clusters were associated with financial strain, White race/ethnicity, obesity and smoking | Harlow 2025 citing Harlow 2017 | VERBATIM (as cited) [S9] |
| 39 | Race/ethnicity mix of US women 35–54 | NOT PROVEN in this lane (Census detail file not pulled) | – | – |

**So What → do this:** Picture her as a working woman (3 in 4 employed), in a household earning above the US median, almost certainly a mother, often with a parent to look after, already taking supplements (64–78%), on Facebook first and Instagram second, using Reddit and search to work out whether what she feels is perimenopause — one in three is not sure. She already spends, mostly under $50 a month, and 42% say even that is hard to afford. Do not write as if all readers are White professionals: the surveys that describe "her" over-sample exactly that group, and Black women in SWAN carry longer and heavier symptom loads with far lower use of hormone therapy.

---

## 3. Other buyer groups that share the problem (for comparison)

| # | Group | Size | Proof of tiredness | Label |
|---|---|---|---|---|
| 40 | **Core: women in perimenopause, tired** | ~2–4M (range 1.2–4.3M) | SWAN 24–27%; NHIS 15–20% | INFERENCE (section 1) |
| 41 | **Suspects perimenopause but unsure** | 34% unsure of stage × 43.25M women 35–54 = **~14.7M**; 42% × 11.18M women 40–44 = **~4.7M** | Rate is from a Flo Health survey (n = 7,640) whose sampling is not stated in the abstract — not shown to be a population sample; "unsure" is not "tired". Uncertainty was 37% "among those with severe symptom burden". Search: "am i in perimenopause" +100%, "perimenopause test" as large as "perimenopause supplements" | VERBATIM rate [S3]; counts INFERENCE; population share NOT PROVEN |
| 42 | **Post-menopausal women** | Women 55–64: **21,303,968**; 65+: 35,583,547; all 55+: 56,887,515. Among women 40–59, 22.1% postmenopausal (NHIS 2015) ≈ 9.3M | Did not wake rested 4+ days: **55.1%** of postmenopausal women 40–59 (highest of the three stages) [S7]; very tired most days, women 45–64: 15.3% [S8] → ~6.4M women 45–64 (15.3% × 41,750,741), any stage. Search: "menopause fatigue" ≈ "perimenopause fatigue" in size; "post menopause fatigue" is a listed related query | DATA [S1]; counts INFERENCE |
| 43 | **Women on hormone therapy and still tired** | Users, not "still tired": 4.9M MHT prescriptions dispensed per month to women 40–74 (June 2026), 68% to ages 40–59 → ≤ ~3.3M prescriptions/month in 40–59; **prescriptions, not women** (one woman can fill two products). Earlier baseline: 4.7% of postmenopausal women in 2020 (NHANES). Epic: 50.4 prescriptions per 1,000 women 50–65 with care encounters, Q3 2025. Survey shares: 7.2% (GoodRx, Feb 2025), 11.5% (self-selected, 2024) | Share of users who remain fatigued: **NOT PROVEN** (no study found; searched PubMed for fatigue + hormone therapy + persistent/residual) | VERBATIM [S36][S26][S37][S32][S31]; bound INFERENCE |
| 44 | **Women 30–37 with early symptoms** | Women 30–37: **18,620,252** (30–34: 11,561,557) | Self-selected only: 55.4% of women 30–35 and 64.3% of 36–40 moderate/severe on the Menopause Rating Scale (>4,400 US app/online respondents); late-reproductive-stage women in the Women Living Better survey report fatigue 50%. National: very tired most days, women 18–44, 20.3%. Population share with perimenopause-type symptoms at 30–37: NOT PROVEN | DATA [S1]; VERBATIM rates [S16][S10][S8] |
| 45 | **Partners or daughters buying for her** | **NOT PROVEN.** No source gives the share of menopause products bought by someone else | Nearest: 450 men with partners aged 45–64 and ≥1 symptom, recruited from "an online research marketplace" (country not stated in the abstract) — "difficulty sleeping (54%) and lack of energy (49%) being frequently identified"; 72% discussed symptoms; "somewhat/very influential (75%) in their partner's decision to seek treatment". Influence, not purchase. Funded and co-authored by TherapeuticsMD (a hormone-therapy maker); 33% completion | VERBATIM (abstract) [S35] |
| 46 | **General tired women, no stage named** | Women 40–54 very tired most days: 15.3–20.3% × 31.63M = **4.8–6.4M**; women 45–64: ~6.4M | NHIS 2022. Search: "why am I so tired" is flat and large; "why am i always tired and have no energy female" +1,450% to +3,700% rising | INFERENCE on VERBATIM rates [S8][S1] |

**Comparison against the brief's rule ("at least as big AND stronger proof of pain or buying"):**
- *Suspects but unsure* (row 41) is plausibly **bigger** than the core (4.7M at 40–44 alone, if the survey rate held) and the search data shows her looking for an answer — but the rate is self-selected and there is no proof these women are tired or buying. Bigger: plausible. Stronger proof: **no**.
- *Post-menopausal* (row 42) is **bigger** (21M aged 55–64) with the highest unrested rate (55.1%) and an established "menopause" shelf (Estroven 20K+/month). But it is the most crowded wording on every marketplace, and its search interest in fatigue is no larger than perimenopause's. Bigger: yes. Stronger proof of buying: yes for menopause products in general, not shown for fatigue.
- *On hormone therapy, still tired* (row 43): fastest-growing base (+141% dispensing) but the "still tired" share is unknown. Size NOT PROVEN.
- *30–37* (row 44): large base, only volunteer data. NOT PROVEN.
- *Partners/daughters* (row 45): NOT PROVEN.
- *General tired women* (row 46): larger and nationally measured, with far bigger generic sales (iron, magnesium, "energy for women over 40" pages), but no stage identity to address her by.

**So What → do this:** None of the alternatives clears both bars on sourced evidence. The honest ranking is: core perimenopause-tired (2–4M, estimate) and post-menopausal (bigger, proven shelf) are the two with real numbers; "unsure if it's perimenopause" is the most interesting adjacent group because one in three women is in it and she is actively searching — treat her as the same woman one step earlier, not a separate market, unless lane evidence on pain and buying says otherwise.

---

## 4. NOT PROVEN (and what was searched)

1. **A count of US women in perimenopause** as women use the word — only a society estimate (2M/yr × 4–8 yrs), an age proxy and a narrow CDC definition.
2. **A US population prevalence of fatigue among perimenopausal women**, and any **moderate/severe** or **work-affecting** share specific to perimenopausal fatigue. PubMed and web searches returned cohort associations and volunteer surveys only.
3. **That perimenopause causes the fatigue** — SWAN found menopause status unrelated to vitality after adjustment.
4. **Education** of US women 35–54 from a population source (Census API key wall; CPS table links 404).
5. **Share of women 40–54 with a child under 18 at home**; **race/ethnicity mix of women 35–54**.
6. **Fatigue prevalence by race/ethnicity.**
7. **Average annual spend per perimenopausal woman** on menopause-related products.
8. **Member counts** of perimenopause subreddits and Facebook groups.
9. **Share of hormone-therapy users who are still tired**; number of women (not prescriptions) on hormone therapy in 2026.
10. **Share of purchases made by partners or daughters.**
11. Full text of the npj Women's Health 2025 paper (nature.com 503) and the GoodRx original (403) — figures taken from the university release and a republication.

## 5. Corrections against the earlier pass

- Earlier pass had **no fatigue prevalence** from SWAN ("No prevalence in the abstract"). Opened the full paper: tired 26.6%, worn out 24.2% (N = 2,329). The earlier pass gave 1.2–3.2M ("very tired most days") and 4–8M ("unrested", a sleep measure). The SWAN fatigue rate gives **1.9–4.3M**; the 4–8M sleep line should no longer be quoted as a fatigue estimate.
- Earlier pass marked eldercare and children-at-home NOT PROVEN. Now: eldercare 20.4% of women 45–54 (SNIPPET), caregiver profile and childlessness (VERBATIM); children under 18 at home by women's age remains NOT PROVEN.
- Earlier pass could not find spend; now AARP national total and GoodRx bands (per-woman mean still NOT PROVEN).
- Earlier Pew "sandwich" row carried a wrong publication date in its source line; re-opened today: survey 2–8 Sep 2025, 54% of adults in their 40s.
- Earlier CRN 2019 row replaced by CRN 2026 and Pew 2026.
- Dropped: every row framed around one ingredient, GLP-1 and night-shift comparison rows.

## Sources

- [S1] https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/national/asrh/nc-est2025-agesex-res.csv · US Census Bureau, Vintage 2025 · 27 Dec 2026.
- [S2] https://menopause.org/news/many-women-still-confused-about-perimenopause · The Menopause Society, 15 Jul 2026 · 27 Dec 2026.
- [S3] https://pubmed.ncbi.nlm.nih.gov/42445976/ · Xu Y et al., Menopause 2026 (online 14 Jul) · PubMed · 27 Dec 2026.
- [S4] https://www.nia.nih.gov/health/menopause/what-menopause · NIH National Institute on Aging · 27 Dec 2026 (earlier pass).
- [S5] https://pubmed.ncbi.nlm.nih.gov/1565019/ · McKinlay SM et al., Maturitas 1992 · PubMed · 27 Dec 2026 (earlier pass).
- [S6] https://pubmed.ncbi.nlm.nih.gov/27676632/ · Paramsothy P et al., Menopause 2017 (SWAN) · PubMed · 27 Dec 2026 (earlier pass).
- [S7] https://www.cdc.gov/nchs/products/databriefs/db286.htm · CDC NCHS Data Brief 286 (NHIS 2015) · 27 Dec 2026 (earlier pass).
- [S8] https://pmc.ncbi.nlm.nih.gov/articles/PMC10651319/ · CDC QuickStats, NHIS 2022 · 27 Dec 2026 (earlier pass).
- [S9] https://menopause.org/wp-content/uploads/press-release/MENO-D-24-00371.pdf · Harlow SD et al., Menopause 2025 (SWAN; PubMed 40067756) · full paper · 27 Dec 2026.
- [S10] https://pmc.ncbi.nlm.nih.gov/articles/PMC8549458/ · Coslov N, Richardson MK, Woods NF, Menopause 2021 (Women Living Better survey) · PMC · 27 Dec 2026.
- [S11] https://pubmed.ncbi.nlm.nih.gov/41603602/ and https://flo.health/newsroom/flo-health-and-mayo-clinic-collaborate-to-publish-first-of-its-kind-global-digital-study-on-perimenopause-awareness · Hedges MS et al., Menopause 2026 · 27 Dec 2026 (earlier pass).
- [S13] https://pubmed.ncbi.nlm.nih.gov/19436224/ (Avis NE et al., Menopause 2009) and https://pubmed.ncbi.nlm.nih.gov/14583689/ (Avis NE et al., Med Care 2003) · PubMed · 27 Dec 2026 (earlier pass).
- [S14] https://pubmed.ncbi.nlm.nih.gov/37115119/ · Faubion SS et al., Mayo Clin Proc 2023 · PubMed · 27 Dec 2026.
- [S15] https://www.aarp.org/pri/topics/work-finances-retirement/employers-workforce/menopause-workplace/ · AARP Research, Jan 2024 · 27 Dec 2026.
- [S16] https://news.virginia.edu/node/375971 and https://www.eurekalert.org/news-releases/1074704 · UVA Health release on Cunningham AC et al., npj Women's Health 2025 (doi 10.1038/s44294-025-00061-3) · 27 Dec 2026.
- [S17] https://www.bls.gov/cps/cpsaat03.htm · BLS Current Population Survey, table 3, 2025 · 27 Dec 2026 (earlier pass).
- [S18] https://www2.census.gov/library/publications/2025/demo/p60-286.pdf · US Census Bureau, Income in the United States: 2024 (search-result text) · 27 Dec 2026 (earlier pass).
- [S19] https://www.census.gov/library/stories/2025/09/older-mothers.html and https://www.census.gov/library/stories/2024/11/family-households.html · US Census Bureau · 27 Dec 2026.
- [S20] https://www.aarp.org/caregiving/basics/caregiving-in-us-survey-2025/ and https://www.aarp.org/press/releases/2025-07-24-new-report-reveals-crisis-point-for-americas-63-million-family-caregivers.html · AARP / National Alliance for Caregiving · 27 Dec 2026.
- [S21] https://www.bls.gov/news.release/elcare.t01.htm · BLS, Unpaid Eldercare in the United States 2023–2024 (search-result text; site 403) · 27 Dec 2026.
- [S22] https://www.pewresearch.org/short-reads/2022/04/08/more-than-half-of-americans-in-their-40s-are-sandwiched-between-an-aging-parent-and-their-own-children/ · Pew Research Center (page updated with Sept 2025 survey) · 27 Dec 2026.
- [S22b] https://www.pewresearch.org/social-trends/2026/02/26/family-caregiving-in-an-aging-america/ · Pew Research Center · 27 Dec 2026.
- [S23] https://pmc.ncbi.nlm.nih.gov/articles/PMC8822825/ · Harlow SD et al., Women's Midlife Health 2022 (SWAN Black–White disparities review) · PMC · 27 Dec 2026.
- [S24] https://pubmed.ncbi.nlm.nih.gov/25686030/ · Avis NE et al., JAMA Intern Med 2015 (SWAN) · PubMed · 27 Dec 2026.
- [S25] https://pubmed.ncbi.nlm.nih.gov/23788671/ · Gold EB et al., Am J Epidemiol 2013 (SWAN) · PubMed · 27 Dec 2026.
- [S26] https://pubmed.ncbi.nlm.nih.gov/39331372/ · Yang L, Toriola AT, JAMA Health Forum 2024 · PubMed · 27 Dec 2026.
- [S27] https://www.cdc.gov/nchs/products/databriefs/db399.htm · CDC NCHS Data Brief 399 (NHANES 2017–18; search-result text) · 27 Dec 2026 (earlier pass).
- [S28] https://www.pewresearch.org/short-reads/2026/09/10/about-8-in-10-americans-take-supplements-and-many-see-them-as-important-to-their-health/ · Pew Research Center · 27 Dec 2026.
- [S29] https://www.crnusa.org/newsroom/new-crn-survey-finds-76-americans-say-fda-supplement-listing-would-increase-consumer · Council for Responsible Nutrition · 27 Dec 2026.
- [S30] https://nielseniq.com/global/en/insights/report/2025/hot-flashes-cold-shoulders-the-underserved-womens-health · NielsenIQ · 27 Dec 2026.
- [S31] https://www.frontiersin.org/journals/global-womens-health/articles/10.3389/fgwh.2026.1924461/full · Frontiers in Global Women's Health 2026 · 27 Dec 2026.
- [S32] https://stacker.com/stories/health/many-women-skip-menopause-treatment-due-high-cost-survey-shows · Stacker republication of GoodRx Research (original https://www.goodrx.com/healthcare-access/research/menopause-survey-affordability returned 403) · 27 Dec 2026.
- [S33] https://www.pewresearch.org/internet/fact-sheet/social-media/ · Pew Research Center · 27 Dec 2026 (earlier pass).
- [S34] https://stacker.com/stories/womens-health/women-are-building-online-communities-get-answers-about-whether-theyre · Stacker · 27 Dec 2026.
- [S35] https://pubmed.ncbi.nlm.nih.gov/31188286/ · Parish SJ et al., MATE survey, Menopause 2019 · PubMed · 27 Dec 2026.
- [S36] https://www.contemporaryobgyn.net/view/menopausehormonetherapy-dispensing-rose-141-percent-2023-2026 · Contemporary OB/GYN on Sarnak et al., JAMA 2026 (PubMed 43056087) · 27 Dec 2026.
- [S37] https://media.epic.com/epicresearch/wordpressmedia/pdfs/hormone-replacement-therapy-prescriptions-for-women-up-72-since-2021.pdf · Epic Research · 27 Dec 2026.
- [S39] https://pmc.ncbi.nlm.nih.gov/articles/PMC11465791/ · Coslov N et al., Menopause 2024 ("not feeling like myself") · PMC · 27 Dec 2026.
- [S41] https://pmc.ncbi.nlm.nih.gov/articles/PMC5620512/ · MEPS-based cost study (search-result text) · 27 Dec 2026.
