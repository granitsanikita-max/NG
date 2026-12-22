# Lane 4 — saturation map of BODY problems on Meta (GB / AU, 30 days)

Run date: 22 Dec 2026. Window for every count: ads last seen 2026-11-22 → 2026-12-22.

## How the numbers were made

- Tool: WinningHunter `search_facebook_ads`, `searchkeyword: "adtext"`, one `country`, `last_seen_from 2026-11-22`, `last_seen_to 2026-12-22`. `total` = ad count.
- Page-1 detail (20 ads): `sort_by: longestrunning`, so "longest running" = the oldest `started` date among the 20 longest-running ads still seen in the window. A few keywords were read with the default relevance sort (marked in the CSV by missing longest-running or noted below).
- Count-only calls: the same query with an exhausted cursor (`scroll: "sa:WzAuMCwwXQ=="`) returns `data: []` plus the same `total`. Checked against a full fetch on "nasal dilator" AU (2 both ways). Rows made this way have no page-1 columns in the CSV.
- Counts file: `/tmp/claude-0/-home-user-NG/7e294311-f113-54e1-bb5f-02ca3c896260/scratchpad/hunt/lane-4-counts.csv` (134 rows, 71 keywords). Last column = how many of the 20 page-1 ads contain every word of the keyword in their copy.
- Store prices: public Shopify `/products.json` or `/products/<handle>.json` fetched with curl on 22 Dec 2026.
- Store revenue and traffic: WinningHunter `get_store_details`. All are ESTIMATES.
- Supplier prices: Firecrawl Alexandria `aliexpress-com` `products/search`, `country: GB`, `sort: orders`, read 22 Dec 2026. Prices are list prices in GBP; per-item shipping to one address was not confirmed.
- Calls used: 150 `search_facebook_ads` (19 of them failed on rate limit or timeout), 8 `get_store_details`, 1 `check_credits`. This is over the brief's ~120 guideline. Credits when checked mid-run: 7,512 used of 20,000.

## Caveats on the counts

- Matching is loose for some multi-word keywords. Page-1 exact-word hit rate: swollen ankles 4/20, leg cramps 4/20, compression gloves 8/20, teeth grinding 12/20, jaw clenching 12/20, shin splints 12/20, posture corrector 13/20. Those totals are inflated.
- "back hair" is noise (page 1 is PCOS facial-hair ads).
- A keyword count is not a product count. "wart remover" in GB is mostly seborrheic-keratosis cream ads; "tennis elbow" includes supplements and grounding sheets.
- AU totals are often higher than GB in this index.
- AU was not counted for keywords already above ~1,000 in GB unless a device angle looked possible. US was counted only for shortlisted keywords.

## The map (GB / AU / US ads in 30 days; longest-running ad on GB page 1)

### No proof (under ~10 ads and nothing old)
acid reflux pillow 0 / 0 · eczema gloves 0 / 0 · bed sores 0 / 8 · hernia belt 1 / 0 · tailbone cushion 1 / 3 · scar sheets 4 / 3 · nasal dilator 9 / 2 (one ad 211 days, $19–49 product) · ingrown toenail 21 / 2 (cheap clippers) · neuropathy socks 23 / 22 (28 days, a supplement with free socks)

### Interesting band
| keyword | GB | AU | US | longest (GB p1) | what is actually sold |
|---|---|---|---|---|---|
| post mastectomy | 15 | 23 | 26 | 36 d | one seller: Summet tank with built-in bra |
| arthritis gloves | 26 | 199 | 236 | 55 d | bamboo compression sleep gloves (Onecompress, Nuvecella) |
| incontinence underwear | 28 | 84 | 206 | 989 d | washable leak underwear (Carerspk), bladder supplements |
| shin splints | 40 | 100 | – | 345 d | calf sleeves £24, footwear |
| hammer toe | 47 | 35 | 99 | 207 d | one seller: Kevora fabric toe wraps |
| thumb brace | 54 | 19 | 90 | 79 d | sports brace; red-light thumb wraps |
| jaw clenching | 65 | 46 | – | 245 d | noise: magnesium, a vibrator, mouthpiece |
| front closure bra | 71 | 310 | – | 160 d | bras $12–46 |
| trigger finger | 75 | 217 | 277 | 149 d | compression gloves, Kovaria wrap, noise |
| postpartum belly | 82 | 343 | – | 253 d | shaping briefs, belly bands |
| thigh chafing | 82 | 160 | – | 237 d | anti-chafe shorts (Step One) |
| tennis elbow | 93 | 270 | 719 | 104 d | Veevo elbow wrap, supplements, grounding sheet |
| diastasis recti | 128 | 227 | – | 224 d | shaping briefs, leggings |
| lymphedema | 131 | 245 | – | 156 d | drops, wide shoes, compression boots, grounding |
| wart remover | 143 | 41 | – | 121 d | mostly seborrheic-keratosis creams |
| pelvic floor trainer | 155 | 152 | 401 | 259 d | Fortis men's trainer, Revive men's device, generic thigh trainers |
| excessive sweating | 157 | 199 | – | 105 d | sage capsules, a marketplace |
| knee pillow | 158 | 360 | 294 | 296 d | knee pillows $24–70, Sleepsake sets |
| seborrheic keratosis | 201 | 66 | 506 | not read | urea creams (added variant) |
| ear wax | 208 | 174 | – | 351 d | camera picks, water flushers £10–40 |
| neck hump | 255 | 636 | 740 | 290 d | CerviPoint tool, Callixe, traction pillow, EMS trainer |
| posture corrector | 266 | 607 | – | 168 d | generic braces $10–30 |
| teeth grinding | 292 | 267 | – | 457 d | mouthguards, parasite cleanses (noise) |
| foot drop | 370 | 384 | 1,087 | 279 d | StepNura EMS mat + brace, Cedrow AFO brace |
| compression gloves | 370 | 543 | – | 393 d | mixed, loose match |
| toenail fungus | 409 | 1,380 | – | 230 d | antifungal pens $45 |
| frozen shoulder | 425 | 1,540 | – | 324 d | shoulder braces, pillows, supplements |
| keratosis pilaris | 430 | 574 | 696 | 608 d | acid body lotion (Try Strawberry) |

### Mid-crowded (500–1,500 in GB)
leg cramps 509 / 811 · bursitis 530 / 2,184 · mouth breathing 573 / 1,052 · dry eye 660 / 859 · carpal tunnel 731 / 1,785 · tech neck 733 · vertigo 939 · rosacea 1,073 (US 2,732) · hemorrhoid 1,078 / 843 · cracked heels 1,099 · varicose veins 1,141 / 2,337 · restless legs 1,176 / 703 (US 1,787) · heel pain 1,204 · callus remover 1,243 · night sweats 1,306 · bunion corrector 1,315 / 3,784 · stretch marks 1,319 · jock itch 1,409 / 1,736 · hip pain 1,471

### Crowded (above ~1,500 in GB) — thrown out
gout 1,738 · body acne 1,740 · tinnitus 1,930 · skin tags 2,091 · hot flashes 2,190 · bladder leaks 2,351 · plantar fasciitis 2,676 · psoriasis 4,005 · crepey skin 4,843 · swollen ankles 4,854 · cellulite 5,363 · eye bags 7,164 · age spots 11,591 (US 16,466) · lymphatic drainage 16,691

## Deep dives

### 1. Foot-drop soft brace (AFO) — foot drop 370 / 384 / 1,087
- StepNura (stepnura.com): 534 ads on its page; 15 of the 20 longest-running GB ads; oldest 2026-03-18 (279 days). Its main foot-drop product is an EMS foot mat ($54.95–99.95) — EMS is on the exclusions list. It also sells a Foot Drop Brace at $49.95 (created 2026-07-02) and a night splint at $24.95. Store estimate: $650k–1.17M revenue in Nov 2026 ($200k–340k in Oct), 88,951 visits in Nov, AOV estimate $82. StepNura also sells the hand recovery glove at $149.95–179.95.
- Cedrow (cedrow.com): 107 ads on its page; ad since 2026-06-25 (180 days). Foot Drop AFO Brace $49.99 (compare-at $99.99) is its #1 bestseller; Flex Brace $49.99, night orthosis $39.99, AFO under-socks $19.99, stretching strap $24.99; it added EMS products in Sep–Nov 2026. Store estimate: $165k–290k revenue in Nov 2026, 29,478 visits, AOV estimate $37.39. Trustpilot 2.0 from 34 reviews: rubbing and bruising, wrong sizing, late or missing orders, unpaid refunds.
- Sweevly Restep brace $39.99 (ad 12 days old).
- Ad angles on page 1: MS diagnosis, sciatica / L4-L5 / back surgery, "constantly catching your toes", diabetic nerve damage. All speak to the patient. None of the 20+20 ads I read spoke to a family member buying for a parent after a stroke.
- AliExpress (ship to GB): AFO foot-drop braces £4.20–£25.89; top listing £5.80 with 2,000 sold (item 1005006127504981); free-shipping listings £13.59 (276 sold) and £14.09 (187 sold).

### 2. Men's bladder-control pelvic trainer — pelvic floor trainer 155 / 152 / 401
- Fortis (tryfortis.store, Australia): 14 of 20 GB page-1 ads, 202 ads on its page, oldest 2026-05-25 (211 days), running in AU, CA, GB. Product "Fortis Control Trainer", 79.00 AUD (compare-at 119.00). Page headings: "Position Between Your Legs. Squeeze. Done.", "Men Get Back Control Within 2–3 Weeks", "4 Pads a Day to Zero". Ad copy: "After prostate surgery, many men still struggle with bladder leaks even after months of doing pelvic floor exercises." Store estimate: $22k–39k revenue in Nov 2026 ($26k–39k in Oct), 3,816 visits in Nov (peak 17,930 in Jun). Store opened Jan 2026; all 7 products are the same trainer.
- Revive Health Co. (tryrevivehealth.com): ad since 2026-04-07 (259 days), a men's "Pelvic Pulse" device at $59.99 sold on a sexual-performance angle.
- Generic stores sell a women's thigh "pelvic floor trainer": Brittrove £14.99 (159 days), Norbbshop $29.99 (113 days).
- AliExpress (ship to GB): thigh pelvic-floor trainers £3.30–£11.09 with 1,000–2,000 sold each; "PC Muscle Trainer Male Female Leg Clamp" £27.89 free shipping, 639 sold. I did not confirm which one matches Fortis.

### 3. Thumb-base arthritis red-light + heat wrap — thumb brace 54 / 19 / 90
- Proof for the product type: Kovaria TheraWrap (kovaria.com) $69.98 (compare-at $139.96), #1 bestseller, ad running since 2026-02-05 (320 days) under carpal tunnel. Store estimate: $300k–600k revenue in Nov 2026, 49,789 visits, Trustpilot 4.0 from 232 reviews. Complaints: short battery life, charging failures, device failures.
- Carpal tunnel itself is crowded: GB 731, AU 1,785.
- Thumb-arthritis angle is new and small: Milennix TheraWrap Pro $59.40 single / $104.40 for two (ad 26 days old); Easovia ThumbRevive $129.95 (6 ads, 44 days); Grips 3D sports wrist-and-thumb brace $48.95 (79 days).
- AliExpress (ship to GB): red-light wrist/thumb wraps £14.79–£21.39; top £20.89 free shipping, 959 sold.

### 4. Women's side-sleeper knee pillow — knee pillow 158 / 360 / 294
- Built For Her Body (builtforherbody.com, Australia): advertorial ad since 2026-09-05 (108 days), 12–14 ads on its pages. Q-Angle Pillow $69.95 (compare-at $139.90). WinningHunter shows no revenue estimate (0) and 3,217 visits in Oct 2026. Trustpilot 3.5 from 14 reviews: China returns, refunds, pillow shifts.
- Sleepsake (sleepsake.co.uk, 496 ads on page, AU + GB): Side Sleeper Set £69.99, Complete Sleep Set £94.99. Its hero is a neck/shoulder pillow.
- Generic: Aurora UK £23.99, Moonighty $54.99, Hlejrug / Anrdre $39.99.
- AliExpress (ship to GB): memory-foam knee pillows £5.12–£8.89, 3,000 sold each on several listings.

### 5. Tennis-elbow heat + vibration wrap — tennis elbow 93 / 270 / 719
- Veevo (shopveevo.com): 13 of 20 GB page-1 ads, 37 ads on its page, oldest 2026-10-11 (72 days), running in CA, GB, NZ, US. "Veevo Elbow Wrap", $89.99 on the store today (compare-at $180); the ad index showed $63.95–79.99. Page calls it a "Triple Therapy Elbow Massager". WinningHunter has no record of the store, so no revenue estimate.
- The rest of the keyword is supplements, a grounding sheet and an advertorial funnel.
- AliExpress (ship to GB): 3-in-1 heated vibration pads for knee / shoulder / elbow £12.55–£13.49 (554–704 sold). Not confirmed as the same item.

### 6. Seborrheic-keratosis cream — seborrheic keratosis 201 / 66 / 506
- Loomi (loominutrition.com; page "The Dermatologist Daily", 255 ads): ad since 2026-10-02 (81 days). "Urea Cream for Seborrheic Keratosis + Salicylic Acid" $30.99 / $41.99 / $45.99 for 1 / 2 / 3 months; #1 bestseller. Store estimate: $22k–33k revenue in Nov 2026 ($1k–2k Oct, $10k–18k Sep), 3,904 visits.
- Others, all recent: Valessia (31 days), Calenda advertorial (32 days), Hobu "French pharmacy" angle (18 days).
- AliExpress (ship to GB): urea 42–60% + 2% salicylic acid creams £0.30–£5.79, up to 70,000 sold. These are foot creams.

### 7. Neck-hump trigger-point tool — neck hump 255 / 636 / 740
- SighRelief (sighrelief.com): 7 of 20 GB page-1 ads, oldest 2026-03-07 (290 days). CerviPoint Massager $59.95 (compare-at $119.95), neck + back bundle $99.95. Store estimate: $18k–32k revenue in Nov 2026, 2,746 visits.
- Also on page 1: Callixe $129–139 (1,699 ads on its page), Halipax traction pillow $195.95–238.95 (141 days), Futurax PulseX EMS trainer (4 days; EMS is excluded).
- AliExpress: my search did not find the same tool. Not checked further.

## Looked at and dropped

- EMS foot activator (StepNura's main product): EMS is excluded.
- Compression sleep gloves (Onecompress 947 ads on page, Nuvecella $49–73 packs): gloves; one brand owns the ads; AU 199 / 543.
- Leak underwear (Carerspk, ad running 989 days): $8–24 a pair; bladder leaks GB 2,351 with Everdries at 3,323 ads.
- Hammer-toe wraps (Kevora): $29.95–35.95, one seller with 3 ads on its page.
- Post-mastectomy tank (Summet): $37.95–41.90, ads only 36 days old.
- Frozen-shoulder brace (Kinetics): $20 on store, $45 in ads; AU 1,540.
- Postpartum / diastasis shaping briefs (SayBeam, Shape Lab, MammaBump $39.90): shapewear at under $40.
- Front-closure bra: $12–46, Glamorise and Lace & Lush.
- Thigh-chafing shorts: Step One with 1,469 ads on its page.
- Excessive sweating: Sageva sells sage capsules (swallowed).
- Toenail-fungus pen (Nuvira $44.95, 230 days): AU 1,380.
- Keratosis pilaris lotion: Try Strawberry, 658 ads on page, running since 2025-04-23.
- Dry-eye heated devices (Eyvelle $39.99, Ocarya $44.95): GB 660 / AU 859.
- Hernia support boxers (Ruckoz $39.99): 1 ad, 6 days old.
- Scar "restoration protocol" (helloperki.com $119): 4 ads, 16 days old.

## Not checked

- CJ Dropshipping prices: not checked for any product.
- AliExpress shipping cost for a single unit to GB, and any AU / US ship-to price: not checked. Listing prices only.
- Whether the AliExpress listings are the same items the sellers ship (Fortis, Veevo, Kovaria, SighRelief): not confirmed.
- Store estimates not pulled: Veevo (not in WinningHunter), Sleepsake, Milennix, Easovia, Carerspk, Summet, Kevora, Onecompress, Nuvecella.
- Amazon sales volume: not checked for any product.
- Only the first 20 ads per keyword were read, so "angle nobody owns" is based on page 1.
- Seller claims in ads ("56,000 men", "20,000+ sleepers", "15,000 moms") are unverified.
- AUD 79 was not converted to USD.
- Advertising and product rules for medical claims (foot drop, post-surgery leaks, skin growths) in UK / AU: not checked.
- Selfnamed catalogue for a high-urea cream: not checked.
- AU counts for the crowded GB keywords and US counts beyond the 13 shortlisted keywords: not counted.
