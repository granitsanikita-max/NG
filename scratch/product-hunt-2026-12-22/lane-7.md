# Lane 7 — Selfnamed worked backwards (22 Dec 2026)

Everything below comes from tool results in this run. Estimates are called estimates. Files:

- Catalogue: `/tmp/claude-0/-home-user-NG/7e294311-f113-54e1-bb5f-02ca3c896260/scratchpad/hunt/lane-7-selfnamed-catalogue.csv` (228 products)
- Ad counts table: `/tmp/claude-0/-home-user-NG/7e294311-f113-54e1-bb5f-02ca3c896260/scratchpad/hunt/l7/ads_counts.tsv`
- Raw product pages, help pages, competitor product JSON: `/tmp/claude-0/-home-user-NG/7e294311-f113-54e1-bb5f-02ca3c896260/scratchpad/hunt/l7/`

## 1. The headline

Selfnamed is easy, but its dropship cost is too high for most body products. A unit costs US$12–18, shipping adds US$7.77–9.80 in the US or £9.76 in the UK, and UK orders carry VAT on top. At the prices competitors actually charge for body products (US$25–66), landed cost is 46–80% of the selling price. The brief wants 30% or less and US$45 left per order.

Only two positions get to about US$45 per order, both in the US and both only as a bundle:

1. Chest and décolleté cream, 3-pack at US$99: US$47 left (2-pack at US$79: US$42; US$46 on the Pro plan).
2. Bumpy-arm (keratosis pilaris) two-step kit, two kits at US$119: US$44 left (US$54 on the Pro plan).

Nothing reaches US$45 per order in the UK at a realistic price. The cheapest way to use the catalogue in the UK is as an add-on to an existing Rosenwyn order, because UK shipping is a flat £9.76 under 5 kg: a second product in the same parcel costs only its unit price plus VAT (about £12.60 for a £10.50 unit).

Selfnamed does not ship to Australia, New Zealand or Canada at all.

## 2. Selfnamed facts

Source: curl of selfnamed.com product pages and help.selfnamed.com articles, 22 Dec 2026.

| Fact | Detail | Source |
|---|---|---|
| Where it ships | EU, UK, US, plus Norway and Switzerland for dropship. Mainland only. No Australia, New Zealand or Canada | help article 10037681 |
| Hubs | Riga, Latvia (EU and UK). Charlotte, North Carolina (US, domestic, no customs) | same |
| US shipping, standard 2–5 working days | under 0.5 kg US$7.77 · 0.5–1 kg US$9.54 · 1–2 kg US$9.80 · 2–3 kg US$13.42 | help article 10009962 (rates raised 23 Jul 2026) |
| UK shipping, standard 4–7 working days | flat £9.76 (US$13.07) under 5 kg. Express 1 day under 1 kg £16.57 | same |
| Ireland shipping, standard 8 working days | under 1 kg €7.30 (US$8.55) · 1–2 kg €7.47 (US$8.75) | same |
| Australia | not served | help article 10037681 |
| Fulfilment time before shipping | single products: 2 working days for 1–20 units. Gift boxes: 3 working days for 1 box, 6 for 2–29 | product pages |
| VAT | charged on deliveries to the UK and EU when the merchant is in the UK or outside the EU. None on US deliveries | help article 15029272 |
| UK customs | any customs fee or tax falls on the customer | help article 10600254 |
| Plans | Free: 15% off the first order. Pro US$34 a month (US$29 a month paid yearly): 15% off every dropship order, 18–30% at volume from US$4,000 a month | pricing page |
| Prices | product pages serve US dollars. A price rise on 16 Dec 2026 is already in the scraped prices. Selfnamed's own table gives £1 = US$1.339 | help article 18870465 |
| US catalogue | no SPF products, no acne or salicylic products, some gift boxes missing | catalogue pages |
| Claims rules | cosmetics only. No treat, heal or cure. Avoid naming acne, eczema, rosacea, psoriasis or bruising. "Sensitive skin" only on the tested products. Labels are checked before production | help articles 10031776, 15678719, 18696209 |
| Not in the catalogue | intimate wash, oral care, pet products, foot cream, any patch other than eye patches | catalogue walk |

Weight guide from Selfnamed: 15–50 ml items weigh 80–150 g, 100–200 ml items 200–300 g, 400–500 ml items 500–700 g. Parcel weights in the margin tables below are my estimates from that guide.

## 3. Catalogue

228 product pages: face care 75, body care 37, gift boxes 29, makeup 24, hair care 22, sample sets 21, sachets 20. Columns: name, category, size, list price, currency (USD), GBP price, GBP source, key actives, fragrance in the ingredient list, US catalogue, US shipping for one unit, UK shipping, SKU, URL, full ingredient list.

GBP prices are Selfnamed's own where its December price table lists the product, otherwise an estimate at US dollars × 0.72 (marked in the `gbp_source` column).

Products that matter for the positions below:

| Product | Size | List price | Fragrance | Note |
|---|---|---|---|---|
| Glycolic Acid Exfoliating Toner | 250 ml | US$16.00 / £11.60 | none | glycolic acid is second in the ingredient list |
| 5% Hydroxyethyl Urea + 2% Panthenol Body Cream | 280 ml | US$16.40 / £11.81 est. | yes | hydroxyethyl urea is a moisturiser, not the skin-softening kind of urea. Honest for rough, dry, bumpy skin; not honest for cracked heels |
| Derma Renewal Duo (gift box) | 430 ml | US$31.00 | — | urea body cream 280 ml + Brightening Face & Hand Exfoliator with Kojic Acid 150 ml |
| Peptide Ageless AM/PM Cream | 50 ml | US$14.60 / £10.50 | yes | the Rosenwyn product |
| Oil-Free Zinc Face Gel for Men | 50 ml | US$15.70 / £11.30 est. | yes | zinc PCA; page says "mattifying", "without shine" |
| Icelandic Volcano Face & Body Scrub | 170 ml | US$15.20 / £10.94 est. | yes | lactic acid, volcanic sand |
| 2-in-1 Hair & Body Wash for men | 490 ml | US$13.10 / £9.50 | yes | |
| Hyaluronic Acid Face Cream for Men | 50 ml | US$16.20 / £11.70 | yes | |
| Sun Protection SPF50 Stick | 12 g | US$14.20 / £10.30 | yes | not sold in the US |
| 3-in-1 Eye Cream for Men | 15 ml | US$15.80 / £11.40 | yes | contains CBD — an ad-policy risk |
| Brightening Face & Hand Exfoliator with Kojic Acid | 150 ml | US$14.30 / £10.30 | yes | |
| Dark Spot Face Cream with Kojic Acid | 50 ml | US$14.90 / £10.80 | yes | |
| Targeted Dark Spot Care, 1% Kojic Acid | 15 ml | US$14.20 / £10.30 | yes | |
| Scalp Care Exfoliating Serum | 30 ml | US$13.30 / £9.58 est. | none | lactic acid second in the list. Rinse-off: leave 3–5 minutes, once or twice a week |
| Sensitive Scalp Shampoo | 400 ml | US$15.20 / £11.00 | yes | page mentions "easily irritated or itchy scalps" |
| Sensitive Skin Body Cream | 190 ml | US$14.90 / £10.73 est. | yes | one of the products allowed the "sensitive skin" claim |
| Sensitive Skin Moisturiser, Fragrance Free | 50 ml | US$14.20 / £10.30 | none | red algae extract |
| Sensitive Skin Overnight Cream, Fragrance Free | 50 ml | US$15.10 / £10.90 | none | |
| Aluminum-free Roll-on Deodorant | 50 ml | US$12.60 / £9.07 est. | yes | |

## 4. Ad counts

Method from the brief: WinningHunter `search_facebook_ads`, `searchkeyword: "adtext"`, one country, last seen 22 Nov – 22 Dec 2026. `total` is the count. Benchmarks from the brief: hair loss 12,636 (GB), joint supplement 1,349, target under about 400.

| Keyword | GB | AU | US | Who shows up in the first 20 rows |
|---|---|---|---|---|
| chest wrinkles | 40 | 39 | 129 | Celloa (US), Queen Tape, Wrinkles Schminkles (AU), The Ayurveda Experience "Neck Glue" |
| decollete | 13 | — | — | Nip+Fab, The Ayurveda Experience |
| dark underarms | 166 | — | 422 | Kaoli, Strawberry, GloMelanin (GB); Indian brands in the US rows |
| menopause skin | 173 | — | 573 | Monday Muse, Orena, Senzio (GB); Stripes, Naples Soap (US). Mostly face products |
| bald head | 223 | 322 | 661 | BLD BRO (10 of 20 rows GB, 17 of 20 AU), Domepeace (US), razor sellers |
| strawberry legs | 223 | — | — | Strawberry on 14 of 20 rows, across six ad pages |
| flaky scalp | 278 | — | 619 | MooGoo, Vichy via Boots, Dermeleve |
| keratosis pilaris | 430 | 574 | 696 | Strawberry, Wildpier, Clearica, The Booty Co., Australian Bodycare |
| itchy scalp | 521 | — | 983 | The Cornish Seaweed Bath Company (GB), MooGoo, Dermeleve |
| rosacea | 1,073 | — | 2,732 | Rosalique (GB), Prequel, Musely, Anua (US) |
| stretch marks | 1,319 | — | — | Striā Lab, Sokind, Bare Mum |
| razor bumps | 1,525 | — | 3,920 | — |
| ingrown hairs | 1,615 | — | 3,858 | — |
| itchy skin | 1,958 | — | — | Cosi Care and others |
| neck cream | 3,080 | — | 6,649 | Vibriance and Nachtelle fill the first 20 GB rows; Vibriance leads the US rows |
| crepey skin | 4,843 | — | — | Feline Skinscience, NØRD BODY, This Works |
| age spots | 11,591 | — | 16,466 | — |
| cracked heels | 1,099 | — | — | counted by another lane in this run |
| eye bags | 7,164 | — | — | counted by another lane in this run |
| body acne | 1,740 | — | — | counted by another lane in this run |
| ageing hands | 1 | — | — | the one ad was for a handbag; the phrase is too narrow to mean anything |

A dash means not counted. About 46 WinningHunter calls used in this lane.

## 5. Proof of demand

Revenue and traffic figures are WinningHunter `get_store_details` estimates, pulled 22 Dec 2026. Prices are from each store's `/products.json`.

| Store | Position | Estimate | Prices |
|---|---|---|---|
| Strawberry (trystrawberry.com) | keratosis pilaris, strawberry legs, dark underarms | 30-day revenue US$1.0M–1.9M in Nov 2026 (US$0.85M–1.45M in Oct). 221,254 visits in Nov 2026, up from 66,796 in Dec 2025. Traffic US 38%, GB 12.5%, AU 10%, NZ 9.4%. Store opened Aug 2024. Keratosis pilaris ads running since 23 Apr 2025. Trustpilot 3.5 from 437 reviews, with complaints about subscription traps and "indistinguishable from ordinary moisturizer" | Advanced Triple-Acid Complex US$65.99 / US$131.98 / US$197.97 for one, two, three |
| Clearica (tryclearica.com) | keratosis pilaris | not checked. Ads from 21 Nov 2026 | Triple Complex Cream US$54.99 |
| The Booty Co. (thebootyco.com) | keratosis pilaris | not checked. Ad running since 3 Sep 2026 | KP Kit 100.62 (currency not checked) |
| Australian Bodycare UK | keratosis pilaris | not checked | cream £12.99–30.99 |
| SiO Beauty (siobeauty.com) | chest and neck wrinkle patches | 30-day revenue US$65k–115k in Nov 2026 (US$117k–175k in Oct). 24,888 visits. Store since 2016, ships US only | Chest patch US$38, Neck & Décolleté Cream US$50, Face-Neck-Chest ritual US$96 |
| Womaness (womaness.com) | menopause neck, chest and body creams | 30-day revenue US$120k–240k in Nov 2026 (US$220k–390k in Oct). 32,200 visits. Store since Nov 2020. Estimated average order US$48. Best seller is "Let's Neck", a neck and décolleté cream; "The Works" body cream is third | Let's Neck US$34.99, The Works US$24.99, Tight and Smooth Kit US$89.97 |
| Celloa (try-celloa.com) | chest patches | not checked. 182 active ads on the page, up 123 in 14 days. Ads only since 21 Nov 2026, so under 60 days | Chest patch US$49.90 / US$89.90 / US$99.90 |
| Wrinkles Schminkles (wrinklesschminkles.com.au) | chest patches | not checked. Chest product published 2020; ad running since 7 Dec 2025 | Chest Wrinkle Patches 44 / 79 / 112 / 176 (currency not checked, Australian store) |
| Queen Tape (queentape.com) | chest patches | not checked | 24.95 / 44 / 56 |
| BLD BRO (bldbro.com) | skincare for bald heads | 30-day revenue US$90k–165k in Nov 2026 (US$180k–320k in Sep). 26,580 visits in Nov, 74,506 in Jul. Traffic GB 73%, US 18%. Based in Birmingham, store since Jan 2022. Trustpilot 5 from 1,435 reviews | Daily £24.99, Scrub & Balm Duo £38.99, Day & Night Trio £69.99, Ultimate Collection £98.99 |
| Domepeace (domepeace.co) | bald head care, US | not checked. 18 active ads | Shaving Protocol US$89, Complete Scalp Care Protocol US$125, Scalp SPF 50 US$50 |
| Kaoli (trykaoli.com) | kojic soap for dark spots and dark underarms | 30-day revenue US$480k–840k in Nov 2026, from US$35k–62k in Oct and US$15k–26k in Sep. Visits 82,919 in Nov, 7,179 in Oct. Traffic US 81%, CA 19%. Estimated average order US$25.83. One month of scale only | Turmeric & Kojic soap US$39.99 |
| GloMelanin (uk.glomelanin.com) | dark underarms, inner thighs, UK | not checked. 280 active ads; ad running since 4 Jun 2026 | soap £14.99, Body Brightening Bundle £49.99, Melanin Skin Bundle £79.99 |
| Jupiter (hellojupiter.com) | dandruff and flaky scalp | 30-day revenue US$190k–310k in Nov 2026. 48,783 visits. Traffic US 67%. Store since 2020. Estimated average order US$50 | Dandruff Control Duo US$56, serum US$32, trio US$88, Complete Routine US$110 |
| Rosalique (rosalique.co.uk) | redness | not checked. 137 active ads | creams £34.99, duos £54.99–59.99 |

## 6. Margin

Inputs: Selfnamed list prices and shipping from section 2. UK landed cost = (units + £9.76) × 1.2, on the assumption the client cannot reclaim the VAT. "Pro" takes 15% off the units. "Left" is selling price minus landed cost, before ads, payment fees and refunds. Selling prices are set against the competitor prices in section 5.

| Position and bundle | US landed | US price | US left | UK landed | UK price | UK left |
|---|---|---|---|---|---|---|
| Bumpy arms: urea cream alone | US$24.17 | US$39 | US$15 | £25.88 | £29 | £3 (US$4) |
| Bumpy arms: toner + cream | US$41.94 | US$69 | US$27 (Pro US$32) | £39.80 | £49 | £9 (US$12) |
| Bumpy arms: two kits | US$74.60 | US$119 | US$44 (Pro US$54) | £67.90 | £85 | £17 (US$23) |
| Chest cream ×1 | US$22.37 | US$49 | US$27 | £24.31 | £39 | £15 (US$20) |
| Chest cream ×2 | US$36.97 | US$79 | US$42 (Pro US$46) | £36.91 | £59 | £22 (US$30) |
| Chest cream ×3 | US$51.57 | US$99 | US$47 (Pro US$54) | £49.51 | £75 | £25 (US$34; Pro US$42) |
| Bald head: gel + scrub | US$38.67 | US$55 | US$16 | £38.40 | £39 | £1 |
| Bald head: wash + scrub + gel + cream (4 items, about 1.1 kg) | US$70.00 | US$119 | US$49 | £63.84 | £89 | £25 (US$34) |
| Dark patches: kojic exfoliator + cream | US$36.97 | US$59 | US$22 | £37.03 | £45 | £8 (US$11) |
| Dark patches: kojic trio | US$52.94 | US$79 | US$26 (Pro US$33) | £49.39 | £59 | £10 (US$13) |
| Flaky scalp: serum + shampoo | US$38.04 | US$56 | US$18 | £36.41 | £42 | £6 (US$7) |
| Flaky scalp: 2 serums + shampoo | US$51.34 | US$79 | US$28 (Pro US$34) | £47.90 | £59 | £11 (US$15) |
| Menopause body: body cream ×3 | US$54.24 | US$79 | US$25 | £50.34 | £59 | £9 (US$12) |
| Menopause body: body cream + urea cream + cleanser | US$53.60 | US$89 | US$35 (Pro US$42) | £49.56 | £65 | £15 (US$21) |
| Redness: two fragrance-free creams | US$37.07 | US$59 | US$22 | £37.15 | £55 | £18 (US$24) |

Break-even rule of thumb: a single 50 ml cream needs a US price of about US$68, or a UK price of about £58, to leave US$45.

## 7. Position by position

### A. Bumpy "chicken skin" arms and legs (keratosis pilaris) — two-step kit
- Product: Glycolic Acid Exfoliating Toner 250 ml used on the body, then the urea and panthenol body cream. Glycolic acid plus a urea moisturiser is an honest match for rough, bumpy skin.
- Demand: Strawberry, about US$1.0M–1.9M a month (estimate), selling one cream at US$65.99.
- Crowding: GB 430, AU 574, US 696. Over the 400 line everywhere, and Strawberry runs it through at least six ad pages (the pages seen in my results show 169 to 1,363 active ads each).
- Margin: only two kits at US$119 gets near US$45, in the US.
- Open angle: Strawberry's ads speak to young women ("okay girls", strawberry legs). I saw no ad in the rows I read aimed at women 45–65 who have hidden their upper arms for decades, or at men. That is a reading of 20 rows per search, not a count.
- Doubts: Selfnamed's label rules say to avoid condition names, so "keratosis pilaris" may not be allowed on the label; the toner is sold as a face product; one brand dominates.

### B. Chest and décolleté lines — peptide cream on a different body area
- Product: Peptide Ageless AM/PM Cream, the same formula as Rosenwyn, sold for the chest.
- Demand: the proven product type is a silicone or collagen chest patch (SiO, Wrinkles Schminkles, Celloa, Queen Tape). Creams sell too: Womaness's best seller is a neck and décolleté cream at US$34.99, and The Ayurveda Experience has run "Neck Glue" for neck and chest wrinkles in GB since 26 Aug 2026.
- Crowding: GB 40, AU 39, US 129. The emptiest position I found.
- Margin: US 3-pack at US$99 leaves US$47. UK does not reach US$45.
- Open angle: every advertiser in the rows I read sells a patch for sleep creases. Nobody sells a daily cream for the chest "above a V-neck" to UK women 45–64.
- Doubts: the proof is for patches, not creams, and the stores are small (US$65k–240k a month). Selfnamed has no chest patch. Same woman as Rosenwyn, so it works better as a second product in the same parcel than as a new brand.

### C. Bald head care kit for men 40–65
- Product: Oil-Free Zinc Face Gel (shine), Icelandic Volcano scrub, 2-in-1 wash, Hyaluronic Acid Face Cream for Men; SPF50 stick in the UK only.
- Demand: BLD BRO, US$90k–165k a month (estimate), 1,435 Trustpilot reviews at 5.0.
- Crowding: GB 223, AU 322, US 661.
- Margin: only a four-item kit at US$119 leaves about US$49, and that is the leaders' top price.
- Doubts: BLD BRO owns the UK (half the GB rows) and sells singles at £25. The category's core product is an SPF moisturiser, which Selfnamed cannot ship to the US and only offers as a stick in the UK. None of these Selfnamed products is made for the scalp.

### D. Dark underarms, inner thighs, elbows and knees — kojic acid kit
- Product: kojic exfoliator, kojic cream, 1% kojic spot treatment.
- Demand: Kaoli, US$480k–840k in Nov 2026 (estimate) on a US$39.99 kojic soap, but that is one month; Strawberry also advertises a cream for dark underarms.
- Crowding: GB 166, US 422.
- Margin: trio at US$79 leaves US$26. Does not reach US$45.
- Doubts: the buyer is mostly younger women, not one of the buyers the client said yes to. Competitor prices are low (soap US$39.99, £14.99). The Selfnamed products are labelled for face and hands.

### E. Flaky, itchy scalp — serum and shampoo
- Product: Scalp Care Exfoliating Serum and Sensitive Scalp Shampoo.
- Demand: Jupiter, US$190k–310k a month (estimate).
- Crowding: flaky scalp GB 278, US 619.
- Margin: best case US$28 in the US.
- Doubts: very close to the scalp scrub the client already ruled out. No anti-dandruff active in either formula. The serum is a rinse-off treatment in a 30 ml bottle.

### F. Dry, itchy body skin in menopause — body cream
- Product: Sensitive Skin Body Cream, urea body cream, Sensitive Skin cleanser.
- Demand: Womaness "The Works" body cream at US$24.99 is its third best seller; Stripes sells a body kit at US$114. No store-level figure for a body cream alone.
- Crowding: menopause skin GB 173, US 573, mostly face products. Plain "itchy skin" is GB 1,958.
- Margin: three-item set at US$89 leaves US$35; UK £65 leaves US$21.
- Doubts: price anchors are low. Both creams contain fragrance. Best seen as a Rosenwyn add-on, not a brand.

## 8. Rejected

1. Redness-prone face cream — rosacea is GB 1,073 and US 2,732, Rosalique leads the UK, and Selfnamed's rules bar the word.
2. Crepey skin body product — GB 4,843.
3. Age spots on hands and face — GB 11,591, US 16,466.
4. Neck cream — GB 3,080, US 6,649; Vibriance and Nachtelle fill the first 20 GB rows.
5. Men's eye bags — eye bags GB 7,164; the men's eye cream contains CBD.
6. Razor bumps and ingrown hairs — GB 1,525 and 1,615, US 3,920 and 3,858.
7. Cracked heels — GB 1,099, and the urea in the Selfnamed cream is the moisturising kind, so the claim would not be honest. No foot cream in the catalogue.
8. Stretch marks — GB 1,319; buyer is pregnant women; only a body oil to sell.
9. Body and back acne — GB 1,740; acne products are not in the US catalogue; acne claims are barred.
10. Underarm odour — the roll-on costs US$12.60 plus US$7.77 shipping against a low-priced category; not counted.
11. Intimate wash, oral care, pet, foot — not in the catalogue.
12. SPF — UK and EU only, no US.
13. Bath salts — 500 g parcel, and magnesium is on the do-not-bring list.
14. Baby range — not a buyer the client said yes to.
15. Anything for Australia, New Zealand or Canada — Selfnamed does not ship there.

## 9. Not checked

- Whether Selfnamed's label check will pass "keratosis pilaris", "bumpy skin", "dark underarms" or "flaky scalp" wording. Their published rules suggest condition names will be refused.
- Meta's ad rules for these condition words.
- Real parcel weights. The bundle shipping tiers are estimates from Selfnamed's weight guide.
- Whether the client can reclaim UK VAT. The UK columns assume not.
- Store estimates for Clearica, The Booty Co., Australian Bodycare, Celloa, Wrinkles Schminkles, Queen Tape, Domepeace, GloMelanin, Rosalique, Wildpier.
- The price of The Ayurveda Experience "Neck Glue" (not in the first 250 products of the store's product JSON).
- Ad counts for Ireland, New Zealand and Canada, and Australian counts for everything except keratosis pilaris, chest wrinkles and bald head.
- A hands position ("ageing hands" returned 1 ad; no better plain keyword tested).
- Whether each Selfnamed product is in stock for the US hub today. I used the catalogue flag only.
- How many of the counted ads are for a different product. The counts are raw keyword matches; I read only the first 20 rows of each.
