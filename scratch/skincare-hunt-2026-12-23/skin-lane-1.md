# skin-lane-1 — problem-first crowding map for skin, body and scalp problems

Run date: 23 Dec 2026 (UTC). Lane: skincare / body-care / scalp-care consumables only.
Nothing was logged into, ordered or signed up for. No client details were sent anywhere.

## Files
- Counts CSV (97 keywords): `/tmp/claude-0/-home-user-NG/7e294311-f113-54e1-bb5f-02ca3c896260/scratchpad/hunt/skin-problem-counts.csv`
- Working files: `hunt/sk/` (`counts.tsv` raw counts, `page1.jsonl` page-1 advertisers, `pj/*.json` store product feeds, `p.py`, `mkcsv.py`)

## Method and limits
- Ad counts: WinningHunter `search_facebook_ads`, `searchkeyword: adtext`, `last_seen_from 2026-11-22`, `last_seen_to 2026-12-22`, `total` field. 100 ad-search calls this run. Screening used `countries: "GB,US"` (a union, so each country is at most that number); the 22 most interesting keywords were then split by country, 15 got an AU count.
- 28 keywords reuse counts from earlier lanes of this same hunt (same window, run 22–23 Dec). They are flagged in the CSV `count_source` column.
- The match is on ad text, so a keyword count includes ads that only mention the word in passing. "hard water" and "boils" are polluted by non-skin ads. Counts drift between runs (keratosis pilaris GB was 430 on 22 Dec, 377 on 23 Dec).
- "US ≤ N" in the CSV means only the GB+US union was pulled.
- Store revenue: WinningHunter `get_store_details` (3 stores) and `search_shopify_stores` (9 calls). All revenue, visit and order-value figures are WinningHunter ESTIMATES. Eight of the nine store searches by brand name returned unrelated stores and gave nothing.
- Prices and bundles: each store's public `/products.json` feed, fetched 23 Dec. Ingredients: product pages fetched 23 Dec.
- Amazon: Alexandria `amazon-com` and `amazon-co-uk` `products/search`, 3 searches only (each response is very large). The UK provider returns no "bought in past month" field.
- Complaint quotes are the excerpts shown in Firecrawl search results on 23 Dec. The full threads were not opened, so wording is as excerpted.
- Total WinningHunter calls: about 112.

## 1. Crowding map (headline rows; full table in the CSV)
Under ~150 ads in GB (split counts): folliculitis 10 · milia 28 · tattoo aftercare 37 · perioral dermatitis 41 · skin picking 47 · fungal acne 54 · oily scalp 59 · keloid 69 · scar cream 72 · hand eczema 91 · ingrown hair 109 · cracked hands 119.
Under ~150 in GB+US combined (so under 150 in each): smelly scalp 0 · swimmers hair 1 · angular cheilitis 4 · scalp acne 5 · dry eyelids 5 · maskne 9 · cracked fingertips 15 · hidradenitis 20 · dyshidrotic eczema 21 · itchy legs 21 · beard dandruff 23 · shaving cuts 30 · prickly heat 33 · ball sweat 33 · chilblains 51 · butt acne 56 · teenage acne 81 · dark inner thighs 100 · smelly feet 100 · skin picking 144.
Middle (150–1,100): perioral dermatitis US 166 / AU 170 · fungal acne US 129 / AU 99 · folliculitis US 211 / AU 134 · scalp psoriasis GB 217 / US 855 / AU 405 · seborrheic dermatitis GB 359 / US 1,039 / AU 467 · hand eczema US 449 / AU 83 · cracked hands US 778 / AU 522 · keratosis pilaris GB 377 · dry scalp 1,074 (GB+US).
Crowded (GB+US): eczema 24,222 · loose skin 10,331 · chafing 9,785 · dandruff 7,445 · razor burn 7,066 · acne scars 5,077 · melasma 3,722 · brittle nails 3,349 · body odor 2,675 · spider veins 2,527 · sun spots 2,252 · hormonal acne 2,013 · vaginal dryness 1,687 · chapped lips 1,341 · cold sores 1,223 · vaginal odor 1,213 · sweaty feet 1,184.

## 2. Proof found (estimates labelled)
| Store | Problem | WinningHunter estimate (30 days) | Hero product and price | Key ingredients (from product page) | Ladder / bundles |
|---|---|---|---|---|---|
| Seb Skincare, sebskincare.com (GB, store opened Dec 2023, 3 products + 1 bundle) | Skin and scalp "prone to seborrheic dermatitis, dandruff & psoriasis" | US$1.25M–2.2M; 216,815 visits Nov 2026; GB 75.4% of visits; order value est. 29.28; 233 active ads; Trustpilot 4.0 (191) | Seb Natural Calming Serum £23 (larger size £40) | Caprylic/capric triglyceride (MCT), squalane, vitamin E, sunflower oil, lavender, tea tree, chamomile and rosemary oils | Soothing Balm £23; Skin Biome Complex (drink) £44; Complete Seb Routine £84 |
| Dermazen, dermazen.co (US) | Same, US | not obtained (store search returned a different store) | Calming Seborrheic Serum US$49.95 / 79.95 | Water, sea salt, xylitol, MSM, urea, niacinamide, colloidal silver, hyaluronate, aloe, grapefruit seed extract, tea tree, rosemary | Face Relief System $99.95; Scalp Relief System $119.89–194.79; Peaceful Skin System $219.79–274.69; shower filter head $139.95 |
| Malezia, malezia.com (US, since Nov 2020, 13 products) | Fungal-acne / Malassezia-prone skin | US$160k–275k (Nov 2026); Oct $241k–352k; Sep $245k–410k; 35,459 visits; US 75.6%, GB 8.4%, AU 5.3%; order value est. $35.86; Trustpilot 3.0 (6) | 5% Urea Moisturizer $28.50 | Ingredient list not captured (page did not render); product names state 5% urea, 10% azelaic acid, 2.5% benzoyl peroxide, MCT oil, BHA/PHA | Core Regimen $71.60; Skin Renewal Trio $74.50 |
| Lissy Skincare, shop.lissyskincare.com (US) | Fungal acne (9 of 20 page-1 ad rows) | not checked | Mandelic Serum 5% $52; ad price $47.95 | not captured | Basics Bundle $96.90; Best Seller Bundle $102; Skin Essentials Bundle $198.05 |
| Conserving Beauty, conservingbeauty.com (AU) | Perioral-dermatitis-prone and sensitive skin (12 of 20 page-1 ad rows) | US$22k–34k; 6,104 visits; AU 50%, US 40%, GB 10% — small | Skin Clearing Gel Moisturizer A$48 | Aloe juice, 20% glycerin, 2% centella, 1% allantoin, squalane; fragrance-free | Super Sensitive Essentials "Eczema + Perioral Dermatitis" A$115; ad price A$105 |
| Amperna, us.amperna.com (AU brand, US store) | Perioral dermatitis ads; ad copy says "Over 80,000 people" (their claim) | not obtained | Pro+ DS Soothing Serum US$50 (100 ml $90) | Lactococcus ferment lysate, urea, panthenol, allantoin, zinc gluconate, copper gluconate, ceramides | Soothing Duo $90; Barrier Boost Duo $94; Soothing Daily Edit $129 |
| Senzio, senzio.store (US, since Jun 2024) | Eczema-prone hands (runs "hand eczema" ads in GB and US) | Whole store US$820k–1.23M; 193,624 visits Nov 2026; US 66%, AU 12%; order value est. $31.32; Trustpilot 4.5 (1,628). Mostly pain balms: the Skin Rescue Balm was only published 6 Nov 2026, so its own sales are unknown | Skin Rescue Balm US$80 | Black seed oil, PEA (palmitoylethanolamide), sunflower seed oil, shea butter, beeswax | single price only |
| AUNU, aunubeauty.com (US, store created Jun 2025, 16 products) | Eczema-prone, "compromised" skin | US$170k–320k; visits 25,443 Nov 2026 (6,186 in Oct); US 98%; order value est. $150; 23 ads | Mānuka Salve $68–72 | Medical-grade mānuka honey, oats, oat kernel oil | Kits $130–450 |
| Dermatology M, dermatology-m.com (GB) | Scalp psoriasis ads | not checked | Softening Scalp Set $65 in feed (£54.17 in ad) | Chinese-herbal creams; not captured | sets $27–125 |
| Blum, us.blum-brand.com | Beard dandruff | not checked | Scrub Reset $39.99 (men's scrub $34.99) | not captured | serum $28.99 |
| Ecloura, ecloura.com | Back and bum acne (20 of 20 GB "back acne" page-1 rows) | not obtained | Bacne Out Bar; ad price £20 / US$18.75. Feed prices 71–113 are in an unconfirmed currency | not captured | lotion, scrubber, bundles |

Amazon US (`amazon-com` search, 23 Dec 2026):
- "seborrheic dermatitis face cream" (122 results): top organic "Seborrheic Dermatitis Face Cream ... MCT Oil, Squalane" $33.99, 2K+ bought past month, 688 ratings; another at $24.99, 1K+; DERMAdoctor 2% pyrithione zinc wash $36, 2K+; Dermaharmony zinc soap $8.97, 4K+. Roycederm kits at $49.95–69.45 show 50+ or no band; a $79.99 trio shows no band. So Amazon buyers mostly pay $20–37; kits over $60 sell slowly there.
- "perioral dermatitis cream" (only 31 results at $25+): no product is built for it. Results are borrowed eczema and seb-derm creams (First Aid Beauty barrier balm $36, 2K+; Avène XeraCalm $38, 1K+; Grahams face & eyelid kit $44.99, no band).
Amazon UK (`amazon-co-uk` search "hand eczema cream", 23 Dec 2026): page 1 is £1.19–£16.93. O'Keeffe's Working Hands 96 g £5.50 with 84,428 ratings; O'Keeffe's Eczema Relief hand cream £6.65 (Amazon's Choice, 47,565 ratings); Nursem Caring Skin Fix £9.99 (1,247 ratings). No monthly-bought figure on this provider. Nothing over £17 on page 1.

Supplier cross-check (from the sibling lane's file `hunt/skin-lane-2.md` and `hunt/skin-supplier-actives.csv`, not re-verified here): Selfnamed unit cost face median US$15.70, body US$12.00, hair US$13.30; UK shipping £9.76 flat under 5 kg; US US$7.77 under 0.5 kg. The catalogue lists MCT (caprylic/capric triglyceride) in 49 products, squalane in 14, urea in 7, a "Sensitive Scalp Shampoo" and a "Scalp Care Exfoliating Serum" (lactic acid #2 of 8, fragrance-free). It lists no piroctone olamine, no sulfur, no mandelic acid. Whether any stock formula is free of the oils and esters that fungal-acne buyers avoid was NOT checked.

## 3. Shortlist (6, ranked). None passes every round-3 rule cleanly; the failing rule is named.

### 1. Flaky, red, itchy face and scalp (seb-derm-prone skin)
- Ads: GB 359, US 1,039, AU 467. Page 1 (GB+US): InnaDerm supplement $49.99 with two front pages ("Gut Skin Journal", "Emily Whitfield MD"), Seb Skincare £23, Dermazen $149.95.
- Proof: Seb Skincare est. US$1.25M–2.2M in 30 days from 3 products, 75% UK. £84 routine. Amazon US 2K+ a month at $33.99.
- Fails: GB count is above 150 and one brand (Seb, 233 active ads) owns the UK. US is contested.
- Complaints: "20 years of it and tried EVERYTHING." https://www.mumsnet.com/talk/general_health/4327433-Seborrheic-dermatitis-arghhh · "Redness patches around eyebrows nose are slightly on beard line ..tried everything finally gonna try some mct oil thanks to this sub." https://www.reddit.com/r/SebDerm/comments/1j4056s/face_seb_derm_what_are_your_symptoms/ · "Tried everything and every product" https://www.reddit.com/r/SkincareAddiction/comments/d1zd0l/personal_eyebrow_dandruff_and_sebhoric_dermatitis/
- Who buys: adults with long-running flakes around nose, brows, hairline and scalp. Seb's site and ads are unisex.
- Buyer the ads ignore (my reading of page 1, not measured): men with beards (beard dandruff has only 23 ads in GB+US, and Reddit beard threads end in "it turned out I had seborrheic dermatitis" https://www.reddit.com/r/beards/comments/13qy6m7/any_tips_for_beard_dandruff/), and the US at a mid price between Amazon's $25–37 and Dermazen's $100+.
- Ingredients that honestly help the look and feel: MCT oil (C8/C10 only), squalane, urea, niacinamide, glycerin, panthenol; salicylic acid to lift scale. Seb's hero is a plain MCT + squalane oil with essential oils. Dermazen's page says the EU banned zinc pyrithione in cosmetics in March 2024 (their statement, not checked against the regulation).
- Claims: see section 5.

### 2. Small itchy bumps that acne products make worse (fungal-acne / Malassezia-prone skin)
- Ads: GB 54, US 129, AU 99 — under 150 in all three. Page 1: Lissy Skincare $47.95 (9 rows), Malezia $71.60 bundle (5 rows), BYBI, Sukoshi, Dermazen.
- Proof: Malezia est. US$160k–275k in 30 days (higher in Sep–Oct), 13 products, 8% of visits from GB. Lissy bundles $96.90–$198.05 (revenue not checked).
- Fails: best-proven seller's bundles are $71.60–74.50 and its order value is est. $35.86, so the US$90+ bundle is not proven at Malezia. Pool size not measured.
- Complaints: "I feel like I have tried EVERYTHING." https://www.reddit.com/r/IAmA/comments/1byki9b/i_am_a_pityrosporum_folliculitis_fungal_acne/ · "Tried everything (nizoral, stridex pads and so much more) and nothing helps. Bumps like these all over my forehead and cheeks" https://www.reddit.com/r/SkincareAddiction/comments/8funbj/ba_3_weeks_to_win_a_battle_ive_fought_for_two/ · "Folliculitis on cheeks & have tried everything." https://www.reddit.com/r/SkincareAddiction/comments/os1zgn/skin_concerns_what_products_do_you_recommend_for/
- Who buys: ingredient-checking skincare buyers, mostly 18–35, forehead, chest and back bumps.
- Buyer the ads ignore (my reading): UK buyers (54 ads; Malezia ships from the US) and gym / sweat-triggered chest and back bumps.
- Ingredients: this buyer shops by what is LEFT OUT (most plant oils, fatty-acid esters, polysorbates). What goes in: urea, squalane, MCT (C8/C10), glycerin, niacinamide, azelaic acid, salicylic or mandelic acid, sulfur.
- Risk: a stock private-label cream is unlikely to be "fungal-acne safe" without an ingredient-by-ingredient check. Not checked.

### 3. Red bumpy rash round the mouth and nose (perioral-dermatitis-prone skin)
- Ads: GB 41, US 166, AU 170. Page 1: Conserving Beauty (12 rows, A$105), Cleure toothpaste $13, Amperna, The Tallowed Truth, Mantleskin.
- Proof: thin. Conserving Beauty est. only US$22k–34k in 30 days. Amperna sells $90–$129 sets and claims "Over 80,000 people" in its ad; its revenue was not obtained. Amazon US has no dedicated product.
- Fails: no seller found making real money from this problem alone. Pool not measured; smaller than items 1 and 4.
- Complaints: "This latest flare up has been going on since late February and I have tried everything from barebones routines to the use of a slew of skincare" https://www.reddit.com/r/SkincareAddiction/comments/gjen2o/skin_concerns_i_cannot_get_my_perioral_dermatitis/ · "I tried everything I saw in threads, all the soaps and creams. I tried creams from my doctor" https://www.reddit.com/r/SkincareAddiction/comments/11jn36d/perioral_dermatitis_success_stories_skin_concerns/ · UK: "As I like to cure things myself naturally, I tried everything, before finally relenting and going to the doctor" https://www.mumsnet.com/talk/menopause/4633378-hrt-and-perioral-dermatitis
- Who buys: women, per the forums found (one Mumsnet thread is in the menopause board).
- Buyer the ads ignore (my reading): UK women, and women on HRT / in menopause.
- Ingredients: a stripped-back fragrance-free routine. Glycerin, centella, allantoin, squalane, zinc, azelaic acid, sulfur. Forum users also switch to fluoride-free toothpaste ("Fluoride-free toothpaste was the only thing that worked" https://www.reddit.com/r/30PlusSkinCare/comments/1e4dbg2/what_caused_your_perioral_dermatitis/), which is what Cleure advertises.

### 4. Cracked, split, itchy working hands (eczema-prone hands)
- Ads: "hand eczema" GB 91, US 449, AU 83; "cracked hands" GB 119, US 778, AU 522; "cracked fingertips" 15 and "dyshidrotic eczema" 21 (GB+US). Page 1 for cracked hands is copy-paste squalane hand-cream dropship pages; for hand eczema it is Senzio ($80), Strawberry (via "Nicole Knows Skin Care") and HarlanMD.
- Proof: Senzio sells an $80 Skin Rescue Balm and runs GB and US ads on it, but it launched 6 Nov 2026 and its own sales are unknown. AUNU (est. US$170k–320k, US) sells a $68 honey salve for eczema-prone skin generally. Skinfix balm + hand cream $70 on Amazon US (no sales band).
- Fails: price proof. Amazon UK page 1 is all under £17 and owned by O'Keeffe's. Cracked-hands ads are already a dropship staple format in the US and AU.
- Complaints: "I have tried everything....and I mean everything...Ive spent a fortune in hand creams and moisturizers, cotton gloves, oils, dish gloves....." https://www.reddit.com/r/SensitiveSkinSurvival/comments/1xar047/chronically_dry_cracked_hands_whats_your_holy/ · "I have incredibly dry hands, to the point where they split/crack over the knuckles and I feel like I have tried everything!" https://www.mumsnet.com/talk/general_health/4763002-help-my-hands-please-pic-included · nurse thread: "tried everything including la mer hand cream" https://www.reddit.com/r/SkincareAddiction/comments/od15of/skin_concerns_nurse_struggling_with_painful/
- Who buys: frequent hand-washers and wet-workers (nurses, lab staff, hairdressers, cleaners, parents), winter sufferers.
- Buyer the ads ignore (my reading): UK (91–119 ads) and named trades; Senzio's page shows older buyers (testimonials aged 34–59).
- Ingredients: urea 5–10%, glycerin, colloidal oatmeal, ceramides, panthenol, petrolatum / dimethicone / beeswax as the seal, shea, niacinamide. Senzio uses black seed oil, PEA, sunflower oil, shea, beeswax.

### 5. Bumps on the bum, thighs and chest (folliculitis-prone body skin, "butt acne")
- Ads: "folliculitis" GB 10, US 211, AU 134 — every one of the 20 US page-1 rows is one seller (Abera Bitter Melon Shower Gel, two pages, linking to Amazon). "butt acne" GB+US 56, AU 41 — Ecloura and its second page "Body Care Journal" (18 of 20 rows).
- Proof: not established. Abera's Amazon sales and Ecloura's revenue were not obtained. Ecloura's ad price is about £20 / $18.75 per bar.
- Fails: no proof of a $50+ sale. Body acne overall is crowded (GB 1,740, back acne GB 1,006, Ecloura owns page 1).
- Complaints: "I am embarrassed to wear a bikini or even take my clothes off because of it." https://www.reddit.com/r/SkincareAddiction/comments/1ka48td/acne_butt_acnefolliculitis_help/ · "i am sick of dealing with this butt acne/roughness and the massive confidence loss during swimsuit season or sex. ... I've tried everything." https://www.reddit.com/r/SkincareAddiction/comments/17fec01/acne_how_do_i_get_rid_of_butt_acne_and_roughness/ · "I've had terrible folliculitis on my upper thighs for YEARS. I tried everything: panoxyl, amlactin, turmeric spray, alcohol wipes, glycolic" https://www.reddit.com/r/SkincareAddiction/comments/k0wwzg/skin_concerns_my_cure_for_chronic_resistant/
- Who buys: women 20–40 before holidays; gym-goers and cyclists.
- Buyer the ads ignore (my reading): UK (10 ads for folliculitis) and exercise-triggered cases ("Exercise induced butt acne" thread https://www.reddit.com/r/30PlusSkinCare/comments/1mjm1o4/exercise_induced_butt_acne/).
- Ingredients: salicylic acid, glycolic / lactic acid, hypochlorous acid spray, sulfur, urea, niacinamide. Benzoyl peroxide is the forum standard but is a drug active in the US and, as I understand it, not permitted in UK/EU cosmetics (not checked).

### 6. Itchy flaky beard (beardruff)
- Ads: GB+US 23 (GB page had 3 rows), AU 4. TryBlum $39.99, Warlord, Braw Beard £50.99, Beardbrand $29.
- Proof: not checked. Prices on page 1 are $29–$51.
- Fails: ticket too low for $60 left per order unless sold as a routine; proof missing. Best used as an angle inside item 1, not alone.
- Complaints: thread titled "Tried everything, still flakes" https://www.reddit.com/r/BeardAdvice/comments/1hekd2u/tried_everything_still_flakes/ · "I've been having severely dry and irritable skin under my beard for more than a year. I've tried different routines and products and it only takes a couple weeks of growth then my skin gets flaky, itchy, and unmanageable." https://www.reddit.com/r/BeardTalk/comments/o5zpni/beard_dandruff_and_dry_skin/
- Ingredients: as item 1 (MCT, squalane, salicylic acid wash); avoid ordinary beard oils (a Reddit user reports improvement after "I stopped putting oil on my beard").

## 4. Money (my arithmetic from the sibling lane's supplier figures; not verified here)
A three-item routine from Selfnamed at about US$12–16 a unit is US$36–48, plus £9.76 UK shipping (about US$13 at the sibling lane's rate) = about US$49–61 landed. Sold at Seb's £84 (about US$112) that leaves about US$51–63 before ads and payment fees; at a US$99.95 kit (Dermazen's entry price) with US$7.77–9.80 US shipping, about US$42–56. That is at or just under the US$60 target. A single £23–£40 bottle does not pass. An oil-only serum like Seb's hero (MCT + squalane) may cost less than a cream, but no supplier price for one was found in this lane.

## 5. Claims limits (general regulatory position as I understand it; not legal advice and not checked against MHRA/FDA text in this run)
- UK: naming a medical condition together with "treats", "heals", "cures", "clears", "relieves" or "anti-fungal" presents a cosmetic as a medicine. That covers eczema, seborrheic dermatitis, psoriasis, rosacea, perioral dermatitis, folliculitis, acne and fungal claims. The wording actually used by the UK market leader on its product pages is "For Skin & Scalp Prone To Seborrheic Dermatitis, Dandruff & Psoriasis" and "Formulated for skin prone to ..." (Seb Skincare feed, 23 Dec 2026). Safer still: describe the look and feel — "flaky, red-looking, itchy-feeling skin around the nose and brows", "calms the look of redness", "comforts dry, cracked-feeling hands", "suitable for eczema-prone skin".
- US: a product claiming to treat dandruff, seborrheic dermatitis, psoriasis, eczema or acne is an over-the-counter drug and needs a monograph active (for example pyrithione zinc, salicylic acid, coal tar, colloidal oatmeal, hydrocortisone, benzoyl peroxide) and drug labelling. Amazon listings in this run do exactly that ("Pyrithione Zinc 0.1% Treatment", "Hydrocortisone 0.75%"). A cosmetic must stay with "-prone", "appearance of", "feel of".
- Selfnamed's own label rules (from the briefs): no treat/heal/cure, and avoid naming acne, eczema, rosacea, psoriasis on the label. The condition word could then only appear in ads and on the site, where Meta's health-claim and personal-attribute rules also apply (do not address the viewer as having the condition).
- Before/after imagery of a medical condition is a further risk on Meta. Not checked.

## 6. Rejected and why
- Seen-it or staple: keratosis pilaris (GB 377, excluded KP kit), strawberry legs (Strawberry owns; est. US$1.0M–1.9M, earlier lane), dark inner thighs / knees / underarms / neck / lips (kojic and turmeric soap; kojic GB 1,392), bald head (excluded), under-breast sweat (295 ads, one liner brand; skin-fold cream excluded), faded tattoo (723, copy-paste dropship pages), scalp scrub for scalp psoriasis (BeKynd; scalp scrub excluded), nail and toenail items, skin tags.
- Crowded: eczema 24,222 · loose skin 10,331 · chafing 9,785 · dandruff 7,445 · razor burn 7,066 · acne scars 5,077 · melasma 3,722 · brittle nails 3,349 · body odor 2,675 · sun spots 2,252 · hormonal acne 2,013 · vaginal dryness 1,687 · chapped lips 1,341 · cold sores 1,223 · sweaty feet 1,184 · dry scalp 1,074 (all GB+US); plus earlier-lane GB counts: age spots 11,591 · eye bags 7,164 · cellulite 5,363 · crepey skin 4,843 · psoriasis 4,005 · itchy skin 1,958 · body acne 1,740 · ingrown hairs 1,615 · razor bumps 1,525 · cracked heels 1,099 · rosacea 1,073 · stretch marks 941.
- Scalp-psoriasis-prone flakes: GB 217, US 855, AU 405. Over the ad limit in all three, the only $50+ seller found sells Chinese-herbal sets, and the honest actives (salicylic acid, coal tar) are drug claims in the US.
- Cracked mouth corners (angular cheilitis): 4 ads, all a supplement advertorial. No lip product seller, no proof, and it is an infection-type claim.
- Not a consumable or not skincare: smelly feet (socks, 19 of 20 rows), sweaty feet (socks), thigh chafing (shorts), hyperhidrosis (device), tattoo aftercare (numbing cream is a medicine).
- Anti-ageing, excluded by the client: tech neck, hand ageing (216), "ozempic face" (186), large pores (185).
- Intimate: vaginal odor 1,213, vaginal dryness 1,687 (crowded; arousal/intimate serum already seen).
- Scars: scar cream GB 72, AU 17, but page 1 is a fake-doctor dropship page ("Dr. Alexander Bennett", 14 of 20 rows) and a mother-and-baby brand at $34. Keloid GB 69. No $50+ proof found; "scar" removal claims are medicinal.

## 7. Not checked
- Low-ad problems with no seller proof gathered (count-only calls, page 1 not pulled): milia (GB 28, AU 187), skin picking (GB 47, AU 72), teenage acne (81 GB+US, AU 40), hidradenitis (20; AU 5), dyshidrotic eczema (21; AU 15), cracked fingertips (15), itchy legs (21), chilblains (51), prickly heat (33), ball sweat (33), scalp acne (5), dry eyelids (5), smelly scalp (0), swimmers hair (1), maskne (9), shaving cuts (30), whole body deodorant (170), sebaceous filaments (308).
- Not searched at all: hard-water skin as its own keyword set (the one keyword tried is polluted), gym / athlete skin, post-pregnancy skin, bruising-prone skin (excluded), nail damage after gels, menopausal itch beyond the earlier-lane "menopause skin" count (GB 173, US 573).
- Revenue for Dermazen, Amperna, Lissy, Ecloura, Blum, Dermatology M, InnaDerm, Abera: not obtained.
- Amazon monthly sales for hand creams (UK provider has no such field), folliculitis washes, fungal-acne products, beard products, scar gels: not checked.
- AU counts for most keywords; US split for keywords shown as "≤".
- Pool sizes (how many people have each problem): no prevalence source was pulled.
- Whether these appear on dropship "winning product" lists: one web search returned nothing relevant; treat as not checked.
- TikTok Shop and Google ad presence: not checked.
- Supplier fit (a formula that matches each problem, its price, and "fungal-acne safe" composition): not checked in this lane; see `hunt/skin-lane-2.md`.
- The regulatory section is not checked against primary sources.
