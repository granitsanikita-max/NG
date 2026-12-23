# Round 3 — Lane F: winners in non-English markets not yet in UK/AU/US (23 Dec 2026)

## Verdict
**Nothing in this lane passes all 7 round-3 rules.** The non-English top charts are the same products as the
English ones (IPL, hair stylers, pillows, insoles, shower filters, nasal strips, skin-tag removers, supplements).
One product type is a genuine non-staple with strong foreign proof and almost no English ads — the physical
phone app blocker — but it fails rule 6 (the product is really an app; AliExpress has no equivalent).

## What was run (WinningHunter ≈ 46 charged calls of the 110 budget)
- `search_facebook_ads`, one country each for DE, FR, NL, IT, ES, SE, NO, DK, PL, FI. Filters that worked:
  `page_type: products`, `sort_by: reach` (`reach_timeframe: 30`), `min_days_running: 45`,
  `last_seen 2026-12-09..2026-12-23`, `ad_created 2026-02-01..2026-11-08`, `max_active_ads: 400`, `min_price: 50`,
  `max_products_on_store: 25`, `exclude_countries: US,GB,AU,CA,NZ,IE`, local `language`,
  `niches: HT,BY,SK,PB,GG,HE,HH,MG,SH,FK,HI`. Page 1 for all ten, page 2 for DE, FR, NL, IT, ES, SE, DK, PL.
  Extra pulls: DE and FR with `niches: HT,PB`; all 13 non-English EU countries with `niches: PB`; all 13 with
  ads created 2026-08-20..2026-11-08; DE keyword pulls (`schwitzen`, `heizkosten`); NL/BE/DE/AT `schermtijd`.
- Filter problems: `sort_by: longestrunning` returned 2023 brand ads (page 1 DE was kalimbas, T-shirts, jewellery),
  so I switched to reach. `sort_by: adspend` silently dropped the country and day filters (returned US ads) — unusable.
  The tool has no JP or KR ad country. A page is 20 ads, so depth per market is 20–40 ads, not hundreds.
- Rows read: 580 ad rows = 305 distinct advertiser+landing pairs from 270 advertisers
  (`hunt/rF/all.json`, printed lists in `hunt/rF/out1.txt` … `out7.txt`).
- `search_shopify_stores`: the brief's visitor-country + `aov_min` + rising-visits combination returned 0–1 stores
  (three attempts on DE). What worked: merchant `country`, `product_count_max: 10–12`, `min_revenue: 50–80k`,
  `max_revenue: 2.5M`, sorted by 30-day revenue estimate, 50 rows. Done for DE, SE, NL, JP, KR
  (`hunt/rF/st_*.txt`). FR, IT, ES, DK, NO, PL stores not run (rate limit of 2 calls in flight, then low yield).
- English ad counts: `searchkeyword: adtext`, one country, `last_seen 2026-11-22..2026-12-22`.
- AliExpress: `aliexpress-com products/search`, sort `orders`, ship-to GB and AU.

## Closest misses (with evidence)

### 1. Physical phone app blocker (NFC puck/card you tap to lock social apps) — fails rule 6
- Foreign proof (all estimates are WinningHunter's):
  - tapoutclub.com (NL): "Tap Out Point – iOS & Android" €49.95; 30-day revenue estimate 650k–1.1M; 151,950 visits/mo;
    271–404 active ads on page; ad started 2026-09-15 still live 2026-12 (99 days); visitors NL 79%.
  - thezenbox.de (DE): "The Zenbox" €49.99, one product; estimate 330k–610k; 56,109 visits (+154% 3-mo); 15 ads; DE 99%.
  - unpluq.com (NL): Unpluq Tag €26.50 + subscription €28–44, Family €79.95–99.95; estimate 300k–500k; 53,009 visits.
  - enterphase.app (NL, "Phasefocus"): Phase €54; 7 of the 11 US "app blocker" ads are theirs, still in Dutch copy.
- English ad counts for adtext "app blocker" (30d): GB 6 · AU 2 · US 11. US advertisers: Phasefocus 7, Loftie 2
  (Loftie Card US$59.99), Outliers 2. Angle word "doomscrolling" GB = 264, but those are puzzles, crafts, tea, hoodies.
- Why it fails: AliExpress search "app blocker nfc focus phone screen time" = zero results in GB and AU. The hardware is
  a 50p NFC tag; the product is the iOS/Android app. A dropshipper cannot source the app.
  Price is also US$50–60 single, so US$60 left per order needs a 2-pack.
- Not checked: Brick's (US) ad volume — a landing-URL search for "getbrick" returned 0, so its domain is not that;
  whether a free third-party app could be paired with a blank NFC tag.
- Hardware-only alternative: timed phone lock box. AliExpress GB £6.30–£23.49, AU A$12.09–A$37.99, top listing
  2,000 sold. Fails rule 6 on money (sells ~US$30–50) and is a known item.

### 2. Coverless washable duvet ("duvet + cover in one") — fails "not in UK", bulky, incumbent
- The biggest cross-market winner in the pulls: MagicSplashy "EasySleep" (DE/AT) €129.99, 193 ads on page, top ad est.
  EU spend 18,274 / 1.66M views in 30d, running since 2026-03-21; Lunex "EasySleep" (FR/BE) €109.99, 346 ads,
  est. 11,402; Reeest "DormiPuro" (IT) €79.90, 373 ads, est. 9,665.
- English counts for "coverless duvet" (30d): GB 283 (Pleene "EasyRest" 12 of first 20, Night Lark 6) · US 57
  (Pleene 20 of first 20) · AU not counted. It has already crossed to the UK and Night Lark owns the term there.
- Bulky bedding; lane rule says throw out.

### 3. Mattress firming support (IQ Living "Madrasstöd", SE/NO) — bulky, supply not verified
- 899–1,799 SEK; 157 ads on page; ad running since 2026-05-10; top ad est. EU spend 6,227 / 566k views (30d).
- Real problem (bed too soft → back pain). It is a board/panel laid under the mattress: bulky, no AliExpress
  equivalent checked. English count not run.

### 4. Things that confirm earlier picks but are excluded
- Silent vibrating alarm wristband: three Nordic sellers at once — WakePulse (SE, 349 SEK, since 2026-05-28),
  ZZEN (DK, 249 DKK), Pulsor (SE/NO, ADHD mornings angle, 118 ads). "Vibrating alarm watch" is on the tried list.
- Aligner/night-guard ultrasonic cleaner: Cleon (IT, €69.95–79.95, 53 ads), Orabliss (NO, 1,299 NOK).
  "Dental appliance / retainer cleaner" is on the tried list.

## Rejected (seen-it list, or fails a rule)
- BagIt sneaker wash bag (FR, €59.95, 107 ads, est. 17,579) — not a real problem; £5 item.
- Vaerm / Kokoro electric hot-water bottle (DE) — heat product.
- Nubio child nasal saline nebuliser (FR, €59, 17 ads) — under US$60 left; portable nebulisers are a common item.
- Noleva couples' positioning pillow (DE, €129) — bulky, adult category, pillow.
- Fjordliving SmartRack wall drying rack (SE 1,349 SEK / DK 999 DKK, est. 11,875) — bulky.
- Badhink foldable adult bathtub (badhink.se, est. 500–850k, 71,654 visits) — bulky, nice-to-have.
- Holdster (NO) — nano tape. RenaRumpor bidet sprayer (SE, 469 SEK) — cheap. EzFix wall touch-up roller (SE) — cheap.
- LifeSaveAir anti-choking suction device (DE, €79, est. 180–300k) — LifeVac owns it; fear purchase, not a daily problem.
- SalinoVatis mini salt tower (DE, €139.90, est. 180–330k) — proprietary, no supplier.
- Nuuca wearable sleeping bag (JP, ¥19,980–29,980, visits +3,005%) — bulky comfort product.
- Solvene / Melora / Lorana colour-adapting foundation (PL, SE, NO) — old TikTok staple, cosmetic.
- Solippy IPL (5 markets), Flincut head shaver, Skini / SilkySkin intimate shaver, Nala hair tools, Whipl airstyler,
  Cloudpillo / Fitkissen / Somnia / Vivita pillows, Orthomax / Rehabia / InnStepp insoles, Klense / Duschkompaniet /
  Showerlabs shower filters, Inflow / Nuku nasal strips, Santéprocare skin-tag remover, Azouna neck device,
  noom.pl EMS foot pad, Ellecera microcurrent, Aviyanni cupping, Tanah / RAAE tallow, Dentura flosser, Repello,
  Nordslip chainsaw sharpener, Krotos knife sharpener — all on the seen-it list.
- Kijimea, Sonvital, Mavosten, Restaxil, FEZI, SoulNectar, Kosbiotic — swallowed.

## Not checked
- JP and KR Meta ads (tool has no JP/KR ad country); only 50 Shopify stores each.
- Shopify store pulls for FR, IT, ES, DK, NO, PL.
- Pages 3+ of every market (each market was read 20–40 ads deep).
- AU count for coverless duvet; English counts for mattress support.
- "Winning products" list check for the app blocker: one web search returned nothing relevant; not confirmed either way.
