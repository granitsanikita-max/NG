# lane-us-suppliers — Blanka + Supliful first, US launch (23 Dec 2026)

Verdict: NOTHING passes all six rules. Nearest = men's face-care kit from Blanka's men's line (fails rule 5 as evidenced, plus "real problem" and anti-ageing-overlap doubts).

## Method / sources
- Catalogue: skin-supplier-actives.csv (checked 23 Dec). Re-fetch of blankabrand.com/products.json FAILED this run (HTTP 429 "local_rate_limited", then a "Verifying your connection" bot page; Firecrawl scrape was denied by the permission classifier). Not worked around. Blanka rows therefore = CSV as of earlier today.
- Supliful: fetched supliful.com/catalog/10-percent-niacinamide-serum (HTTP 200). Price is a "View price" button linking to /auth. No $ figure in page. Two web searches found no public Supliful unit price. => price not public, nothing estimated.
- Meta ad counts: WinningHunter search_facebook_ads, searchkeyword=adtext, one country, last seen 2026-11-22..2026-12-22. Log: us/counts.log
- Stores: WinningHunter list_market_stores market 2168208 "Men's Grooming" (Nov 2026, estimates), get_store_details kizenskincare.com, search_shopify_stores keyword "glycolic acid".
- Amazon US: alexandria amazon-com products/search "glycolic acid serum", beauty, min_price 40, best-seller sort.
- ~33 WinningHunter calls used.

## US ad counts this run (30d)
glycolic acid 4,258 | beard oil 1,326 | beard care 1,172 | beard kit 184 (Best Beard Stuff 20/20 page-1 rows, growth kit) | beard itch 17
men's skincare US 211 / GB 191 / AU 208 | skincare for men US 74 | face wash for men US 7 (all Indian brands)
tanning drops 186 | self tanner 1,312 | oily skin 2,060 | curl cream 931 | niacinamide serum 291 | snail mucin 814 (COSRX 12/20)
pdrn 22,382 | dark spot serum 381 (Arencia Global 19/20, Amazon link) | dark underarms 381 (Chemist At Play 18/20, INR) | intimate brightening 13 (Mesoderm RX 12/13)
goat milk soap 149 (Goat Milk Stuff 10/20, $6.29 bar)

## Men's Grooming market (WH estimate, Nov 2026, 2,243 stores, US$75.7M, top3 11.7%)
Forge Men store.try-forge.com $4.75M (-66.8% vs Oct), avg price $76.83, 210 avg daily ads, bestsellers Rejuvenating Tallow Balm / Revitalizing Serum / Purifying Face Wash
The Beard Struggle $1.65M, 1,917 ads | The Beard Club $1.65M, 1,004 ads (growth) | Badass Beard Care $1.6M (+78%), 99 ads | bestbeardstuff $1.575M, 595 ads (growth) | Fable Beard Co $1.375M (+181%) | Live Bearded $825k, 185 ads, bestseller Complete Beard Kit
Men's Care > Hair Care: Brickell Men's Products $1.2M
KIZEN (Suntory) kizenskincare.com: est $80–140k/30d (Nov), $128–224k (Sep); 5 products; Complete Facial Moisturizer $90 /100 ml, $25 /20 ml; 227 page ads; 92% US visitors.
Men's skincare page-1 advertisers: US = LAB SERIES 8, KIZEN 8, Dogface4Men 4 ; "skincare for men" US = Jackfir 9, The Grey 3 (98 page ads), Brickell 1 (83 page ads). GB = The Buff Co 11, Quivy tallow balm 8, BAZ & CO 1. AU = Mr Jones Skincare 11 ("the six pack" A$270, 102 page ads), Bondi Skin Co 5 (kits), Above The Collar 3, Zea 1.
Live Bearded Complete Beard Kit (wash, conditioner, oil, butter): $69 (was $79); kits collection $69–90 (search snippet of livebearded.com, 23 Dec).
Trustpilot snippets: Forge Men 4.4–4.5, 2,306–4K reviews; category page shows a review titled "Absolutely TERRIBLE customer service" (https://www.trustpilot.com/categories/health_and_beauty_shop?page=55); "Users describe mixed interactions with order processing" (https://uk.trustpilot.com/review/try-forge.com?page=10). The Beard Struggle 4.7, 3,000+; "some liquid bottles occasionally leaked or spilled" (https://ca.trustpilot.com/review/www.thebeardstruggle.com?page=3). These are Trustpilot AI-summary lines, not customer quotes.

## Amazon US, glycolic acid serum at $40+ (best-seller sort)
PCA Skin Nutrient Toner $46, 2K+/mo, 1,955 ratings | Murad Rapid Dark Spot Correcting Serum $88, 3K+/mo, 2,321 | LRP Glycolic B5 Dark Spot Serum $44.97, 1K+/mo, 2,571 | Sunday Riley Good Genes $85, 2K+/mo. All prestige/derm brands, face dark-spot / anti-ageing use.

## Kit maths (Blanka unit prices from CSV + $9.99 US shipping; plan fee $39/mo extra = $1.30/order at 30 orders)
Men's 2-piece: Kale Face Cleanser 19.10 + Men's Face Moisturizer 24.00 = 43.10 +9.99 = 53.09 landed -> retail 113.09 for $60 left
Men's 3-piece budget: Kale Cleanser 19.10 + Oil Control Hydrator 9.20 + Glycolic Acid Serum 16.30 = 44.60 +9.99 = 54.59 -> 114.59
Men's 3-piece men's line: cleanser 19.10 + moisturizer 24.00 + Men's Under Eye Cream 24.20 = 67.30 +9.99 = 77.29 -> 137.29
Beard: Foaming Beard Wash 10.40 + Beard Oil 10.20 + Beard Butter 10.20 = 30.80 +9.99 = 40.79 -> 100.79 (Live Bearded 4-piece is $69)
Dark-area duo: Glycolic Acid Serum 16.30 + Niacinamide Vitamin Boost Serum 18.10 = 34.40 +9.99 = 44.39 -> 104.39
Tan duo: Tanning Drops 19.90 + Tanning Mousse 20.60 = 40.50 +9.99 = 50.49 -> 110.49
(payment processing not included)
