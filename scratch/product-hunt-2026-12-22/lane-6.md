# Lane 6 — marketplace proof x supplier cost (22 Dec 2026)

Status: COMPLETE (22 Dec 2026) (notes appended as I go)

## Method / tool notes
- Amazon US best sellers: Firecrawl Alexandria `amazon-com` `products/bestsellers` (department + node). Only first 30 of each 50-rank page carry title/price/ratings.
- Amazon AU best sellers exist (`amazon-com-au`), Amazon UK has NO bestsellers capability (only search/product).
- Amazon "Movers & Shakers" is not published any more (contract says so). New releases available via list_type.
- Best-seller lists do NOT show "bought in past month" — that only comes from `amazon-com products/search` cards.
- Row format below: rank | price USD | rating count | title (cut)

## Amazon US best-seller pulls (22 Dec 2026) — leads noticed
(all rows = rank in that sub-category list, price, number of ratings)

Orthopedic Supplies > Specialty Medical Pillows (node 3732031 / 206803283011)
- 5 | 27.99 | 3,040 | AUVON donut pillow hemorrhoids/tailbone
- 8 | 39.99 | 1,462 | MOYOAMA 2-pc hysterectomy pillow set + gel pack
- 11 | 34.99 | 1,638 | MOYOAMA post shoulder surgery pillow
- 14 | 41.99 | 2,295 | MOYOAMA post mastectomy pillow
- 15 | 54.99 | 1,674 | BLISSBURY piercing pillow / ear pillow with hole (CNH ear pain, side sleepers)
- 2 | 14.99 | 4,776 | Wuronsa ear piercing pillow with hole (CNH)
- 19 | 79.00 | 3,918 | Lunderg CPAP pillow
- 28 | 49.99 | 175 | MOYOAMA 4-pc hysterectomy pillow set

Hip & Waist Supports (8620014011)
- 9 | 34.95 | 10,129 | Everyday Medical inguinal hernia belt for men (Comfort Truss)
- 7 | 28.94 | 3,518 | BLITZU umbilical hernia belt
- 15 | 29.99 | 2,389 | inguinal hernia belt men & women
- 20 | 25.49 | 4,145 | TENB inguinal hernia belt
- 25 | 27.75 | 6,505 | ORTONYX umbilical hernia belt
- 4 | 59.95 | 7,044 | Serola sacroiliac belt (too close to excluded back/sciatica belt)

Bladder Control Devices (3763321)
- 1 | 34.99 | 4,156 | Intimate Rose pelvic wand
- 26 | 49.99 | 3,207 | Intimate Rose vibrating pelvic wand
- 14 | 49.99 | 5,964 | Kegel weights (pelvic floor exercise devices)
- 18 | 199.00 | 926 | Perifit Care+ pelvic floor trainer
- 23 | 149.00 | 346 | Perifit pelvic floor trainer
- 25 | 79.99 | 1,573 | small vaginal dilators (pelvic floor therapy / vaginismus)
- 4 | 49.46 | 1,505 | VWELL silicone wands/dilator 5-pc kit
- 19 | 34.90 | 3,189 | WIESNER male incontinence clamp
- 2 | 34.99 | 2,990 | Revive bladder support pessary (regulated device – not for us)

Adaptive Bed Assistance (3775431)
- 24 | 69.95 | 9,129 | Vive alternating air pressure mattress pad (bed sores)
- 21 | 42.49 | 1,070 | CPAP pillow
- 17 | 24.99 | 2,063 | positioning bed pad with handles

Electric Massagers (3767521) / Massage tools (10080000011)
- 5 | 59.99 | 27,092 | RENPHO Eyeris 1 eye massager with heat
- 13 | 59.99 | 7,085 | RENPHO Eyeris 3 eye massager heat+cooling
- 7 | 55.16 | 10,890 | CINCOM hand massager with heat (arthritis) — too close to rejected hand glove
- 21 | 54.99 | 758 | IKEEPFIT cordless knee massager with heat
- 25 | 59.99 | 4,665 | REVO 4-in-1 smart cup (electric cupping: suction, heat, vibration, red light)
- 12 | 79.99 | 7,102 | Medcursor shiatsu foot massager (bulky)

Leg exercisers (3776591)
- 13 | 259.94 | 1,545 | LegXercise Ellipse One + mat (motorised seated leg exerciser for seniors)
- 30 | 274.94 | 389 | LegXercise Ellipse One + mat + straps
- 9 | 89.97 | 265 | MDODM pedal exerciser bike for seniors
- 23 | 59.99 | 600 | KneeSled (after knee replacement)

Snore reducing aids (702368011)
- 1 | 39.99 | 6,188 | Intake Breathing magnetic nasal strips starter kit
- 2 | 39.99 | 2,755 | Intake Breathing refill tabs (30)
- 17 | 39.98 | 2,030 | reusable internal nasal dilators
- 3 | 21.99 | 19,460 | Rhinomed Mute nasal dilators

Hearing (8626342011)
- 27 | 179.95 | 3,911 | TV Ears wireless TV headset system (hard-of-hearing TV listening)
- 1 | 78.40 | 3,513 | Audien Atom One OTC hearing aids (regulated + crowded – skip)

Diabetic foot care (3780001)
- 21 | 69.89 | 5,888 | FitVille diabetic shoes men extra wide slip-on, swollen feet
- 6 | 56.33 | 3,238 | Silverts men's adaptive easy-closure slippers
- 8 | 25.99 | 4,737 | women's wide diabetic walking shoes adjustable

Salon & spa (15144566011)
- 5 | 69.95 | 21,341 | Pure Daily Care NuDerma high-frequency skin therapy wand
- 15 | 99.99 | 2,487 | INIA Flare red light therapy device face & neck

Other
- Arm/hand: 17 | 32.95 | 4,297 | Comfort Cool CMC thumb brace (thumb arthritis)
- Leg/foot: 17 | 60.00 | 16,146 | Incrediwear knee sleeve
- Traction: 13 | 49.99 | 7,107 | Neck Hammock; 17/18 | 129.98 | 30/55 | heated neck traction + red light (new)
- Sleep: 18 | 15.99 | 13,436 | MyHalos heated eye mask for dry eyes/blepharitis/MGD
- Ear: Bebird ear-wax camera 16.99–42.29 (24k/12k/4.6k ratings) – under $60

## More Amazon US best-seller rows (22 Dec 2026)
Bedwetting Monitors (8622358011): 2 | 37.99 | 6,066 | DryEasy alarm · 4 | 35.99 | 6,422 | Wet-Stop 3+ (blue) · 18 | 35.99 | 3,774 | Wet-Stop 3+ (green) · 11 | 99.99 | 1,725 | Chummie Premium · 10 | 299.00 | 1,922 | TheraPee · 24 | 59.95 | 1,614 | DryEasy Plus wireless · 25 | 149.00 | 538 | DRI Sleeper Eclipse · 19 | 49.95 | 394 | DryEasy Pro wireless · many new wireless clones 34.99–85.99 with <50 ratings
Toilet Tissue Aids (3775731): 9 | 53.49 | 2,385 | FreedomWand master kit · 14 | 45.99 | 3,252 | Bottom Buddy · 19 | 30.99 | 203 | ANNND wiping aid · 24 | 46.99 | 56 | electric portable bidet wiper set
Dog Boots & Paw Protectors (2975316011): 7 | 39.99 | 4,502 | Dr Buzby's ToeGrips (senior dog traction) · 16 | 29.99 | 1,074 | anti-slip dog paw pads for senior dogs on hardwood
Paraffin Baths (3787271): 1 | 139 | 2,122 | ELLA BELLA · 9 | 44.99 | 8,656 | Homedics · 12 | 89.95 | 3,870 | Karite · 13 | 88.19 | 1,361 | Karite auto-lid · 5 | 64.99 | 1,307 · 8 | 44.99 | 10,945 | Therabath refill wax
Pressure Mattresses (8624812011): 1 | 69.95 | 9,129 | Vive alternating pressure pad · 8 | 62.99 | 2,510 | Vaunn · 2 | 129.95 | 1,073 | Lunderg recliner pad · 3 | 57.41 | 489 | Alcedo
Plantar fasciitis night splints (7491807011): 15 | 48.98 | 5,847 | Vive · 16 | 33.99 | 7,172 | BraceAbility sock · 28 | 44.99 | 3,671 | BraceAbility boot · 14 | 39.50 | 2,213 | Strassburg Sock
Foot supports (5006363011): drop-foot AFO braces: 20 | 29.17 | 2,024 | Dosh AFO · 27 | 23.17 | 838 | Dosh · 29 | 39.17 | 704 | Dosh · 17 | 44.99 | 461 | Brace On AFO · 24 | 35.99 | 405 | Komzer · 30 | 59.80 | 25 | AFO hemiplegia
Daily-living foot & nail (8624433011): "nail fungus care light" devices 42.99–65.99 but only 3–36 ratings each (new listings)
Dog safety ramps (2975350011): 59.95–158.95 (bulky – not for single-parcel AliExpress)
Hearing amplifiers (3775901): 6 | 179.95 | 3,911 | TV Ears · 7 | 202 | 2,211 | Pocketalker Ultra
Low-vision clocks (3776361): talking clocks/watches 29–70, low rating counts (max 1,656)
First aid: 28 | 79.99 | 12,652 | LifeVac anti-choking device (NOT pursued: knock-off life-saving device = safety/ethics problem)
Lifting cushions (3776831): BBL pillows 28.88–65.97 (YESINDEED 2,488 + 2,020 ratings); Carex Upeasy seat assist 131.56 (963)

## TikTok Shop (WinningHunter search_tiktok_products, US, sort revenue_30_days, 22 Dec 2026)
keyword "pain relief", min_price 30 — top rows are mattress toppers, cervical pillows, neck massagers; relevant:
- $43.39 | 3,490 sold 30d | $151.43k | Comfytemp cordless heating pad "uterus warmer belt"
- $99.99 | 2,120 sold 30d | $212.58k | lower back massager / back stretcher (spinal decompression)
- $79.18 | 485 sold 30d | $82.28k | SHINE WELL cordless red light therapy massage belt
- $90.99 | 1,612 sold 30d | Hem Hero hemorrhoid supplement (eaten – excluded)
category 601450 (beauty & personal care) min $45: dominated by medicube/Shark/hair tools; NuDerma high-frequency wand $499.99 bundle 5,195 sold 30d $2.60m; INIA red light belt $349 7,767 sold 30d
category 602118 (pet) min $40: litter boxes, fountains, beds, DNA tests — no old-dog problem-solver in top 40
GB category query returned 0 rows (tool has no GB data for that category id).

## AliExpress ship-to AU (Alexandria aliexpress-com products/search, country AU, default sort; prices AUD; 22 Dec 2026)
Note: delivery_text came back null on every AU card; "Choice" items are free shipping over AU$15 (a single item under AU$15 would pay shipping – amount not shown on card).
- bedwetting alarm: AU$27.79 free ship, 644 sold, 4.9 (id 1005010439373371); AU$27.81 free ship, 520 sold, 4.3 (1005006827179471); wireless clip type AU$28.12 (1005012352635572, no sold count)
- inguinal hernia belt: AU$7.97 (386 sold, 4.5; 1005010631714212); AU$8.20 (189 sold, 4.8); VELPEAU AU$35.32 (179 sold, 4.8; 1005005226224966)
- drop foot brace AFO: AU$12.48 (534 sold, 4.5; 1005012105672834); AU$32.79 free ship (89 sold, 4.8; 1005012821702620); AU$22.59 (74 sold, 4.8)
- nail fungus laser device: AU$32.79 free ship (187 sold, 4.5; 1005009013055981); laser pen AU$23.39 free ship (229 sold, 4.6; 1005011994688126)
- paraffin wax bath (hands/feet): AU$91.54 free ship (331 sold, 4.8); 3L AU$48.39 (120 sold) -> too dear for 30% rule
- alternating pressure mattress + pump: only 9 results, none the real product -> NOT available single-unit on AliExpress
- toilet wiping wand: AU$11.49 (860 sold, 4.6; 1005007377882945)
- dog anti-slip paw grips (adhesive pads): AU$3.26–3.51 (1K–2K+ sold)
- ear pillow with hole (CNH): AU$8.99 (6K+ sold, 4.9; 1005009045159615); AU$13.19–17.09 variants
- electric cupping massager: AU$25.99 free ship (3K+ sold, 4.9; 1005013111052438); AU$21.59 (1K+ sold, 4.9); AU$38.99 free ship (10K+ sold, 4.9)
- swollen-feet / diabetic adjustable shoes: AU$20.19 free ship (3K+ sold, 4.7; 1005008994368325); AU$20.99–24.00
- calf air-compression massager (wireless): AU$35.59 free ship (2K+ sold, 4.9; 1005009738308239); 6-chamber boots AU$64.32–141.39
- heated knee massager: AU$39.19 free ship (385 sold, 4.9); AU$25.39 free ship (92 sold)
- wireless TV headphones / amplifier: AU$35.79–48.19 free ship
- queries that missed the product (need re-run): kegel/pelvic floor (returned thigh trainers), eye massager (returned heated masks), magnetic nasal strips (returned adhesive strips), mastectomy pillow (returned generic pillows), CMC thumb brace (generic wrist/thumb wraps AU$4–6)

## AliExpress ship-to GB (Alexandria aliexpress-com products/search, country GB, default sort; prices GBP; 22 Dec 2026)
Delivery line shown on most GB cards: "Delivery: Dec 28 - 31" (6–9 days) or "Dec 24 - 30". Caveat: cards tagged promo "bundle" show a bundle-deal price (may need 2–3 items in basket); items "Free shipping over £8" pay a small fee if bought alone (fee not shown on card).
- bedwetting alarm wireless: £17.37 free ship, 1K+ sold, 4.9 (1005008077642259); £16.80 free ship, 1K+ sold, 4.9 (1005007345291528); £17.92 free ship 1K+ sold 4.9 (1005008720976884). AU same items A$30.99–31.79 free ship.
- inguinal hernia belt: £3.30 (415 sold, 4.2); £4.30 (386 sold, 4.5; 1005010631714212); inflatable £7.45 (328 sold, 4.6); VELPEAU £21.85 free ship (179 sold, 4.8); single-side groin £3.30 (1K+ sold, 4.7; 1005007169494286); male inguinal £5.30 (825 sold, 4.8; 1005008270363642)
- drop foot AFO brace: £5.80 (2K+ sold, 4.4; 1005006127504981); £6.90 (184 sold, 4.4); £7.49 (118 sold, 4.7)
- nail fungus light/laser device: £3.30 (2K+ sold, 4.9; 1005010759683033); £8.30 (1K+ sold, 4.4); £14.95 free ship wireless multi-toe (389 sold, 4.9; 1005009185013706)
- ear pillow with hole: £3.17 (6K+ sold, 4.9; 1005009045159615); £7.30–8.30 variants (300+ sold)
- electric cupping massager: £20.17 free ship (10K+ sold, 4.6; 1005005889010752); £10.30 (2K+ sold, 4.9; 1005011781249667); £9.30 (1K+ sold, 4.9)
- toilet wiping aid: £4.31 (860 sold, 4.6); £4.69 (244 sold, 4.8)
- wireless calf air-compression massager: £18.18 free ship (754 sold, 4.5; 1005009293720610); £18.79 (1K+ sold; 1005011560345684); pro leg £59.59
- heated knee massager: £12.19 free ship, delivery Dec 24–30 (938 sold, 4.9; 1005012959219856); £18.09 free ship (292 sold, 4.9)
- eye massager (airbag + heat + bluetooth): GB £23.79 free ship (1K+ sold, 4.5; 1005009682923593), £26.19 (701 sold, 4.9); AU A$41.99–45.39 free ship (1K+ sold)
- magnetic nasal strip starter kit: GB £8.29 free ship (1K+ sold, 4.3; 1005007983364654); AU A$14.79 free ship; dual-magnet strip refills 20 pcs £2.90 / A$4.99 (17 sold)
- plantar fasciitis night splint (AU only): A$14.16 (967 sold, 4.6)
- queries that missed (returned other products): automatic pill dispenser (returned plain organisers), bed-exit alarm for caregivers (returned bedwetting alarms), hernia support underwear (returned belts)

## Meta ad counts so far (WinningHunter search_facebook_ads, adtext, last seen 2026-11-22..2026-12-22)
- "bedwetting alarm" GB = 128 (eq). Advertisers on page 1 mostly general stores that started 8–13 Dec 2026 with identical copy ("Your Bedwetting Alarm Device Is Too Loud And Embarrassing For Kids" – i.e. they sell a quiet/vibrating alternative); Unikor (unikor.shop, US$44, since 2026-04-05); drynestco.com US$120 (since 2026-11-19); vigornatura.com (a non-alarm product positioned against alarms)
- "hernia belt" GB = 1 (eq): Ruckoz (ruckoz.com/products/belly-waist-pants, US$39.99, buy 2 get 1 free; hernia support boxers; started 2026-12-16)
- "drop foot" GB = 15 (eq): Sweevly (sweevly.com, US$34.99, 11 of the 15, since 2026-11-07), LuvianPros (US$45.95, since 2026-10-15)
- "nail fungus" GB = 1,019 (eq) – oils/creams/pens; saturated
- "swollen feet" GB = 1,546 (eq) – shoe stores; saturated

## Amazon US search with "bought in past month" (Alexandria amazon-com products/search, 22 Dec 2026; price USD | ratings | bought past month)
- bedwetting alarm: DryEasy 37.99 | 6,066 | 900+ · Wet-Stop 3+ 35.99 | 6,422 | 400+ · new wireless 85.99 | 21 | 500+ · wireless 79.99 | 27 | 100+ · wireless 59.99 | 21 | 100+ · TheraPee 299 | 1,922 | 100+ · Chummie 99.99 | 1,725 | 50+
- inguinal hernia belt: 29.99 | 85 | 1K+ · Everyday Medical 34.95 | 10,129 | 900+ · 25.16 | 1,059 | 800+ · 24.99 | 40 | 700+ · 29.99 | 2,389 | 600+ · 25.49 | 4,145 | 500+ · 25.95 | 1,732 | 400+ · 28.49 | 6,442 | 300+ · right-side daily-wear belt 53.99 | 1,319 | 100+ · "invisible underpants" hernia garment 47.99 | 206 | 50+
- drop foot brace: Dosh 23.17 | 838 | 500+ · reel-adjust 29.99 | 707 | 200+ · 35.99 | 405 | 100+ · 58.65 | 473 | 100+ · 59.80 | 25 | 100+ · 34.99 | 23 | 100+
- ear pillow with hole: 14.99 | 4,776 | 9K+ · 19.99 | 1,860 | 1K+ · 16.99 | 314 | 1K+ · 39.99 | 121 | 1K+ · BLISSBURY adjustable memory foam 54.99 | 1,674 | 600+ and 54.99 | 546 | 300+
- magnetic nasal strips: Intake Breathing starter kit 39.99 | 6,188 | 20K+ · refills 30ct 39.99 | 2,755 | 10K+ · refills 60ct 59.99 | 7K+ · 90ct 79.99 | 7K+ · clones 24.99–39.99 | 2K–4K+
- bed alarm for elderly/dementia: Lunderg wireless early-alert pad + pager 119.95 | 1,699 | 1K+ · Smart Caregiver exit alarm with pager 105.95 | 406 | 400+ · Smart Caregiver bed & chair 79.95 | 219 | 400+ · Lunderg large 129.95 | 284 | 100+ · Lunderg under-mattress 199.95 | 375 | 100+ · motion sensor + pager 25.00 | 995 | 500+ · 33.99 | 322 | 200+ · CallToU motion sensor 25.73 | 186 | 200+
- automatic pill dispenser: 55.97 | 3,552 · Betife 78.99 | 1,398 · Betife 63.99 | 1,066 · 159.99 | 687 · 129.99 | 81 (no "bought" figure shown)
- wireless TV headphones for seniors: Avantree Ensemble 109.99 | 15,628 | 2K+ · generic with dock 59.99 | 150 | 1K+ · 59.99 | 27 | 1K+ · 59.98 | 104 | 1K+ · 77.99 | 39 | 800+
- pelvic floor/kegel: thigh-type trainers 25.99–29.99 | 4,949–7,273 | 1K–2K+ · FDA-cleared stimulators 129.99 | 27 | 200+ and 139.99 | 26 | 200+
- cordless calf / leg compression massager: CINCOM 51.97 | 12,157 | 4K+ · CINCOM heat 89.99 | 4,723 | 4K+ · LINGTENG 49.99 | 1,059 | 900+ · cordless 99.99 | 18 | 500+ · cordless 89.99 | 35 | 400+ · Comfytemp cordless 99.99 | 49 | 300+
- toenail fungus light device: 65.99 | 29 | 1K+ · 53.99 | 3 | 600+ · 55.99 | 3 | 400+ · 42.99 | 36 | 300+ (new listings, very few ratings)
- toilet wiping aid: Fanwer 9.29 | 22,210 | 4K+ · Juvo 22.99 | 9,192 | 1K+ (too cheap)
- dementia day clock: 29.99 | 2,515 | 9K+ · 26.99 | 7,633 | 6K+ · American Lifetime 59.95 | 23,962 | 2K+ (cheap Amazon anchor)
- digital magnifier low vision: Eyoyo 3.5" 75.99 | 614 | 200+ · 5" 189.99 | 29 | 50+
- dog knee brace torn ACL: 39.99 | 22 | 200+ · 55.20 | 29 | 100+ · 45.99 | 355 | 50+ (thin volume)
- hearing aid dryer: PerfectDry LUX 58.99 | 2,329 | 800+ · 35.99 | 19 | 300+ · 39.00 | 124 | 100+ · Dry-Cap UV2 110.75 | 143 | 50+
- insulin cooler travel case: ice-pack cases 8.99–12.99 | 4K–6K+ each · 4AllFamily Nomad 39.99 | 3,809 | 2K+ · 54.99 | 800+ · electric 119.99 | 312 | 200+
- men's washable incontinence underwear: 49.99 | 133 | 600+ · 39.99 | 788 | 500+ · 42.99 | 400+ · 65.99 | 81 | 100+ (multi-packs)
- heated eye mask for dry eyes: Aroma Season 28.99 | 9,327 | 4K+ · cordless 24.99 | 1,886 | 4K+ · cordless 39.99 | 1,795 | 3K+ · cordless 49.99 | 535 | 2K+ · 64.50 | 567 | 800+

## Amazon UK / AU search (Alexandria amazon-co-uk and amazon-com-au products/search, 22 Dec 2026; no "bought" field returned)
- UK hernia belt: £19.40 (739, Amazon's Choice) · Everyday Medical £26.95 (6,153) · Tenbon £29.99 (637) · Wonder Care £19.99 (1,452). AU: Wonder Care A$39.99 (658), A$32.89 (430), A$25.99 (312), Tenbon A$39.99 (24)
- UK bed alarm: Lunderg £124.95 (1,628, Amazon's Choice) · Lunderg £114.95 (177) · bed exit motion sensor + pager £54.95 (205) · motion-sensor pager £25.64 (371) · TabTime pressure mat £129.99 (43). AU: under-mattress pad alarm A$108.75 (102) · pressure mat A$304.53 (57) · PELEGON A$179.16 (34)
- UK bedwetting alarm: DryEasy £36.95 (5,617) · DryEasy Pro wireless £49.95 (396) · new wireless £59.99 (22). AU: DryEasy A$57.50 (5,566) · DryEasy Plus wireless A$79.90 (1,590, Amazon's Choice) · Eclipse A$197 (525)
- UK foot drop brace: £19.93–27.99, ratings 87–431. AU: A$38.99 (509), A$45.99 (47), A$49.99 (6)
- UK nail fungus light device: £3.69–39.99, ratings 1–43 (cheap, no traction)
- UK ear pillow with hole: "The Original Pillow with a Hole" (UK made) £59.99 (2,457) · BLISSBURY £39.99 (2,352) · cheap £12.59–25.99

## AliExpress third pass (22 Dec 2026)
- bed-exit alarm: no plug-and-play pressure pad + pager kit found in 3 queries (GB/AU). Closest: Zigbee/Tuya pressure pad sensor £25.09 free ship GB / A$40.84 AU (338 sold, 4.6; 1005010633396757; needs a Zigbee hub + app) and WiFi caregiver pager/SOS button £21.60 GB / A$39.79 AU (971 sold, 4.9; 1005006860790465)
- automatic locked pill dispenser: £64.39–70.19 GB, A$112.69 AU -> too dear (Amazon sells at US$56–79)
- dementia clock: £24.19 free ship (70 sold) -> no margin vs Amazon US$27–30
- digital magnifier: 3.5" £49.77–51.39, 5" Eyoyo £119.39 -> no margin
- dog knee brace: only soft sleeves £2.42–3.99 / hinged A$17.79 (71 sold)
- hearing aid dryer (USB/UV): GB £20.57 free ship (535 sold, 4.9; 1005007857097481), £11.09–14.19 free ship (148–216 sold); AU A$21.19–26.99 free ship
- electric insulin cooler: £42.79–55.99 -> no margin
- men's washable incontinence underwear: £8.89 each (501 sold, 4.4)
- cordless heated eye mask (dry eye): GB £13.49 (1K+ sold, 4.6; 1005009708228922); USB corded £5.30–6.30 (500–4K+ sold); AU cordless A$21.84 (492 sold)
- high frequency wand: £11.30 (4K+ sold, 4.9), 6-tube Darsonval £30.69 free ship (2K+ sold)
- hernia belt AU re-check (sort by orders): A$7.97–13.48
- hernia support underwear: not found on AliExpress in 2 queries (only belts)

## More Meta ad counts (same method)
- "hernia" GB = 851 (eq) – page 1 is hernia-mesh lawsuit/"read about hernia treatment" arbitrage ads and a hiatal-hernia reflux product (thefluxwell.com US$65.99); no hernia belt seller on page 1
- "hernia belt" US = 1 (eq) – and that one ad is a menopause bracelet that mentions a belt; no seller
- "cupping" GB = 1,501 (eq) – Revomadic (780 ads on page), Nuvyalabs VacuEase €69; saturated
- "ear pillow" GB = 21 (eq) – merrivy.com "CradleEar" 16 of them (started 2026-12-16), zionsorganics.com US$39.99
- "nasal strips" GB = 1,631 (eq) – Histrips (3,611 ads on page) etc.; saturated
- "bed alarm" GB = 1 (eq) – a supplement ad that mentions a bed alarm; no seller
- "foot drop" GB = 370 (eq) – StepNura (stepnura.com, US$69.95, since 2026-06-05, 534 ads on page) is 19 of the first 20
- "pill dispenser" GB = 204 (eq) – all pet pill "poppers" from general stores; no elderly dispenser seller on page 1
- "foot drop" AU = 384 (eq) – StepNura again 19 of the first 20 -> one brand owns GB + AU
- "hernia belt" AU = 0 (eq)
- "inguinal" US = 28 (eq) – none of the page-1 advertisers sells a hernia belt (lymphatic, pet, jock-itch, nursing-course ads)
- "bed alarm" US = 56 (eq) – page 1: Overnighter Pajamas (tryovernighter.com US$69, bed-wetting pyjamas, 5 ads), supplement/shoe story ads that only mention a bed alarm; no bed-exit alarm seller
- "bed alarm" AU = 19 (eq) – same pattern, no bed-exit alarm seller
- "bedwetting alarm" AU = 152 (eq) – Briskrhythm/Vigourgagem general stores (started 8–9 Dec 2026), Unikor US$44 (since 2026-04-05), drynestco.com US$120 (since 2026-11-19), Brolly Sheets NZ (DriSleeper wireless), vigornatura.com
- "bedwetting alarm" US = 294 (eq) – Unikor, Briskrhythm, Vigourgagem, omyoz.com US$119.80 (since 2026-10-12), edennaturals.store US$56, nightbuddy.shop
- "ear pillow" AU = 7 (eq) – 1 real seller (merrivy.com CradleEar, started 2026-12-16); rest are unrelated supplement ads

## AliExpress fourth pass (22 Dec 2026)
- bed-exit alarm kit FOUND (GB): "Bed Alarm for Elderly Adults – Bed Sensor Pad and Pager – Wireless Bed Exit Alert" £37.89 free shipping, 65 sold, 4.8 (1005010392420913); "Chair Sensor Pad & Pager for Elderly Dementia Patients Caregiver Bed Alarm" £33.79 free shipping, 29 sold, 5.0 (1005010536024410); motion-sensor alarm system for dementia £32.49 free shipping, 5 sold (1005010395501572). Delivery line not shown on these cards. AU search ("bed exit alarm pad", min A$20) returned no matching kit -> AU supply NOT confirmed.
- hernia support underwear: still not found (3 queries) – only belts; bilateral belt £17.99 free ship (67 sold, 4.8)
- adjustable ear-hole pillow: £14.09–15.09 (26–39 sold) – low sold counts
- wireless calf compression massager AU: A$32.56–38.79 free ship each (557–2K+ sold, 4.5–4.9)
- heated knee massager AU: A$20.19 (704 sold), A$39.19 free ship (385 sold)

## FX used for comparisons (api.frankfurter.dev, rate date 2026-12-21): US$1 = £0.78213 = A$1.5426  (so £1 = US$1.279, A$1 = US$0.648)

- "leg massager" GB = 63 (eq) – general stores at £29.99–39.99 / US$49.99–69.99 (Ottostuart, Charnent, Storekyloe UK, Cajatesoro 12 ads); AU = 76 (eq) – ReliefHunt A$113.96 (7 ads, since 2026-11-07), EverEase A$233.90, general stores
- "knee massager" GB = 2,308 (eq) – saturated
- "dry eye" GB = 660 (eq) – Ocarya (ocarya.com US$44.95, 11 of first 20, "30 day dry eye reset" heat device), Eyvelle US$39.99 (since 2026-06-28)
- NOT counted: hearing aid dryer, toenail fungus light as a device keyword, plantar night splint, toilet aid, TV headphones, US for leg massager / ear pillow / foot drop

## DTC store prices read today (public Shopify product JSON via curl, or WinningHunter ad fields)
- herniabrief.com: HPH Men's Hernia Boxer US$139.00; HPH Men's Hernia Brief 139.00; HPH Hernia Mini-Belt 139–149 (products created 2018–2019)
- peskyhernia.com: Orione men's hernia support briefs 73.99; inguinal brief with 2 pads 98.99 (store currency not confirmed)
- ruckoz.com hernia support boxers US$39.99, "2 + 1 free" (ad field; started 2026-12-16)
- smartcaregiver.com: Bed Alarm with Caregiver Pager (large pad) US$99.95 (page shows was $139.95); with wireless monitor 121.95; with voice alerts 119.95
- unikor.shop: NightGuard Wireless Bedwetting Alarm US$69.00; wired 39–54.60; Complete Bedwetting Solution Bundle 149.00
- drynestco.com bedwetting product US$120 (ad field); omyoz.com "Mon DryHero" 119.80 (French-language store)
- stepnura.com: Foot Drop Brace 49.95; EMS Foot Activator 69.95–99.95; (also sells the hand motion glove 149.95–179.95)
- sweevly.com: Step+ Drop Foot Brace 34.99; StepLift 44.90
- merrivy.com CradleEar ear pillow: variants 34.99 / 59.99 / 79.99 (product created 2026-12-14)
- tryovernighter.com bedwetting pyjamas US$69 (ad field)

## TikTok Shop keyword check
- "hernia belt" US, sort revenue_30_days: best adult belt = 28 sold/30d at $8.30; inguinal belt $22.27 = 8 sold/30d -> no TikTok proof; proof for hernia is Amazon only
- bed alarm / bedwetting alarm / ear pillow / calf massager on TikTok Shop: NOT checked

## FINAL SHORTLIST (ranked) – see hand-back for the table
1 men's inguinal hernia support (belt / support underwear)  2 bed-exit alarm (pad + pager) for a parent who falls or wanders  3 wireless bedwetting alarm  4 cordless calf air-compression massager  5 ear-hole pillow for ear pain (CNH)
Rejected after checks: drop-foot brace (StepNura owns GB+AU), electric cupping (1,501 ads GB), magnetic nasal strips (1,631), knee massager (2,308), swollen-feet shoes (1,546), toenail fungus light (category 1,019 + doubtful efficacy), heated dry-eye mask (660 ads, $40–45 price), hearing-aid dryer ($59 ceiling), eye massager / TV headphones / pill dispenser / dementia clock / digital magnifier / insulin cooler / paraffin bath (AliExpress cost too high vs selling price), alternating pressure pad (not on AliExpress), toilet wiping aid / dog paw grips (too cheap), dog knee brace (thin Amazon volume), LifeVac-type device (safety).
