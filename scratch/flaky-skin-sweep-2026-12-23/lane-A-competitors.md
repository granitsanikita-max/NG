# Lane A — competitor census & saturation (run 23 Dec 2026) — WORKING NOTES

Method: WinningHunter search_facebook_ads, searchkeyword=adtext, last_seen 2026-11-22..2026-12-23, relevance sort, 20 rows/page.
Caveat found: 20 rows per page (not 40). Read page 1 (20 rows) per keyword/country; for "seborrheic dermatitis" also ran a 4-country
band sweep by page-active-ads (min/max_active_ads) to enumerate advertisers. Keyword match is loose for long copy (some matched ads
don't contain the phrase in `copy`), so totals overstate.

## Inline results not saved to file (noted by hand)
- beard dandruff AU total 4: Sheopal's India (592 page ads, INR 599 beard oil, AU/CA) x2; SKOL BEARD CO (221 ads, AU/NZ, xmas kit) x2
- beard dandruff CA total 2: Sheopal's India x2
- eyebrow dandruff GB+US+AU+CA total 4: Antati (CA/LB, eyebrow gel $30.20) x2; Abera Sebum Ecze Cream (US, 12 page ads, started 2026-11-30, links to Amazon B0H39762YS + aberacosmetic.com) x2
- "scalp serum flakes" 4-country total 0
- beard flakes 4-country total 23: Seb Skincare 10 of first 20, InnaDerm 6, BEARDO, Thegroominglabco, Craftivon-shop, Benji 1 each
- malassezia 4-country total 612 (first 20: BeKynd Beauty 11, Seb 3, Malezia 3, Skynbio 1, Pilgrim 1, TheManCompany 1)
- MCT oil (niche SK) 4-country 492: first 20 all Glov Beauty astaxanthin capsules / Ancestral Cosmetics body oil — no seb-derm skin use seen
- seb derm band sweep (4 countries, phrase "seborrheic dermatitis"): pages>=20 ads total 1097; bands: 5-19 ads:35 | 20-45:24 | 46-90:76 | 91-160:116 | 161-243:88 | 245-547:387 (TryCalvris all 20 top rows) | 549-1035:395 (MooGoo, GQ editorial, Daily Wellness Journal=blepharitis) | 1037-4510: 4 (MooGoo, Blood Sugar Balance Community)

## Seb Skincare get_store_details (WinningHunter, estimates)
- GB, Ellesmere Port. 3 products. Shop created 2023-12-05 (shop_created_at 1701785574000). Currency GBP.
- 30d revenue est US$1.25M–2.2M (Nov 2026); Sept 2026 est $420k–780k. 1-day est 45k–79k.
- visits: 2025-12 154,947; 2026-01 210,583; 02 200,970; 03 164,781; 04 153,398; 05 200,440; 06 209,722; 07 189,117; 08 159,336; 09 91,963; 10 264,551; 11 216,815
- top countries visits: GB 75.42%, US 7.22%, ES 6.85%, IN 2.55%, DE 2.37%
- AOV est 29.28 (GBP presumably). ships_to list in metadata: AT AU BE BG CH CY CZ DE DK EE FI FR GB HK HR HU IE IL IT JP KR LT LU LV MT MY NL NO NZ PL PT RO SE SG SI SK (no US, no CA in that list)
- prices: Calming Serum 23.00, Soothing Balm 23.00, Skin Biome Complex 44.00 (published 2026-10-31)
- apps: Attentive, Bundler, GoAffPro, Klaviyo, Loox (reviews), Replo, Seal Subscriptions, UpCart, TikTok
- Trustpilot (WH sync to 2026-11-16): rating 4, 191 reviews; 40 negative, 30 replied, reply rate 75%, avg 7.07 days.
  complaint themes (WH gap analysis, count of reviews): Product worsens skin condition 9; poor/unresponsive customer service 3; delivery delays 3; refund problems 3; ineffective despite prolonged use 3; fake or censored positive reviews 2; oily residue/texture 2; strong smell 2; high price vs cheaper alternatives 2; benefits only temporary 2; inconsistent batch quality 2; potency declined vs earlier purchases 2; unexpected subscription charges 1; requires frequent reapplication 1
- page active ads 244; growth fields on ad rows: 1m=164, 3m=92 (meaning unclear: prior counts?)

## Raw per-keyword advertiser listings
See /tmp/claude-0/s/723280983650/scratchpad/seb/A/allkw.txt (page-1 rows per keyword/country) and allbands.txt (band sweeps).

## Ad counts (total field), 22 Nov–23 Dec 2026
keyword | GB | US | AU | CA
seborrheic dermatitis | 381 | 1106 | 470 | 499
seb derm | 20 | 60 | 38 | 33
dandruff | 1328 | 7287 | 3660 | 3869  (US/AU/CA page 1 = Indian brands TheManCompany, Pilgrim, Plix, Derma Co, Mamaearth mis-targeted; GB = Jovees, Goodsgoo/Buttebuy/Shkjens/Cecurpo sulfur-shampoo drop stores, Sans Ceuticals, Nizoral via Amazon influencer)
flaky scalp | 291 | 626 | 342 | 428 (Boots/Vichy Dercos, MooGoo lead)
itchy scalp | 506 | 998 | 298 | 342 (GB p1 = 20/20 Cornish Seaweed Bath Co; US = Dermeleve, Plix, Mikokos)
scalp psoriasis | 236 | 989 | 405 | 803 (Doriela spray US/CA; BeKynd scrub AU/US/CA; GB = Dermatology M, Smiles And Joys, Hune Wellness)
beard dandruff | 13 | 20 | 4 | 2 (GB all Braw Beard; US Warlord, Beardbrand, TryBlum 8, Octaskin)
beard flakes (4 countries combined) 23; eyebrow dandruff (combined) 4; malassezia (combined) 612; "scalp serum flakes" 0

## GB "seborrheic dermatitis" split by page size (381 total)
pages with 1-92 ads: 18 ads (Gut Skin Journal→InnaDerm, Skincare By Dr V £44 scalp exfoliant, Orising, Bella Carter/selorashop, Diane Ellington/dorevielle)
pages 95-415: 335 ads (first 20 asc: InnaDerm 6, Seb Skincare 5, learndigital.shop 5 [course, noise], Lauren Collins/trynaturesheal 2 [oregano softgels], The Black Hair Care Journal→montosero.com "Restore" $49.99 2)
pages 417+: 11 (TryCalvris)
## AU (470): pages 1-243: 79 (19/20 Seb Skincare); 417-1035: 35 (TryCalvris 12, MooGoo 8)
## CA (499): pages 1-243: 96 (Seb 15/20, Stank Products 4, Bea's Bayou 1)

## Store data (WinningHunter search_shopify_stores / Explore Shops, 23 Dec 2026) — ALL revenue/visits are tool ESTIMATES
domain | HQ | est 30d rev US$ | visits Nov-26 (trend) | AOV est | active ads (history) | ad countries | top visitor countries | Trustpilot | hero + price | shop created
calvris.com | US | 90k–145k | 20,001 (Jun 56,753; Jul 39,653; Aug 42,641; Sep 35,308; Oct 35,326) m1 -43% | 29.1 | 297 (May 386, Jun 179, Jul 383/345/317, Sep 193, Oct 269, Nov 297); ad rows show 416 on page | NZ197 AU190 CA190 IL190 US190 GB144 BE140 IT136 | US75 GB20 DE5 | 4/364 | Beard Recovery Cream $44.99; scalp relief balm $44.99; flake-free duo | 2025-06
innaderm.com | US | 80k–150k | 15,319 (Sep 6,079; Oct 13,855) | n/a | 95 (Oct 64, Nov 82, Dec 95) | US84 GB10 | US100 | none | 1 product: gut-skin supplement $49.99 | 2024-05
trynewaura.com | US | 9k–15k (looks low vs 402 ads — my remark) | 16,728 (Sep 34,140; Oct 39,901) | 36.9 | 402 (May 28, Jun 71, Jul 161/118, Sep 198, Oct 235, Nov 402) via pages Robert's Skincare Blog 179, Thefungalskinlab 170, Dr. Michael Kracin 26, Try New Aura 8, Dandruff Tips For Men 6 | AU/CA/CH/NZ/US 364, GB134, IE131 | IN100 (odd) | 4/141 | Anti-Fungal Beard Cream $55 (handle seborrheic-dermatitis-cream); Relief Cream $55 | 2025-04
dermgentle.com | US | 40k–75k | 6,098 (Jun 2,564 → Oct 6,916) | 40.6 | 44 (Sep 26, Oct 26, Nov 44) | US only | US100 | 0 | Seborrheic Face Cream $39.99; Cleanser $29.99; Scalp Serum $39.99 | 2022-03
dermazen.com | US | 420k–630k | 71,325 m1 +33% m3 -10% | 0 | 177 [US25] | US | US76 IN4 GB4 ES4 | none | Calming Seborrheic Serum $49.95; Scalp Therapy Shampoo $49.99; Soothing Malassezia Moisturizer $34.95; system $149.95 | 2020-10
roycederm.com | US | 410k–700k | 66,112 m1 +85% m3 +33% | 24.3 | 98 [US87] | US | US70 CA10 IN7 ES5 | 0 | Tea Tree Oil Soap $21.95; Antifungal Soothing Care Cream $22.95; Skin+Scalp relief trio $64.46; 70 products (broad antifungal) | 2024-05
moogoo.com.au | AU | 2.3M–4.2M (whole 163-product range) | 370,661 m1 +13% m3 +28% | 45.1 | 1030 [US416 AU415 CA415 NZ415] | AU93 US3 GB1 | 3.5/30 | Pink Flake Free Anti-Dandruff shampoo A$22.50; Milk Shampoo A$19.50 | 2022-08
celsiusherbs.com | US | 210k–360k | 43,800 | 0 | 34 [US6] | US78 | 3/12 | dermveda Psoriasis & Seborrheic cream $26.89 | 2021-01
harlanmd.com | US | 500k–850k | 127,372 m1 +79% | 67 | 47 [US44] | US38 GB13 CA7 | SmartLotion Eczema Cream $44, 2-pack $79, 3-pack $104 (eczema/seb derm adjacent) | 2021-01
grahamsnatural.co.uk | GB | 90k–175k | 14,251 | 45.3 | 76 [AU67 NZ67] | GB73 US27 | 2.5/4 | Face & Eyelid Eczema Cream £19.99 | 2019-01
Not found by Explore keyword: bekyndbeauty, tryelvara.

## Seb Skincare ads (WinningHunter; landingurl=sebskincare.com, last seen 22 Nov–23 Dec: total 131 ads; page shows 244 active; brief said 333 for keyword "seb skincare")
Country targeting in the 20 longest-running rows: AU 20, CA 20, NZ 20, US 20, GB 13. Every sampled ad targets AU+CA+NZ+US; most also GB. Visits are 75% GB (est).
"total_eu_views/adspend" = EU+UK transparency reach only (WH estimate of spend).
Top ads by WH rank (get_store_top_ads):
1. started 2026-06-24, video, 3,636,422 EU/UK views, est spend 40,000.64 — "Stop Feeding the Yeast. Start Seeing Results." copy: "Many conventional moisturisers contain ingredients that feed Malassezia yeast... 4,800+ five-star reviews. 30-day money back guarantee."
2. 2026-07-02, dco, 425,019 views — "Still Treating It Like Dry Skin?" "Over 5,000 5-Star Reviews"
3. 2026-07-13, dco, 1,942,828 views, est spend 21,371 — "Soothe Itch, Calm Flakes, Feel Good" "You thought it was just dryness, but it turns out Malassezia was behind the flakes."
4. 2026-08-27, video (AU/NZ/US/CA only, no view data) — "Still scratching your beard?" "Beard Flakes isn't just about dry skin — it's a sign your microbiome is out of balance."
6. 2026-08-25, video, 1,394,685 views, est spend 15,341 — "The Reason Nothing Has Worked. Until Now."
7. 2026-06-30, video, 388,221 views — "It's Not Just Dry Skin"
8. 2026-06-09, dco, 566,707 views — "Don't Buy This (Unless You Want Relief)"
10. 2026-04-12, image — "Try Seb for £20 Today" (auto discount)
12. 2026-07-02, image, 263,242 — "Just Restocked. 4,800+ Five-Star Reviews." "visible improvements in as little as 7 days... 30-day money back"
13. 2026-09-05, image, 525,846 — "Calm Redness & Flakes Naturally" "Flakes around your nose?"
Oldest still live: 2026-03-15 image "Flakes Down. Comfort Up." (87,304 views).
Other live angles: "Nothing Worked. Then They Found Seb." (home remedies list), "6,600+ 5-Star Reviews." (landing /pages/calming-skin-serum), "It's Not Your Beard. It's What You Put On It.", "Balance Your Scalp, Naturally" (tea tree, lavender), "Still Flaking? This Was Made for You." (shirt you stopped wearing), Black Friday BOGO (20–30 Nov), Skin Biome Complex drink "Save 20% with a monthly subscription" (from 22 Nov).
Review-count claims in ads (their claim): 4,800+ → 5,000+ → 6,600+ five-star reviews.

## TikTok / Google ads (WinningHunter, 23 Dec 2026)
search_tiktok_ads "seborrheic dermatitis" US,GB,AU,CA, 22 Nov–23 Dec: total 0 (tool responded; zero rows).
search_google_ads "seborrheic dermatitis" same window, all countries: total 172; first 30 rows = laevia.it (IT), pisfitness.com (EU), dogncat.pe, soteriskin.com (US, 2 ads), danishskincare.dk, harlanmd.com (US 1), dogsuppy.it, alliumcapilar.com (CO). None of the Meta seb-derm sellers in the first 30. Pages 2–6 not read.

## Price ladders
curl /products.json: sebskincare.com, trynewaura.com, roycederm.com returned a "Verifying your connection..." bot check; calvris/dermazen/dermgentle returned local_rate_limited. Not bypassed. Prices in the table are from WinningHunter store rows / ad rows.
Seb PDP via Firecrawl scrape 23 Dec (https://www.sebskincare.com/products/calming-serum): sizes 50 ML and 100 ML ("Best value"); one-time "$53.00", subscribe save 10% "$47.70" (currency symbol as served to the scraper; not GBP; size selected unclear); "Discounts automatically applied at checkout"; "30 day money back guarantee"; "Free UK shipping on orders £34+"; Loox widget "7,747 Reviews 4.9"; ingredients: Caprylic/Capric Triglyceride (MCT), Squalane, Tocopherol, Helianthus Annuus oil, lavender, tea tree, chamomile, rosemary oils; "100% Natural 70% Organic", "Made in the UK"; claim line "For Skin & Scalp Prone To Seborrheic Dermatitis, Dandruff & Psoriasis" and "The ultimate ally against seborrheic dermatitis, dandruff, and psoriasis."
WH: serum £23 (ad prices seen 20 / 23 / 27.95 / 31); Trustpilot reviewer states "£34 per 100ml".

## Trustpilot (Firecrawl scrape of https://uk.trustpilot.com/review/sebskincare.com, 23 Dec 2026)
205 reviews, TrustScore 3.8; "174 reviews in the last 12 months"; company replies to most. (WH sync to 16 Nov said 4.0 / 191.) Calvris shown as 4.1 (389) in "People also looked at".
Quotes:
- "At £34 per 100ml, consumers are paying a premium for a wellness-led skincare product rather than a clinically established treatment. Do yourself a favour go to boots get something containing ketoconazole for around £7" https://uk.trustpilot.com/reviews/6b2a3b466d9ad2191d8f4573 (22 Dec 2026)
- "It did nothing to improve my condition, so I reached out to Seb Skincare for help. I didn't hear back, but the promotional emails kept coming." https://uk.trustpilot.com/reviews/6b2823003a4f2bbb17536196 (20 Dec)
- "Made a purchase during black Friday expecting to receive the promotional offering of a free second product... due to ordering with a subscription plan I would not receive the free product" https://uk.trustpilot.com/reviews/6b2565473334175a20e80cc2 (27 Nov)
- "mediocre already existing product claiming to be a unique cure, buys comments for their ad placements" https://uk.trustpilot.com/reviews/6b2502c50023d307272f9a16 (17 Dec)
- "I do need to use it daily, it only takes 4-5 days before it's back if I stop but whilst in use I have zero complaints" https://uk.trustpilot.com/reviews/6b243842a1ca55fee1a6b518 (17 Dec, positive)
- "it's good at keeping scalps moist for about an 1/2 hour max" https://uk.trustpilot.com/reviews/6b2088910a37f1d8d2577d65 (15 Dec)
- "The product immediately made irritation worse. I emailed for 30 day free return offer and have so far been ignored." https://uk.trustpilot.com/reviews/6b1c297652abcb9be11e8d36 (11 Dec)
- "My GP originally prescribed an antifungal cream containing steroids, but unfortunately, it made my condition worse... I started using SEB Skincare, and the difference has been incredible." https://uk.trustpilot.com/reviews/6b0def8f287acd3469111da6 (30 Nov, positive)

## Amazon (Firecrawl Alexandria amazon-com / amazon-co-uk products/search, 23 Dec 2026; top 10 non-sponsored; UK returns no bought-in-month or brand field)
US "seborrheic dermatitis cream" (189 results): B0D8RNX734 Seb Derm Face Cream w/ MCT oil + squalane $33.99, 2K+ bought/mo, 4.4/688; B01FO1IT02 $11.89 4.2/6,886; B0HRKPZC9M $24.99 1K+ 4.8/66; Roycederm B09Y279LYK $28.95 4.3/1,788; B0GV1KFC3Q $31.99 300+ 4.5/656; B0C8BHM75Y $21.99 4.3/1,064; B0GGZZVHY1 $16.99 400+; Roycederm B0FDT97MXD $36.95 300+ 4.2/1,229; tagrid ZPT 0.1% $31.99.
US "seborrheic dermatitis face" (244): same leaders + DERMAdoctor 2% ZPT wash $36 2K+; Dermaharmony ZPT soap $8.97 4K+ 4.4/7,079.
US "MCT oil seborrheic dermatitis" (72): B0D8RNX734 2K+; B0DBSWLKXV MCT Scalp Moisturizer (Dermazen per web search) $27.96 900+ 4.4/326; Dermazen Overnight Calming Serum B0B8TGMSQX $37.46 1K+ 4.2/930; B0F53W68L1 scalp serum $23.99 600+; RoyceDerm spray $22.95 600+; food MCT oils 7K–10K+ (not skin-specific).
US "dandruff scalp serum" (1,000+): Shea Moisture $12.97 2K+; Dove $12.97 3K+; Vichy Dercos $48.99 1K+; Head & Shoulders Royal Oils $13.30 5K+ (21,484 ratings); Jupiter $32 800+; tea tree spray $17.99 10K+.
US "beard dandruff" (1,000+): Nizoral 1% keto $16.88 100K+ (114,890 ratings); CeraVe anti-dandruff shampoo $9.97 40K+; Viking Revolution $18.99 5K+; Every Man Jack 2–3K+; OneDTQ beard wash $22.66 400+.
UK "seborrheic dermatitis cream"/"face": £13.99 (4.5/73), Sebclair £13.41 (4.4/1,914), £19.99 (4.6/223), RoyceDerm £24.95 & £29.00 (4.3/290), ISDIN Nutradeica £21.86 (4.4/4,767), £13.99 (3.9/165), Clever Soap piroctone face wash £9.99 & cream £7.99, antifungal cream £9.38 (4.6/663).
UK "MCT oil seborrheic dermatitis": only food-grade MCT oils (£7.95–£29.99) — no skin-specific MCT product in top 10.
UK "dandruff scalp serum": Nizoral leave-in £7.99 (4.5/1,035), E45 £13.75, H&S DermaXPro £6.66, Australian Bodycare £9.99 (5,523), Minimalist £11.99, Nature Spell £5.99, Kérastase £37.72, Maria Nila £32, Aveda £32.25.
UK "beard dandruff": L'Oréal Men Expert £5.49 (12,752), Bulldog £3.99/£3.50, Seven Potions £10.99, Horace £11.90 — generic beard care, no seb-derm-specific product.

## Web search (Firecrawl, 23 Dec)
"seborrheic dermatitis serum MCT oil brand buy": Dermazen (Amazon + own site), Octaskin blog, r/SebDerm MCT threads, Etsy MCT scalp oils ($18–23), clearseb.com guide, flapen.com "MCT oil for scalp Amazon US $53K/mo, -26.5% 90-day growth" (third-party estimate, not verified).
"dandruff face cream seborrheic dermatitis UK": eBay/Amazon UK generics, Roycederm, Biotrade Sebomax, ISDIN. No UK DTC brand other than Seb surfaced.
