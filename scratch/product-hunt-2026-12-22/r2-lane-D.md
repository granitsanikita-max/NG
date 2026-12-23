# Round 2 — Lane D: high-ticket winners from small/mid advertisers (23 Dec 2026)  [WORKING NOTES — interim]

## Method actually used
- WinningHunter `search_facebook_ads`, filters on every sweep: page_type products, min_days_running 60, last_seen 2026-12-09..2026-12-23,
  max_active_ads 300, min_price 80, max_price 250, language en. No "upgrade" message was returned; filters were accepted.
- Niche codes recorded (include_filter_reference): BY Beauty, SK Skin Care, HT Health, SP Supplements, FT Fitness & Gym, YG Yoga,
  HH Hair Care/Tools, MG Mens Grooming, PB Problem-Solving Everyday Life, HE Household, HI Home Improvement, PS Pets, DC Dog, CT Cat, OR Organic.
- Sweep totals (ads matching, eq): GB BY 817 · GB SK 382 · GB HT 1065 · GB PB 31 · GB HH+MG 300 · GB FT+YG 441 · AU BY 1725 · AU SK 1007 ·
  AU HT 2714 · AU PB 115 · AU HH+MG 748 · US SK 1630 · US HT 3623 · US PB 148.
- Caveats: page size is 20; plan allows 2 calls in flight (shared with other lanes) so only 1-3 pages per sweep were pulled.
  The price filter is loose (rows with price 17, 39, 44.99 or "False" came back) -> price re-checked per candidate.
  Niche tags are noisy (wigs, corsets, golf balls inside Beauty/Health). `sort_by longestrunning` is not strictly ordered.
  Adding page_created_from 2025-03-01 (young pages) surfaced far more single-product stores, so most later sweeps used it.
  Then keyword probes ("device", "skin", "migraine", "grounding", "ingrown", "period cramps") with the same small-advertiser filters,
  countries GB,AU,US combined.
- Days running = lastSeen - started, computed in Python.

## Raw sightings (advertiser | days | page active ads | price | landing)
HAND MASSAGER (arthritis / carpal tunnel / trigger finger / neuropathy)
- Solvora | 435 d (also 397, 261) | 12 | US$85 (one row 39) | solvoraus.com/products/solvorav1 | US,CA,NZ,AU,GB | UK est spend on one ad 1,688
- Neurivo | 265 d (also 100, 98, 86) | 37 | US$89.99-99.98 | neurivolab.com/products/neurivo-hand-massager
- Try Smitten | 278 d | 27 | US$119.99 | trysmitten.com/products/smitten-smart-heated-hand-massager | US
GROUNDING SHEET / MAT  (probe "grounding": 409 ads 60d+, <=300 page ads, >=80, GB+AU+US)
- GroundLuxe | 501 d | 178 | US$129.95 | groundluxe.com/products/groundluxe-organic-fitted-grounding-sheet | US,CA
- GroundingWell (many advertorial pages: Amber Hayes, The Honest Mama, Cynthia Roberts...) | 97-104 d | 2-36 | US$99-99.90 | groundingwell.com/products/groundingwell-bedsheet
- Premium Grounding | 109 d | 108 | 246 | premiumgrounding.com/products/grounding-earthing-sheet | NZ,CA,AU,US
- Selfawear | 215 d | 48 | A$177 | selfawear.com.au/products/earthpad-grounding-mat | AU,NZ
- About Earthing (shoes) | 272 d | 171 | US$159.90 | earthingharmony.com
WOMEN'S INTIMATE ELECTRIC TRIMMER / SHAVER
- Boosh | started 2025-06-20, 548 d (others 515, 304, 292, 273) | 158 | NZ$134.99 shaver, 169.99 starter kit | boosh.co.nz / boosh.store | NZ,AU | ad rank 1
- Strawberry Skin | 63 d | 213 | A$89.90 | strawberryskin.com.au/products/berry-smooth-shaver
- (same problem, other product: Koochi CA wash+oil bundles CAD153-169, 78 ads; Camelie Eco "smooth-af-bikini-line" 199, AU/NZ, 76 d; IPL: Iluumi A$179.95-249.95 232 ads, Hello Silky US$239.90)
RF (radio-frequency) SKIN TIGHTENING DEVICE
- StreamShop Australia | 248 d | 105 | A$219.99 | streamshopau.com/products/radio-frequency-device | AU
MIGRAINE RELIEF HEAD DEVICE (probe "migraine": only 14 ads)
- GetCalmare | 79 d | 64 | US$149 | getcalmare.com graphene heating head massager air pressure eye hot compress | US
- Vivee (page "Quiet Head Stories") | 197 d | 6 | 250 | viveehealth.com/products/vivee-migraine-relief-mask | US
PERIOD HEAT + MASSAGE WRAP (probe "period cramps": 5 ads)
- OurBlooom | started 2026-05-21, 213 d | 82 | A$89.95 | ourblooom.com/products/blooom-luna-wearable-heat-massage-wrap | US,CA,AU
SAUNA BLANKET
- MiHIGH | 291 d | 57 | GBP140 | uk.mihigh.com/products/infrared-sauna-blanket | UK est spend 9,257
- Welzo | 167 d | 139 | GBP169.99 | welzo.com/products/sauna-blanket
IONIC FOOT BATH
- Evero | 355-368 d | 14 | US$99 | tryevero.com/products/ionic-foot-bath
OTHER sightings: Cliadore keratin kit A$129.95 420 d 16 ads AU · Banish acne-scar kit US$117-130 275-326 d 70 ads · Lokolash lash serum NZ$85 412 d ·
Bored Brows lash serum NZ$99.99 228 d · Azome "Style Me Big" styling tool US$169.70 169 d 111 ads · ArctixFlow heatglide brush NZ$155 234 d 76 ads ·
Capriccio "Firmly" red light US$99 301-330 d 5 ads · A Better castor oil bundle A$95 805 d · Lumoral oral light kit GBP249 301 d 42 ads ·
Pishuw DreamCradle baby reflux A$107 390 d 211 ads (UK est spend 8.9-10.4k) · Tubo bath filter (excluded) · OptilifeCompany bunion fix US$69 488 d (excluded type) ·
Shiatsu Relief massager US$89 484 d 2 ads · Arden Optics blue-light glasses 441 d · Tottlebee pregnancy mattress US$99 103 d 56 ads ·
MYTREX medi-neck 238 179 d · Nura Teethcare longevity set GBP115 245 d 58 ads · mynumy vibrators US$90 147-250 d · Dermalea LED mask US$169.95 172 d 358 ads ·
Spinely ComfortPro seat A$89.90 59 d · Nomisk "maia" US$129 401 d 103 ads (type not checked).

---
# FINAL SECTION (23 Dec 2026) — step 5 checks and verdicts

WinningHunter calls used: about 72 of 120. No "upgrade" message seen. FX used for money-left sums is MY ASSUMPTION, not from a tool: £1 = US$1.27, A$1 = US$0.65, NZ$1 = US$0.58. "Money left" = sell price minus AliExpress single-unit landed price, before ads, payment fees, VAT/GST, returns.

## 30-day Meta ad counts (search_facebook_ads, searchkeyword adtext, one country, last seen 2026-11-22..2026-12-22, `total`, all "eq")
- bikini trimmer: GB 51 · AU 66 · US 62 (top: Tanvera Shop 13-14 ads GB/US; The Wellness Shop India 9 AU)
- hand massager: GB 243 · AU 316 · US 401
- head massager: GB 42 · AU 109 · US 106 (renpho is the top advertiser in AU and US)
- migraine cap (other lane): GB 122 · AU 18
- period cramps: GB 263 · AU 275 · US 685
- radio frequency: GB 262 · AU 585 · US 854 (FREYARA Cosmetics top in AU/US; keyword also catches clinics)
- grounding sheet: GB 515 · AU 1276 · US 750
- sauna blanket: GB 309 · AU 206 · US 977
- hot brush: GB 133 · AU 138 (TYMO Beauty 13-16 ads in each; ghd in GB)
- related, other lanes: ingrown hair GB 109/AU 149/US 214; ipl hair removal GB 261/US 487; eye massager GB 1110/AU 1035; heating pad GB 2212/AU 3149; led face mask GB 569/AU 889/US 2028; microcurrent GB 3231; cavitation GB 311/AU 968/US 512

## Store prices (Shopify product JSON via curl, 23 Dec 2026)
- boosh.store "Electric trimmer for women" 134.99 (store currency NZD); boosh.co.nz same handle returned 111.60 (currency not confirmed); starter kit 140.53 on .co.nz (compare 169.48); blades 34.99, 8-pack 140.00
- strawberryskin.com.au Berry Smooth Shaver 89.90 (compare 179.80), created 2026-07-16
- neurivolab.com hand massager 89.99 (compare 300); trysmitten.com 79.99 (ad row showed 119.99); solvoraus.com 39.00 (compare 85) -> price erosion
- getcalmare.com Calmare One Head Massager 149.00 (compare 349); body_html carries AliExpress page markers ("a2g0o.detail") = copied from an AliExpress listing
- viveehealth.com migraine relief mask 250.00
- streamshopau.com RF device 219.99 AUD (compare 285.99)
- ourblooom.com heat & massage pad 109.00 (compare 199); nomisk.com "Maia for periods" 99.00 (compare 199), created 2022
- uk.mihigh.com sauna blanket 126.00, 6.5 kg; welzo.com 129.99, 5 kg
- groundingwell.com bedsheet 99.90 / 2 for 159.90 / 3 for 199.90; tryevero.com ionic foot bath 99.00
- cliadore keratin kit 169.00; getcamelie "Smooth AF Bikini Line" 199.00; azomebeauty Style Me Big 149.70; aruvia.store Ionic Hot Brush 166.00
- groundluxe.com JSON fetch failed (not confirmed)

## get_store_details (WinningHunter ESTIMATES)
- boosh.store: est. 30d revenue 22k-39k; monthly history Sep 2026 90k-150k, Oct 7k-13k, Nov 22k-39k; visits Nov 5,554 (Sep 20,690); AOV 95.99; ships AU, NZ only; 10 products; Trustpilot 4.5 (32). boosh.co.nz not found.
- neurivolab.com: est. 30d revenue 68k-112k (Oct 72k-126k); visits 11,626 (100% US); AOV 102.35; owner country RO; Trustpilot 2.5 (38 reviews; complaints: weak massage, poor fit for large hands, refunds, slow delivery).
- streamshopau.com: est. 30d revenue 120k-190k WHOLE STORE (59 products); top sellers are LED light machine / LED masks / red light panel — RF device NOT in top 8; visits 24,775 (Sep 74,082); AOV 248.
- nomisk.com: est. 30d revenue 32k-56k; "Maia for periods" is bestseller #1; visits fell from 52,662 (Mar 2026) to 7,134 (Nov); Trustpilot 3.5 (1,594 reviews; complaints: shipping delays, weak heat/massage, short lifespan).
- Not run: Solvora, Smitten, Strawberry Skin, GetCalmare, OurBlooom, Vivee.

## AliExpress single unit (Alexandria aliexpress-com products/search, sort orders, regular price, 23 Dec 2026)
- heated hand massager air compression: GB £17.64 (5,000 sold, 4.9, id 1005013097445461), £18.88 glove-style (4,000 sold, 4.9, id 1005009738062791), £41.39 (5,000 sold, id 1005013410679681), all free shipping. AU A$34.79 (id 1005009738062791), A$70.19 (id 1005013410679681), free shipping.
- women electric bikini trimmer: GB £13.30 dual-head 2-in-1 (8,000 sold, 4.9, id 1005007987811253), £8.48 (7,000 sold, id 1005010759511550); AU A$25.39 same dual-head (free shipping over A$15).
- head massager air pressure heat eye: AU A$59.32 "Graphene Heating Head Massager - Air Pressure & Eye Hot Compress" (144 sold, 4.3, id 1005010685746226), A$54.39 (120 sold, 4.5, id 1005009971160394), free shipping. GB: top 14 rows were eye massagers only (£23-26); head unit not seen = GB not confirmed.
- menstrual heating pad massage belt cordless: GB £8.30 (4,000 sold, 4.7, id 1005010429046490), £12.55 5000mAh free shipping (1,000 sold, 4.8, id 1005010351965731); AU A$23.39 same 5000mAh unit, A$21.39 (748 sold, id 1005013111094109).
- home RF device: GB £51.93 ANLAN multi-polar RF (1,000 sold, 4.8, id 1005009203365036), £15.29 dot-matrix RF (3,000 sold, 4.9, id 1005007345299484), £28 mini HIFU/RF/EMS (2,000 sold). AU: no clean match in top 9 (A$101.19 tripolar, 53 sold). StreamShop's exact 7-pole unit NOT matched.
- grounding sheet: GB £13.99-28.57 flat, £58.41 fitted; AU A$22-32 flat, A$94.34 fitted.
- infrared sauna blanket: GB £114.39-154.39 (11-36 sold); AU A$150.39 -> no margin at £126-130 retail.

## Verdicts
KEEP (5, ranked):
1. Women's intimate/body electric trimmer — lowest ad count of anything checked (51/66/62), 548-day rank-1 ad from Boosh (158 page ads), second seller Strawberry Skin 63d. Money left ~US$61 at Boosh price (NZ$134.99), ~US$42 at A$89.90. Doubt: Philips/Braun sell trimmers at mass retail far cheaper; Boosh revenue swings 7k-150k/month; identical supplier unit not matched.
2. Period heat + massage wrap — two unrelated sellers (Nomisk 401d, OurBlooom ~213d). Landed ~US$15-16; money left ~US$83 at US$99, ~US$56 at A$109. Doubt: same item is £8-13 on AliExpress and cheap on marketplaces; Nomisk traffic down ~85% since March.
3. Migraine / head massager (air pressure + heat + eye compress) — GetCalmare 79d at US$149, Vivee mask 197d at US$250. Money left ~US$110 (AU landed A$59). Counts 42/109/106. Doubt: proof thin (one 79-day seller of this exact unit, no revenue estimate run); supplier rating 4.3 with 144 sold; migraine claims.
4. Heated hand massager — strongest proof (3 unrelated sellers, 435/265/278 days; Neurivo est. 68k-112k/30d) and US$66 left, BUT same buyer as the hand glove the client already tried and rejected; older arthritis audience; Solvora now $39 and Smitten down to $79.99; Neurivo Trustpilot 2.5.
5. Home RF skin tightening device — single advertiser (StreamShop 248d, A$219.99), RF is not their top seller; money left ~US$77 if the ANLAN unit is comparable (not matched). Counts 262/585/854. Doubt: burn/safety, returns, anti-ageing device space next door is crowded (microcurrent GB 3,231).

NOT DONE: US HH+MG sweep, AU FT+YG sweep, find_winning_products US, find_winning upscaling GB and US; most sweeps 1-3 pages not 3-5; keyword counts are literal ad-text matches so they under-count ads that describe the product differently.
