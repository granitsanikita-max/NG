# P2E — Demand, seasonality, marketplace, market size (lane E)

**Scope:** ONE problem, no product: US women in perimenopause who are exhausted. "Solutions" below means what she already searches for, buys or is sold. All rows read **27 Dec 2026**, US unless marked.
**Labels:** VERBATIM = page or file opened and text copied · SNIPPET = search-result text only · DATA = tool figure or index (an estimate, not a count) · INFERENCE = my arithmetic or reading. Source tags [S#] match the list at the end.
**Raw data:** `/tmp/claude-0/s/723280983650/scratchpad/peri2/raw/E/` (`trends/`, `marketplace-summary.md`, `tiktok-summary.tsv`, `web/`, `pubmed/`).

---

## 1. Google Trends — US, 5 years (27 Dec 2021 → 27 Dec 2026)

**How built:** headless Playwright (Chrome) on `trends.google.com/trends/explore?date=today 5-y&geo=US`, 9 charts of up to 5 terms, all HTTP 200, no 429s. Trends is an **index (0–100 inside one chart), not a count**; charts cannot be compared with each other unless they share a term. Last week (27 Dec) is partial, so **December 2026 is slightly understated**. Yearly figure = mean of weekly index. DATA [S1].

### 1a. The problem in her words — size and growth

| # | Term | Chart (what = 100) | 2022 | 2023 | 2024 | 2025 | 2026 | 2026 vs 2025 | Weeks at zero (of 262) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | perimenopause fatigue | p1 (itself, wk 31 May 2026) | 7.5 | 17.1 | 25.0 | 40.0 | 51.2 | +28% | 43 |
| 2 | perimenopause brain fog | p1 | – | – | 4.2 | 21.9 | 35.0 | +60% | 149 (own chart) |
| 3 | perimenopause tired | p1 | – | – | – | 13.7 | 20.6 | +50% | – |
| 4 | perimenopause exhaustion | p1 | 0 | 0.2 | 0.8 | 1.8 | 1.2 | – | 248 |
| 5 | perimenopause tired all the time | p1 | 0 | 0 | 0 | ~0 | ~0 | – | 260 |
| 6 | menopause fatigue | p9 (itself, wk 21 Jun 2026) | 26.0 | 31.4 | 30.9 | 35.4 | 45.3 | +28% | 4 |
| 7 | perimenopause fatigue (same chart as row 6) | p9 | 7.1 | 16.2 | 23.3 | 37.5 | 48.1 | +28% | 43 |
| 8 | perimenopause (head term) | p2 (itself, wk 21 Jun 2026) | 20.9 | 31.3 | 46.9 | 73.0 | 85.4 | +17% | 0 |
| 9 | perimenopause symptoms | p2 | 3.9 | 5.4 | 8.9 | 11.6 | 12.6 | +9% | 0 |
| 10 | perimenopause fatigue (same chart as row 8) | p2 | – | – | – | 0.7 | 0.8 | – | below chart resolution |
| 11 | why am I so tired | p3 ("tired all the time", wk 7 Jun 2026) | 57.8 | 62.7 | 62.0 | 58.7 | 61.7 | +5% | 0 |
| 12 | tired all the time | p3 | 63.0 | 65.7 | 64.1 | 67.2 | 87.1 | +30% | 0 |
| 13 | why am I so tired in my 40s | p3 | 0 | 0 | 0 | 0 | 0 | – | 262 |
| 14 | why am i so tired in my 40s female · fatigue in women over 40 | p8 | 0 | 0 | 0 | 0 | 0 | – | 262 each |
| 15 | exhausted all the time | p8 ("no energy", wk 7 Jun 2026) | 0.5 | 0.6 | 0.9 | 0.9 | 1.1 | +26% | 63 |
| 16 | always tired | p8 | 7.8 | 7.7 | 7.8 | 7.7 | 8.9 | +16% | 0 |

What the table shows (INFERENCE from rows above):
- **She types "fatigue", not "exhaustion".** "perimenopause exhaustion" and "…tired all the time" are near-zero; "perimenopause fatigue" is the live phrase, 7× its 2022 level.
- **"perimenopause fatigue" passed "menopause fatigue" in 2025** on the same chart (37.5 vs 35.4; 48.1 vs 45.3 in 2026).
- **The problem phrase is tiny next to the head term:** "perimenopause fatigue" ≈ 1% of "perimenopause" on the same chart (0.8 vs 85.4). Most searching is for the condition and its symptom list, not for tiredness by name.
- **Age-tagged tiredness searches do not register** ("…in my 40s", "…over 40": zero in all 262 weeks; the only related query Google lists for "why am I so tired in my 40s" is "…in my 40s male", Breakout). General tiredness searches are large and flat ("why am I so tired" 58–63 for five years). The two worlds are not linked by the words she uses. The share of general-tired searchers who are perimenopausal women is NOT PROVEN (Trends has no age/sex split).

### 1b. Solution categories she searches

| # | Term | Chart | 2022 | 2023 | 2024 | 2025 | 2026 | 2026 vs 2025 | Note |
|---|---|---|---|---|---|---|---|---|---|
| 17 | HRT | p4 (itself, wk 9 Nov 2025) | 27.4 | 32.9 | 40.5 | 54.8 | 72.8 | +33% | includes non-menopause meanings (mtf hrt, hrt bus, fbi hrt) |
| 18 | magnesium for sleep | p4 | 3.6 | 7.8 | 12.4 | 16.4 | 21.5 | +31% | not perimenopause-specific |
| 19 | iron deficiency symptoms | p4 | 5.7 | 6.2 | 6.4 | 6.2 | 11.8 | +90% | spikes Feb (21.8) and Jun (25.0) 2026; Dec 2026 4.5 |
| 20 | perimenopause symptoms (anchor) | p4 | – | – | – | – | 13.8 | – | anchor |
| 21 | perimenopause supplements | p4 | – | – | – | 1.7 | 1.7 | flat | ≈ 1/13 of "magnesium for sleep", ≈ 1/7 of "iron deficiency symptoms" |
| 22 | perimenopause supplements | p7 ("perimenopause treatment", wk 5 Apr 2026) | 15.6 | 25.8 | 39.9 | 64.3 | 63.5 | −1% | first flat year after four of growth |
| 23 | perimenopause treatment | p7 | 13.2 | 18.9 | 28.9 | 48.8 | 62.1 | +27% | |
| 24 | hrt for perimenopause | p7 | 0.2 | 1.5 | 13.0 | 32.8 | 46.3 | +41% | 102 zero weeks (new term) |
| 25 | perimenopause test | p7 | 17.8 | 26.0 | 43.3 | 62.0 | 67.5 | +9% | "am I in it?" intent |
| 26 | best supplements for perimenopause | p7 | 0.1 | 1.5 | 3.8 | 11.4 | 11.8 | +4% | |

INFERENCE: in 2026 searches for **prescription routes kept growing** (HRT +33%, hrt for perimenopause +41%, perimenopause treatment +27%) while **"perimenopause supplements" stopped growing** (−1%). Testing ("perimenopause test") is as big as supplements on the same chart.

### 1c. Year-on-year by month, second half of 2026 (the cooling)

| # | Term | Jul | Aug | Sep | Oct | Nov | Dec* |
|---|---|---|---|---|---|---|---|
| 27 | perimenopause | – | – | – | −1% | −7% | −6% |
| 28 | perimenopause symptoms | – | – | – | −8% | −14% | −16% |
| 29 | perimenopause fatigue | +28% | +22% | −4% | +7% | −18% | −36% |
| 30 | menopause fatigue | +19% | −2% | −4% | +9% | −37% | −28% |
| 31 | perimenopause supplements (p7) | −9% | −29% | −18% | −22% | −36% | −45% |
| 32 | best supplements for perimenopause | +57% | −25% | −60% | −62% | −58% | −71% |
| 33 | perimenopause treatment | +30% | +6% | +5% | −26% | −27% | −37% |
| 34 | perimenopause test | −1% | −4% | −5% | −20% | −22% | −33% |
| 35 | hrt for perimenopause | +32% | +44% | +24% | +29% | −27% | −27% |
| 36 | tired all the time (general) | – | – | – | +35% | – | +38% |

*December includes one partial week. DATA [S1].
Second source, reused from the earlier pass (WinningHunter Exploding Topics, **worldwide, not country-filtered**, read 27 Dec 2026): "Perimenopause" 823,000 monthly volume, 3 months −25%, 12 months −12%, 15 years +577%; "Perimenopause supplement" 33,100, 2026 monthly index 77 80 100 97 94 83 70 61 65 51 47 43; "perimenopause fatigue": "No topic found." DATA [S2]. Both sources agree: peak spring 2026, fall into late 2026.

### 1d. Seasonality by month

Seasonal index = month average ÷ that calendar year's average, mean of 2022–26. **Caveat (INFERENCE):** this is not de-trended. For terms growing 30–60% a year, January–February read low and later months read high for growth reasons alone. The flat general terms (rows 41–42) are the clean seasonal read; for growing terms use the December→January step (1e).

| # | Term | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 37 | perimenopause fatigue | 0.60 | 0.60 | 1.20 | 1.07 | 1.18 | 1.23 | 1.48 | 1.15 | 1.12 | 1.02 | 0.65 | 0.69 |
| 38 | menopause fatigue | 0.81 | 0.83 | 1.12 | 1.27 | 1.25 | 1.27 | 1.21 | 1.12 | 0.89 | 0.88 | 0.59 | 0.71 |
| 39 | perimenopause | 0.85 | 0.89 | 0.97 | 1.02 | 1.01 | 1.03 | 1.09 | 1.07 | 1.05 | 1.05 | 0.96 | 0.99 |
| 40 | perimenopause supplements | 0.90 | 1.01 | 1.06 | 1.02 | 0.98 | 1.07 | 1.13 | 1.11 | 1.03 | 0.93 | 0.88 | 0.90 |
| 41 | why am I so tired (flat series) | 0.93 | 0.96 | 1.04 | 1.07 | 1.06 | 1.11 | 1.10 | 1.03 | 0.98 | 0.97 | 0.86 | 0.88 |
| 42 | tired all the time | 0.88 | – | – | 1.09 | 1.10 | 1.10 | – | – | – | – | 0.89 | 0.90 |
| 43 | always tired (flat series) | 0.95 | 1.02 | 1.05 | 1.05 | 1.05 | 1.01 | 1.03 | 0.99 | 1.01 | 0.98 | 0.94 | 0.93 |

2026 actual months, "perimenopause fatigue" (p1): 37.2 · 50.2 · 60.0 · 66.2 · **75.4** · 70.8 · 68.5 · 51.0 · 42.0 · 40.8 · 27.4 · 22.8. "perimenopause brain fog" 2026: 32.5 · 24.5 · **47.0** · 49.2 · 42.0 · 42.5 · 38.0 · 31.4 · 31.8 · 30.5 · 28.4 · 20.5.

### 1e. December → January step (each year-pair read)

| # | Term | Steps | Up in |
|---|---|---|---|
| 44 | perimenopause | +12%, +25%, +20%, +7%, +21% | 5 of 5 |
| 45 | perimenopause symptoms | −7%, +13%, +30%, +2%, +18% | 4 of 5 |
| 46 | perimenopause fatigue | +271%, +6%, +56%, +5% | 4 of 4 (first from a near-zero base) |
| 47 | menopause fatigue | +24%, +18%, −8%, +11%, +38% | 4 of 5 |
| 48 | perimenopause supplements | +40%, +29%, +28%, +14%, +33% | 5 of 5 |
| 49 | perimenopause test | −21%, +50%, +32%, +16%, +24% | 4 of 5 |
| 50 | magnesium for sleep | +70%, +81%, +57%, +31%, +31% | 5 of 5 |
| 51 | why am I so tired | +9%, +17%, +2%, +10%, +6% | 5 of 5 |

### 1f. Related and breakout queries (Google's own lists)

| # | Seed term | TOP (relative) | RISING |
|---|---|---|---|
| 52 | perimenopause fatigue | "perimenopause and fatigue" 100 · "does perimenopause cause fatigue" 44 · "can perimenopause cause fatigue" 26 · "is fatigue a symptom of perimenopause" 7 | "does perimenopause cause fatigue" +80% |
| 53 | perimenopause tired | "does perimenopause make you tired" 100 · "can perimenopause make you tired" 61 | – |
| 54 | perimenopause | top 25 include hrt 12, perimenopause test 12, perimenopause supplements 12, reddit 11, weight gain 10, anxiety 8, hot flashes 7. **Fatigue is not in the top 25** | itchy ears +2,550% · frozen shoulder +1,600% · perimenopause reddit +1,000% · 34 symptoms +900% · hrt for perimenopause +650% · hrt +500% · specialist near me +250% · best supplements for perimenopause +120% · am i in perimenopause +100% · does perimenopause cause fatigue +60% |
| 55 | perimenopause supplements | supplements for perimenopause 100 · best supplements 57 · weight gain supplements 9 · natural supplements 9 | happy mammoth, primal queen, hormone harmony, berberine (all Breakout) · thorne supplements +400% · magnesium +180% · best hormone balancing supplements +250% |
| 56 | best supplements for perimenopause | "best supplements for weight loss" 99 · "…for perimenopause weight gain" 66 | – |
| 57 | menopause fatigue | fatigue and menopause 100 · post menopause fatigue 14 · menopause fatigue treatment 11 · vitamins for menopause fatigue 8 | vitamins for menopause fatigue +90% · menopause fatigue treatment +40% |
| 58 | why am I so tired / always tired | – | "why am i always tired and have no energy female" +1,450% (p3) / +3,700% (p8) · "…no matter how much sleep i get" +1,050% · "…all of a sudden female" +750% · "…3 days before my period" +950% |
| 59 | crashing fatigue | sudden crashing fatigue 100 · "…female" 76 | "sudden crashing fatigue female" Breakout (term itself is zero in 255 of 262 weeks) |
| 60 | HRT | – | winona hrt Breakout · helix hrt +1,600% · fountain hrt +1,400% · hrt for perimenopause +800% |
| 61 | perimenopause test | test for perimenopause 100 · hormone test 25 · blood test 22 · at home 11 · test kit 7 | how to test for perimenopause +50% |

INFERENCE: her fatigue searches are **questions of cause** ("does/can perimenopause cause fatigue", "is fatigue a symptom"), i.e. she is checking whether the tiredness belongs to perimenopause. Supplement searches lean to **weight** and to named brands.

### 1g. Regional skew by state

| # | Term | Highest | Lowest |
|---|---|---|---|
| 62 | perimenopause | Vermont 100 · Maine 97 · New Hampshire 96 · Oregon 96 · Montana 92 · Wyoming 91 · Kentucky 89 · Wisconsin 88 · Maryland 87 · Missouri/Minnesota/Colorado 85 | North Dakota 64 · South Dakota 63 · DC 63 · Florida 63 · Texas 62 · Nevada 59 |
| 63 | perimenopause symptoms | Wyoming 100 · Maine 87 · Vermont 80 · New Hampshire 80 · Alaska 77 · West Virginia 77 · North Dakota 76 · Tennessee 75 · Montana 74 · Ohio 72 | New York 57 · California 56 · New Mexico 56 · Nevada 55 · DC 55 · Florida 51 |
| 64 | why am I so tired / tired all the time | South Dakota, North Dakota, West Virginia, Indiana, Michigan, Idaho | New York, California, Florida, DC |
| 65 | perimenopause fatigue (own chart) | Wyoming 100 · Alaska 85 · North Dakota 71 · West Virginia 71 | Rhode Island 14; several at 28 — **too little volume to trust** |

INFERENCE: interest per capita is highest in northern New England and the northern Mountain/Midwest states and lowest in Florida, Texas, Nevada, California, New York. Indexes are per-capita interest, so the biggest states still hold the most searchers in absolute terms (not measured here).

**So What → do this:** Write to "perimenopause fatigue" and its question forms ("does perimenopause cause fatigue?"), not "exhaustion". Treat it as a narrow, intent-rich slice of a large, cooling head term: demand is 7× 2022 but fell year-on-year in Nov–Dec 2026, and supplement-seeking searches fell hardest (−36% to −45%). The lead should not assume 2025's growth rate continues.

---

## 2. Marketplace demand

### 2a. Amazon US, page 1 of search (48 organic cards per query)

**How built:** Firecrawl Alexandria `amazon-com/products/search` on `https://www.amazon.com/s?k=<query>`; card title, price, rating, rating count and "bought in past month" badge copied as returned. Card fields VERBATIM-as-returned [S3]; classification and sums are INFERENCE. "Floor units" = sum of the lower bound of each "X+ bought in past month" badge on the page (a floor for page 1 only; December read, holiday period). Title rules: peri = title contains perimenopause/peri-menopause/pre-menopause variants; meno-only = "menopaus" without those.

| # | Query | Results shown | Titles naming perimenopause | Menopause only | Neither | Title has energy/fatigue word | Title has fatigue/tired/exhaust | Floor units/mo (page 1) | Median price | Cards ≥ $40 |
|---|---|---|---|---|---|---|---|---|---|---|
| 66 | perimenopause fatigue | 690 | 30 | 17 | 1 | 8 | **2 (both books)** | 74,100 | $21.49 | 6 |
| 67 | perimenopause energy | 980 | 20 | 16 | 12 | 7 | 0 | 144,300 | $24.97 | 5 |
| 68 | perimenopause brain fog | 234 | 17 | 11 | 20 | 5 | 0 | 85,000 | $24.99 | 8 |
| 69 | perimenopause supplement | over 1,000 | 30 | 15 | 3 | 2 | 0 | 76,000 | $24.95 | 6 |
| 70 | menopause fatigue supplement | 906 | 8 | 36 | 4 | 4 | 0 | 101,100 | $21.49 | 1 |
| 71 | energy supplement for women over 40 | over 1,000 | 0 | 1 | 47 | 15 | 0 | 350,450 | $19.99 | 7 |
| 72 | iron supplement for women | over 4,000 | 0 | 0 | 48 | 8 | 1 | 418,300 | $16.99 | 4 |
| 73 | magnesium glycinate | over 8,000 | 0 | 0 | 48 | 0 | 0 | 1,034,000 | $19.99 | 4 |

What ranks for "perimenopause fatigue" (top cards, as returned):

| # | Product | Price | Rating · count | Badge |
|---|---|---|---|---|
| 74 | Amberen Perimenopause (B0C3T4CHQ2) | $21.81 | 4.3 · 1,333 | 1K+ bought |
| 75 | Nature's Way Alive! Perimenopause | $14.60 | 4.8 · 26 | 400+ |
| 76 | Estroven Complete (B07N813336) | $19.97 | 4.4 · 19,985 | 20K+ · Best Seller |
| 77 | Amberen Menopause | $24.97 | 24,092 ratings | 3K+ |
| 78 | Health & Her Perimenopause (B08H6KGPX3) | $23.68 | 3,477 ratings | 1K+ |
| 79 | Estroven Stress Relief & Energy Boost (B000UEBH8A) | $18.19 | 4.5 · 6,184 | 6K+ |
| 80 | Ritual Perimenopause Health | $30.09 | 68 ratings | 1K+ · Overall Pick |
| 81 | OLLY Balanced Perimenopause | $21.49 | 499 ratings | 2K+ |
| 82 | Estroven Perimenopause & Pre-Menopause (B00TUCFBI0) | $18.99 | 4,566 ratings | 3K+ |
| 83 | Needed Perimenopause | $47.99 / $37.99 | 3.9 · 35 | – |
| 84 | THORNE Perimenopause Complete | $52.00 | 80 ratings | 1K+ |
| 85 | Stonehenge Menopause Support | $57.95 | 382 ratings | 800+ |
| 86 | Book: "Perimenopause Burnout: A Practical Guide for High-Achieving Women Over 40 to Overcome Brain Fog and Fatigue" | $14.95 | 25 ratings | – |
| 87 | Book: "The New Perimenopause" | $13.27 | 4.7 · 799 | – |

Other pages: "perimenopause energy" — OLLY Daily Energy $13.99, 13,149 ratings, 4K+, Overall Pick; BEAM Glow Hormone Balance $35.99, 4K+, Best Seller; URO Vaginal Moisture & Mood 30K+; DIM 200 mg 30,470 ratings, 10K+; Primal Queen beef organ $43.50, 4.1, 5,313 ratings, 10K+; Pink Stork Perimenopause Multivitamin $33.00, 700+. "perimenopause brain fog" — Lion's Mane $24.98 Overall Pick 1K+; Neuriva Plus $39.97, 37,938 ratings, 10K+; Qualia Perimenopause & Menopause $63.20; Amberen Find Focus $24.99. Benchmarks — Nature Made Iron 65 mg $7.78, 59,925 ratings, 50K+; THORNE Iron Bisglycinate $16.00, 50K+; MegaFood Blood Builder $16.99, 30,424 ratings, 10K+; Nature's Bounty Magnesium Glycinate $15.97, 80K+; Pure Encapsulations Magnesium Glycinate $46.50, 55,601 ratings, 90K+. Across the four perimenopause pages: 192 cards, 115 unique ASINs. [S3]

INFERENCE: (a) **No supplement title on the four perimenopause pages uses "fatigue", "tired" or "exhaust"** — the only two that do are books. Perimenopause-named products sell hormone balance, hot flashes, mood. (b) Page-1 floor volume for "perimenopause fatigue" (74,100) is **5.6× smaller** than "iron supplement for women" (418,300) and **14× smaller** than "magnesium glycinate" (1,034,000): tired women are buying in the generic aisles in far larger numbers, though those pages are not perimenopause-only buyers. (c) Price sits at $21–25 median; a minority above $40 (Needed, Thorne, Stonehenge, Qualia, Primal Queen) still shows 800+ to 10K+ badges.

### 2b. Walmart.com, search results (40 items per query, includes sponsored and secondary stacks; store context Miami 33102)

Firecrawl Alexandria `walmart-com/products/search` on `https://www.walmart.com/search?q=<query>`. Cards VERBATIM-as-returned [S4]; counts INFERENCE.

| # | Query | Total results | Sponsored on page | Peri titles | Menopause only | Energy/fatigue word | Fatigue/tired/exhaust word | Median price | Median reviews |
|---|---|---|---|---|---|---|---|---|---|
| 88 | perimenopause fatigue | 91 | 12 | 19 | 20 | 3 | 0 | $21.99 | 103 |
| 89 | perimenopause supplement | 176 | 15 | 12 | 13 | 2 | 0 | $21.54 | 149 |
| 90 | menopause fatigue supplement | 126 | 15 | 4 | 25 | 5 | 1 | $19.98 | 179 |
| 91 | perimenopause energy | 75 | 13 | 19 | 18 | 10 | 0 | $23.89 | 76 |
| 92 | perimenopause brain fog | 12 | 14 | 12 | 7 | 3 | 0 | $24.99 | 179 |

Top items: Estroven Complete $19.97, 4.6, 4,817 reviews ("In 100+ people's carts", "Overall pick"); Amberen Perimenopause 60 ct $35.65, 986 reviews; OLLY Balanced Perimeno $23.89, 308; ResBiotic resW Perimenopause $39.99, 60; Natures Craft Perimenopause $14.99, 76; Spring Valley Menopause Support $14.88 (Best seller); O Positiv MENO gummies $36.97, 749; THORNE Perimenopause Complete $52, 2 reviews (sponsored); Stonehenge $57.95; Beam Glow $31.99. Walmart shows no monthly-bought badge.

INFERENCE: same picture as Amazon at smaller scale — total catalogue for "perimenopause fatigue" is 91 items, none titled for fatigue; 12–15 of 40 slots are sponsored, i.e. brands are paying for these terms.

### 2c. TikTok Shop US (WinningHunter `search_tiktok_products`, country US, sorted by 30-day revenue)

All figures are **tool estimates (DATA)**; the 30 days include Black Friday/Cyber Monday [S5].

| # | Query | Products returned | Leading rows (price · 30-day revenue · 30-day units) |
|---|---|---|---|
| 93 | perimenopause | 5 | NeuEve moisturiser $84.50 · $9.67k · 92; armpit-odour masks; a book. **No energy/fatigue supplement** |
| 94 | menopause (top 10) | 10 read | UPSA FEM Urovital bladder $57.06 · $71.01k · 1,167; Kellie's Menopause Bundle $139.95 · $33.54k · 233; Gynable Uro Collagen $27.09k; Progesto-Life cream $34.95 · $23.34k · 640 (50,570 lifetime); DIAGNOX FSH test kit $12.95 · $13.80k · 879 (39,562 lifetime) |
| 95 | hormone balance (top 10) | 10 read | iTREE Hormone Balance tea $19.93 · $71.63k · 2,887; Beam Glow, 5 listings · $54.20k, $47.28k, $13.10k, $13.05k, $10.71k; Gynable Uro Collagen $50.01k; Remedy & Restore tea $19.52k (170,598 lifetime units) |
| 96 | fatigue (top 10) | 10 read | unrelated goods (headset, face brushes, massagers); one exercise-fatigue supplement |
| 97 | brain fog | 4 | HerAuré 20-in-1 Magnesium Complex ("Brain Fog Relief… Energy Support") $36.39 · $159.18k · 4,151 units · 43,636 lifetime · 4,150 reviews; Nello Superfocus $51.94 · $41.55k · 800 |

INFERENCE: on TikTok Shop the words "perimenopause" and "fatigue" return almost nothing saleable; money sits under **"hormone balance"** (teas, Beam Glow), bladder/intimate products, and one magnesium product sold on brain fog + energy. Search covered five queries only (credit budget), so this is a sample, not the whole shop.

**So What → do this:** On all three marketplaces the tired perimenopausal woman is sold "hormone balance" and "menopause relief"; nobody on page 1 names her fatigue. That is a wording gap that is proven; whether it is a demand gap is NOT PROVEN — the same search volume could simply be small (see 1a). Price anchor she already sees: $20–25, with $36–64 tolerated for premium or bundles.

---

## 3. US market size and growth — named reports

| # | Publisher · report | Figure | Year / horizon | What it includes | Label |
|---|---|---|---|---|---|
| 98 | Mordor Intelligence, "United States Menopause Market" | "USD 6.15 billion in 2025 to USD 6.41 billion in 2026 and reach USD 8.03 billion by 2031, growing at a CAGR of 4.61%" | 2025 base, to 2031 | Treatments by type; "dietary supplements & OTC support products led with 84.87% share in 2025"; "vasomotor symptoms accounted for 53.83% share"; "retail pharmacies and drugstores retained 47.23% share"; online/DTC fastest channel (6.79% CAGR) | VERBATIM [S6] |
| 99 | Grand View Research, US Menopause Market | $5.56B (2024) → $8.58B by 2033, CAGR 5.0% (2025–2033); supplements ~94.3% | 2024 base, to 2033 | Hormonal, non-hormonal, dietary supplements | SNIPPET (site returned 403 again today; reused from earlier pass) [S7] |
| 100 | Spherical Insights, "United States Menopause Market" | "USD 5545.6 Million in 2024"; "CAGR of around 5.07% from 2025 to 2035"; "USD 9556.2 Million by 2035" | 2024 base, to 2035 | "By Treatment (Dietary Supplements and OTC Pharma Products)" | VERBATIM [S8] |
| 101 | Research and Markets (Global Industry Analysts), Menopause | US market "valued at $4.7 Billion in 2025" | 2025 | scope not read | SNIPPET [S9] |
| 102 | AARP Research (survey-based, not a market report) | "women spend over $13 billion annually on treating their menopause symptoms — over $10 billion on nonmedical treatments… and over $2.7 billion on hormone replacement therapy (HRT)" | survey Sept 2023, published Jan 2024 | Self-reported spend, US women 35+ with ≥1 symptom, n = 1,510 | VERBATIM [S10] |
| 103 | SPINS via NutraIngredients (tracked retail channels) | menopause = second-largest women's-health supplement segment, "close to $53 million (up 2.8%)", 52 weeks to Sept 2024 | 2024 | tracked natural/conventional retail only | SNIPPET [S11] |
| 104 | Euromonitor via NutraIngredients | "from 2021 to 2023, menopause-positioned SKUs in U.S. consumer health products rose by 39%" | 2021–23 | product count, not sales | VERBATIM (secondary) [S12] |

INFERENCE: the syndicated reports agree on roughly **$5.5–6.2B and ~5% a year**, with supplements/OTC 85–94% — but AARP's survey gives $13B and SPINS-tracked retail gives $53M for the supplement segment. These are not the same thing measured three ways; they are different scopes and methods, none shown in full. **No report sizes perimenopause separately from menopause, and none sizes fatigue/energy as a symptom segment** (Mordor's symptom split is led by vasomotor, 53.83%). A search summary also mentioned an NBJ figure (~$819M US menopause supplements by end-2026, +10%) — I could not find it on any page I opened, so it is an unverified lead, not a row.

**So What → do this:** Quote the market as "about $5.5–6.2B, growing ~5% a year, mostly supplements (Mordor/Spherical/GVR)" and say plainly that the perimenopause-fatigue slice has no published size. Do not present ~5% category growth as the growth of this problem.

---

## 4. Venture, prescription and retail signals since 2024

| # | Signal | Fact | Label |
|---|---|---|---|
| 105 | Midi Health Series D, 3 Feb 2026 | "raised $100 million in a Series D financing round led by Goodwater Capital… The round values the company at over $1 billion"; "Each week, more than 25,000 patients turn to Midi" | VERBATIM [S13] |
| 106 | Midi scale | "500 providers across 50 states serving more than 230,000 patients"; "raised more than $250 million to date"; "initially focused on perimenopause and menopause care" | VERBATIM [S14] |
| 107 | FDA label change, 10 Nov 2025 | Press announcement titled "HHS Advances Women's Health, Removes Misleading FDA Warnings on Hormone Replacement Therapy" (title VERBATIM). Detail that boxed warnings were removed from estrogen products except the endometrial-cancer warning on systemic estrogen-alone: SNIPPET | VERBATIM title / SNIPPET [S15] |
| 108 | Hormone-therapy dispensing (JAMA research letter, Sarnak et al., Dec 2026; IQVIA National Prescription Audit) | "Monthly dispensing of menopause hormone therapy (MHT) to female patients aged 40 to 74 years in the United States grew from 2.0 million to 4.9 million between July 2023 and June 2026, a 141% increase"; "After the FDA's November 2025 removal of the boxed warning, dispensing increased a further 33% through June 2026"; "Female patients aged 40 to 59 years accounted for 68% of all MHT transactions"; transdermal estrogen +306% | VERBATIM (trade-press report of the letter; PubMed record 43056087 confirms the letter, abstract has no numbers) [S16][S17] |
| 109 | Epic Research | "Hormone replacement therapy (HRT) prescriptions increased 72% from Q2 2021 to Q3 2025 among women aged 50 to 65, from 29.3 prescriptions per 1,000 women to 50.4"; 24,235,834 women studied | VERBATIM [S18] |
| 110 | Truveta | HRT prescriptions +26% July 2025 → Feb 2026 among women 45–54 | SNIPPET [S19] |
| 111 | Retail: Bonafide into Target, Sept 2025 | "now available in more than 1,800 Target stores across the U.S."; company says "availability at retail is one of the biggest drivers of trial" | VERBATIM [S20] |
| 112 | NielsenIQ (2025 report page) | "54% of women aged 35–49 are actively seeking supplements to ease symptoms associated with menopause"; "While menopause supplements are growing in-store, the majority of sales still happen online"; magnesium products "up 21%". Sample and method not stated on the page | VERBATIM [S21] |
| 113 | Community growth | "the subreddit r/perimenopause nearly quadrupled from Jan. 1 to June 30, 2025, compared to the same period in 2024, according to a new report from Weber Shandwick" (Reddit internal data; what "quadrupled" measures is not stated) | VERBATIM (news article citing the report) [S22] |
| 114 | Telehealth HRT brands in search | Rising on "HRT": winona hrt (Breakout), helix hrt +1,600%, fountain hrt +1,400% | DATA [S1] |

INFERENCE: since 2024 the money and the momentum are on the **prescription/telehealth side** (dispensing +141%, a unicorn round, a federal label change), and retail is widening (Target). Over the same window supplement-seeking searches flattened and then fell (1b, 1c). I do not claim one caused the other; the two facts sit side by side. Venture totals for menopause start-ups as a class: NOT PROVEN (search returned only a women's-health-wide figure).

**So What → do this:** Assume she now has an easy, heavily promoted prescription route and has likely heard of it. Any non-prescription answer to her tiredness has to make sense *next to* hormone therapy (for women on it and still tired, or not wanting/able to use it), not instead of acknowledging it.

---

## 5. Launch timing — what the data says

| # | Window | Evidence | Read |
|---|---|---|---|
| 115 | **Worst: November–December** | Lowest months for every series, including the flat ones: "why am I so tired" 0.86 / 0.88, "always tired" 0.94 / 0.93, "menopause fatigue" 0.59 / 0.71, "perimenopause fatigue" 0.65 / 0.69, "perimenopause supplements" 0.88 / 0.90 (1d). 2026 actuals: "perimenopause fatigue" 27.4 and 22.8 vs a May peak of 75.4 | DATA; holds in growing and flat terms alike |
| 116 | **January: reliable step up from December, not a peak** | December→January rise in 5 of 5 years for "perimenopause" (+7% to +25%), "perimenopause supplements" (+14% to +40%), "magnesium for sleep" (+31% to +81%), "why am I so tired" (+2% to +17%); 4 of 4 for "perimenopause fatigue" (1e). Exploding Topics (worldwide) agrees: +19% to +30% [S2] | DATA |
| 117 | **Best: March–July** | General tiredness peaks June–July (1.10–1.11) and is above average March–August. In 2026 every perimenopause term peaked March–June ("perimenopause fatigue" May 75.4; "brain fog" March–April 47–49; "perimenopause supplements" March 83.2; "treatment" May 83.8). "menopause fatigue" index 1.25–1.27 in April–June | DATA; for growing terms part of the mid-year high is trend (caveat in 1d) |
| 118 | October (World Menopause Month, International Menopause Society) | No visible spike: "perimenopause" October index 1.05; "perimenopause fatigue" 1.02. Awareness month exists (reused SNIPPET [S23]); the search data does not show it moving her | DATA |
| 119 | Sales by month for this category | NOT PROVEN. Amazon badges are current-month only; no report gives monthly sales | – |
| 120 | Ad costs by month | NOT PROVEN in this lane (not measured). Q4 retail competition is widely assumed; I have no sourced CPM series | – |

**So What → do this:** Today is 27 Dec, the seasonal floor. Searches say: prepare in January–February (the step-up is consistent but modest), be fully live for March–July, and avoid judging the test on November–December numbers. Check the trend again before scaling — the late-2026 fall (1c) may be seasonal trough plus cooling, and January's reading will show which.

---

## 6. NOT PROVEN (and what was searched)

1. **Absolute US search volume** for any term — Google Trends gives an index only. Exploding Topics' 823,000/month for "Perimenopause" is worldwide and a tool estimate; it had no topic for "perimenopause fatigue".
2. **Share of general tiredness searches made by perimenopausal women** — no age/sex split in Trends; age-tagged phrases are zero.
3. **Why searches fell in late 2026** — not established. Candidates (seasonal trough, partial last week, attention moving to prescription routes, AI-answer use replacing search) are untested.
4. **Sales volume beyond page 1** on Amazon/Walmart; Walmart units; sponsored share on Amazon (provider flagged 0 sponsored, which may be a provider limitation).
5. **TikTok Shop coverage** — five queries only; "energy" + "women" queries not run (credit budget).
6. **A published size for the perimenopause segment or for fatigue/energy as a symptom segment** — none of Mordor, GVR, Spherical splits it (pages read; GVR 403).
7. **Total venture funding into menopause companies 2024–26**; retailer assortment counts at Ulta/CVS/Walmart (one search each, nothing specific returned).
8. **Monthly sales seasonality** and **ad-cost seasonality** for this category.

## 7. Corrections against the earlier pass

- Earlier pass built demand around one ingredient; all ingredient-named rows are dropped. Kept: Exploding Topics "Perimenopause" rows and the IMS October row (original source and date).
- Earlier pass read a single "perimenopause" chart. New: on the same chart "perimenopause fatigue" is ~1% of "perimenopause" — the earlier files did not state this ratio.
- Earlier pass called January the launch month on the December→January lift. Refined: the lift is real (5 of 5 years) but January is still below the yearly average for most terms; the peak window is March–July.
- New and against the growth story: every perimenopause term is down year-on-year in Nov–Dec 2026; "perimenopause supplements" has been down year-on-year since July 2026.
- My own correction in this run: the first Trends script did not map responses to terms; I patched it and re-ran chart 1 before using any figure.

## 8. Tool log and spend

| Playbook tool | Result |
|---|---|
| Google Trends via headless browser (Playwright) | **Ran.** 9 charts, all HTTP 200, no fallback needed |
| WinningHunter Exploding Topics (playbook fallback) | Not re-run; earlier-pass rows reused as second source, labelled worldwide |
| Amazon / Walmart search | **Ran** through Firecrawl Alexandria providers: 13 calls × 5 = **65 Firecrawl credits** (budget ~200) |
| WinningHunter TikTok Shop | **Ran:** 5 `search_tiktok_products` calls + 1 credit check; pool 960 → 956 (**~4–5 credits**, budget 100). Stopped at five queries because each response is very large |
| Web pages (curl) | Blocked: grandviewresearch.com 403, globenewswire 403, bls.gov 403, cdc.gov db576 403, sciencenews 403, drugtopics 403, goodrx 403, nature.com 503. Used other sources or SNIPPET; no workaround attempted |
| Census API | Now answers "Missing Key"; no key requested (no sign-ups) |
| Reddit | Not opened (blocked from here; no paid providers used). Only a news article quoting Reddit's own data |

## Sources

- [S1] Google Trends Explore, US, past 5 years — `https://trends.google.com/trends/explore?date=today%205-y&geo=US&hl=en-US&q=<terms>` · Google Trends · 27 Dec 2026. Charts: p1 perimenopause fatigue, perimenopause exhaustion, perimenopause tired all the time, perimenopause brain fog, perimenopause tired · p2 perimenopause symptoms, perimenopause fatigue, perimenopause brain fog, perimenopause supplements, perimenopause · p3 why am I so tired, tired all the time, why am I so tired in my 40s, why am i always tired female, extreme fatigue in women · p4 HRT, iron deficiency symptoms, magnesium for sleep, perimenopause supplements, perimenopause symptoms · p5 perimenopause fatigue · p6 perimenopause brain fog · p7 perimenopause supplements, perimenopause treatment, hrt for perimenopause, perimenopause test, best supplements for perimenopause · p8 why am i so tired in my 40s female, fatigue in women over 40, exhausted all the time, always tired, no energy · p9 perimenopause fatigue, menopause fatigue, perimenopause exhaustion, menopause exhaustion, crashing fatigue.
- [S2] WinningHunter Exploding Topics (`search_exploding_topics`), worldwide, tool connector (no public URL) · read 27 Dec 2026 in the earlier pass (`../E-demand.md` §1e).
- [S3] Amazon.com search pages `https://www.amazon.com/s?k=perimenopause+fatigue` (and `perimenopause+energy`, `perimenopause+brain+fog`, `perimenopause+supplement`, `menopause+fatigue+supplement`, `energy+supplement+for+women+over+40`, `iron+supplement+for+women`, `magnesium+glycinate`) · Amazon via Firecrawl provider · 27 Dec 2026.
- [S4] Walmart.com search pages `https://www.walmart.com/search?q=perimenopause+fatigue` (and `perimenopause+supplement`, `menopause+fatigue+supplement`, `perimenopause+energy`, `perimenopause+brain+fog`) · Walmart via Firecrawl provider · 27 Dec 2026.
- [S5] WinningHunter `search_tiktok_products`, country US, sort 30-day revenue; queries perimenopause, menopause, hormone balance, fatigue, brain fog · TikTok Shop estimates · 27 Dec 2026.
- [S6] https://www.mordorintelligence.com/industry-reports/united-states-menopause-market · Mordor Intelligence · 27 Dec 2026.
- [S7] https://www.grandviewresearch.com/industry-analysis/us-menopause-market-report and https://www.grandviewresearch.com/press-release/us-menopause-market-analysis · Grand View Research (search-result text) · 27 Dec 2026.
- [S8] https://www.sphericalinsights.com/reports/united-states-menopause-market · Spherical Insights · 27 Dec 2026.
- [S9] https://www.researchandmarkets.com/reports/6068564/menopause-global-strategic-business-report · Research and Markets (search-result text) · 27 Dec 2026.
- [S10] https://www.aarp.org/pri/topics/work-finances-retirement/employers-workforce/menopause-workplace/ · AARP Research (doi 10.26419/res.00720.001) · 27 Dec 2026.
- [S11] https://www.nutraingredients.com/Article/2024/10/10/Women-s-health-supplements-Baby-making-and-menopause-transition-in-focus · NutraIngredients (search-result text) · 27 Dec 2026.
- [S12] https://www.nutraingredients.com/Article/2025/11/20/from-taboo-to-trending-the-evolution-of-the-womens-health-supplement-market · NutraIngredients · 27 Dec 2026.
- [S13] https://joinmidi.com/press-release/series-d-announcement · Midi Health press release · 27 Dec 2026.
- [S14] https://www.fiercehealthcare.com/health-tech/womens-health-clinic-midi-health-closes-100m-series-d-round-hitting-1b-valuation · Fierce Healthcare · 27 Dec 2026.
- [S15] https://www.fda.gov/news-events/press-announcements/hhs-advances-womens-health-removes-misleading-fda-warnings-hormone-replacement-therapy-1 · FDA · 27 Dec 2026.
- [S16] https://www.contemporaryobgyn.net/view/menopausehormonetherapy-dispensing-rose-141-percent-2023-2026 · Contemporary OB/GYN · 27 Dec 2026.
- [S17] https://pubmed.ncbi.nlm.nih.gov/43056087/ · Sarnak DO, Shen W, Alexander GC. JAMA 2026;336(24):2283-2285 · PubMed · 27 Dec 2026.
- [S18] https://media.epic.com/epicresearch/wordpressmedia/pdfs/hormone-replacement-therapy-prescriptions-for-women-up-72-since-2021.pdf · Epic Research · 27 Dec 2026.
- [S19] https://www.emarketer.com/content/hormone-therapy-prescriptions-climb-safety-label-changes-drive-women-s-health-demand · eMarketer on Truveta (search-result text) · 27 Dec 2026.
- [S20] https://www.nutraingredients.com/Article/2025/09/11/menopause-care-goes-mainstream-as-bonafide-health-launches-into-target-stores · NutraIngredients · 27 Dec 2026.
- [S21] https://nielseniq.com/global/en/insights/report/2025/hot-flashes-cold-shoulders-the-underserved-womens-health · NielsenIQ · 27 Dec 2026.
- [S22] https://stacker.com/stories/womens-health/women-are-building-online-communities-get-answers-about-whether-theyre · Stacker (citing Weber Shandwick / Reddit) · 27 Dec 2026.
- [S23] https://www.imsociety.org/wmd-2014/ · International Menopause Society (search-result text, earlier pass) · 27 Dec 2026.
