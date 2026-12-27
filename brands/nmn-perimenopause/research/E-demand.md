# E-demand.md: demand, seasonality and launch timing (lane E, playbook 0B)

Market: NMN 500 mg capsules sold in the US to exhausted women in perimenopause.
All sources read 27 Dec 2026. Labels: VERBATIM (page opened, shown as displayed), SNIPPET (search excerpt), DATA (tool figures or an index), INFERENCE (my arithmetic or reading). Sources [E-D#] at the end.

Kept apart throughout: NMN · other NAD boosters (NAD+, NR) · menopause and perimenopause supplements · general tiredness searches.

---

## 1. Google Trends, United States, past 5 years

How it was read: Google Trends "Explore", geo United States, "Past 5 years" (27 Dec 2021 to 27 Dec 2026), all categories, web search. Run with Playwright (headless Chrome), no login. The first two attempts today returned HTTP 429 (rate limit) in both Playwright and browser-use; a plain retry later worked. Google allows 5 terms per chart, so the 8 terms were read in two charts, each with "perimenopause" as the common yardstick. Screenshots: raw/E/trends-g2.png and raw/E/trends-g3.png. Weekly figures: raw/E/trends-g2-widgetdata_multiline-10.json and raw/E/trends-g3-widgetdata_multiline-24.json. Monthly averages (my arithmetic on the weekly index): raw/E/trends-g2-monthly.tsv, raw/E/trends-g3-monthly.tsv.

How to read the numbers: Google Trends is an index, not a count of searches. 100 = the busiest week of the busiest term in that chart ("perimenopause", week of 21–27 Jun 2026). Every other number is a share of that. The last week is partial. DATA [E-D5][E-D6].

### 1a. Yearly average of the weekly index (same scale across all rows)

| Term | 2022 | 2023 | 2024 | 2025 | 2026 | 5-year average shown by Google | Peak week | Last 4 full weeks | Reading |
|---|---|---|---|---|---|---|---|---|---|
| perimenopause | 20.9 | 31.3 | 46.8 | 72.8 | 85.5 | 51 | 21–27 Jun 2026 (100) | 71, 64, 71, 64 | Rising for 4 years, about 4× since 2022. Flat to slightly down since October 2026 |
| perimenopause symptoms | 3.9 | 5.4 | 8.9 | 11.5 | 12.6 | 8 | 22–28 Mar 2026 (15) | 10, 9, 10, 9 | Rising, same shape as "perimenopause", about one-seventh the size |
| perimenopause fatigue | 0.0 | 0.0 | 0.1 | 0.7 | 0.7 | 0 | never above 1 | 0, 0, 0, 0 | Too small to measure. First registers in 2024 |
| why am I so tired | 7.7 | 8.5 | 8.3 | 7.9 | 8.2 | 8 | 18–24 Jun 2023 (11) | 8, 8, 8, 7 | Flat for 5 years. Steady, not growing |
| NMN | 6.1 | 12.3 | 8.6 | 9.8 | 23.5 | 12 | 12–18 Apr 2026 (42) | 11, 10, 10, 9 | Spiked Feb–Jun 2026, now back near its 2024–25 level |
| NMN supplement | 1.8 | 4.5 | 3.0 | 3.1 | 6.8 | 4 | Feb 2026 (monthly 10.8) | (Dec 2026 monthly 2.8) | Same spike and fall as "NMN" |
| NAD supplement | 1.0 | 1.6 | 5.7 | 8.0 | 5.1 | 4 | 17–23 Nov 2024 (16) | 3, 2, 2, 2 | Peaked late 2024, falling since. Dec 2026 is 69% below Dec 2025 |
| "NAD+" (Google read it as "NAD") | 26.2 | 30.1 | 43.9 | 67.2 | 75.1 | 48 | Apr 2026 (monthly 94) | (Dec 2026 monthly 56) | Rose from mid-2024. Off its peak. Includes every meaning of "NAD", not only the supplement |

Note on "NAD+": Google dropped the plus sign; the chart's own request shows the keyword as "NAD" [E-D6]. Treat that row as a broad, noisy measure.

### 1b. Month by month, 2025 and 2026 (monthly average of weekly index) INFERENCE on DATA

| Term | Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| perimenopause | 2025 | 55.8 | 57.5 | 67.4 | 73.8 | 73.8 | 76.4 | 82 | 84 | 78.5 | 80.2 | 72.8 | 71.5 |
| perimenopause | 2026 | 86.8 | 80 | 93.4 | 95.8 | 93.2 | 94.8 | 92.5 | 88.6 | 84.8 | 79.5 | 67.8 | 69.2 |
| NMN | 2025 | 8.8 | 8.5 | 8.4 | 9.5 | 7.8 | 8.6 | 12 | 9.4 | 9.2 | 9.2 | 13.2 | 13 |
| NMN | 2026 | 18.5 | 27.5 | 31.8 | 38.2 | 33.8 | 35 | 23.5 | 20.4 | 17.8 | 14.2 | 12 | 9.5 |
| NAD supplement | 2025 | 12.5 | 8.5 | 7.4 | 10.8 | 8.5 | 8.6 | 7.8 | 6.6 | 5.8 | 6 | 7.6 | 6.5 |
| NAD supplement | 2026 | 6.2 | 7 | 7.2 | 7 | 5.6 | 5.2 | 5 | 4.6 | 5.2 | 3.8 | 3 | 2 |
| why am I so tired | 2025 | 7.5 | 7.8 | 8.4 | 8.2 | 8.5 | 8.6 | 8.8 | 8.2 | 7.8 | 7.2 | 6.6 | 7 |
| why am I so tired | 2026 | 7.5 | 7.5 | 8.2 | 9 | 8.4 | 8.5 | 9 | 8.6 | 8.2 | 8.5 | 7.4 | 7.5 |

Earlier years are in the tsv files.

### 1c. What the charts show

| Finding | Numbers | Label |
|---|---|---|
| "perimenopause" grew every year | Yearly average 20.9 → 31.3 → 46.8 → 72.8 → 85.5 | DATA |
| Growth stopped in late 2026 | Oct 2026 79.5 vs Oct 2025 80.2 (−1%); Nov 67.8 vs 72.8 (−7%); Dec 69.2 vs 71.5 (−3%, last week partial). First year-on-year falls in the 5-year window. First half of 2026 was still up: 90.7 vs 67.5 | INFERENCE on DATA |
| December to January lift, "perimenopause" | +25% (Dec 2022→Jan 2023), +20%, +7%, +21% (Dec 2025→Jan 2026). Four years out of four | INFERENCE on DATA |
| Late-year dip in "perimenopause" | November sits below the summer months every year: 19 vs 23.2 (Jul) in 2022; 32 vs 33.8 (Sep) in 2023; 50.2 vs 54.8 (Oct) in 2024; 72.8 vs 84 (Aug) in 2025; 67.8 vs 95.8 (Apr) in 2026. No fixed peak month (the yearly high moved: Jul 2022, Sep 2023, Oct 2024, Aug 2025, Apr 2026) because the rising trend swamps any season | INFERENCE on DATA |
| "why am I so tired" has a mild season | Yearly high falls between April and July (8.8–9.8). November is the lowest or joint-lowest month in all five years (6.5–7.4). December→January: +15%, 0%, +7%, +7% | INFERENCE on DATA |
| NMN had a one-off surge in 2026 | 13 (Dec 2025) → 38.2 (Apr 2026) → 9.5 (Dec 2026). Dec 2026 is 27% below Dec 2025 | DATA |
| NMN December→January | +67% (into Jan 2023), +2%, −4%, +42% (into Jan 2026). Two years out of four: not a reliable January effect | INFERENCE on DATA |
| "NAD supplement" is in decline | Peak Nov 2024–Jan 2025 (12.2–12.6); Dec 2026 = 2.0 | DATA |
| Size gap | "perimenopause" averages 51 against 12 for "NMN" and 8 for "why am I so tired": about 4× NMN | DATA |

### 1d. Related searches Google lists (US, 5 years) VERBATIM from the Trends widgets [E-D5][E-D6]

| Term | Rising searches |
|---|---|
| perimenopause | "midi health" (Breakout), "itchy ears perimenopause" (+2,550%), "frozen shoulder perimenopause" (+1,600%), "perimenopause reddit" (+1,000%), "what are the 34 symptoms of perimenopause" (+900%), "hrt for perimenopause" (+650%), "hrt" (+500%) |
| perimenopause fatigue | Top: "fatigue and perimenopause" (100), "does perimenopause cause fatigue" (44), "can perimenopause cause fatigue" (26). Rising: "does perimenopause cause fatigue" (+80%) |
| why am I so tired | "why am i so tired in my 40s male" (Breakout), "why am i always tired and have no energy female" (+1,450%), "why am i so tired all the time no matter how much sleep i get" (+1,050%), "why am i so tired all of a sudden female" (+750%) |
| NMN | "nmn banned" (Breakout), "why i stopped taking nmn" (Breakout), "best nmn supplement 2026" (Breakout), brand names "renue nmn", "wonderfeel nmn", "black forest nmn" (Breakout) |
| NMN supplement | "nmn supplement banned" (Breakout), "gmp nmn supplement" (+850%), "nmn supplement 1000mg" (+500%), "spermidine" (+500%) |
| NAD supplement | "best nad supplement for women" (+500%), "liposomal nad supplement" (+450%), brand names "rho", "reus research", "xkq" (Breakout) |
| NAD | "cata kor nad", "rho nad", "reus research nad" (Breakout); top includes "nad iv" (41), "nad injections" (37) |

Reading (INFERENCE): the rising searches around perimenopause are about symptoms, hormone therapy (HRT) and a telehealth clinic, not about NMN or energy pills. No NMN or NAD term appears among the perimenopause related searches, and no perimenopause term among the NMN ones. The NMN list includes doubts ("banned", "why i stopped taking nmn"). The tired list shows women asking why they have no energy, which matches the angle.

**So What → do this:** the buyer's word, "perimenopause", is a large and long-rising search (about 4× NMN) but it has stopped growing since October 2026, so plan for a steady market, not a rising tide. NMN search interest has fallen back to where it was before 2026; do not count on product-name demand. Lead ads with the tired woman's own question; hormone therapy is the alternative she is already searching for and the page must answer "why not just HRT?".

---

## 1e. Second source: WinningHunter Exploding Topics (NOT country-filtered)

Run before the Google retry worked, as the brief's stated fallback. Worldwide data, not US. DATA [E-D7]. Raw: raw/E/et-perimenopause.json, raw/E/et-nad.txt, raw/E/et-perimenopause-family.txt.

| Topic | Tool's monthly volume | Growth shown | Monthly index, 2026 Jan→Dec |
|---|---|---|---|
| Perimenopause | 823,000 | 3 months −25%, 12 months −12%, 24 months +7%, 15 years +577% | 80 75 89 93 100 92 85 78 87 71 63 61 |
| Perimenopause supplement | 33,100 | | 77 80 100 97 94 83 70 61 65 51 47 43 |
| NMN supplement | 246,000 | | 65 92 100 96 80 75 68 57 48 32 29 28 |
| NAD Supplement | 110,000 | | 56 58 65 68 54 51 43 44 49 34 28 22 |
| Nicotinamide mononucleotide | 14,800 | | |
| Longevity supplements | 8,100 | | |
| Midi health | 201,000 | | |
| "perimenopause fatigue" | "No topic found." | | |
| "why am I so tired" | no such topic (nearest: "Mental exhaustion" 18,100) | | |
| "perimenopause symptoms", "NAD+" | not queried here: Google Trends covered them | | |

The tool's quarterly volume for Perimenopause: 121,426 (2012) → 242,852 (2020) → 350,786 (2023) → 472,213 (2024) → 769,032 (Jan 2025) → 1,349,180 (May 2026, peak) → 823,000 (Dec 2026).

Agreement between the two sources: both show the long rise of "perimenopause", a peak in spring 2026, a fall into late 2026, and a December→January lift (Exploding Topics: +30%, +25%, +19%, +23% in the four years read). Correction to my own earlier note: I first read the 2026 peak-and-fall in this tool as a tool-wide glitch, because unrelated topics showed the same shape. Google Trends US shows the same shape for "perimenopause" and "NMN" but not for "why am I so tired", so the late-2026 cooling is real for these terms, though the tool may exaggerate it.

---

## 2A. Amazon US search results (marketplace demand)

Source for all four tables: Amazon.com search page, page 1 (48 cards), read 27 Dec 2026 via Firecrawl (`firecrawl_scrape`, Alexandria provider `amazon-com/products/search`, country US; the NMN page was also scraped as markdown and the two agree: raw/E/amazon-nmn-supplement.json). Solidity: VERBATIM for price, rating, rating count and badge (they are what the card showed). "Bought in past month" is Amazon's own band (e.g. "10K+" = at least 10,000), not an exact count. Rating counts are shared across size variants of one listing. The provider returned organic cards only (0 flagged sponsored). Position = order on the page.

### [E-D1] "NMN supplement" - https://www.amazon.com/s?k=NMN+supplement - "1-48 of over 1,000 results"
| # | Listing (title cut) | Price | Stars | Ratings | Bought past month | Badge | ASIN |
|---|---|---|---|---|---|---|---|
| 1 | Sublingual NMN 500mg, NMN Supplement (120-Day Supply), 99% Pure, 120 Lozenge | $25.65 | 4.8 | 928 | 700+ | Overall Pick | B0G4D19WND |
| 2 | NMN 1000mg Per Serving Maximum Strength - 99% Pure NMN, Stabilized, 60 Caps | $26.93 | 4.8 | 542 | 1K+ | | B0G4CLFV8B |
| 3 | NMNH Supplement, NAD Supplement, 60 Capsules | $25.99 | 4.9 | 41 | 300+ | | B0HMLPQ5YS |
| 4 | 10-in-1 NMN Complex 1000 mg Per Serving, 120 Veg Capsules, Filler Free | $34.95 | 4.6 | 1,763 | 10K+ | | B0FXJ8YYX4 |
| 5 | Cata-Kor NMN Supplement - 4-in-1 NAD Supplement with Quercetin, TMG, Resveratrol | $35.99 | 4.5 | 2,280 | 10K+ | Best Seller, Limited time deal | B0FWGXBT3C |
| 6 | Nutricost NMN 500mg, 60 Capsules | $19.95 | 4.6 | 733 | 9K+ | | B09HL4JDQZ |
| 7 | Liposomal NMN Supplement 1800mg Per Serving, 5-in-1 | $9.99 | 4.6 | 171 | 2K+ | | B0GVK5MWGC |
| 8 | Life Extension NMN with Resveratrol Elite, 90 Veg Caps | $30.44 | 4.7 | 168 | 2K+ | | B0H1JYJS5Z |
| 9 | TRU NIAGEN NAD Supplement, Nicotinamide Riboside 300mg, 30 servings (NR, not NMN) | $44.10 | 4.4 | 14,820 | 10K+ | Best Seller, Limited time deal | B07TK5K5TQ |
| 10 | ProHealth Liposomal NMN Pro Complete, Uthever, 90 Ct | $48.00 | 4.6 | 110 | 600+ | | B0CBF8V1SB |
Closest like-for-like to our product (plain NMN 500 mg capsules): #6 Nutricost 500 mg x 60 caps at $19.95 (9K+ bought, $0.33 a capsule); #13 ProHealth NMN 500, 30 capsules, $24.95, 4.0 stars, 45 ratings, 100+ bought; #23 partiQlar NMN 500mg x 60, $48.00, 4.5, 475 ratings, 3K+; #39 "NMN 500mg Supplement ... for Women & Men, 60 Count" $49.00, 4.5, 31 ratings, 400+.
Whole page (48 cards): bought-past-month bands 20K+ x1, 10K+ x3, 9K+ x2, 7K+ x1, 3K+ x3, 2K+ x6, 1K+ x8, under 1K x21, none shown x3. Median price $30.44. Titles containing "perimenopause": 0 of 48. Titles containing "women": 3 of 48. Titles containing "energy" or "fatigue": 9 of 48.

### [E-D2] "NAD supplement" - https://www.amazon.com/s?k=NAD+supplement - "1-48 of over 2,000 results"
| # | Listing (title cut) | Price | Stars | Ratings | Bought past month | Badge | ASIN |
|---|---|---|---|---|---|---|---|
| 1 | NAD Supplement 1600mg, NAD+ with Resveratrol & Nicotinamide Riboside | $9.99 | 4.7 | 361 | 2K+ | Overall Pick | B0FQN13G14 |
| 2 | Cata-Kor Liposomal NAD+ Supplement with Resveratrol | $35.99 | 4.5 | 5,926 | 20K+ | Best Seller, Limited time deal | B0FBSC1CDZ |
| 3 | Thinbi Liposomal NAD+ Supplement with Resveratrol & CoQ10, 60 Count | $39.97 | 4.5 | 2,515 | 10K+ | Best Seller | B0DM2N7RNF |
| 4 | Nutricost NAD+ Supplement 1,000mg per Serving, 120 Capsules | $29.95 | 4.5 | 1,981 | 6K+ | | B0DVFD5Q65 |
| 5 | TRU NIAGEN NAD Supplement, Nicotinamide Riboside 300mg, 30 servings | $44.10 | 4.4 | 14,820 | 10K+ | Best Seller, Limited time deal | B07TK5K5TQ |
| 6 | Life Extension NAD+ Cell Regenerator and Resveratrol Elite, 30 Capsules | $38.99 | 4.6 | 3,666 | 9K+ | | B08PMJFLP8 |
| 7 | NAD+ Supplement 120 Capsules, Liposomal NAD+ with Resveratrol | $9.99 | 4.7 | 436 | 2K+ | | B0FQJJZXK8 |
| 8 | Cata-Kor NMN Supplement - 4-in-1 NAD Supplement | $35.99 | 4.5 | 2,280 | 10K+ | Best Seller, Limited time deal | B0FWGXBT3C |
| 9 | NAD Supplement 1500mg, 95% Pure NAD+ Resveratrol Supplement 90 Count | $29.99 | 4.5 | 3,898 | 3K+ | | B0C4JRN98N |
| 10 | TRU NIAGEN NAD Supplement, Nicotinamide Riboside 300mg, 90 servings | $101.60 | 4.4 | 14,820 | 4K+ | Best Seller, Limited time deal | B07TK4VYWS |
Whole page (48 cards): 20K+ x1, 10K+ x4, 9K+ x1, 7K+ x1, 6K+ x1, 5K+ x1, 4K+ x2, 3K+ x3, 2K+ x5, 1K+ x11, under 1K x17, none x1. Median price $35.00. Titles containing "perimenopause": 0 of 48. "women": 6 of 48 (e.g. #19 "Anti-Aging Support for Women &...", $9.97). "energy"/"fatigue": 14 of 48. Also on the page: #11 "NAD Supplement for Men - Liposomal NAD+ NMN Alternative ... Prostate Health" $35.00, 5K+; #40 Rho Nutrition Liposomal NAD+ Liquid $55.95, 10K+.

### [E-D3] "perimenopause supplement" - https://www.amazon.com/s?k=perimenopause+supplement - "1-48 of over 1,000 results"
| # | Listing (title cut) | Price | Stars | Ratings | Bought past month | Badge | ASIN |
|---|---|---|---|---|---|---|---|
| 1 | Health & Her Perimenopause Supplement, 9-in-1 Multivitamin, 30 Day Supply | $23.68 | 4.4 | 3,477 | 1K+ | | B08H6KGPX3 |
| 2 | Perimenopause Supplements Women for Hormonal Balance & Mood Swings Relief | $26.99 | 4.3 | 353 | 1K+ | | B0DR9NDC7F |
| 3 | Nature's Way Alive! Perimenopause Symptom Support Capsules, 30ct | $14.60 | 4.8 | 26 | 400+ | | B0H97S38S6 |
| 4 | OLLY Balanced Perimenopause, 500 mg FenuSMART Fenugreek Extract, 30 Count | $21.49 | 4.4 | 499 | 2K+ | | B0F4X2YBP1 |
| 5 | Ritual Perimenopause Health. Supplement to Support Hormone Balance | $30.09 | 4.5 | 68 | 1K+ | Overall Pick, Limited time deal | B0HFV6LLV1 |
| 6 | Estroven Complete Multi-Symptom Menopause Supplement for Women, 28 Count | $19.97 | 4.4 | 19,985 | 20K+ | Best Seller | B07N813336 |
| 7 | Estroven Perimenopause & Pre-Menopause Supplement for Women, 30 Count | $18.99 | 4.3 | 4,566 | 3K+ | | B00TUCFBI0 |
| 8 | Perimenopause Supplements for Women, Hot Flash & Mood Support, Vegan, 60 Ct | $28.95 | 4.3 | 49 | 300+ | | B0FJG837NZ |
| 9 | Amberen Perimenopause Supplement, Multi-Symptom Relief, 30 Day Supply | $21.81 | 4.3 | 1,333 | 1K+ | | B0C3T4CHQ2 |
| 10 | Perimenopause Support for Women Supplement, Hormone Balance, Mood & Sleep | $19.99 | 4.4 | 111 | 200+ | | B0G1TSN2B6 |
Also: #11 THORNE Perimenopause Complete $52.00, 4.3, 80 ratings, 1K+ (the highest-priced perimenopause-named listing in the top 22); #12 Amberen Perimenopause 90 Day $64.99, 400+; #17 DIM Supplement 200 mg $24.95, 30,470 ratings, 10K+.
Whole page (48 cards): 20K+ x1, 10K+ x1, 6K+ x2, 4K+ x2, 3K+ x1, 2K+ x2, 1K+ x6, under 1K x29, none x4. Median price $24.95. Titles containing "perimenopause": 29 of 48. Titles containing "energy" or "fatigue": 2 of 48. Titles containing NMN or NAD: 0 of 48.

### [E-D4] "menopause energy supplement" - https://www.amazon.com/s?k=menopause+energy+supplement - "1-48 of over 2,000 results"
| # | Listing (title cut) | Price | Stars | Ratings | Bought past month | Badge | ASIN |
|---|---|---|---|---|---|---|---|
| 1 | Estroven Stress Relief & Energy Boost for Menopause Relief, 28 Count | $18.19 | 4.5 | 6,183 | 6K+ | | B000UEBH8A |
| 2 | Estroven Complete Multi-Symptom Menopause Supplement for Women, 28 Count | $19.97 | 4.4 | 19,985 | 20K+ | Best Seller | B07N813336 |
| 3 | Menopause Supplements for Women - Black Cohosh, Pre & Probiotics, 60 Caps | $15.99 | 4.3 | 1,072 | 2K+ | Overall Pick | B0DZXYQVWV |
| 4 | One A Day Women's Menopause Multivitamin, 50 Count | $19.97 | 4.8 | 411 | 6K+ | | B0GXLDLFZG |
| 5 | Estro Support Max + Energy Tablets Menopause Support 30 count | $9.99 | 4.4 | 74 | 50+ | | B0BH6MDY3R |
| 6 | Menopause Supplements for Women, Hot Flashes Menopause Relief | $23.97 | 4.8 | 373 | 1K+ | | B0H1HHQ6BP |
| 7 | Estroven Mood Boost for Menopause Relief Supplement for Women, 30 Count | $11.48 | 4.5 | 8,257 | 4K+ | | B0091CG65G |
| 8 | 21st Century Estro Support Max + Energy Vegetarian Capsules, 30 Count | $7.87 | 4.4 | 104 | 200+ | | B07PDT54B1 |
| 9 | Menopause Supplements for Women, 60 Servings & 0 Sugar Menopause Gummies | $23.49 | 4.6 | 204 | 300+ | | B0GZZ1C45L |
| 10 | Menopause Supplement for Women - Complete Multi-Benefit Menopause Relief Gummy | $9.82 | 4.3 | 510 | 100+ | | B0BBK6KJJL |
Also: #15 Metagenics Estrovera $39.95 (the only listing above $35 in the top 22), 2K+; #19 Amberen Menopause $24.97, 24,092 ratings, 3K+.
Whole page (48 cards): 20K+ x1, 6K+ x3, 5K+ x1, 4K+ x3, 3K+ x5, 2K+ x4, 1K+ x10, under 1K x19, none x2. Median price $19.97. Titles containing "energy" or "fatigue": 10 of 48. Titles containing NMN or NAD: 0 of 48.

### What the four pages show (facts, then INFERENCE)
- FACT: on all four pages every top-10 listing is priced at or under $48 except TRU NIAGEN 90-serving ($101.60). Median page price: NMN $30.44, NAD $35.00, perimenopause $24.95, menopause energy $19.97. Our planned $59.99 for 30 x 500 mg is 3.0x the Nutricost per-bottle price for twice the capsules (Nutricost: $19.95 for 60 x 500 mg = $0.33 a capsule; ours = $2.00 a capsule).
- FACT: no listing on the NMN or NAD page names perimenopause in its title (0 of 96), and no listing on the two menopause pages names NMN or NAD (0 of 96). On Amazon page 1 the two worlds do not overlap.
- FACT: the perimenopause page sells hormone balance, hot flashes and mood; only 2 of 48 titles say energy or fatigue. The top menopause-energy seller is Estroven Stress Relief & Energy Boost (6K+ bought, $18.19).
- INFERENCE (lower bound, built from Amazon's own bands): adding the minimum of each band over the 48 cards gives at least 112,750 units a month on the "NMN supplement" page (45 cards with a badge) and at least 133,550 on the "NAD supplement" page (47 cards) (pages overlap: at least 6 ASINs appear on both, so do not add them), at least 71,100 on "perimenopause supplement" (44 cards) and at least 95,100 on "menopause energy supplement" (46 cards) (these two overlap heavily: Estroven Complete, 20K+, is on both). Arithmetic: sum of band floors (20K+ counted as 20,000, 1K+ as 1,000, 700+ as 700, and so on).

**So What → do this:** see the line at the end of 2B, which covers both marketplaces.

---

## 2B. TikTok Shop US (WinningHunter; tool estimates)

Source: WinningHunter `search_tiktok_products` (country US, sorted by 30-day revenue) then `get_tiktok_product` (metrics and 180-day history). DATA [E-D8]. Raw: raw/E/tiktok-nmn-search.tsv, raw/E/tiktok-menopause-search.tsv, raw/E/tiktok-catakor-nmn-history.json. Caveats: revenue is an estimate; the 30 days include Black Friday; the tool flagged stale data and outage days on 23–27 Dec; its "lifetime revenue" is lifetime units × today's price, so it is inflated after price rises. Use units.

### NMN on TikTok Shop US: covered, and large

| # | Product (title cut) | Price | 30-day revenue | 30-day units | Lifetime units | Reviews |
|---|---|---|---|---|---|---|
| 1 | Cata-Kor NMN Supplement Powder 1000 mg, 100 servings | $99.99 | $759.49k | 5,883 | 33,462 | 2,821 |
| 2 | Cata-Kor Vanessa's Longevity Stack (glutathione, NMN 1000 mg, NAD+) | $119.99 | $353.37k | 2,945 | 20,164 | 1,347 |
| 3 | Cata-Kor NMN 1000 mg + Quercetin, TMG, Resveratrol capsules | $51.99 | $335.45k | 5,158 | 223,457 | 15,863 |
| 4 | Selerb NAD+ Supplement for Men with NMN, 60 capsules | $29.89 | $291.91k | 7,831 | 120,409 | 9,571 |
| 5 | Pure NMN Powder, 6 month jar | $64.95 | $164.00k | 2,525 | 54,484 | 3,385 |
| 6 | Selerb Liposomal NAD+ for Men (NMN, resveratrol, CoQ10) | $35.00 | $163.35k | 4,525 | 21,073 | 1,876 |
| 7 | Micro Ingredients NMN Complex 1,000 mg, 10-in-1 | $39.95 | $154.88k | 3,846 | 143,079 | 7,601 |
| 8 | Selerb Liposomal NAD+ Stack for Men | $29.89 | $134.67k | 3,755 | 63,001 | 4,573 |
| 9 | Cata-Kor Energy & Defense DUO | $85.79 | $125.08k | 1,458 | 15,641 | 275 |
| 10 | Black Forest Longevity Mix Mocha Coffee with NMN | $59.96 | $85.02k | 1,418 | 14,554 | 959 |

Top 20 NMN results together: about $3.09 million and 49,433 units in 30 days (INFERENCE: sum of the tool's rows). Of the 20 titles, 7 say "for Men"; 1 names menopause: "Kellie's Menopause Bundle: Collagen Powder, Astaxanthin, Omega-3, Vitamin D3K2, Pumpkin Seed Oil & NMN Complex", $139.95, $33.54k and 233 units in 30 days, 2,661 lifetime units, 238 reviews. None names perimenopause. No plain NMN 500 mg × 30 capsule product is in the top 20; winners are 1,000 mg, powders, stacks and bundles.

History of the best-selling NMN capsule (Cata-Kor 1000 mg, id 1731960825625415902): units added per month Jul 11,744 · Aug 11,904 · Sep 8,298 · Oct 7,204 · Nov 5,953 · Dec (27 days) 3,912, with 2, 2, 6, 7, 10 and 10 outage days in those months, and list price moving from $31.99–39.99 (July) to $51.99–105.99 (December). Tool metrics: 30 days $335,448; 90 days $1,349,433; 180 days $2,560,080; growth −20.6%. Reading (INFERENCE): unit sales of the category leader's capsule roughly halved from summer to December while its price rose; part of the fall is missing data.

### Perimenopause and menopause supplements on TikTok Shop US: barely covered

| Search word | What came back |
|---|---|
| "perimenopause" | 5 products in total. None is an energy supplement. Top: NeuEve Silver 45-55 moisturiser, $84.50, $9.67k and 92 units in 30 days. The rest: an armpit odour mask (3 listings) and a book |
| "menopause" (first 8 by revenue) | UPSA FEM Urovital bladder support $71.01k; Kellie's Menopause Bundle (above) $33.54k; Gynable Uro Collagen $27.09k; Progesto-Life hormone cream $23.34k (50,570 lifetime units); DIAGNOX FSH menopause test kit $13.80k (39,562 lifetime units); Zenzsual Bye Bye Menopause capsules $1.08k |

Reading (INFERENCE): TikTok Shop US has heavy NMN volume but almost nothing sold under the word perimenopause, and nothing for perimenopause energy. That is either open space or a sign that this buyer does not shop there; the data cannot tell which. The one menopause product containing NMN sells as a $139.95 bundle, about 233 units a month.

**So What → do this:** NMN sells in volume on Amazon and TikTok, mostly at $20–52 a bottle and usually with more capsules or a higher dose than ours, so a $59.99 bottle cannot win on product comparison; it has to be sold on the perimenopause-exhaustion story where neither marketplace has an NMN offer. Expect buyers to price-check on Amazon: the page needs a reason the cheap bottle is not the same thing, and that reason must be true.

---

## 3. Verdict inputs

| Question | Answer | Basis | Source |
|---|---|---|---|
| Is the buyer's problem searched more or less over time? | "perimenopause": grew about 4× from 2022 to 2026, flat to slightly down since Oct 2026 (−1% to −7% year on year). **Stable at a high level, no longer growing** | Google Trends US | [E-D5] |
| Tiredness searches | **Stable** for 5 years (7.7–8.5) | Google Trends US | [E-D5] |
| NMN | **Declining from a 2026 spike**; Dec 2026 is 27% below Dec 2025 and close to the 2024–25 baseline | Google Trends US; TikTok leader's units falling since August | [E-D5][E-D8] |
| NAD supplement | **Declining** since late 2024 | Google Trends US | [E-D5] |
| Marketplace demand now | Amazon page 1 lower bounds: NMN ≥112,750 units a month, NAD ≥133,550, perimenopause supplements ≥71,100, menopause energy ≥95,100. TikTok top-20 NMN ≈49,433 units in 30 days | Amazon badges; WinningHunter | [E-D1]–[E-D4][E-D8] |
| Peak months | "perimenopause": no fixed peak month; November below summer every year. "why am I so tired": high between April and July, lowest in November | Google Trends US | [E-D5] |
| January | "perimenopause" rose from December to January in 4 of 4 years (+7% to +25%); "why am I so tired" in 3 of 4 (0% to +15%); NMN in 2 of 4. **A January launch catches a real but modest lift in the buyer's searches** | Google Trends US; Exploding Topics agrees (+19% to +30%) | [E-D5][E-D7] |
| "New year" buying of supplements by this group | NOT PROVEN. I found no sourced sales-by-month figure for menopause supplements. The January case rests on search interest only | Searched: Trends, Exploding Topics, Amazon pages (badges are current month only) | |
| October | "the IMS has now designated October as World Menopause Month" (International Menopause Society page). A second excerpt: "October 18 was also ..." named as World Menopause Day (page not opened) | SNIPPET | [E-D9] |
| Does October lift searches? | Not visibly: October was the yearly high only in 2024 (54.8); in 2025 and 2026 October was below the summer months | Google Trends US | [E-D5] |
| Ad crowding (from the earlier file, not re-counted by me) | 1,487 US ads with NMN as product name; 397 US health ads naming perimenopause | prior/02-AGEAURA-NMN.md, lines 8, 32, 47 | lane A1 re-checks |

Overall reading for 0B (INFERENCE): demand for the problem is large and steady, demand for the product name is cooling, and the two do not yet meet on either marketplace. Seasonality is weak: December is the low, January to spring is better. Nothing here says wait for a season; nothing says the market is rising fast enough to carry a weak offer.

**So What → do this:** if the test goes ahead, start in January rather than late November or December, which are the lowest search months for both the perimenopause and the tiredness terms. Judge the test on cost per purchase against the kill line in E-product.md, not on trend. Re-pull the two Trends charts after eight weeks of running to see whether the late-2026 dip in "perimenopause" has continued.

NOT PROVEN in this file: any US search count in absolute numbers (Trends is an index); monthly sales seasonality for menopause supplements; whether the late-2026 dip in "perimenopause" continues; TikTok Shop coverage of small sellers; sponsored placements on Amazon (the provider returned organic cards only).

---

## Sources (all read 27 Dec 2026)

- [E-D1] Amazon.com search "NMN supplement": https://www.amazon.com/s?k=NMN+supplement
- [E-D2] Amazon.com search "NAD supplement": https://www.amazon.com/s?k=NAD+supplement
- [E-D3] Amazon.com search "perimenopause supplement": https://www.amazon.com/s?k=perimenopause+supplement
- [E-D4] Amazon.com search "menopause energy supplement": https://www.amazon.com/s?k=menopause+energy+supplement
- [E-D5] Google Trends, US, past 5 years, terms perimenopause / NMN / NAD supplement / why am I so tired / perimenopause symptoms: https://trends.google.com/trends/explore?date=today%205-y&geo=US&hl=en-US&q=perimenopause,NMN,NAD%20supplement,why%20am%20I%20so%20tired,perimenopause%20symptoms
- [E-D6] Google Trends, US, past 5 years, terms perimenopause / perimenopause fatigue / NMN supplement / NAD+ / NMN: https://trends.google.com/trends/explore?date=today%205-y&geo=US&hl=en-US&q=perimenopause,perimenopause%20fatigue,NMN%20supplement,NAD%2B,NMN
- [E-D7] WinningHunter Exploding Topics (`search_exploding_topics`), queries: perimenopause, perimenopause fatigue, perimenopause supplement, NMN, NMN supplement, NAD supplement, why am I so tired. Not country-filtered. Tool call through the WinningHunter connector; no public page URL.
- [E-D8] WinningHunter TikTok Shop (`search_tiktok_products` country US, keywords NMN, perimenopause, menopause; `get_tiktok_product` id 1731960825625415902, slices metrics and history)
- [E-D9] International Menopause Society, World Menopause Day page: https://www.imsociety.org/wmd-2014/ ; second excerpt from a search result for a Facebook post by a medical society (https://www.facebook.com/iugaoffice/posts/october-is-menopause-awareness-month-this-year-the-international-menopause-socie/1735161345282012/), not opened
