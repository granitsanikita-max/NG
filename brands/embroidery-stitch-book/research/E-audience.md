# E-audience: size, profile and problem size (lane E)
All sources read 30 Dec 2026. Tags: DATA = number read from a table or computed by me from a public microdata file; VERBATIM = exact words on a page I opened; SNIPPET = search excerpt only; INFERENCE = my own step. Ranges in brackets are 95% intervals that ignore survey design, so the true range is wider.

## 0. Answer first
| Question | Answer | Solidity |
|---|---|---|
| US women 50+ who live alone | **16.09 million** (Mar 2026) | DATA |
| ...who shop online | **about 8.8 million: above the coach's 5M floor** | DATA x DATA |
| ...who shop online AND use social networks (the Meta-reachable slice) | **about 6.6 million: above the floor** | DATA x DATA |
| ...who already did any needle craft in the past year | **about 3.6 million: BELOW the floor** | DATA |
| ...existing needle crafters who also shop online / also use social | about 2.0M / 1.5M | INFERENCE (assumes independence) |
| ...who feel lonely at least sometimes | about 5.9M; with online shopping about 3.2M | DATA / INFERENCE |
| "Would try embroidery but does not do it now" | **NOT PROVEN.** No survey found | - |

**So what:** the market passes only if the brand sells to women alone 50+ who are NOT already stitchers (beginners and returners). An existing-stitcher target fails the floor. A "lonely" target is also smaller, and most of these women say they are rarely or never lonely (section 6), so aim at the long evening, not at loneliness.

## 1. Women living alone by age and marital status
Computed from Census CPS ASEC March 2026 public-use file (household of one; person weight): https://www2.census.gov/programs-surveys/cps/datasets/2026/march/asecpub26csv.zip - DATA, n = 6,111 women 50+ alone. Millions:

| Age | Widowed | Divorced | Never married | Separated | Spouse absent | All | % of women that age who live alone |
|---|---|---|---|---|---|---|---|
| 18-34 | 0.05 | 0.15 | 2.82 | 0.05 | 0.08 | 3.15 | 8.3% |
| 35-49 | 0.08 | 0.56 | 1.65 | 0.12 | 0.16 | 2.57 | 7.7% |
| 50-64 | 0.69 | 2.04 | 1.42 | 0.22 | 0.19 | 4.56 | 14.7% |
| 65-74 | 1.78 | 2.09 | 0.92 | 0.17 | 0.17 | 5.12 | 26.1% |
| 75+ | 4.18 | 1.52 | 0.46 | 0.07 | 0.17 | 6.41 | 40.7% |
| **50+** | **6.65** | **5.65** | **2.81** | **0.46** | **0.53** | **16.09** | |
| 18+ | 6.77 | 6.36 | 7.27 | 0.63 | 0.78 | 21.81 | |

- 65+ alone = 11.53M. This replaces the older "10.1M (ACL 2021, snippet)". The ACL page itself was not opened.
- Cross-check, 2025 file (asecpub25csv.zip): 15.76M women 50+ alone.
- Not every widow lives alone: 11.15M women 50+ are widowed, 6.65M of them live alone.
- Men 50+ alone: 11.14M (not the target).

### Trend since 2000
Census Table AD-3 (tables/families/time-series/adults/ad3-35-64.xls, ad3-65-74.xls, ad3-75andover.xls at www2.census.gov/programs-surveys/demo/) - DATA

| Women alone | 2000 | 2010 | 2023 |
|---|---|---|---|
| 35-64 | 5.96M (11.1%) | 7.06M (11.5%) | 7.23M (11.5%) |
| 65-74 | 2.98M (30.6%) | 3.10M (27.7%) | 4.88M (27.1%) |
| 75+ | 4.44M (49.5%) | 5.01M (47.4%) | 5.63M (41.8%) |

The headcount grows because there are more older women. The SHARE living alone is falling at 65+. Do not write "more and more older women are living alone" without saying it is a count, not a share.
One-person households, all ages: 38.1M (2023), 38.5M (2024), 39.7M (2025), 40.5M (2026) (Table HH-4, hh4.xls). 2025: 29% of households (https://www.census.gov/newsroom/press-releases/2025/families-and-living-arrangements.html).

## 2. The slice, step by step
| Step | Rate | People | Source and solidity |
|---|---|---|---|
| Women 50+ living alone | - | 16.09M | CPS ASEC 2026, DATA |
| Use the internet anywhere | 79.0% | 12.7M | CPS Computer and Internet Use Supplement Nov 2025, DATA |
| ...and shop / book / use consumer services online (past 6 months) | 69.0% of users (+/-1.7, n=3,973) | **8.77M** | same, DATA. The question also covers travel booking, so it is slightly wider than shopping |
| ...and use social networks ("such as Facebook, Twitter, or Instagram") | 51.9% of users do both | **6.60M** | same, DATA |
| Open to needlework | - | **NOT PROVEN** | only current practice is measured: 22.6% (+/-3.3) = 3.6M |
Supplement file: https://www2.census.gov/programs-surveys/cps/datasets/2025/supp/nov25pub.csv

By group (% of internet users who shop online / use social / do both): 50-64 77.5/78.3/64.1; 65-74 72.5/69.4/54.9; 75+ 58.2/56.3/38.3; widowed 61.9/63.3/44.6; divorced or separated 73.9/70.3/56.9; never married 72.4/-/54.9.
Internet use at all: 50-64 88.1%, 65-74 81.3%, 75+ 70.6%; widowed 74.0%, divorced 83.3%.
**Reachable now (shop + social), INFERENCE from the rates above:** 50-64 2.6M, 65-74 2.3M, 75+ 1.7M. By status: divorced/separated 2.9M, widowed 2.2M, never married 1.3M. The biggest reachable marital group is divorced/separated, not widowed.
Adding women 35-49 alone (2.57M; 78.9% of users do both) adds about 1.8M reachable, but that age shows less needlework (15.1%, wide error).

**Facebook itself** (Pew fact sheet table, opened, DATA: https://www.pewresearch.org/internet/fact-sheet/social-media/): ever use Facebook: women 77%, men 63%; ages 50-64 71%, 65+ 59%. YouTube: women 83%, 65+ 65%. Instagram 65+ 21%; TikTok 65+ 11%. No table for women 65+ or for living alone. **So what: Facebook first, YouTube second; not TikTok.**

## 3. Who does needlework
NEA Survey of Public Participation in the Arts, July 2022 microdata (question: "any weaving, crocheting, quilting, needlepoint, knitting, or sewing", past 12 months): https://www2.census.gov/programs-surveys/cps/datasets/2022/supp/jul22pub.csv - DATA. My all-adult figure (11.7%) matches the NEA's published 11.7% (https://www.arts.gov/sites/default/files/SPPA_Comprehensive_Report_FINAL.pdf).

| Group | Did it in past year |
|---|---|
| Women 18+ / men 18+ | 20.1% / 2.7% |
| Women 50+ | 24.5% (+/-2.5) |
| **Women 50+ alone** (n=929) | **22.6% (+/-3.3)** |
| alone 50-64 / 65-74 / 75+ | 17.8% / 27.6% / 23.1% |
| alone widowed / divorced / never married | 26.8% / 20.7% / 17.3% (+/-5 to 8, differences not proven) |
| Metro / non-metro, all adults | 11.2% / 14.3% |
Trend, all adults: 16.0% (2002), 7.1% (2008), 12.7% (2012), 11.7% (2017), 11.7% (2022): flat, not a boom, up to 2022.
- AGAINST: living alone does not raise needlework (22.6% v 24.5% for all women 50+).
- It covers all needle crafts. Embroidery alone at this age: NOT PROVEN.
- Craft Industry Alliance 2025: knitters/crocheters average age 58.8, 51% retired (SNIPPET, from prior notes). TNNA 2016 counted 299 hand embroiderers in 6,147 US adults, about 5% (SNIPPET, 10 years old; the PDF returned 404). A claim that embroiderers' median age fell from 52 to 38 comes from an unverified statistics page: do not use. Association for Creative Industries: nothing open found.

## 4. Profile of women 50+ alone (ICP inputs)
CPS ASEC 2026 unless stated, DATA.
| Field | Figure |
|---|---|
| Household income | median **$34,721**; middle half $18,608-$64,255; 35.1% have $50k+ |
| Income by age | 50-64 $45,320; 65-74 $33,634; 75+ $30,240 |
| Income by status | widowed $32,081; divorced/separated $36,000; never married $38,220 |
| Income bands | <$15k 17.8%; $15-25k 18.5; $25-35k 14.0; $35-50k 14.6; $50-75k 15.0; $75-100k 7.2; $100k+ 12.9 |
| Work | 59.5% retired, 27.9% employed, 8.4% disabled/not working. Employed: 50-64 64.6%, 65-74 22.4%, 75+ 5.9% |
| Home | own 64.2% (widowed 73.4%), rent 34.5%; single-unit house 62.7%; building of 10+ units 21.8%; mobile home about 4.4% |
| Place | South 39.6%, Midwest 21.0, West 20.0, Northeast 19.3; metro 82.8%, non-metro 16.3% |
| Eyes | 6.4% have serious difficulty seeing even with glasses (75+ 8.8%) |
| Company | gets together with people they are close to less than once a week 15.4%; 56.9% went to no club or group meeting in 12 months (Census HTOPS 2026) |
| Hobby money | Single women: "toys, hobbies and playground equipment" $68 a year on average, age 65+ $56 (BLS Consumer Expenditure 2020-21, Table 4110, SNIPPET; BLS refused direct access). The average includes women who spend nothing |

**So what:** $49.99 is a real purchase on about $2,900 a month before tax, and close to the average yearly hobby spend. The core buyer to describe is **55-74, divorced or widowed, homeowner, retired or near it, on Facebook**. 75+ is the biggest group but the hardest to reach online.

### Section 3A: other real groups
| Group | Size (alone) | Shop + social | Note |
|---|---|---|---|
| Widowed 65+ | 5.96M | lowest rates (44.6%) | most needlework (26.8%), most time alone |
| Divorced/separated 50+ | 6.11M | about 2.9M | largest reachable group |
| Never married 50+ | 2.81M | about 1.3M | highest median income |
| Working women alone 50-64 | about 2.9M (64.6% of 4.56M) | rates above | best income, highest loneliness (section 6) |
| Women alone 35-49 | 2.57M | about 1.8M | outside the locked target |

## 5. Hours alone and TV
- Adults 60+ living alone spend "about 10 and a half hours alone each day - almost twice as much time as those who live with a spouse" (Pew, VERBATIM, waking hours; data 2014-17: https://www.pewresearch.org/short-reads/2019/07/03/on-average-older-adults-spend-over-half-their-waking-hours-alone/).
- "Those who are widowed spend a sizable 11 hours a day alone, on average." (AARP 2025, VERBATIM)
- When lonely, 45+ adults say they watch TV or stream (78%) or work on a hobby (66%). The hobby share is LOWER among lonely people (60%) than among others (71%) (AARP 2025, DATA).
- TV, 65+: 4h14m a day (BLS, SNIPPET). TV hours for women living alone: **NOT PROVEN** (BLS returns 403).

## 6. How big is the problem? Most say they are not lonely
**Census Household Trends and Outlook Pulse, 5 waves Mar-Nov 2026 pooled** (some people may answer more than once): "How often do you feel lonely?" https://www2.census.gov/programs-surveys/demo/datasets/hhp/2026/topical/ - DATA

| Group | Always/usually | Sometimes | Rarely | Never |
|---|---|---|---|---|
| **Women 50+ alone (n=7,648)** | **6.7%** | **30.1%** | **34.9%** | **28.3%** |
| Women 50+ not alone | 3.5 | 17.1 | 33.5 | 45.9 |
| alone 50-64 | 11.8 | 32.2 | 30.8 | 25.2 |
| alone 65-74 | 5.3 | 28.5 | 38.1 | 28.2 |
| alone 75+ | 4.4 | 30.1 | 34.8 | 30.7 |
| alone widowed / divorced / never married | 5.9 / 6.7 / 5.8 | 34.2 / 28.9 / 26.8 | 32.7 / 36.0 / 39.4 | 27.2 / 28.4 / 28.0 |
| Men 50+ alone | 8.5 | 32.2 | 31.1 | 28.3 |
| All adults | 7.0 | 20.7 | 32.2 | 40.0 |

**63% of women 50+ living alone say rarely or never lonely.** An earlier Census panel in 2024 gave 45.6% lonely at least sometimes (n=11,426); a different panel, so do not read a trend.

**AARP 2025** (n=3,276, age 45+, 20-item scale; paid for by AARP): https://www.aarp.org/content/dam/aarp/research/topics/social-leisure/relationships/loneliness-social-connections-2025.doi.10.26419-2fres.00983.001.pdf
- Lonely: 40% overall; women 37%, men 42%; ages 45-49 49%, 50-59 45%, 60-69 41%, 70+ 28%.
- Never married 62%, divorced/separated 47%, widowed 41%, married 34%. Income under $25k 63%.
- VERBATIM: "However, they are no more likely than the average 45-plus adult surveyed to be lonely (41% vs. 40%)." (about widowed people)

**Liking it:** "Thirty-five percent of those surveyed agreed that freedom and autonomy are the best parts of living alone, while 22% said loneliness was the worst part." (VERBATIM, https://www.aarp.org/press/releases/2025-11-10-bulletin-more-older-adults-are-living-alone/). Same survey: 59% feel at ease, 56% in control (SNIPPET, n=503).

**Others:**
- CDC NHIS 2025: always/usually lonely 5.4% of adults, women 5.5%, 65+ 4.7%, the lowest age group (opened: https://cdc.gov/nchs/data/hestat/hestat125.htm).
- Gallup 2025: lonely "a lot of the day yesterday" 21% of adults, 15% at 65+ (SNIPPET, news.gallup.com/poll/694199).
- Surgeon General 2023: about half of US adults report loneliness (SNIPPET; older than all the above). NSHAP: not found in the time spent.

## 7. Section 0 scores (1-5)
| Score | Value | Evidence |
|---|---|---|
| Urgency | **2** | Only 6.7% are lonely always/usually; 63% rarely/never; living alone has real upsides for many. Nobody needs a kit tonight |
| Staying power | **4** | Living alone at this age tends to last (INFERENCE); about 10.5 waking hours alone every day; the group grew 15.76M to 16.09M in a year (within survey error) |
| Scope | **3** | 16.1M people, 6.6M reachable, but only 3.6M already do needlework and median income is $34.7k |
Total 9/15: a real, lasting but LOW-URGENCY market. **So what:** the ad must create the moment (after dinner, TV on, hands empty); it cannot lean on pain. Section 7 input: cold traffic is mostly unaware or problem-aware, so lead with the evening, then the book.

## NOT PROVEN
Openness to embroidery among women alone who do not stitch; embroidery-only participation 50+; TV hours for women alone; Facebook use by women 65+ alone; hobby spend from a page I opened; NSHAP; ACL profile primary page; whether any buyer of a stitch book lives alone.
