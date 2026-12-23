# Round 3 — Lane H (NEW AND RISING) — notes

Run date 2026-12-23. All numbers are from tool results in this run. "Estimate" = WinningHunter (WH) store estimate.
Ad-count method: WH `search_facebook_ads`, `searchkeyword: adtext`, one country, last seen 2026-11-22..2026-12-22, response `total`.
WH calls used: about 66 of 110.

## Verdict
Nothing passes all 7 rules. Four closest misses below. The clearest "new type" signal in the window was intimate-skin itch creams (4 unrelated new advertisers), but it fails on proof and money.

## What was run
1. Exploding topics (health by 6m growth, beauty by 6m growth, health by exponent): nothing usable. Seen: hypochlorous acid spray vol 450k (+57% 6m), acupressure slippers 49.5k (+212%), exoskeleton legs 33.1k (+56%), depuffing wand 12.1k (+188%), lung cleanse spray 2.9k, red light mask 450k (banned). `get_exploding_topic_detail` not used.
2. Fresh Meta ads (started 2026-10-15..12-05, seen 2026-12-16..23, page <=150 ads, price >=60, en):
   - all niches, upscaling: GB 14,062 / AU 24,532 / US 47,515 — noise (fashion, gifts, kits).
   - Health + Problem-solving niches: GB 3,376 / AU 5,749 / US 10,544.
   - plus product created 2026-08-15..12-05, Shopify, duplicates: US 96 / GB 234 / AU 203 (2 pages each read).
   - new pages (created 2026-04-01..12-05), 15+ ads: GB 128 / AU 67 / US 31.
   - tech/home niches: GB 120 / US 19.
   - problem-word sweeps in the fresh window: GB "embarrassed" 218, AU "itchy" 186, GB+AU+US "device" 336, "finally" 411.
3. New Shopify stores (created 2026-05-15..12-23, AOV>=60, est. revenue>=10k): 13 stores, none a qualifying problem product (Phoenix gravity water filter US$169, est. $220-390k/30d; rest fashion, fishing, jewellery, furniture, toys). With min revenue 40k: 1 store.
4. TikTok Shop: NOT CHECKED — `get_tiktok_trending_products` and `search_tiktok_products` returned Bad Gateway / "Failed to fetch products from API" on 5 attempts.

## Closest misses

### 1. Electric nasal rinse machine (dual-tank, suction)
- Seller: LONAMO "AquaFlow Pro — Dual-Action Nasal Cleanser" (lonamo.com, Florida; product created 2026-08-28). products.json: US$93.99 single, US$109.99 bundle; newer listings US$94.70-99.99. Page 48 active ads. Earliest LONAMO ad in my data started 2026-10-26.
- Other new advertisers: Nasalix (getnasalix.com, US$106, ad started 2026-11-09, page 6 ads); NasalFreshmd (offer.nasalfreshmd.com, ads from 2026-10-08, page 178 ads); Toveq (US$16.99). Navage Nasal Care (established brand, page 114 ads) in US.
- Ad counts: "nasal irrigator" GB 20 / AU 30 / US 37; "nasal rinse" GB 79 / US 87 (AU not taken). Most of these are mullein/oregano supplement advertorials that only mention rinsing, so device ads are fewer than the totals.
- Proof: LONAMO WH estimate only US$5-7k in 2026-11, visits 526 (Oct) -> 2,548 (Nov) — weak. Amazon AU search "electric nasal irrigator": NASALFRESH MD A$141 (3,546 ratings), MAOEVER A$99 (2,397 ratings). Amazon UK: NASALFRESH MD £111.37 (7,413 ratings), but clones at £25.49-47.49 (1,245 and 2,486 ratings). Amazon US: Navage US$109.95, 400+ bought past month, 6,862 ratings; clone US$30.90, 300+ bought.
- Source (AliExpress, sort orders, regular price, free shipping): dual-tank system £47.50 GB / AU$71.09 AU (649 sold, item 1005008611174765); cheaper dual-tank £35.11 GB / AU$60.39 (55 sold, 1005012703806459); simple pulsating bottle £26.39 GB / AU$47.88 (70 sold, 1005007754483781).
- Fails: rule 6 (money). At about US$95-106 selling price and a £35-48 / AU$60-71 unit, roughly US$40-55 is left (FX is my assumption, not from a tool). Also rule 5 in the US (Navage owns the type) and Amazon UK sells the same machine at £25-47. LONAMO also sells an intranasal red light (banned type) as the bundle add-on.
- Web check: one search ("winning dropshipping products 2026 nasal irrigator") returned no dropshipping-list page; it returned Amazon top-10s and a TikTok Shop "sinus rinser" page.

### 2. Men's foreskin / balanitis soothing gel
- Seller: Halvor "reset — 30-day balancing gel" (gethalvor.com; FB page "Men's Health Unfiltered", 97 active ads; store created about Oct 2026; product created 2026-10-28). Ads started 2026-11-26 and 2026-11-30 in AU + GB. Prices (products.json): 61.00 single, 122.00 "buy 2 get 1 free", 183.00 "buy 3 get 2 free".
- Second new advertiser (US): Celsius Herbs "Dermveda Balanitis Relief" cream, started 2026-12-03, page 26 ads.
- Ad counts "balanitis": GB 3 / AU 3 (all Halvor) / US 4 (images only; full US count not taken).
- Proof: WH shows 0 visits / 0 revenue for Halvor (too new). Amazon US search "balanitis cream for men": Hermon Men Relief Kit US$26.99 800+ bought/month; Man1 Man Oil US$26.85 1K+; terrasil antifungal kit US$26.95 1K+; generic clotrimazole US$4.85 30K+. Amazon UK: balanitis creams £12.99-28.99 with 25-220 ratings.
- Fails: rule 4 (no proof the Meta offer sells; Amazon proof is at US$21-33, not US$60+), rule 6 (cream; AliExpress has no matching product — search returned lubricants and enlargement creams; Selfnamed does not ship AU and its catalogue has no intimate product in the lane-7 file), rule 7 (cannot show it working on camera), plus medical-claim ad risk. Close cousin of the rejected skin-fold cream.

### 3. Women's vulvar itch night balm (lichen sclerosus angle)
- Seller: Zurii "NightSkin Relief Balm" (zurii.store, Melbourne; price 55-61 AUD, compare-at 91; pages Zurii / Lisa Green / Women's Health After 50, 86-87 active ads each). First ads 2026-08-10.
- Ad counts "vulvar": GB 59 / AU 53 / US 131. AU also has Bawdee (372 page ads) and Medicine Mama; US has Medicine Mama (166 page ads), DIVA, Solv Wellness.
- Proof: Zurii WH estimate US$3-5k in 2026-10, $0-1k in 2026-11; Trustpilot 4.5 from 73 reviews. Amazon US: VMAGIC vulva balm US$28.98, 20K+ bought past month, 16,409 ratings.
- Fails: rule 5 in the US (Medicine Mama/VMAGIC owns it), rule 6 (balm sells US$20-29 on Amazon; no no-minimum supplier found for AU), rule 3 for the lichen sclerosus angle (rare condition), rule 7.

### 4. At-home insemination kit
- Seller seen new: Solene Fertility (solenefertility.com; 1 cycle SGD 125.10, 3 cycles SGD 242.90; ad started 2026-10-18 GB; page 23 ads).
- Ad counts "insemination": GB 122 / AU 145 / US 156 — first 20 rows in every country are all Twoplus Fertility (page 145-225 ads, £109 / US$147 applicator, ads since 2026-06/07).
- Proof: Amazon US Frida At-Home Insemination Kit US$49.99, 1K+ bought past month; generic kits US$23-28, 100-200+ bought. Amazon UK kits £22.99-68.99, 30-174 ratings.
- Fails: rule 5 (one brand, Twoplus, owns the ads; Frida owns Amazon US), rule 3 (trying-to-conceive couples only), rule 6 (Amazon sells kits at US$23-50). AliExpress search returned generic syringes only, no kit.

## Other things seen and dropped
- HaloBlinds no-drill made-to-measure blackout blinds (haloblinds.com, US$89.95, created 2026-07-30, page "The Better Home Guide" 58 ads, ad started 2026-11-12): made to size, so no single-unit source; counts not taken.
- Veloma antifungal soap (skin-fold angle, banned); Herbies Oregano+ (supplement, 39.93).
- iPhone fold cases: 5+ new advertisers, genuinely new type, but an accessory, not a problem.
- Sanvorie BreezeStep body dryer US$164.95 (bulky); Pleume hands-free hair dryer US$249.99 (not a 2am problem); Thyronova US$99 (unclear device); SleepLabs CPAP alternative (snoring family); MisbehavD body shaver (shaver, banned); Modern Aussies intimacy pillow.
- Banned types that keep appearing in the fresh window: GetCalmare migraine head massager, IpswichHealth SnoreWatch, JOAME NerveHeal red light, Selorna gel seat cushion, Thermolab steam sauna, Yoeyou / Swirise EMS, PeakStillness acupressure mat, Anakil and ClarityPro hearing aids, folding wheelchairs.
- Keyword crowding: GB "restless legs" 1,131 (supplements, magnesium, grounding); GB "condensation" 1,793 (mostly unrelated).

## Not checked
- TikTok Shop (API errors).
- `get_exploding_topic_detail` growth curves.
- US "balanitis" count without the images filter; AU "nasal rinse" count; any count for blackout blinds.
- True first-ad dates: dates given are the earliest start date among ads still seen in the last 30 days, not a full history.
- Whether a nasal rinse machine with salt packets can be sold at US$120+ (the only way it clears the money rule).
- CJ Dropshipping prices; AliExpress shipping times.
