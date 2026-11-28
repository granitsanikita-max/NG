# P1C — §0 mass-desire evidence + §0B Demand & Seasonality — Dog Lift Harness (AU first)
Agent P1C · collected 2026-11-28 · NO economics (deferred by Nikita). Every number: source tag → Sources list at bottom (URL · platform · date) + solidity tag.
Companion files: `scope_math.md` (buyer-size arithmetic), `trends/` (raw Google Trends JSON + README table), `amazon/` (4 marketplace scrapes), `ads/` (Winning Hunter logs + de-duped advertiser JSON), `tools_P1C.md` (§20 tool log).

---
## HEADLINE (read this first)
1. **AU search demand for the PRODUCT is ~zero; demand for the PROBLEM exists and is growing.** "dog lift harness" in AU Google Trends sits below Google's threshold in 259 of 261 weeks (5 yrs) [S1 DATA]; "help em up" 257/261 zero weeks [S2 DATA]. Problem/adjacent terms carry volume: "senior dog" avg 53, "dog ramp" 44, "dog arthritis" 24, "dog back legs" 18, "TPLO" 16 [S1,S2 DATA]. → AU buyers are problem-aware, NOT product-aware. Meta interruption creative must name the problem (stairs/car/back legs/after TPLO) — nobody is typing the product name.
2. **Growth: yes, from a low base.** AU last-52-wk vs first-52-wk: TPLO +224%, dog sling +457% (tiny base), senior dog +73%, dog arthritis +30%, dog ramp +28%, dog back legs +2% (flat) [S1,S2 DATA].
3. **Amazon AU velocity is low.** 165–289 results, top lift harnesses A$100–127, and **no "bought in past month" badge on any AU listing in 2 independent scrapes** (incl. one with AU geolocation) — while amazon.ca with CA geolocation DOES show 50+/100+ badges (control) and amazon.com shows 5K+/1K+/600+/200+ [S4,S5,S6,S7 DATA].
4. **CORRECTION to the handoff's "0 in Australia":** Help'Em Up may have 0 AU ads, but **the AU Meta space is NOT empty.** In the last 30 days (last seen 29 Oct–28 Nov 2026) Winning Hunter shows AU-targeted ads from **2 full-body lift-harness brands (Canine Assist, Pawwie)**, a **swarm of 27 rear/hind-leg-harness advertisers (26 throwaway pages on 15 domains selling one "Non-Slip Hind Leg Support Harness for Injured Elderly Dogs", launched 10–28 Nov 2026)**, and 4 adjacent (Rabbitgoo Lift Assist, ZoRixey knee-brace harness, Hunters Doggy sling carrier, Callbacke brace) [S10–S13 DATA]. A third full-body brand (PawLift) ran AU/NZ/GB/CA/US Jan 18 → May 18 2026 (~4 months) and stopped [S9 DATA]. Nobody is big or long-running in AU yet — the longest AU-targeted lift-harness advertiser is Pawwie (since 2026-08-02, ~4 months).
5. **Seasonality AU: troughs in December, peaks May–Aug (AU late autumn/winter).** → Do NOT launch into December. Build now, test late Jan–Feb, scale Mar–Aug.

---
## §0 · Mass desire test (Schwartz) — scores + evidence
(Owner-pain quotes live in V1/V2 data bank; here = scope/urgency/staying evidence. Scope arithmetic in `scope_math.md`.)

### Scope evidence (AU first)
| Metric | Value | Tag |
|---|---|---|
| AU pet dogs | **7.4 million**; **49%** of households have ≥1 dog (2025) | [S20 VERBATIM] |
| AU dogs >25 kg ("large") | **24%** (38% ≤10 kg, 38% 10–25 kg) | [S21 VERBATIM, AMA PDF p.9] |
| AU named common breeds | "Labrador Retrievers, Golden Retrievers, German Shepherds, Border Collies, Kelpies and Jack Russells" | [S21 VERBATIM p.10] |
| AU total pet spend | **A$21.3 B/yr**; dog household avg **A$2,520/yr**; products/accessories **A$1.4 B** total, **A$117 per dog household/yr** | [S21 VERBATIM p.39–41] |
| AU pet owners' homes | "Pet owners are more likely to be in larger free-standing homes (78%)" | [S21 VERBATIM p.7] |
| AU online buying | 18% of pet owners buy most pet healthcare products online | [S21 VERBATIM p.54] |
| AU dwelling stock (all) | "70 per cent were separate houses, 13 per cent were townhouses and 16 per cent were apartments" (Census 2021); two-storey townhouse count +17.5% in 5 yrs | [S22 SNIPPET, S23 SNIPPET] |
| AU share of homes with internal stairs | **NOT FOUND** — no ABS stat for two-storey separate houses surfaced. Gap; don't claim a number. | — |
| Share of dogs aged ≥8 ("aged") | **31.7%** of vet-visiting dogs (Great Britain, SAVSNET, 2017); median age 5.2 yrs | [S24 VERBATIM] |
| Share aged ≥10 | **NOT FOUND** as a population figure (AMA 2025 has no age split). Gap. | — |
| Large-breed median lifespan | **11.9 yrs** (UK, 584,734 dogs) | [S25 SNIPPET of paper text] |
| Breed lifespans | Labrador **13.1**, Golden **13.2**, Border Collie **13.1** (Dogs Trust 2024 table); German Shepherd **11.5** | [S26 SNIPPET], [S27 SNIPPET] |
| Osteoarthritis (OA) diagnosed | **2.5%** annual period prevalence, all UK dogs (≈200,000 UK dogs/yr); higher odds: Labrador, Golden, GSD, Rottweiler (OR 3.1), heavier dogs (OR 2.3), age >8 | [S28 VERBATIM abstract via search] |
| OA wider estimates | "from 2.5 and 6.6% ... up to 20% of dogs over 1 year of age" (systematic review) | [S29 SNIPPET] |
| OA radiographic (weak source) | "Approximately 60% of medium- to large-breed dogs between 4 and 10 years of age show evidence of osteoarthritis on X-rays" — AAHA HealthyPet Facebook post | [S30 SNIPPET — weak, confirm before use] |
| CCL rupture (US) | Owners spent **US$1.32 B** on CCL treatment in 2003 (Wilke 2005); TPLO is the most-performed repair (63% of surgeons) | [S31 SNIPPET], [S32 SNIPPET] |
| TPLO price (US) | "around $3,500 ... from under $3,000 to well over $6,000" | [S33 SNIPPET] |
| CCL prevalence/volumes AU | **NOT FOUND** (no AU surgery-volume source). UK VetCompass 2023 CCL study gave risk breeds (Rottweiler etc.) not a % in the abstract. Gap. | [S34 VERBATIM abstract] |
| Degenerative myelopathy | prevalence **2.01% in German Shepherds** (1.51% Chesapeake Bay Retrievers) | [S35 SNIPPET] |
| IVDD prevalence | not pinned down this run (sources found but no figure confirmed). Gap. | — |
| US dogs | **89.7 M** dogs (2024); 58.9 M dog-owning households | [S36 SNIPPET], [S37 SNIPPET] |
| UK dogs | **15.5 M** dogs; 41% of households (UK Pet Food 2026) | [S38 SNIPPET] |
| CA dogs | **7.2 M** dogs (2024) | [S39 SNIPPET] |

### Scores (1–5)
| Dimension | Score | Evidence | So what |
|---|---|---|---|
| **Urgency** | **4** (post-surgery 5 · senior 4) | Post-surgery: TPLO searches in AU up +224% in 5 yrs, peak 25.6 avg in 2026 [S1]; a vet/surgeon instruction = must-solve-this-week (handoff quotes "our surgeon recommended your product"). Senior: the dog physically can't climb stairs/get in the car/stand — a daily, visible failure; owners also risk their own backs (handoff quotes "I also have 2 herniated discs"). Large dogs = 30–45 kg, too heavy to carry. | Lead creative with the moment of failure (stuck at the stairs / can't get in the car / collapsed on tiles). Post-surgery angle = fastest buyer. |
| **Staying power** | **4** | OA is chronic + progressive; diagnosed more in dogs >8 yrs and heavier dogs [S28]; large breeds live to a median 11.9 yrs [S25], Labs/Goldens ~13 [S26] → a multi-year decline phase where stairs/car/toilet trips recur DAILY. Post-surgery need fades after recovery (INFERENCE: ~8–12 wks rehab) → lower staying power for B2. "dog back legs" search is flat-but-steady for 5 yrs in every market (AU +2%, US +14%, GB +15%) [S1,S3] = a permanent, non-fad problem. | Senior/back-legs = the evergreen base; post-surgery = burst buyers. Both are real; senior carries LTV/word of mouth. |
| **Scope** | **3 (AU)** · 5 (US) | AU: 7.4 M dogs × 24% large = ~1.78 M large dogs; ~0.56 M large dogs aged ≥8 (INFERENCE, `scope_math.md`). BUT product-term search is below threshold in AU [S1] and no AU Amazon listing hits a sales badge [S4,S5]. Problem terms carry real volume ("dog arthritis", "dog ramp", "dog back legs"). US scope is ~12× AU on dog count [S36] with visible marketplace velocity (5K+/mo on one sling) [S6]. | AU is a real but small, problem-aware pool — Meta can reach it, but don't expect search-led or marketplace-proven demand. Low score is about AU *awareness of the product*, not the pain. |

**Mass-desire verdict:** a genuine painkiller (urgency 4 / staying 4) in a **moderate-scope AU market (3)** where desire exists for the *problem* but not yet the *product name*. Channel the existing desire ("he can't do the stairs any more") — don't sell "a lift harness".

---
## §0B · Demand & Seasonality

### Search trend (Google Trends, 5 yrs, Playwright headless — worked, no block) [S1–S3; table: `trends/README.md`]
**AU** (comparison: dog lift harness · dog sling · dog back legs · senior dog · TPLO), avg / first-52 → last-52 / chg:
- dog lift harness: 0 / 0 → 0 / below threshold (259/261 zero weeks). Solo query: only Nov 2026 registers [S1b].
- dog sling: 5 / 2.3 → 12.6 / **+457%** (186/261 zero weeks — very low base); peaks Jun, Sep, Apr; trough Dec.
- dog back legs: 18 / 18.1 → 18.5 / **+2% flat**; peaks Oct, Feb, Sep; low Jul, May, Dec.
- senior dog: 53 / 42.4 → 73.5 / **+73%**; peaks Aug, Jun, Jul; trough Dec.
- TPLO: 16 / 7.8 → 25.1 / **+224%**; peaks May, Aug, Jul; trough Dec, Nov, Jan.
- AU 2nd comparison [S2]: dog ramp 44 (+28%; peaks Jan, Jul, Sep), dog arthritis 24 (+30%; **peaks Jun, Jul, May = AU winter**; low Feb, Sep, Nov), dog wheelchair 2, dog harness for back legs 0, help em up 0.
**US** [S3]: dog lift harness avg 1 (+272–289%, real but tiny; peaks Apr–Jun), dog sling +142% (peaks Apr–May), senior dog +106% (peaks Apr–Jun; 2026 spike weeks of 81–100 = possible news/viral event, treat with caution), TPLO +62%, dog arthritis +74% (peaks Apr–Jun), dog ramp +45%, help em up avg 3 (+71%) — **US is the only market where the product/brand term registers every week (0 zero-weeks for "help em up")**.
**GB** [S3]: dog lift harness 0 (258/261 zero), dog sling +96%, dog back legs +15%, senior dog +76%, TPLO +110%, dog arthritis +35% (peaks Apr, May, Aug), help em up ~0.
**CA** [S3]: dog lift harness 0, dog sling +66%, dog back legs +20%, senior dog +64%, TPLO +62%, dog arthritis +49% (peaks Apr, Jul, Mar).
**NZ** [S3]: everything near threshold (too small to chart) — NZ is not a search-measurable market.
Caveat: "senior dog" jumps in 2026 in every market at once (AU +73%, US +106%, GB +76%, CA +64%) — may be partly a Google data/attention shift, not pure need. Problem terms like "dog back legs" are the steadier read.
Exploding Topics (Winning Hunter) for "dog lift harness": "No topic found" [S8] — not needed as fallback (Trends worked).

### Marketplace demand
**Amazon AU** [S4,S5]: "1-48 of 165 results" (US-IP scrape) / "1-48 of 289 results" (AU-geolocated scrape, timezone Australia/Sydney). **0 "bought in past month" badges in both.** Top lift listings (AUD): Doggie Stylz full-body vest $116.75–127.03 (2.1K ratings), PetSafe CareLift $113.17 (1.2K), PetSafe Support Harness $119.22 (2.2K), COODEO carry sling $83–89 (616–1.5K), "Dog Lift Harness for Large Male Dogs, 2-in-1" (the 4-handle comp) **$110.45, 4.5★, 558 ratings**, "Dog Lift Harness for Extra Large Dogs" $101.95 (179). Rating counts are likely pooled with amazon.com listings (INFERENCE) — don't read them as AU sales.
**Amazon US** [S6]: "over 2,000 results". Badges on page 1: sling 5K+ (6.2K ratings), LOOBANI sling 1K+ (13.8K), small-dog sling 1K+/900+, Dotoner sling 600+ (1.6K), "Dog Lift Harness, Full Support, Medium Conventional (45-80lbs)" US$106.25 **600+** (268), rear sling US$74.99 600+, "Dog Lift Harness for Large Male Dogs, 2-in-1" US$101.96 **200+** (565, 4.6★), Coodeo 100+ (6.7K), OneTigris 100+/50+ (960). Sum of page-1 lift/sling badges ≈ **8.4K–10.3K+/month** lower bound (INFERENCE; ~75% is US$14–28 rear-only slings; full-body US$94–106 harnesses = 200+ and 600+).
**Amazon UK** [S7]: "over 2,000 results"; US-proxy scrape (USD prices; badges possibly suppressed) — top: 4-handle "Help Em Up Harness"-titled listing US$110.53 (558), Doggie Stylz (763), PetSafe CareLift (1.2K), Ruffwear Web Master (383). No badges seen (unreliable).
**Amazon CA** [S7b] (CA-geolocated, control): "over 20,000 results"; badges render: OneTigris C$67.99 50+ (998), large sling C$35.99 100+ (535), full-body C$84.95 50+ (179), slings 50+ ×2; 4-handle comp C$93.45 (561) no badge. Page-1 badge sum ≈ 300+/mo (INFERENCE).
**TikTok Shop** [S14,S15]: Winning Hunter `search_tiktok_products` country AU, "dog lift harness" → **0 results** (AU TikTok Shop not covered / no data — say so). US: "dog lift harness" → 1 product (small-dog carrier sling, US$16.84, 1 sale in 30 d, 25 lifetime); "lift harness" same 1; "dog sling back legs" 0. → **TikTok Shop is not a demand signal for this product in any market.**

### Ad demand (Meta) — Winning Hunter `search_facebook_ads` [S9–S13]; full logs `ads/wh_fb_log.md`, de-duped JSON `ads/wh_advertisers_by_country.json`
Method: countries=[X], last_seen 2026-10-29→2026-11-28 (active in last 30 d), sort relevance; paged with `scroll` until a page added no new relevant advertisers (max 5); de-duped by page_id in python; relevance = ad text/URL mentions lift harness / sling / mobility / back-hind-rear leg / TPLO / ACL / cruciate / IVDD / arthritis / wheelchair / knee brace / hip dysplasia / senior dog; listicle-arbitrage pages (muvost/kenust/etc.) and off-topic hits removed.
Queries (AU): "dog lift harness" (3 pages; WH total 1,120), "dog sling" (2; 4,570), "senior dog harness" (3; 97), "dog mobility" (2; 5,493), "dog back legs" (2; 39,074). NZ/GB/US: "dog lift harness" (2 pages each; totals 829 / 1,147 / 2,591). (WH "total" = loose token matches, not lift-harness ads.)

**AU — 44 relevant advertisers (30-day active), de-duped:**
- **A · Full-body lift harness (2):** **Canine Assist** (getcanineassist.com/products/full-body-lift-harness, shown US$119.99; AU+NZ+GB; first ad 2026-10-24, 16 ads in NZ results, page active ads 13; hook "Lift at the Chest and Hips, Not the Belly"; copy: "Until one day they give out on the stairs, or in the middle of a potty break. And you're the one bent over, trying to catch your dog.") · **Pawwie** (pawwie.store, pet-assisted-harness US$107.95; AU/CA/GB/NZ; since **2026-08-02**, 18 ads; listicle funnel "Is Your Dog Losing Mobility?" / "#1 Rated Dog Mobility Harness"; copy angle = nerve damage / rehab "The other twenty-three hours a day, your dog lies on the floor.").
- **B · Rear/hind-leg harness (27):** 26 throwaway pages (names like "Consequentlk.sn09", "Convergek/", "Cordialk.ah10") on 15 domains (megamaree.com ×10 pages, dailygote, preciousrare, liberyta, esaske, nookvely, …) all selling "Non-Slip Hind Leg Support Harness for Injured Elderly Dogs" (US$12.99–78.99), started **10–28 Nov 2026**, multi-country incl. AU; + Inexcepted One (rear-leg support harness, 11 Nov). = a dropship network blitz-testing this exact problem RIGHT NOW. Copy: "🪜 Easy steps up the stairs – sturdy hand straps help senior dogs ascend safely".
- **C · Adjacent (4):** Rabbitgoo Lift Assist escape-proof harness w/ handle (AU/CA/US, from 18 Nov 2026, page +17 ads in 1 wk); ZoRixey dual-leg knee-brace harness (since 16 Sep 2026, 18 ads, page 72 active); Hunters Doggy Shop sling carrier (since 12 Aug 2026, 22+ ads, page 104 active — carrying small/tired dogs, not mobility); Callbacke hind-leg brace sleeve.
- **D · Supplements / content (11):** Dog Years joint chews (AU/NZ, **since 2024-09-10 — longest-running in the set**), Zesty Paws AU hip & joint, PupDose (2 pages), happytail-blog advertorial "the reason joint supplements fail most senior dogs", iHeartDogs, Dogs4motion course, etc. → proves senior-mobility is an actively-bought problem in AU via supplements.
- **Stopped:** PawLift (paw-lift.com full-body, US$69.99–79.99) — 18 ads AU/NZ/GB/CA/US, started 18 Jan–6 Mar 2026, all last seen **18 May 2026**, page now 0 active. Hooks "Safely Support Your Dog After TPLO Surgery" / "Make Every Day Easier For Your Aging or Injured Dog". [S9]
**NZ (1 kw):** 4 — Canine Assist, Hollo Goods (full-body US$79.99, NZ, 9–14 Nov), Pawwie, ZoRixey.
**GB (1 kw):** 7 — Canine Assist, Gentlekin Pets, Sable Haus (full-body), Liberyta + Jenfedoa (hind-leg), ZoRixey, Aneedpicks.
**US (1 kw):** 4 — NuggalOfficial (full-body US$69.90, since 21 Sep 2026), Gentlekin Pets (20 ads, since 28 Oct), Best Ecom Finds/faveta, Rabbitgoo. **Help'Em Up did NOT appear** in WH keyword results for "dog lift harness" in any country → WH keyword search under-captures brands whose copy avoids the phrase; P1B owns the Help'Em Up page-level count (~210 US per Nikita).
**Longest-running in AU (lift/mobility product, not supplement):** Pawwie ~4 months (since 2026-08-02); Hunters sling ~3.5 months; ZoRixey ~2.5 months; Canine Assist ~5 weeks. Nobody has run a lift harness in AU for >4 months (PawLift ran 4 months and stopped).
**Meta Ad Library (direct):** headless Playwright render of facebook.com/ads/library (AU/NZ/GB/US, "dog lift harness" exact phrase) → only the shell + "Log in" loads, no results (logged as blocked — did not attempt to log in) [S16]. `mcp__facebook__ads_library_search`: page-scoped AU (Canine Assist + Pawwie) → 0 (connector only returns commercial ads for EU/UK); GB keyword "dog lift harness" → "estimated_total_count":1457 but results were unrelated drama/fiction ads (word-matched) → count unusable [S17]. 🔁 Winning Hunter is the Ad-Library substitute.

### Seasonality + launch timing
- **AU peaks:** dog arthritis Jun/Jul/May; TPLO May/Aug/Jul; senior dog Aug/Jun/Jul; dog sling Jun/Sep/Apr. **AU trough = December** for TPLO, senior dog, dog sling, dog back legs (and dog arthritis is low Nov) [S1,S2]. → AU winter (May–Aug) is the demand window; supports the "cold-weather stiffness" hypothesis for AU.
- **Counter-evidence (honest):** in the US/GB/CA, dog-arthritis and lift-harness searches peak in **spring (Apr–Jun)**, not winter [S3] → the driver is likely "activity season + vet visits/surgery scheduling" as much as cold. AU's May–Jul peak fits either explanation. Don't build creative on "winter makes it worse" until V1/S1 find owner/vet quotes saying so.
- **Christmas:** every AU series dips in December → holiday-gift demand does not exist for this product (INFERENCE from trend). Christmas car-trips/travel with dogs: no evidence of a December uplift in "dog ramp"/"dog sling" in AU (ramp peaks Jan, Jul, Sep; sling trough Dec) [S2].
- **Shipping:** today is 28 Nov 2026; CJ listing ships from China (handoff). No reliable China→AU pre-Christmas delivery date was found (Australia Post's published dates are for sending FROM Australia [S18]) → INFERENCE: a store launched now cannot promise pre-Christmas delivery; and supplier not locked yet.
- **Q4 CPMs:** no sourced AU CPM benchmark found this run → INFERENCE only: Black Friday–Christmas auctions are the most expensive of the year; January–February typically cheaper. Mark unverified.
- **Competitive clock:** a 26-page dropship swarm started testing the hind-leg harness in AU in the last 3 weeks [S11] and Canine Assist entered AU/NZ on 24 Oct [S10] → the AU window is open but closing; waiting until winter risks a crowded feed.

**VERDICT (§0B):** **Growing** (problem & post-surgery searches up in all 4 markets; product term only measurable in the US) · **AU peak months May–Aug, trough December** · **Launch-timing call: build store + creative in December (no spend), soft-launch test late January–February (post-holiday CPMs, before competitors scale, stock landed), scale March→August into the AU winter peak. Do NOT spend into December.** Lead AU creative with problem-language (stairs / car / back legs / after TPLO), not "lift harness" — AU doesn't search the product name.

---
## Sources (P1C)
- [S1] Google Trends AU 5-y, q=dog lift harness,dog sling,dog back legs,senior dog,TPLO — https://trends.google.com/trends/explore?date=today%205-y&geo=AU&q=dog%20lift%20harness,dog%20sling,dog%20back%20legs,senior%20dog,TPLO&hl=en-US · Google Trends · fetched 2026-11-28 · DATA (raw: trends/AU5.json). [S1b] solo: …geo=AU&q=dog%20lift%20harness (trends/AUsolo.json); AU dog sling solo (trends/AUsling.json).
- [S2] Google Trends AU 5-y, q=dog wheelchair,dog arthritis,dog ramp,dog harness for back legs,help em up — https://trends.google.com/trends/explore?date=today%205-y&geo=AU&q=dog%20wheelchair,dog%20arthritis,dog%20ramp,dog%20harness%20for%20back%20legs,help%20em%20up&hl=en-US · 2026-11-28 · DATA (trends/AUb.json)
- [S3] Google Trends US/GB/CA/NZ 5-y (same 5-term set) + US/GB/CA q=dog lift harness,dog wheelchair,dog arthritis,dog ramp,help em up — URLs inside trends/{US5,GB5,CA5,NZ5,USb,GBb,CAb}.json · 2026-11-28 · DATA
- [S4] https://www.amazon.com.au/s?k=dog+lift+harness · Amazon AU · scraped 2026-11-28 (Firecrawl, cachedAt 22:34Z) · DATA (amazon/amazon_AU.txt)
- [S5] https://www.amazon.com.au/s?k=dog+lift+harness&ref=au1 · Amazon AU, AU-geolocated, maxAge 0 · 2026-11-28 · DATA
- [S6] https://www.amazon.com/s?k=dog+lift+harness · Amazon US · 2026-11-28 · DATA (amazon/amazon_US.txt)
- [S7] https://www.amazon.co.uk/s?k=dog+lift+harness · Amazon UK (US proxy) · 2026-11-28 · DATA · [S7b] https://www.amazon.ca/s?k=dog+lift+harness · Amazon CA, CA-geolocated · 2026-11-28 · DATA
- [S8] Winning Hunter search_exploding_topics "dog lift harness" → "No topic found." · 2026-11-28 · DATA (not country-filtered)
- [S9] Winning Hunter search_facebook_ads keyword "dog lift harness", countries AU, no date filter · PawLift page 927437920456000 (paw-lift.com) · 2026-11-28 · DATA
- [S10] WH search_facebook_ads "dog lift harness" AU + NZ + GB, last-seen 2026-10-29→11-28 · Canine Assist page 1394755763716013 (getcanineassist.com) · 2026-11-28 · DATA
- [S11] WH search_facebook_ads "senior dog harness" AU 30-d (3 pages, total 97) · hind-leg harness swarm (megamaree.com etc.) · 2026-11-28 · DATA
- [S12] WH search_facebook_ads "dog mobility" AU 30-d (2 pages) · Pawwie page 1196040743598172 (pawwie.store), Dog Years page 102442355687100 · 2026-11-28 · DATA
- [S13] WH search_facebook_ads "dog sling" + "dog back legs" AU 30-d (2 pages each) · Hunters Doggy, ZoRixey, Callbacke · 2026-11-28 · DATA
- [S14] WH search_tiktok_products "dog lift harness" country AU → 0 results · 2026-11-28 · DATA
- [S15] WH search_tiktok_products US "dog lift harness" / "lift harness" / "dog sling back legs" · product 1732485966838534575 · 2026-11-28 · DATA
- [S16] https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=AU&is_targeted_country=false&media_type=all&q=%22dog%20lift%20harness%22&search_type=keyword_exact_phrase (+NZ/GB/US) · Meta Ad Library, headless Playwright · 2026-11-28 · BLOCKED (login shell, no results rendered)
- [S17] mcp__facebook__ads_library_search (page_ids Canine Assist+Pawwie, AU → 0; GB keyword → 1457 unrelated) · 2026-11-28 · DATA (unusable)
- [S18] https://auspost.com.au/personal/sending/christmas-sending-dates · Australia Post · 2026 · SNIPPET
- [S20] https://animalmedicinesaustralia.org.au/news-and-media/australias-most-comprehensive-pet-survey-shows-nearly-three-quarters-of-australian-homes-now-have-a-pet/ · AMA media release · 18 Sep 2025 · VERBATIM (search excerpt of page)
- [S21] https://animalmedicinesaustralia.org.au/wp-content/uploads/2025/09/SNR-2403006-Pet-Ownership-Study-2025-Designed_F3.pdf · AMA "Pets in Australia" 2025 report (72 pp) · Sep 2025 · VERBATIM (Firecrawl PDF query, page refs given)
- [S22] https://www.abs.gov.au/statistics/people/housing/housing-census/latest-release · ABS Housing: Census 2021 · SNIPPET
- [S23] https://www.ahuri.edu.au/analysis/brief/what-kinds-homes-are-we-building · AHURI · SNIPPET
- [S24] https://link.springer.com/article/10.1186/s12917-017-1138-9 · Sánchez-Vizcaíno et al., BMC Vet Res 2017 · VERBATIM (page query)
- [S25] https://www.nature.com/articles/s41598-023-50458-w · McMillan et al., Sci Rep 2024 · SNIPPET (search excerpt of results text)
- [S26] https://www.dogstrust.org.uk/downloads/life-expectancy-breeds-table-2024.pdf · Dogs Trust 2024 breed table · SNIPPET
- [S27] https://www.washingtonpost.com/world/interactive/2024/quiz-which-dog-breeds-live-longest-why/ · Washington Post 2024 (citing McMillan) · SNIPPET (GSD 11.5)
- [S28] https://www.nature.com/articles/s41598-018-23940-z · Anderson et al., Sci Rep 2018 (VetCompass OA) · VERBATIM-level search excerpt of abstract/results
- [S29] https://pmc.ncbi.nlm.nih.gov/articles/PMC7198754/ · Systematic review of canine OA risk factors · SNIPPET
- [S30] https://www.facebook.com/AAHAHealthyPet/posts/canine-osteoarthritis-may-be-more-common-and-more-easily-missed-than-many-pet-ow/1543984733759319/ · AAHA HealthyPet FB · SNIPPET (weak)
- [S31] https://pubmed.ncbi.nlm.nih.gov/16313037/ + https://www.researchgate.net/publication/7456063 · Wilke et al. JAVMA 2005 · SNIPPET
- [S32] https://www.mvma.ca/wp-content/uploads/2020/02/Management-of-Cranial-Cruciate-Disease-Medical-Surgical.pdf · MVMA · SNIPPET
- [S33] https://www.slatonvet.com/dog-acl-surgery-cost-tplo-guide/ · vet clinic blog · SNIPPET
- [S34] https://pubmed.ncbi.nlm.nih.gov/36708945/ · Pegram et al., Vet J 2023 · VERBATIM (abstract query)
- [S35] https://www.vin.com/doc/?id=4516249&meta=generic · VIN (Coates) DM review · SNIPPET
- [S36] https://www.avma.org/news/pet-population-continues-increase-while-pet-spending-declines · AVMA · SNIPPET
- [S37] https://www.avma.org/resources-tools/reports-statistics/us-pet-ownership-statistics · AVMA · SNIPPET
- [S38] https://www.ukpetfood.org/industry-hub/data-statistics-/uk-pet-population-.html · UK Pet Food 2026 · SNIPPET
- [S39] https://cahi-icsa.ca/canadian-pet-population-survey-highlights-the-importance-of-access-to-veterinary-care · CAHI, 11 Mar 2025 · SNIPPET
