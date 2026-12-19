# Demand, ads, mass desire, awareness proxy and verdict (P1C · §Pre-0 · §0 · §0B · §5)

Collected 2026-12-19 by P1C. The market is the UK. The product is the Selfnamed Peptide Ageless AM/PM Cream 50 ml (Hexapeptide-11 + HA; no PDRN, Argireline or retinol; contains fragrance).

Companion files:
- `data/trends.md` (search trend)
- `data/market_uk.md` (market size and scope maths)
- `data/amazon_uk_P1C.csv`
- `data/ads_gb_P1C.csv`
- `data/p1c_src/` (raw pulls)

---

## Pre-0 KPI table (INFERENCE, from figures given in the handoff, not verified by P1C)
Inputs come from the run handoff: planned price £39–49 for a single unit; landed cost about £17–21; processing 3%; other costs £0.
**COGS is not confirmed. Send the real Selfnamed landed cost to finish this table.**

| Metric | £39 · landed £17 | £39 · landed £21 | £49 · landed £17 | £49 · landed £21 |
|---|---|---|---|---|
| CM £ = P − landed − 3%·P | 20.83 | 16.83 | 30.53 | 26.53 |
| CM % | 53.4% | 43.2% | 62.3% | 54.1% |
| Break-even ROAS = 1/CM% | 1.87 | 2.32 | 1.60 | 1.85 |
| Break-even CPA = CM £ | 20.83 | 16.83 | 30.53 | 26.53 |
| Kill line (20% net) CPA = CM − 0.2P / ROAS | 13.03 / 2.99 | 9.03 / 4.32 | 20.73 / 2.36 | 16.73 / 2.93 |
| Scale line (30% net) CPA = CM − 0.3P / ROAS | 9.13 / 4.27 | 5.13 / 7.60 | 15.83 / 3.10 | 11.83 / 4.14 |

Reading (INFERENCE): at £39 with £21 landed, the scale line needs a ROAS of 7.6, which is not realistic for cold traffic. A single unit only works at about £49, or with a bundle or AOV lift.

---

## §0B Marketplace demand

### Amazon UK
Source: `firecrawl_scrape` of amazon.co.uk search results, location GB, 2026-12-19. Raw pages are in `p1c_src/amz_*.md`; rows are in `data/amazon_uk_P1C.csv` (DATA).
- **"anti wrinkle cream"**
  - 57 unique listings.
  - The "bought in past month" badges add up to a floor of **~275k units/month**; 38 listings show 1K+.
  - **Median price £11.20**; only 8 of 57 listings cost £30 or more.
- **"peptide face cream"**: 53 unique listings, with a badge floor of about 383.5k/month. Prices on this page rendered in USD.
- **Both searches together**: 98 unique ASINs, **~495k units/month** (badge floor) and about 406k ratings.
- **Top listings by badge** (VERBATIM badge · ratings):

| Badge | Ratings | Listing | Price |
|---|---|---|---|
| 100K+ | 29,775 | medicube PDRN Pink Peptide Serum (Salmon DNA) | — |
| 90K+ | 21,033 | medicube Jelly Cream (Collagen & Niacinamide) | £7.08 |
| 20K+ | 35,944 | celimax Retinal Shot Tightening Booster | £12 |
| 10K+ | 7,798 | NIVEA Q10 Anti-Wrinkle Power | £7.49 |
| 10K+ | 1,224 | OLAY Regenerist Retinol + Peptides night cream | £11.95 |
| 10K+ | 63,863 | COSRX Snail 92 | £13.20 |
| 10K+ | 14,226 | COSRX 6 Peptide Collagen Booster | — |
| 10K+ | 2,686 | medicube Salmon DNA PDRN cream | — |

- **Reading (INFERENCE):**
  - Demand is huge and evergreen, but Amazon is a **£7–16 mass and K-beauty arena**, led by PDRN and Korean "glass skin" products.
  - A £39–49 own-label peptide cream cannot win there on price. It has to win off-Amazon through a story or mechanism and a proof-led funnel.
  - Several mass brands already use "filler" or "firming" claims, so a plain "anti-wrinkle peptide cream" message is commoditised.

### TikTok Shop UK
**Not covered.** Winning Hunter `search_tiktok_products` with country GB and with UK returned 0 rows on 2026-12-19; its TikTok Shop data is US-only. For reference only, US figures from the same tool, not UK:
- Sungboon EGF toner: 80,245 units per 30 days at $40.
- Qure anti-wrinkle patches: 4,401 units at $79.

---

## §0B Ad demand (Meta, target country GB)

Method:
- Winning Hunter `search_facebook_ads` with countries=GB, sort=longestrunning.
- Paged with the `scroll` cursor until new advertisers dried up or the page cap was hit: **4 pages (80 ads) per keyword**. The fifth page was skipped because botox-alternative new-advertiser yield was already 6 → 3 → 1 → 1.
- De-duplicated by `page_id` in Python.
- Cross-checked with the Meta Ad Library connector (`ads_library_search`, GB, ACTIVE).
- Raw JSON is in `p1c_src/wh_ads/`; advertiser rows are in **`data/ads_gb_P1C.csv`**.

| Keyword (query used) | WH ads in index (GB, all statuses) | Unique advertisers in first 80 ads | New advertisers per page | **Meta Ad Library ACTIVE GB est.** |
|---|---|---|---|---|
| botox alternative | 1,230 | **11** | 6 · 3 · 1 · 1 (saturating) | **764** |
| anti wrinkle cream | 1,894 | 23 | 9 · 6 · 7 · 1 | **602** |
| peptide cream | 16,521 (broad-match noise: lash serum, joint cream) | 26 | 10 · 7 · 6 · 3 | **4,124** |
| no needles | 389,551, **unusable**: WH ignores quotes and matches "no" OR "needles" (hair extensions, toys…) | n/a | n/a | 1,611,346, **unusable** (same OR-match) |
| needle-free (substitute, ad-text field) | 11,258 (mostly off-niche: punch-needle kits, ultrasound) | 7 (2 relevant: Qure microinfusion, "Korean Skincare Reviews") | 7 | not run |
| tweakment | **1** (Medicube, started 2026-12-16: "ad \| Two years since my last tweakment and I've replaced injectables with salmon DNA instead!…" VERBATIM) | 1 | — | **9** (Renew + Me ×2 GBP, Medicube, a supplement, a tinned-fish brand) |

Meta Ad Library counts are `estimated_total_count` from `mcp__facebook__ads_library_search`, 2026-12-19 (DATA).

**Longest-running relevant advertisers.** Run length is the oldest ad start to its last-seen date within the WH sample, so it is INFERENCE from DATA. Full list: `data/ads_gb_P1C.csv`.

| Advertiser | Keyword | Oldest start | Last seen | ~Days | Page active ads | Offer / URL |
|---|---|---|---|---|---|---|
| Nip+Fab (UK) | peptide cream | 2025-05-08 | 2026-10-21 | 531 | 239 | £49.95 "award-winning duo" nipandfab.com |
| Frøya Organics (+ advertorial pages Anne's Skincare Blog, Maggie Jones, Nordic Wellness Secrets, Dr. Amy) | peptide / anti-wrinkle | 2025-09-03 | 2026-12-17 | 470 | **10,784** | advertorial "Harvard dermatology study… 'the death of Botox'" (VERBATIM hook) |
| JSHealth (4 pages) | peptide cream | 2025-08-12 | 2026-12-17 | 443 | 10–30 | Peptide Eye Serum $27.99 |
| Amanda Lee Hill Beauty → Qure | botox alternative | 2025-10-22 | (still active) | ~423 | 14 | Qure micro-infusion offer page |
| Beauty Ninja | anti wrinkle cream | 2025-07-16 | 2026-08-18 | 398 | 4 | "Japanese skincare" wrinkle repair |
| **Scarlette (UK-targeted)** | botox alternative | 2026-01-17 | 2026-12-16 | 333 | **1,176** | tryscarlette.com/pages/**uk**-skin-science-journal… hook: "I've seen every 'Botox alternative' ad. Expensive creams. Face yoga. LED masks. All hype." (VERBATIM) |
| Navaro | botox alternative | 2026-01-29 | 2026-12-16 | 321 | 522 | **£34** Peptide Deep Collagen Lifting Ampoule |
| KoseonBeauty + Korean Clinical Skincare Lab (same funnel) | botox alternative | 2026-03-05 | 2026-12-17 | 287 | 749 / 58 | collagen eye masks $35, 55 ads in sample: "I'm 49 and my dermatologist asked what procedure I had done…" (VERBATIM) |
| Skulta Beauty | botox alternative | 2026-08-27 | 2026-12-17 | 112 | 1,094 | "I'm 51 and people started asking what procedure I had done…" (VERBATIM) |

**Reading (INFERENCE):**
- The category is **crowded and proven**: there are hundreds of active GB ads for each core keyword, and several advertisers have run for 10–17 months.
- **The ads mostly go through advertorials.** The winners run advertorial and listicle funnels (Frøya, Scarlette, Koseon) at very high ad volume.
- **The winners don't sell "a peptide cream".** They sell a mechanism story ("salmon DNA", "melting silk peptide threads", "Harvard study") plus "what procedure did you have?" social proof.
- **"Botox alternative" is already being mocked.** Scarlette's ad does it in its own hook, so the phrase is wearing out.
- **"Tweakment" is almost unclaimed in paid social:** 1 WH ad and 9 Ad Library ads, and Medicube owns that one.

---

## §0 Schwartz mass-desire test (scores = INFERENCE from cited DATA)

| Dimension | Score | Evidence |
|---|---|---|
| **Urgency** (wants it fixed now) | **2 / 5** | YouGov 2026: only **6%** of GB adults actively try to slow or reverse ageing, the lowest of any market surveyed; 34% say preventing ageing is "important" (market_uk M6). Only **3%** have tried Botox although 69% know it (M5). Mintel 2024: 10% interested in Botox (M7). Wrinkles nag but don't hurt; this is a strong *want*, not a painkiller. Sharper moments exist (the mirror or a photo shock, an event, "Ozempic face", menopause skin changes), but they are triggers, not constant pain. |
| **Staying power** (keeps nagging) | **4 / 5** | Ageing is progressive and seen daily. Anti-wrinkle / peptide search interest has stayed above its 2022 level for 5 years (trends.md: wrinkle serum +139% vs 2022; peptide cream +637%). Amazon shows **10K+/month** badges on evergreen mass creams (NIVEA Q10, Olay). 7.7M UK people had aesthetic treatments in 2023 (M12), and treatments are repeat-by-design. |
| **Scope** (how many feel it) | **4 / 5** | **11.32M** UK women aged 40–64 (ONS mid-2025, M1); ~13M peri/post-menopausal (M17); ~495k units/month on just two Amazon UK searches (badge floor). The paying subset at £39–49 who refuse needles is far smaller: about **0.34–1.1M** (INFERENCE, market_uk scope calc). |
| **Total** | **10 / 15** | **Moderate. Scope and staying power are strong; urgency is the weak leg.** Desire has to be channelled through trigger moments and a needle-fear / "look done" angle, because the problem alone is not urgent. Flag: low urgency means a long consideration cycle and price sensitivity. Expect advertorial or proof-heavy funnels, as the long-running competitors above use. |

---

## §5 Awareness: discourse-volume proxy

**Method and blocks:**
- The Arctic Shift Reddit API timed out or rate-limited on all 15 sub × term queries (2026-12-19).
- reddit.com search JSON returned **403**, logged as blocked and not bypassed.
- → Fallback: `firecrawl_search` `"<term>" reddit` restricted to reddit.com, **limit 50** (the index cap, so 50 means "at least 50"), then tallied by subreddit.
- Mumsnet: `firecrawl_search` restricted to mumsnet.com. The instant lane returned only 3 hits per query, so the true count is unknown.
- Raw results: `p1c_src/reddit_search/*.json`. Arctic Shift attempt log: `p1c_src/reddit_counts.tsv`.

| Term | Reddit hits (cap 50) | r/30PlusSkinCare | r/SkincareAddictionUK | r/Botox | Other beauty subs | Example titles (VERBATIM) |
|---|---|---|---|---|---|---|
| botox or not | 50 | 19 | 0 | 0 | PlasticSurgery 4, SkincareAddiction 2 | "Botox or no Botox?" · "Is Botox really worth it?" · "Who is NOT doing Botox / fillers?" (r/AskWomenOver50) |
| scared of botox | 50 (many off-topic: migraine, TMJ) | 9 | 0 | 0 | SkincareAddiction 3, beauty 1 | "I want Botox but I'm scared!!" · "I'm scared of Botox and fillers. What's your take?" |
| alternative to botox | 50 (some off-topic) | 8 | 0 | 0 | beauty 2, PlasticSurgery 2, 40PlusSkinCare 1 | "Has anyone actually found a legit alternative to Botox…" · "Botox alternatives? SOS" · "Anything other than Botox that helped with your 11's?" |
| dissolve filler | 50 | 18 | 0 | 0 | PlasticSurgery 10, **r/Hyaluronidase 9** | "Sharing my experience of dissolving mid-face filler" · "Filler Dissolving Alternative" |
| creams that actually work | 50 | **24** | 1 | 0 | SkincareAddiction 7, 45PlusSkincare 3 | "Do anti-aging creams actually work?" (r/SkincareAddictionUK) |

**Mumsnet "Style & beauty"** (threads exist for every term; counts not available, SNIPPET):
- "Face care at 50 to Botox or not to botox that is the question…" (at least 3 pages)
- "AIBU to consider Botox for forehead lines at 40?"
- "40…Botox but scared"
- "Alternative to Botox for frown line"
- "Botox pros and cons?"
- "Unhappy with fillers I got and torn on what I should do" (4+ pages)
- "Dissolving lip fillers – how many appointments…"

Source: mumsnet.com/talk/style_and_beauty/…, retrieved 2026-12-19.

**Rough stage split** (INFERENCE: keyword rules on 141 unique beauty-subreddit titles from the 5 searches):
- Solution-aware ("does X work / alternative / worth it / recs"): **~39%**
- Product-aware (named treatment reviews, "X vs Botox"): ~10%
- Problem-aware ("scared", "wrinkles around eyes"): ~9%
- Most-aware: ~0% (the single rule hit was a false positive)
- Unclassified (treatment stories / PSAs): 41%
- Unaware: not measurable; INFERENCE says small for women 40+.

The V1/V2 agents' snippet split should replace this.

**Reading (INFERENCE):**
- **"Pages and pages of threads"** means the market is at least **problem-aware and mostly solution-aware**. She knows about Botox and filler and is weighing them against creams. Enter at **solution-aware**: "why creams didn't work for you / what's different here". A comparison, advertorial or quiz funnel fits. Don't sell the problem cold.
- **UK caveat:** the discourse is US-heavy. r/SkincareAddictionUK barely appears (1 of 250 hits) and r/Botox appears 0 times. **UK women have this conversation on Mumsnet**, so mine Mumsnet for UK voice.

**Symptom list** (for the symptom → problem bridge; SNIPPET, retrieved 2026-12-19).
Sources:
- MedlinePlus (US NLM) https://medlineplus.gov/ency/article/004014.htm
- NIA https://www.nia.nih.gov/health/skin-care/skin-care-and-aging
- Penn Medicine https://www.pennmedicine.org/conditions/facial-aging

Symptoms:
- fine lines and wrinkles (first at eye corners and expression folds)
- sagging or drooping; loose skin below the jawline
- reduced elasticity (elastosis) and firmness
- thinner, paler, translucent skin
- dryness and itchiness / reduced barrier
- age spots and uneven tone
- fragile skin (vessels break easily)

**Gap:** no NHS or BAD page on ageing-skin symptoms came up in this search, so no UK clinical source is cited yet.

---

## §0B Verdict (INFERENCE from the DATA above)
- **Direction: STABLE-TO-GROWING for the category; DECLINING for the "Botox-dupe" framing.**
  - Peptide cream is +38% vs the beauty baseline, and anti-wrinkle cream proxies are in line or mildly up.
  - The Botox / Argireline / "botox serum" searches lag the baseline (−16% to −41%). Ozempic face is cooling (−43% from its Mar-26 peak).
  - PDRN / salmon DNA is the hot sub-trend (+196%), and **our cream has none**.
- **Peak months** (2022–24 before the artefact):
  - Creams peak **Oct–Dec**.
  - Problem searches ("wrinkle serum", face yoga, Profhilo, baby botox) peak **Jan–Mar**.
  - All-time highs fell in Apr–May 2026, partly a data artefact.
- **Launch timing call (UK):**
  - Today is 19 Dec. Don't launch into the Christmas tail: shipping cut-offs and CPMs are bad, and the Q4 gifting peak is already spent.
  - **Go live in the first week of January 2027** to catch the new-year "fix my face" surge (Jan–Mar problem-search peak).
  - Scale toward **Mothering Sunday, 7 Mar 2027** (Easter is 28 Mar 2027; Mothering Sunday is 3 weeks before) with gift sets.
  - Then the **pre-wedding / summer-event season (Apr–Jun)**: "event-ready without needles".
  - Plan the next Q4 push (Oct–Dec: creams and gifting peak, Christmas party season) as the scale window.
- **Biggest risk:**
  - **Weak urgency (2/5)** plus a crowded advertorial field with low-price Amazon anchors (median £11).
  - A trend that favours PDRN, which we lack.
  - The win has to come from the angle (needle-free "tweakment" positioning, which is almost unclaimed in UK paid social) and from proof, not from the ingredient.
