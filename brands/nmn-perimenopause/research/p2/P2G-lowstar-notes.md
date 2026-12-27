# P2G — low-star voice: notes

Lane G, read 27 Dec 2026. File: `P2G-lowstar.csv` (67 rows, ids P2G-0001…P2G-0067, same 27-column header as DATABANK.csv, tags per TAGS.md). All quotes VERBATIM from public pages. No login, no captcha, no stealth proxy; Firecrawl `proxy: "basic"` only. No Reddit.

Every row is a brand or clinic review page, so the writer is a customer by definition; her stage is tagged only from her own words.

## 1. Counts (DATA, from the CSV)

| Cut | Count |
|---|---|
| Rows | 67 |
| Stars | 1★ 37 · 2★ 16 · 3★ 14 |
| Country | **US 51** · GB 8 · AU 4 · CA 1 · IE 1 · HK 1 · FI 1 |
| US rows by stars | 1★ 26 · 2★ 11 · 3★ 14 |
| Source | Trustpilot 65 · BBB customer reviews 1 · CVS.com 1 |
| Brand | Amberen 24 (22 US) · Winona 15 (15 US) · Happy Mammoth 14 (1 US) · Midi 5 (5 US) · Primal Queen 4 (4 US) · Alloy 4 (4 US) · WelleCo 1 (0 US) |
| Product type | menopause_supplement 39 · telehealth_hrt 24 · organ_supplement 4 |
| Stage in her own words | perimenopause_stated 15 (9 US) · menopause_or_post 3 (3 US) · suspects_peri 2 (2 US) · peri_product_buyer 1 · **menopause_stage_unspecified 46 (36 US)** |
| Gender from her own words | woman 25 · unknown 42 |
| Year of review | 2014–2019: 4 · 2020–2022: 20 · 2023–2026: 42 · not shown: 1 |
| Rows where she talks about tiredness or energy | 40 of 67 (pain `exhausted_all_day` 29; an energy outcome tag 33) |
| Energy outcome tags | energy_not_helped 14 · energy_worse 12 · felt_energy 5 · energy_mixed 2 |

Before this lane the data bank had 27 rows at 1–3★ out of 786 review rows. These 67 are all new (0 URL overlap with DATABANK.csv; the 5 captured reviews already in the bank were dropped).

**What this is not.** It is a search-filtered sample, not a full feed: on the large profiles I read the first low-star page and then Trustpilot's own on-site search for "energy", "tired", "fatigue", "exhausted", "menopause", "perimenopause" inside the 1–3★ filter. It shows *how* the product failed for the women who wrote about tiredness. It cannot give the share of buyers who were unhappy.

## 2. Top reasons it failed her (rows can carry more than one)

| Reason (tag) | Rows | What she says |
|---|---|---|
| No effect (`no_effect`) | 34 | Took it weeks to months, nothing moved; 14 rows say energy specifically did not change |
| Side effects (`side_effects`) | 34 | Weight gain and bloating, headaches or migraines, nausea, stomach pain, palpitations, period came back, anxiety |
| **Made her more tired** (`energy_worse`) | 12 | Amberen 6, Happy Mammoth 4, Winona 2. The product sold for symptoms left her sleepier |
| Price for what it did (`price`) | 13 | "out $250", "out hundreds of dollars", "The cost doesn’t measure up to the benefits." |
| Fell for the hype or the ads (`hype_or_influencer_scam`) | 8 | Happy Mammoth, Winona, Midi, Alloy |
| Worked, then stopped (`wears_off`) | 4 | First weeks good, then "back to square one" |
| Refund or guarantee refused (`refund_or_guarantee_refused`) | 3 | Winona (opened shipment not returnable), Happy Mammoth (guarantee) |
| Poor service (`bad_customer_service`) | 4 | Clinics and Happy Mammoth chat |
| Dismissed by the clinic or doctor (`doctors_dont_get_it`) | 4 | Winona 1, Midi 3: "too young", "normal for my age", no hot flashes so not perimenopause, told it is depression |
| HRT fixed what the supplement did not (`hrt_fixes_it`) | 4 | Happy Mammoth 2 (AU), Amberen 1 (GB), Alloy 1 (US) |

Split by product type:
- **Menopause blends (39 rows):** side effects 27, no effect 21, made more tired 10, energy not helped 5.
- **Online HRT clinics (24 rows):** the complaint is rarely "no effect at all". It is "hot flashes or sleep got better, energy did not" (energy_not_helped 7 of 24, energy_worse 2), no effect 9, side effects 6, cost, and being dismissed.
- **Organ capsules (4 rows, Primal Queen, all US):** "No change in my energy level", price, still waiting at month 5.

## 3. Fifteen strongest verbatim lines

- **P2G-0021** · Amberen · 2★ · US · 2021-10-11 · menopause_stage_unspecified — "I have been extremely tired to the point of falling asleep at my desk or at a red light starting about 2 in the afternoon"
- **P2G-0019** · Amberen · 2★ · US · 2021-09-23 · menopause_stage_unspecified — "This is my 3rd product to combat tired and hot flashes. I’m even more tired"
- **P2G-0013** · Amberen · 2★ · US · 2021-01-03 · menopause_stage_unspecified — "The only thing this pill did for me after taking it daily for 2 months was maintain a LOWER energy overall."
- **P2G-0018** · Amberen · 1★ · US · 2021-07-14 · menopause_stage_unspecified — "I think it's better to suffer from hot flashes then to be as sick and tired as I was."
- **P2G-0009** · Amberen · 1★ · US · 2020-10-06 · perimenopause_stated — "I’m 46 years old with pre menopause." … "YOU WOULD NOT BELIEVE how low energy, tired, and moody I HAVE BEEN FEELING."
- **P2G-0031** · Happy Mammoth · 1★ · US · 2025-03-04 · menopause_stage_unspecified — "well yes I am sleepy....ALL DAY, where is the energy you are supposed to get?"
- **P2G-0039** · Primal Queen · 1★ · US · 2025-04-02 · menopause_or_post;over_60 — "No change in my energy level, no better sleep. Just a waste of money!!"
- **P2G-0042** · Primal Queen · 3★ · US · 2026-11-02 · suspects_peri — "I convinced my husband I NEEDED to try this. I practically begged lol!"
- **P2G-0048** · Winona · 1★ · US · 2024-09-28 · menopause_stage_unspecified;thyroid_condition — "But then I was still very tired, maybe more tired"
- **P2G-0051** · Winona · 1★ · US · 2025-06-28 · menopause_stage_unspecified — "Just disappointed that I fell for the hype of hrt they really draw you in playing on your weaknesses."
- **P2G-0053** · Winona · 3★ · US · 2026-04-04 · menopause_stage_unspecified — "my energy level is still low and still gaining weight."
- **P2G-0049** · Winona · 1★ · US · 2024-10-14 · suspects_peri — "It's exhausting and feels like no one believes me."
- **P2G-0059** · Midi · 1★ · US · 2026-04-29 · perimenopause_stated — "Super tired of being dismissed by doctors/NPs regarding my symptoms. I FEEL different."
- **P2G-0066** · Midi · 1★ · US · 2026-12-17 · menopause_or_post — "I’m in menopause—of course low hormones are "normal for my age.""
- **P2G-0064** · Alloy · 3★ · US · 2025-02-02 · menopause_stage_unspecified — "still 0 sex drive still very tired"

Six more worth having:

- **P2G-0011** · Amberen · 1★ · US · 2020-11-26 · menopause_stage_unspecified — "I’m so tired I cannot do anything. Have to sleep almost all day"
- **P2G-0020** · Amberen · 1★ · US · 2021-09-27 · menopause_stage_unspecified — "I have to choose between having energy and no hot flashes and etc. or gaining weight"
- **P2G-0035** · Happy Mammoth · 1★ · CA · 2025-08-01 · perimenopause_stated — "My sleep is unchanged, mood unchanged, energy unchanged."
- **P2G-0036** · Happy Mammoth · 1★ · AU · 2026-01-29 · menopause_stage_unspecified — "I have since gone on to Estrogen gel, prescribed by my female doctor, and in less than 2 weeks, I am sleeping with no hot flushes and improved energy."
- **P2G-0044** · Winona · 2★ · US · 2022-10-21 · perimenopause_stated — "I’m basically out hundreds of dollars, up in weight and my hormones are now completely out of whack."
- **P2G-0016** · Amberen · 1★ · GB · 2021-04-04 · menopause_stage_unspecified — "Save your money Ladies, just so fed up with people making money out of someone’s misery!!!"

## 4. What was read and what was kept

| Source | Read | Kept | Note |
|---|---|---|---|
| Trustpilot — Amberen (amberen.com) | 157 reviews, score 1.6; all 80 at 1–3★ (4 pages) | 23 | Most date 2020–2021; brand profile |
| Trustpilot — Happy Mammoth | 13,079 reviews, score 4.3; 1–3★ searches: energy 57, fatigue 32, tired 30, perimenopause 21, exhausted 4; menopause (1–2★) 54 | 14 | 13 of 14 are not US (GB 7, AU 3, CA 1, IE 1, FI 1; US 1). 53 more candidates name menopause but not tiredness and were not read one by one |
| Trustpilot — Winona | 9,646 reviews, 4.6; 917 at 1–3★; page 1 + searches energy 19, tired 7, fatigue 7 | 15 | All US |
| Trustpilot — Midi | 1,927 reviews, 4.1; 441 at 1–3★; page 1 + searches fatigue 2, energy 2, tired 4 | 4 | All US |
| Trustpilot — Alloy | 4,392 reviews, 4.3; 765 at 1–3★; page 1 + searches energy 3, tired 4, fatigue 2 | 4 | All US |
| Trustpilot — Primal Queen | 1,618 reviews, 4.2; 288 at 1–2★; page 1 + searches energy 28, tired 8, menopause 3, hormone 2 | 4 | Most low-star text is billing and subscription, with no stage stated |
| Trustpilot — WelleCo | 44 reviews, 1.9; all 35 at 1–3★ | 1 | Complaints are delivery and subscription |
| Trustpilot — O Positiv | 16 reviews; 13 low | 0 | 2 mention menopause, none energy |
| Trustpilot — Bonafide | 7 reviews; 5 low | 0 | None on menopause tiredness |
| Trustpilot — Estroven | 1 review; 0 low | 0 | Nothing to mine |
| BBB — Midi | Rating B, 183 complaints in 3 years, 89 customer reviews averaging 1.24★ | 1 | Rest is billing, $150 follow-ups, 15-minute visits |
| BBB — Primal Queen | Rating F, 59 complaints in 3 years, 15 reviews averaging 1.13★; 10 complaints + 10 reviews read | 0 | Subscription, billing, refund; none states menopause. One 1★ says "You will feel sluggish and exhausted ALL of the time" with no stage |
| BBB — Happy Mammoth | Rating B, 170 complaints in 3 years | 0 | Guarantee covers one jar only |
| BBB — Winona | Rating B-, 21 complaints in 3 years | 0 | Shipping, auto-refill, "did not work"; none on tiredness |
| BBB — Alloy | Rating B, 25 complaints in 3 years | 0 | Fees and price rise |
| CVS.com — Amberen Perimenopause Relief | 696 reviews, 4.5 (447/154/44/18/33 from 5★ to 1★); only the first 8 shown were readable | 1 | Row is promotion-collected and syndicated from amberen.com — marked `incentivised;brand_hosted` |
| CVS.com — Amberen Menopause Relief capsules | 4 reviews, all 4–5★ | 0 | |
| CVS.com — Amberen gummy | 1 review, 1★ (taste) | 0 | No tiredness, no stage |
| CVS.com — Health & Her Perimenopause | 28 reviews (13/12/1/1/1); first 8 read | 0 | All 8 "collected as part of a promotion" |

Total low-star reviews captured from Trustpilot: 470 unique; 178 passed a strict word screen (a menopause or hormone word in her text plus a tiredness or failure word); 65 kept after reading.

## 5. What failed or was not possible

- **CVS star filter:** the review pages show 8 reviews at a time and have no public address for 1–2★ only. 95 low-star reviews exist for Amberen Perimenopause Relief (44 + 18 + 33) but only 2 were on the first page. Not pushed further. The Estroven perimenopause page redirected to the shop home.
- **Walgreens:** product page blocked (plain fetch HTTP/2 error; Firecrawl basic "All scraping engines failed"). Only the list page loaded (Estroven Stress Relief & Energy Boost 853 reviews, 4.5★). 0 rows.
- **iHerb:** review page loads, but the star filter in the address is ignored (10 default reviews, all positive) and the review feed returns a bot check (403). Not pushed. 0 rows.
- **Influenster:** plain fetch gets a Cloudflare check; Firecrawl basic returned the Amberen page with `reviewCount: 0` and no review text. 0 rows.
- **Target.com:** not repeated. Lane B2 already read 9,152 reviews across 32 products there (1,480 at 1–3★, 31 with a perimenopause word).
- **amberen.com, Walmart, O Positiv's own feed:** blocked or not exposed (same result as lane B2).
- **Trustpilot:** plain fetch returns a 403 "Verifying Connection" page; Firecrawl basic returned 200. Same route lane B2 used.

## 6. Caveats for anyone quoting these rows

1. **46 of 67 rows do not say which stage she is in.** She says "menopause symptoms", "hot flashes", or is a customer of a menopause clinic. They are tagged `menopause_stage_unspecified` and must not be counted as perimenopause. Strict perimenopause-stated, US, low-star: **9 rows** (P2G-0009, 0014, 0043, 0044, 0058, 0059, 0061, 0065, 0067).
2. **Amberen rows are old** (22 of 24 dated 2022 or earlier; one 2026, one with no date shown) and the product sold then may differ from today's.
3. **Happy Mammoth rows are mostly UK and Australia.** Keep them out of US counts.
4. **Brand-profile reviews.** Trustpilot profiles are public and unfiltered by the brand, but companies can invite reviewers and flag reviews. Winona, Midi, Alloy and Happy Mammoth score 4.1–4.6 overall; the low-star share shown here was searched for, not sampled.
5. `gender_signal` is `unknown` on 42 rows because she did not say "as a woman" or similar. Names were not used.
6. One row (P2G-0067) was collected by the brand as part of a promotion.

## 7. New tags used (not in the TAGS.md starter lists)

| Column | Tag | Meaning | Rows |
|---|---|---|---|
| buyer_group | menopause_stage_unspecified | Says menopause symptoms or hot flashes, or is a menopause-clinic customer, without saying peri or post | 46 |
| buyer_group | thyroid_condition | States she takes thyroid medication | 1 |
| belief | energy_worse | Says the product left her more tired or with lower energy | 12 |
| objection | refund_or_guarantee_refused | Asked for refund or return and was refused | 3 |
| objection | placebo | Calls it a placebo | 2 |
| objection | too_many_tests | Clinic ordered tests she saw as unnecessary | 1 |
| objection | formula_or_brand_switched | Clinic changed the patch maker and symptoms came back | 1 |
| objection | one_size_fits_all | Clinic had one script and she did not fit it | 1 |
| pain | joint_or_muscle_aches | Aches named with the tiredness | 2 |
| pain | depression_flat | Says depression or flat mood | 1 |
| pain | relying_on_caffeine | Says she drinks caffeine all day to keep going | 1 |
| trigger | fell_asleep_at_desk | Falling asleep at work or at a red light | 1 |
| trigger | told_too_young_or_normal | Told she is too young or that results are normal | 1 |
| trigger | told_no_hot_flashes_so_not_peri | Told no hot flashes means not perimenopause | 1 |
| trigger | told_its_depression | Clinician said it was depression | 1 |
| emotional_state | defeated, fed_up, desperate, dismissed, burned_out | Her own word or plain sense | 1–2 each |
| authority | good_doctor, female_doctor | Who she credits | 1 each |

`energy_not_helped`, `felt_energy`, `energy_mixed`, `time_days/weeks/months`, `peri_product_buyer`, `bad_customer_service`, `ripped_off` were already in use in DATABANK.csv.

## 8. Spend for this job

Firecrawl basic: 39 Trustpilot pages, 10 BBB/CVS/Walgreens pages, 1 CVS category page, 1 Influenster page, 4 CVS review pages, plus 2 searches at 4 credits each ≈ 63 credits. No WinningHunter credits.
