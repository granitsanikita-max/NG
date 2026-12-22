# Lane 5 — Meta saturation map: ageing-parent aids · old/big/sick pets · daily-living aids

Run date 2026-12-22. All ad counts: WinningHunter `search_facebook_ads`, `searchkeyword: adtext`, one `country`, last seen 2026-11-22 → 2026-12-22, `total` field. Counts CSV: `/tmp/claude-0/-home-user-NG/7e294311-f113-54e1-bb5f-02ca3c896260/scratchpad/hunt/lane-5-counts.csv`. Slim page-1 ad data per pull: `hunt/l5/ads/*.json`. Raw running notes: `hunt/l5/interim.txt`.

## Method notes and caveats (read before trusting a number)
- 77 keywords counted in GB and AU (68 seeds + variants: bed handle, leg elevation pillow, toenail clipper, paw balm, toe grips, dog sling, dog halo, raised toilet seat, grab bar, garden kneeler, hip dysplasia [GB only], pressure sores, gel seat cushion, red light therapy for dogs). US counted only for the deep-dive keywords.
- Most counts were taken "count-only": same query with an exhausted scroll cursor (`scroll: sa:WzAuMDAwMDEsMF0=`), which returns `data: []` plus the normal `total`. Verified once against a normal call (bed rail GB = 299 both ways). For these rows the CSV has no advertiser or days-running fields.
- Page-1 detail (20 ads) was pulled for ~35 keyword/country pairs. "Longest-running days" in the CSV is the oldest `started` among those 20 ads only, not across the whole result set. Sort used: relevance for the early GB pulls, longestrunning for later ones (column `sort`).
- Matching is on ad text as a phrase and includes incidental mentions inside long advertorials. Examples seen: "hip protectors" AU 78 = motorcycle jeans; "belly band" = maternity; "toe grips" AU 39 = supplement/shoe advertorials; "raised toilet seat" AU 84 = knee-sleeve and supplement stories; "bed alarm" = bedwetting/supplement stories; "bed rail" includes kids' bed rails and supplement copy. So totals are upper bounds on the real product-level ad count.
- The CSV also contains a few rows from other lanes' calls on the same keywords (the tool-results folder is shared); same method, same window.
- WinningHunter calls used by this lane: roughly 200 (not counted exactly; the brief's guideline was ~120). The lane task itself needed 2 countries × ~70 keywords. Account credits remaining at the end: 12,234 of 20,000 (check_credits, shared with the other lanes).
- `get_store_details` revenue/visit numbers are WinningHunter estimates. Currency of the estimate is not stated by the tool.
- Supplier prices: Firecrawl Alexandria `aliexpress-com products/search`, US storefront (USD, ship-to US), sorted by orders, read 2026-12-22. These are search-card prices; product pages (variants, true shipping to AU/GB, delivery time) were not opened. CJ Dropshipping not checked.
- No currency conversions were done.

## Sorting the map
- Crowded (>1,500 in both GB and AU): jar opener 2,665 / 8,229. Close to crowded in one country: senior dog 970 / 2,136, non slip socks 79 / 1,316, pill dispenser 204 / 1,025, adult bib 653 / 942, magnifying glass 915 / 766, itchy dog 735 / 678.
- No proof (<10 in both): bed assist handle 0/0, couch standing aid 0/0, lift cushion 0/0, dementia tracker 0/0, walker accessories 0/0, elderly phone 0/0, dog hip brace 0/0, dog back brace 0/0, dog recovery suit 0/0, dog cone 0/0, dog car ramp 0/0, dog hot spot 0/0, cat incontinence 0/0, incontinence bed pads 0/1, easy grip cutlery 0/1, leg elevation pillow 0/2, dog ear infection 0/2, long handled sponge 2/2, reacher grabber 2/2, dog wheelchair 3/0, toilet safety rail 4/0, arthritis grip 4/0, cat arthritis 4/0, leg lifter 5/3, fall alarm 5/5, dog nail grinder 5/1, transfer belt 0/8, TV headphones 9/1.
- Band (20–500 in GB or AU): 38 keywords, full list at the end of this file.

## Deep dives

### 1. Dog knee (CCL / cruciate) brace — hinged or dual-leg
- Counts "dog knee brace": GB 19 / AU 80 / US 129.
- GB page 1 (relevance): 2 advertisers only. ZoRixey ×10 (page has 151 active ads; ads from 2026-11-02) → zorixey.com/products/dual-leg-knee-brace-harness; Canine Health Blog ×9 (page 74 ads, from 2026-11-17) → holtpets.com.
- AU (longestrunning): Canine Health Blog ×13, oldest 2026-08-10 = 134 days, targets AU+NZ → holtpets.com/products/holt-stride-ccl-knee-brace; ZoRixey ×7 from 2026-10-15; Sweet Home Australia (generic store) from 2026-12-17.
- US: Tailwindpets ×8, oldest 2025-08-12 = 497 days (page 40 ads); Wag Wize ×9 (page 503 ads) "#1 dual-leg dog knee brace, save 50%"; ZoRixey ×3.
- Prices (product JSON): ZoRixey Dual-Leg Knee Brace Harness US$119.99 (compare-at 399.97), 6 sizes, created 2026-06-18. Tailwind Hinged Knee Brace US$149.95–209.90, 65 variants, created 2022-01-06. Holt Stride CCL Knee Brace A$85 (15 variants) + Anti-Slip Socks A$20 + CCL guide A$19 (from get_store_details; product JSON returned HTTP 429).
- Store estimates (get_store_details): zorixey.com 30d revenue est $6k–12k (Nov 2026), 1,655 visits in Nov, one-product store, US 100%. holtpets.com 30d revenue est 7k–14k (Nov 2026), 1,772 visits, AU 100%, ships AU/GB/NZ, product created 2026-07-07. tailwindpets.com and wagwize.com not checked.
- Angles in use: "avoid a $3,000–6,000 surgery" (ZoRixey), "TPLO fixed one leg, the other knee is going" written as a rehab specialist (Holt), "back in stock".
- Supplier: AliExpress single-leg ACL braces US$12–37 on search cards ("Dog Knee Brace for Torn ACL Hind Leg" $27.29, 84 sold, rating 4.3, id 3256811885527296; "with Metal Stabilizers" $34.09 free shipping, 13 sold, id 3256810611206509; a "Double" version $26.29, 26 sold, id 3256812122483342). A hinged dual-leg harness like ZoRixey's was not identified by title → exact product unmatched.

### 2. Red-light therapy pad / joint wrap for dogs
- Counts "red light therapy for dogs" (exact 5-word phrase, so an undercount): GB 12 / AU 5 / US 6. Found via "hip dysplasia" GB (157 ads, mostly joint supplements).
- GB pull (all 12 ads): LumaPet behind 10 of them through three pages — Grace And The Dogs (67 page ads, ads from 2026-11-11, targets CA+GB), Life With Emma & Pup (66 page ads; its hip-dysplasia ad has run since 2026-06-18 = 187 days, targets US+GB), Vet. Audrey Wystrach Bennett (92 page ads, from 2026-12-14). Funnel domains dogspinecare.com, dogspinehealth.com, ivddprevention.com, all on the same Shopify store as lumapet.co. Others: Hunters Doggy Shop & Daycare "SoothePaws Joint Wrap" A$209.90, started 2026-12-14, targets AU/NZ/US/GB (page 69 ads); Fur and Solace "Red Light Therapy Coat for Dogs", GB, started 2026-12-18 (page 2 ads).
- US pull (6 ads): adds kildepet.com "Kilde pad" US$89.95 (2026-12-07) and petwren.com US$79.99 (2026-11-28).
- lumapet.co (get_store_details, estimates): 30d revenue est $310k–520k (Nov 2026), $610k–1.1M (Oct), $250k–430k (Sep); visits 64,433 (Nov), 111,959 (Oct), 20–40k/month Dec 2025–Aug 2026; US 74%, AU 12%; ships AU/CA/GB/US. Products: Red Light Pad US$79 (compare-at 155), Joint Wrap US$79, Pad for Cats US$79, External Battery US$39. Trustpilot per WinningHunter: 405 reviews, 4.5. Complaint themes listed: defects, battery life, no low-battery indicator, strap fit on large dogs, slow delivery, returns.
- Angles in use: "Red light for dogs is a scam — that's what I thought" (wrong-wavelength mat), "don't switch to Librela", "the rehab clinic uses this light", Lab/Golden owners, IVDD.
- Supplier (AliExpress, USD): "Automatic Timing Pet Red Light Recovery Device" $21.45, 98 sold, 4.7 (id 3256812134486853); handheld 660/850nm pet device $28.45, 170 sold (id 3256812564899600); "Veterinary Use Red Light LED Therapy … Pet Dog" pad $39.15 free shipping, 278 sold, 4.7 (id 3256812434917627); pet knee-brace light $63–66; 88-LED hip/leg wrap $88.09 (31 sold). AU storefront: the vet pad AU$41.59 (278 sold), handheld AU$31.76.

### 3. Bedside assist handle with motion light ("a bed handle, not a bed rail")
- Counts: "bed rail" GB 299 / AU 356 / US 1,186 (inflated: kids' rails, dog bed rails, supplement advertorials). "bed handle" GB 10 / AU 3 / US 2. "bed assist handle" 0 / 0.
- GB page 1: Eupasy 13 of 20 ads (page has 15 active ads, all started 2026-12-03 → 12-10; targets GB/CA/NZ) → eupasy.com/products/bed-assist-handle and advertorial read.eupasy.com. Product "OwnRise" US$119.95 (compare-at 160), created 2026-12-02: base slides under mattress, strap to frame, two floor legs, motion light.
- AU: Aussie Finds "BeSafe Bed Rail" A$119.99 (compare-at 180), product created 2026-02-26; one AU/NZ ad running since 2026-04-12 = 254 days (page 80 ads; general store). Also Perma Child Safety (child rail, A$89.90) and a dog bed rail.
- eupasy.com get_store_details: revenue est 0, visits 0 (too new; one published product). aussiefinds.com.au not checked.
- Angles: Eupasy is all adult-daughter-buying-for-Mum ("The Bed Handle Mom Will Actually Use", "What Mom Grabs at 3AM Now", "Bed rail: which one??"). Aussie Finds uses a plain seniors/fall-prevention line.
- Supplier: AliExpress bed assist rails US$28.79–55.59 with very low order counts (4–13 sold per listing; ids 3256808487300316, 3256811658495392, 3256810357235303). No motion-light version matched. Shipping not shown on cards; steel frame, bulky.

### 4. Pressure-relief honeycomb gel seat cushion for a parent who sits all day
- Counts: "gel seat cushion" GB 243 / AU 144 / US 710. "pressure sores" GB 281 / AU 921 / US 970 (inflated by dog-bed and travel-cushion copy). "wheelchair cushion" GB 25 / AU 27. "pressure cushion" GB 37 / AU 3 (GB page 1 was an unrelated psoriasis advertiser).
- Sellers: Westlyn "MediGel Seat Cushion" US$79 (compare-at 158), cover US$14; ads since 2026-08-20, page 304 active ads; get_store_details est 30d revenue $100k–160k (Nov 2026), $140k–250k (Oct); visits 25,338 (Nov), ~0 before Jul 2026; US 74%. Volosso "CellGel+ Seat Cushion" US$59 (compare-at 99); page "Caregiver Today" ad since 2025-12-20 = 367 days; est 30d revenue $8k–15k (Oct 2026); visits fell from 99,028 (Jan 2026) to 2,613 (Oct 2026). GB: ComforaX since 2026-04-09 (257 days), Honeycushion £29.90, Holie UK US$78, Selorna "MediGel" advertorial pages from 2026-12-03, orveila.shop US$18.98. AU also: tryleniva.com ("Everyday Aged Care" page, pressure sores for Mum), seayesy inflatable wheelchair cushion US$19.99.
- Angles: "Stop pressure sores before they start" told by an adult child after an ER visit (Volosso); "If your parent is at risk of a pressure sore" (Westlyn); wheelchair/amputee ("Since the amputation, he sits all day", Westlyn, started 2026-12-10); tailbone pain for office/driving (ComforaX, Honeycushion).
- Supplier: AliExpress honeycomb gel cushions US$5.33–13.82 (one listing 50,000 sold at $9.33, id 3256809857796557); thicker ones $14.33 (535 sold), $19.65, $22.45; double-faced $60.09.

### 5. Dementia day clock with reminders
- Counts: GB 8 / AU 54 / US 13.
- AU: Simply Big ×19 on page 1, oldest ad 2023-12-19 = 1,099 days (page 190 ads); Big Buttons (bigbuttons.com.au / .co.nz) A$149, ads since 2025-12-01. GB/US: Tech For Independence, GB ad since 2025-12-25 (362 days), US since 2024-04-10 (986 days), page 21 ads. US newcomer Eden Naturals US$59.99 from 2026-12-15.
- Prices: Simply Big Reminder Clock A$149 (7") / A$159 (10"), compare-at 289, created 2022-10-02. Tech For Independence £49 / £59.
- simplybig.com.au estimates: 30d revenue 18k–30k (Nov 2026), 65k–110k (Sep), 6k–10k (Oct); visits 3,794 (Nov), peak 20,079 (Feb 2026); the clock is the #1 bestseller; ships AU/GB/NZ.
- Supplier: AliExpress "12 Alarms Digital LED Calendar Clock … Medicine Time Reminder" US$48.89 free shipping, 988 sold, 4.9 (id 3256805071088413); 10.1" versions $33–38 (13 sold); plain "dementia clocks for seniors" $24.09 (64 sold).
- Verdict: proof is excellent, margin is not. Single-unit cost (~US$49) is about the same number as the UK retail price (£49).

### 6. No-drill suction shower grab bar / bathtub rail
- Counts "grab bar": GB 289 / AU 395 / US 1,266 (mixed products).
- GB longestrunning: Havenhome.uk suction grab bar since 2026-08-28 (116 days, page 106 ads); Oribath ×12 since 2026-09-28 (page 45 ads, targets US+GB), "Oribath Shower Grab Bar" US$63 (compare-at 126), created 2026-06-18; Moonbeamt UK bathtub clamp rail £69.99–79.99 (from 2026-10-29); Anrdre toilet rail 179.
- Supplier: AliExpress suction grab bars US$5.33–10.41, several listings at 1,000 sold.
- Store revenue not checked. Concern: suction bars are balance aids, not weight-bearing; a fall is a liability and a refund story; commodity in every hardware store.

### Others looked at (page-1 detail)
- Car door assist handle: GB 27 / AU 44 / US 305. Mrorea US$24.99 (GB ad since 2026-07-18 = 157 days, page 162 ads), Canily SteadyGrip £34.99 (10 ads from 2026-12-05), Liberyta £9.99. AliExpress US$4.92–8.09 (2,000 sold). Price ceiling ~£35.
- Dog ramp: GB 392 / AU 371. AU: Big Borky (since 2024-04-12, 984 days), PaWz, Pets Gear A$99.95, Ramp Champ A$99, Sakerplus. GB: Sakertool car-ramp funnel, generic ottoman ramps US$29.99–39.99. Bulky.
- Orthopedic dog bed: GB 8 / AU 184. Dog Friendly Co. (page 5,306 ads) ×15, Dazy Dog (since 2025-05-11, 590 days). Bulky, one brand dominates AU.
- Blind dog / dog halo: "blind dog" GB 78 / AU 345 is mostly a Selene Pets "Doggy Fountain" advertorial (page 815 ads) and vision drops (caninedrops.com). "dog halo" GB 32 / AU 46 / US 43: generic stores at US$17–40 (pawndify, innovationek, povlya), oldest ad 42 days. AliExpress halo harness US$17–42.
- Dog boots: GB 109 / AU 127. HowlTrek All-Terrain Dog Boots A$89 (ad since 2026-09-27, page 10 ads), wagwear US$60, VentraFinds waterproof boots with suspenders US$39.90, generic paw covers US$16–22.
- Garden kneeler: GB 28 / AU 42. Vego Garden aluminium kneeler seat US$109.95 (page 364 ads, from 2026-10-22); rest incidental.
- Swivel seat cushion: GB 65 / AU 64. Generic stores at US$20–40, oldest ad 14 days.
- Cat calming: GB 42 / AU 40. Feliway (since 2026-05-11), Zesty Paws UK, pawcarelabs diffuser, calming collar US$32.
- Dementia-adjacent: "bed alarm" US 56 / AU 19 = incidental; tryovernighter.com bedwetting pyjamas US$69 and itslumasan.com (dementia caregivers) surfaced, neither investigated.
- Shower chair GB 288 / AU 259 (rinse-free bath cloths, Casa & Beyond, Avail A$229); sock aid GB 238 / AU 120 (generic £8–17); pill dispenser GB 204 / AU 1,025 (pet pill poppers US$15–50); toilet safety rail GB 4 / AU 0; reacher grabber 2 / 2.
- "toe grips" AU 39: no toe-grip seller; top result tryzoomies.com "NB-1" is NAD+ bottles (supplement).
- Count only, never inspected: button hook 145/60, key turner 45/61, lotion applicator 75/58, zipper pull 255/489, shoe horn 297/303, toenail clipper 20/31, paw balm 42/52, dog socks 23/55, dog stairs 12/22, dog anxiety 22/15, calming dog bed 8/67, dog dental 320/581, dog diapers 19/17, dog stroller 19/9, dog sling 6/13.

## Lane verdict (my ranking)
1. Dog knee brace (hinged / dual-leg): best fit. Low counts in all three countries, US$85–210 price, two small single-product stores already working it in AU/GB, one US seller advertising for 497 days. Open point: exact dual-leg product not found on AliExpress.
2. Dog red-light pad or wrap: the largest proven revenue in the lane (LumaPet est. $310k–520k in 30 days) and almost no other advertisers, but one operator runs ~225 ads across three pages, and at US$79 the margin only works with the ~$21 device, not the $39 pad.
3. Senior pressure-relief gel cushion: proven (Westlyn est. $100k–160k in 30 days), unit cost US$9–22 against US$79, under 250 ads in GB and AU. Commodity risk is high: £19–30 versions already advertise in GB.
4. Bedside assist handle with motion light: right buyer (adult child), US$120 price, but proof is thin (one 254-day AU ad from a general store; the GB seller is three weeks old with no measurable traffic) and the item is bulky steel.
5. Dementia reminder clock: best proof of longevity (1,099-day ad) and low counts, but unit cost ~US$49 leaves no room at the UK price of £49; only the AU price (A$149) might carry it.
6. Suction grab bar / bath rail: cheap to source, US$63 retail, but safety liability and no revenue evidence pulled.

## Full map (ads last seen 2026-11-22 → 2026-12-22)

| keyword | GB | AU | US | oldest ad on page 1, days (where pulled) |
|---|---|---|---|---|
| jar opener | 2665 | 8229 | not counted | not pulled |
| senior dog | 970 | 2136 | not counted | not pulled |
| non slip socks | 79 | 1316 | not counted | not pulled |
| pill dispenser | 204 | 1025 | not counted | GB 36, AU 42 |
| adult bib | 653 | 942 | not counted | not pulled |
| pressure sores | 281 | 921 | 970 | AU 367 |
| magnifying glass | 915 | 766 | not counted | not pulled |
| itchy dog | 735 | 678 | not counted | not pulled |
| dog dental | 320 | 581 | not counted | not pulled |
| zipper pull | 255 | 489 | not counted | not pulled |
| grab bar | 289 | 395 | 1266 | GB 116 |
| dog ramp | 392 | 371 | not counted | GB 253, AU 984 |
| bed rail | 299 | 356 | 1186 | GB 19, AU 254 |
| blind dog | 78 | 345 | not counted | AU 78 |
| belly band | 236 | 305 | not counted | AU 568 |
| shoe horn | 297 | 303 | not counted | not pulled |
| shower chair | 288 | 259 | not counted | GB 66, AU 312 |
| gel seat cushion | 243 | 144 | 710 | GB 257 |
| sock aid | 238 | 120 | not counted | GB 19, AU 195 |
| orthopedic dog bed | 8 | 184 | not counted | AU 590 |
| hip dysplasia | 157 | not counted | not counted | GB 187 |
| button hook | 145 | 60 | not counted | not pulled |
| dog boots | 109 | 127 | not counted | AU 122 |
| raised toilet seat | 65 | 84 | not counted | AU 201 |
| dog knee brace | 19 | 80 | 129 | GB 50, AU 134, US 497 |
| hip protectors | 6 | 78 | not counted | AU 64 |
| lotion applicator | 75 | 58 | not counted | not pulled |
| calming dog bed | 8 | 67 | not counted | not pulled |
| swivel seat cushion | 65 | 64 | not counted | AU 14 |
| key turner | 45 | 61 | not counted | not pulled |
| dog socks | 23 | 55 | not counted | not pulled |
| dementia clock | 8 | 54 | 13 | GB 362, AU 1099, US 986 |
| paw balm | 42 | 52 | not counted | not pulled |
| dog halo | 32 | 46 | 43 | AU 42 |
| car door handle | 27 | 44 | 305 | GB 157, AU 310 |
| cat calming | 42 | 40 | not counted | GB 225 |
| garden kneeler | 28 | 42 | not counted | AU 73 |
| toe grips | 14 | 39 | not counted | AU 119 |
| pressure cushion | 37 | 3 | not counted | GB 18 |
| toenail clipper | 20 | 31 | not counted | not pulled |
| wheelchair cushion | 25 | 27 | not counted | AU 203 |
| dog stairs | 12 | 22 | not counted | not pulled |
| dog anxiety | 22 | 15 | not counted | not pulled |
| bed alarm | 1 | 19 | 56 | GB 57, AU 57, US 62 |
| dog diapers | 19 | 17 | not counted | not pulled |
| dog stroller | 19 | 9 | not counted | not pulled |
| dog sling | 6 | 13 | not counted | not pulled |
| red light therapy for dogs | 12 | 5 | 6 | US 28 |
| bed handle | 10 | 3 | 2 | not pulled |
| tv headphones | 9 | 1 | not counted | not pulled |
| transfer belt | 0 | 8 | not counted | not pulled |
| fall alarm | 5 | 5 | not counted | not pulled |
| leg lifter | 5 | 3 | not counted | not pulled |
| dog nail grinder | 5 | 1 | not counted | not pulled |
| toilet safety rail | 4 | 0 | not counted | GB 25 |
| arthritis grip | 4 | 0 | not counted | not pulled |
| cat arthritis | 4 | 0 | not counted | not pulled |
| dog wheelchair | 3 | 0 | not counted | not pulled |
| reacher grabber | 2 | 2 | not counted | GB 10, AU 16 |
| leg elevation pillow | 0 | 2 | not counted | not pulled |
| long handled sponge | 2 | 2 | not counted | not pulled |
| dog ear infection | 0 | 2 | not counted | not pulled |
| incontinence bed pads | 0 | 1 | not counted | not pulled |
| easy grip cutlery | 0 | 1 | not counted | not pulled |
| bed assist handle | 0 | 0 | not counted | not pulled |
| couch standing aid | 0 | 0 | not counted | not pulled |
| dementia tracker | 0 | 0 | not counted | not pulled |
| lift cushion | 0 | 0 | not counted | not pulled |
| walker accessories | 0 | 0 | not counted | not pulled |
| elderly phone | 0 | 0 | not counted | not pulled |
| dog hip brace | 0 | 0 | not counted | not pulled |
| dog back brace | 0 | 0 | not counted | not pulled |
| dog recovery suit | 0 | 0 | not counted | not pulled |
| dog cone | 0 | 0 | not counted | not pulled |
| cat incontinence | 0 | 0 | not counted | not pulled |
| dog car ramp | 0 | 0 | not counted | not pulled |
| dog hot spot | 0 | 0 | not counted | not pulled |
