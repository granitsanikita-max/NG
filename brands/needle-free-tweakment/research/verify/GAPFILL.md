# GAPFILL — §20 C gap-fill (needle-free-tweakment, UK) · brief G · 2026-12-19

Ready-to-insert blocks below. Every fact carries a [Gn] tag. Each block has its own Sources list.
Solidity tags: VERBATIM / SNIPPET / DATA / INFERENCE. Quoted ad copy is **the competitor's wording, not ours**. Some of it breaks the UK CAP rules on Botox comparisons, so do not reuse it.
Raw curl output is kept in `verify/graw/`.

---

### §1 add-on: similar shops + TikTok/Google top ads

**Winning Hunter lookalikes (find_similar_shops).** Both runs gave nothing a competitor map can use.
- **tryscarlette.com → 14 "lookalikes", all matched on the name only.** Examples: scarlettedove.com, srtscarlette.com, scarletteb.com, scarletteateliers.com, shop.scarlettefever.co.uk and vvsjewellers.ca. They are fashion and jewellery shops, and every similarity_score is 0. WH says it matched on "name/domain + category heuristic". None of them sells skincare. [G1] DATA
- **koseonskincare.com → 14 multi-brand K-beauty resellers, also matched on the name.** None of them sells a needle-frame cream. [G2] DATA
  - koreanskincare.nl: 424,768 visits, $1.9–3.5M per 30 days, 73% NL, Trustpilot 4.5 from 18,650 reviews.
  - korean-skincare.fr: 245,812 visits.
  - korean-skincare.de: 218,744 visits.
  - **koreanskincare.co.uk: 89,226 visits, 81.35% GB, $415–650k per 30 days, 0 active Meta ads.** Its bestseller is Dr.Althea 345 Relief Cream.
  - kselect.shop.com: 23 active ads, 4 of them in GB, Trustpilot 1.5 from 456 reviews.
  - INFERENCE: these sites win on search and brand traffic, not on a needle frame, so they are not direct competitors.

**brief_competitor, the two named needle-frame stores**
- **Scarlette (tryscarlette.com)** [G3] DATA
  - Traffic: 52,615 visits in the month to 26 Nov, 79.86% US and 20.14% GB. Revenue $298–447k per 30 days. Shop created 2024-01-05. Trustpilot 3.5 from 24 reviews. 5 products: silicone collagen sheets at $27–29 and a scar sheet at $27.
  - Ads: **1,261 active Meta ads, 426 of them reach GB (46.9%).**
  - Top scaling GB-inclusive ad, [adlib 28217398247872073](https://www.facebook.com/ads/library/?id=28217398247872073), started 2026-08-31. Their copy: *"I Cancelled My Botox. Here's Why."* / *"…Creams can't stop a fold. Medical-grade silicone can…"* / *"100,000+ women… 4.7/5"* / *"60% off"* / *"Try it for 99 Days Risk Free!"*
  - Two more ads, ids 1009067831714561 (started 2026-06-20) and 1016769957750636 (started 2026-06-21). Their copy: *"✨ Tired of expensive creams and painful Botox that just don't deliver?"* / *"🌸 Celebrate Mom: 60% OFF"*
  - Ad id 1366805001902634, started 2026-07-16. Their copy: *"Botox? I Found Something Better."* / *"As seen in Women's Health and USA Today"*
  - Black Friday set (not GB), started 2026-11-07. Their copy: *"No needles, and nothing frozen."* / *"You get 99 days to see it on your own face, or your money back."*
- **Koseon (koseonskincare.com)** [G4] DATA
  - Traffic: 28,364 visits, 100% US. Revenue $165–280k per 30 days. AOV $35. Shop created 2024-10-18. Trustpilot 2.5 from 18 reviews.
  - Ads: **739 active Meta ads**, up from 124 in May-26 and 835 on 30 Nov. **GB is not in its top 8 ad countries** (AU 662; AE, BH, CA and others 660 each).
  - Bestsellers: Peptide Deep Collagen Eye Mask $35, Peptide Under-Eye Brightener $39, Honeycomb Hydrogel Forehead Mask $25.
  - Ad id 1635256937503455, started 2026-11-20. Their copy: *"✅ Non-surgical alternative to Botox and fillers"* / *"Buy 1 Get 1 FREE"*
  - Ad id 1160350713061803, started 2026-12-02. Their copy: *"…smart formulas, not needles… No injections. No $200 eye creams."*
  - A second domain, try-koreanskincare.com, sells a "Korean Skincare Lift Balm" at 39.90.

**TikTok top ads (WH get_store_top_ads, platform=tiktok)**
- **None in Winning Hunter for any of the three stores.** froyaorganics.com, tryscarlette.com and koseonskincare.com all returned `data: []`.
- A keyword search for "froya" in WH search_tiktok_ads also returned 0. [G5] DATA
- INFERENCE: this is a gap in WH's TikTok index, not proof the stores run no TikTok ads.

**Google top ads.** WH get_store_top_ads with platform=google silently returned Meta data instead, so that route failed. The figures below come from WH search_google_ads filtered by domain.
- **Frøya Organics: 457 creatives, advertiser Norse Organics LLC (AR04540797901034487809), 80 active.** [G6] DATA
  - Longest-running: CR12199622761953361921, image/search, **started 2024-10-27, still live (last seen 2026-12-17), 781 days, 23 countries including GB**. WH captured no copy text.
  - CR04862929115478491137, 717 days, ended 2026-10-14, EU reach 1.56M. Their headline: *"Acne, Redness & Rosacea Stopper 100% Natural Balm - Frøya Organics"*
  - Other long-runners: *"Anti-Aging Day Balm | Organic Glow Day Balm"* (667 days), *"Organic Face Moisturizer | Magic Revive Glow Balm"* and *"Dark Circles & Eye Bag Balm"*.
  - **GB-only YouTube ad** CR17088123511416815617 (YouTube id 2s5sjW_vojo), 2025-06-11 → 2026-11-11, 518 days.
- **Scarlette: 44 creatives.** [G7] DATA
  - Ads under the agency advertiser "HongKong AdTiger Media Co., Limited" (AR14567350391567024129): GB-only search and YouTube, 2025-08-11 → 2026-03-13. The longest ran 214 days (CR10287627738386792449). All are now inactive and no text was captured. YouTube ids: eJBHKIDuXhI, 8rB8qn5WrjI, GsE7cDKGtAo.
  - Kaja International LLC (AR08475391671096311809): CR13705834867441270785, live since 2026-07-10 (156 days), 17 countries including GB.
- **Koseon: 178 creatives, advertiser Cynic LLC (AR16004310255395667969), 52 active, US/CA only, 0 in GB.** [G8] DATA
  - Longest: CR07944604631810703361, started 2026-06-23, 178 days. Their copy: *"Koseon Skincare — 30-Day Guarantee. Shop Koseon"*
  - Text ad: *"BOGO Collagen Eye Masks… Buy 2 Get 1 Free. 30-day guarantee."*

**So what.** The 781-day Frøya Google image ad is the only **long-running GB search presence** among the three named DTC stores. Scarlette's GB Google test stopped after about 7 months. Koseon does not buy GB Google at all. All the Botox-comparison and needle-comparison copy sits on Meta, not on Google or TikTok. INFERENCE

Sources
- [G1] WH find_similar_shops("tryscarlette.com") · Winning Hunter · 2026-12-19 · DATA
- [G2] WH find_similar_shops("koseonskincare.com") · Winning Hunter · 2026-12-19 · DATA
- [G3] WH brief_competitor("tryscarlette.com"), plus https://www.facebook.com/ads/library/?id=28217398247872073 · Winning Hunter / Meta Ad Library · 2026-12-19 · DATA (ad copy VERBATIM from WH)
- [G4] WH brief_competitor("koseonskincare.com") · Winning Hunter · 2026-12-19 · DATA (copy VERBATIM from WH)
- [G5] WH get_store_top_ads(platform=tiktok) ×3, plus search_tiktok_ads("froya") · Winning Hunter · 2026-12-19 · DATA (empty)
- [G6] WH search_google_ads(domain froyaorganics.com) · https://adstransparency.google.com/advertiser/AR04540797901034487809?region=anywhere · 2026-12-19 · DATA
- [G7] WH search_google_ads(domain tryscarlette.com) · https://adstransparency.google.com/advertiser/AR14567350391567024129 · 2026-12-19 · DATA
- [G8] WH search_google_ads(domain koseonskincare.com) · https://adstransparency.google.com/advertiser/AR16004310255395667969 · 2026-12-19 · DATA

---

### §1 add-on: big brands in GB Meta

Method: get the page_id from WH, then query the Meta connector with `ads_library_search` using that page_id, countries ["GB"] and ACTIVE status (client_conversation_id TwkRes1812UkNfx7Qa2B), then cross-check in WH `search_facebook_ads` with countries ["GB"]. Searching the connector by brand name returned unrelated ads, so name search was not used.

| Brand (page_id) | Active GB ads (Meta) | Longest-running GB ad | Leads with | Needle / Botox / clinic frame? |
|---|---|---|---|---|
| **The Ordinary** (285365931564403) | **31** [G9] | Oldest active GB delivery started 2026-11-02, about 47 days, e.g. [1746131929810762](https://www.facebook.com/ads/library/?id=1746131929810762). In WH, the oldest GB-inclusive ad was 1668800710886221 (2026-08-13 → 09-02) [G10] | The "science" frame: *"Feels Like Magic. Actually, Science."* (Lacto-PDRN B9 Firming Eye Cream, Volufiline serum) · *"Visibly Softens Wrinkles."* (Retinol 0.3%) · *"This Year, Ask a Scientist."* · *"Get 1 of 5 Holiday Gifts, On Us."* · Multi-Peptide + Copper 1% *"helps to improve the appearance of fine lines"* | **None seen.** Its authority frame is the scientist, not the clinic. VERBATIM |
| **Olay** (286863750778, a global page) | **1** [G11] | [1596927455486429](https://www.facebook.com/ads/library/?id=1596927455486429), started 2026-12-01 | *"Aging Is Iconic With #OLAY"* | None. No UK-specific Olay page was found: a WH "olay" search in GB returned only "Olaya Essentials", and landing URL olay.co.uk in GB returned 0 [G12] |
| **Charlotte Tilbury Skincare** (108904821966198) | **22** [G13] | In WH: **1185795456610188, started 2025-03-05, last seen 2026-12-02, about 637 days**, a Dark Spot serum ad saying *"CLINICALLY PROVEN!"* Its companion ad, 668411475843011 (2025-03-06 → 2026-12-02), says ***"98% AGREE THEY WOULD DELAY HAVING A LASER TREATMENT!*"*** [G14]. The oldest ad still active per the connector is [1045553311641420](https://www.facebook.com/ads/library/?id=1045553311641420), started 2026-08-25, *"15%* OFF FIRST ORDER!✨"* for Magic Cream | Gift-value maths: *"WORTH £185, YOURS FOR £130"*, *"WORTH £98, YOURS FOR £66"*, *"WORTH £86, YOURS FOR £59"* · Magic Cream *"MOISTURISER + PRIMER IN ONE"* · *"lifted-looking glow"* | **No needle or Botox frame. There is a clinic/laser-delay frame**: a consumer-panel stat that sets the serum against an in-clinic laser. VERBATIM |
| **SiO Beauty** | **0 found** [G15] | — | — | Not found on any route: WH page-name search in GB (0), WH landing URL siobeauty.com in GB and all countries (0), Meta search "siobeauty" in GB with all statuses (0). Caveat: no page_id was confirmed, so this is "not found", not a proven 0 |

**So what.** No big brand runs a needle or Botox frame in GB Meta. Charlotte Tilbury comes nearest, with a stat about delaying a **laser** treatment that has run about 637 days. That makes "a cream instead of putting off the clinic" an angle a big brand already uses, but only as a claimed consumer-panel stat. The needle-swap claim itself is left to small DTC stores such as Scarlette. INFERENCE

Sources
- [G9] Meta ads_library_search(page_ids=[285365931564403], countries GB, ACTIVE) · Meta Ad Library connector · 2026-12-19 · DATA (count = estimated_total_count; copy VERBATIM)
- [G10] WH search_facebook_ads(pagename "The Ordinary", countries GB) · Winning Hunter · 2026-12-19 · DATA
- [G11] Meta ads_library_search(page_ids=[286863750778], GB, ACTIVE) · Meta Ad Library connector · 2026-12-19 · DATA
- [G12] WH search_facebook_ads(pagename "olay", GB), plus WH search_facebook_ads(landingurl olay.co.uk, GB) · Winning Hunter · 2026-12-19 · DATA
- [G13] Meta ads_library_search(page_ids=[108904821966198], GB, ACTIVE) · Meta Ad Library connector · 2026-12-19 · DATA
- [G14] WH search_facebook_ads(Charlotte Tilbury, GB) · https://www.facebook.com/ads/library/?id=1185795456610188 · https://www.facebook.com/ads/library/?id=668411475843011 · 2026-12-19 · DATA (copy VERBATIM)
- [G15] WH search_facebook_ads ×3 (pagename / landingurl), plus Meta ads_library_search("siobeauty", GB, ALL) · 2026-12-19 · DATA (empty)

---

### §15 add-on: sellers not walked

Each line gives: price · best offer · guarantee/returns · URL. Where a cart was not walked, the line says why. No carts were opened beyond product JSON and public pages, and no orders were placed.

- **Nip+Fab**
  - Price: Peptide Fix Face, Neck & Décolleté Lifting Moisturiser 50 ml **£34.95**.
  - Kits: Award-Winning Duo **£39.95** (was £59.90) · Plump Me Up Kit £14.95 (was £29.95) · Plumping & Firming Kit £74.95 (was £111.80) · Fine Lines & Wrinkles AM/PM Kit £114.95 (was £179.65).
  - Best offer, their wording: *"Buy any 3 for 2 - all single items"* + *"FREE Winter essentials bundle worth £110 on all orders over £100"* + *"FREE shipping on all orders over £39.95"* (£3.99 below that) · Klarna/Clearpay · *"30,000+ Five Star Reviews"*.
  - Returns: *"30-day return policy… unworn or unused… original packaging"*. No efficacy guarantee.
  - https://www.nipandfab.com/products/peptide-fix-face-neck-and-decollete-lifting-moisturiser-50ml [G16] VERBATIM
- **Wrinkles Schminkles**
  - **Cart not walked: the brand-shop domain now serves an unrelated store** ("contr x BakBlade | Build your kit", empty catalogue). INFERENCE: the domain was repurposed.
  - Price evidence from search snippets only: eBay UK "Smoothing Forehead Reusable Wrinkle Silicone Patches 2 Pack… returns accepted within 30 days"; a US retailer at $22.00 for a single.
  - The brand's own ad says it is stocked at Boots ("online and in 60 @boots stores"; "20% off sitewide"). The Boots page was not walked because it is bot-walled.
  - https://shop.wrinklesschminkles.co.uk · https://www.ebay.co.uk/itm/820378052627 [G17] SNIPPET
- **Plexaderm** (US, not on Shopify)
  - Price: *"6 Application Trial Pack $14.95 TV Special FREE SHIPPING & PROCESSING"* · 1-month supply **$59.95** · 3-month $119.90 *"SAVE 33%"* (3 for the price of 2).
  - Guarantee: *"30-Day Money Back Guarantee"*, *"…within 30 days for a full refund, less the cost of shipping and processing"*.
  - Their headline claims: *"Results within 10 minutes"*; press quote *"Best Injection Alternatives…"*.
  - UK price and shipping are unknown. Cart not walked: USD checkout.
  - https://www.plexaderm.com [G18] VERBATIM
- **Biotulin** (brand site in EUR)
  - Price: Supreme Skin Gel **€39** (compare €49) · 2× Gel + Skinroller €68 (compare €98) · Duo System Set €79 · Gel & Cream 3-week system €84, 6-week system €110.
  - Returns: *"Biotulin has a 30 day returns policy"*.
  - **UK price: Amazon UK £29.00 (list £39), 3.8★ from 3,142 ratings.** The Amazon listing bullet says *"NATURAL ALTERNATIVE TO INJECTIONS"*; that is their claim.
  - https://www.biotulin.com/products/supreme-skin-gel-1 · https://www.amazon.co.uk/dp/B00TOGEGCY [G19] VERBATIM / DATA
- **Vitayes Instant Ageback**
  - Price: **£57.36** on Amazon UK, sold and shipped by Amazon EU, "Only 3 left in stock", **3.5★ from 2,894 ratings**.
  - Their claims: *"reduces deep wrinkles and under eye bags by up to 85% in just 5 minutes which lasts up to 9 hours"*; *"10% Argireline… without injections"*.
  - Brand site not walked: vitayes.com did not respond (curl 000). Returns follow Amazon's standard policy (INFERENCE).
  - https://www.amazon.co.uk/dp/B071WM96SH [G20] DATA
- **VELAMO ADVANCED Instant Eye & Face Lift Cream 30 ml**
  - Price: **£8.99** (list £14.99, −40%) on Amazon UK, sold by VELAMO ADVANCED Official and fulfilled by Amazon, **4.0★ from 11,640 ratings**, BSR #68 in Eye Creams.
  - Their claims: *"2-Minute Firming"*; *"Skip costly treatments… non-surgical option"*.
  - Brand site not walked: velamo.com returns 404 and is not Shopify.
  - https://www.amazon.co.uk/dp/B0HLT8XDVJ [G21] DATA
- **Tatcha** (US Shopify store, USD)
  - Price: The Silk Cream 50 ml **$125** (10 ml $38) · Dewy Skin Cream 50 ml $74 · Ageless Enriching Renewal Cream $198.
  - Offer: *"Subscribe & Save… 10% off"* (US only) and complimentary samples.
  - Returns: *"…within 60 days from the date of purchase"* (US domestic).
  - **No UK price on the brand site.** UK cart not walked because the brand store is US-only. A UK retailer price would need to be collected.
  - https://www.tatcha.com/products/the-silk-cream-line-smoothing-firming-moisturizer [G22] VERBATIM
- **Clarins UK**
  - Homepage offer, their wording: *"up to 40%* off a selection of our most-loved beauty must-haves"*; *"Club Clarins Members enjoy Free Delivery on orders over £60!*"*.
  - **Product price and cart not walked.** The site runs on Salesforce Commerce Cloud and has no public product JSON, so no product price or returns text was collected.
  - https://www.clarins.co.uk [G23] VERBATIM (homepage only)
- **revented.nl (Smooth™ reusable wrinkle softeners)**
  - **Cart not walked: TLS certificate error** (hostname mismatch on both curl and Firecrawl). It was not bypassed.
  - Last known from the earlier ad data: **€19.95 (compare €45)**, TikTok ad ran 685 days, their copy *"Trust me - 50 off ends today."*
  - https://revented.nl [G24] DATA (ad data) / blocked
- **plumpinglips.com (Plumping Anti-Wrinkle Patches)**
  - **Cart not walked: site down** (ERR_EMPTY_RESPONSE / curl 000).
  - Last known: **27.95 (compare 55)**, *"Wow! 50% OFF Only Today!"*; TikTok ad last seen 2025-10-28.
  - https://plumpinglips.com [G25] DATA (ad data) / site down
- **PRIA Clinic**
  - **Not walked: an in-clinic service, not a product.** priaclinic.com is listed "for sale" and priaclinic.co.uk did not respond.
  - Their GB ad copy: *"A skin booster without needles?! ✨ The Baby Skin Injection, delivered with LDM instead of MTS."* INFERENCE: a Korean clinic, since it is listed next to Ortaclinic Seoul.
  - No online price was found.
  - https://www.instagram.com/p/Ddh-V8KH3Tb/ [G26] SNIPPET

**So what.** The instant-lift price band on UK Amazon is wide: **£8.99 (VELAMO) / £29 (Biotulin) / £57.36 (Vitayes)**. The cheapest has by far the most ratings (11,640). The only **efficacy money-back guarantee** found is Plexaderm's 30 days (US). Nip+Fab, Biotulin and Tatcha offer standard returns of unused stock only. Scarlette's "99 days risk-free" remains the most generous guarantee in the set (see the §1 block). INFERENCE

Sources
- [G16] https://www.nipandfab.com/products/peptide-fix-face-neck-and-decollete-lifting-moisturiser-50ml.js plus /products.json and /policies/refund-policy.json · Shopify · 2026-12-19 · VERBATIM
- [G17] https://shop.wrinklesschminkles.co.uk (curl + Firecrawl) · https://www.ebay.co.uk/itm/820378052627 · Firecrawl search · 2026-12-19 · SNIPPET
- [G18] https://www.plexaderm.com (homepage HTML) · brand site · 2026-12-19 · VERBATIM
- [G19] https://www.biotulin.com/products/supreme-skin-gel-1.js plus refund policy · Shopify · https://www.amazon.co.uk/dp/B00TOGEGCY (Firecrawl amazon-co-uk products/product) · 2026-12-19 · VERBATIM / DATA
- [G20] https://www.amazon.co.uk/dp/B071WM96SH · Firecrawl amazon-co-uk products/product · 2026-12-19 · DATA
- [G21] https://www.amazon.co.uk/dp/B0HLT8XDVJ · Firecrawl amazon-co-uk products/product · 2026-12-19 · DATA
- [G22] https://www.tatcha.com/products/the-silk-cream-line-smoothing-firming-moisturizer.js plus refund policy · Shopify · 2026-12-19 · VERBATIM
- [G23] https://www.clarins.co.uk (homepage HTML) · brand site · 2026-12-19 · VERBATIM
- [G24] https://revented.nl (TLS error) · data/raw_p1b/google_tiktok_ads_notes.md (earlier WH TikTok data) · 2026-12-19 · DATA / blocked
- [G25] https://plumpinglips.com (down) · data/raw_p1b/google_tiktok_ads_notes.md · 2026-12-19 · DATA / site down
- [G26] https://www.instagram.com/p/Ddh-V8KH3Tb/ (search snippet), plus earlier GB Meta ad pull (raw_p1b) · 2026-12-19 · SNIPPET

---

### §0B/§1 add-on: Etsy

One Firecrawl scrape of the Etsy UK search page for "peptide face cream". It was **not blocked**. Etsy lists **4,495 items** for the query; the page header says "1,000+ items with ads" [G27].

The search grid shows prices but **no review counts**. The Etsy listing provider was run on 4 key listings: it returns favourites but no review count. **Review counts are therefore not collected.** Favourites are shown as the closest proxy.

| # | Listing (shop) | Price | Incl. postage | Ad? | Ships from | Favs | Created |
|---|---|---|---|---|---|---|---|
| 1 | Copper Peptide Face Cream, GHK-Cu + Argireline + Syn-Ake, "PEPGLO+" (LPTOPICALSHOP) | **£24.07 sale** (was £34.38, −30%) | £45.63+ | Ad | US | 2 | 2026-12-17 |
| 2 | Anti-Aging Peptide Face Cream, Matrixyl 3000 + Vit C, 30 ml (AURELIAskincare) | £42.24 | £63.80+ | Ad | — | — | — |
| 3 | "The Glow" Peptide Face Cream (TimelessRadianceSkin) | £29.47 | £59.28+ | Ad | — | — | — |
| 4 | Privilege Peptide Night Cream 50 ml, UK-made (PrivilegeSkincare) | £55.00 | £58.00 | organic, #1 | GB | — | — |
| 5 | Copper Peptide Moisturiser, GHK-Cu + SNAP-8 + Ectoine (AureonCosmetics) | £24.99 | £31.24 | organic | — | — | — |
| 6 | GHK-Cu Copper Peptide Cream with PDRN, 4% niacinamide, 50 ml (SaponneNaturalsUK) | £29.95 | Free delivery | organic | GB | 9 | 2026-12-11 |
| 7 | **Glowjan Peptide Ageless AM/PM Cream 50 ml** (GLOWJAN) | **£18.00** | £22.99 | Ad | GB | 0 | 2026-09-23 |
| 8 | **Peptide Ageless AM/PM Cream** 50 ml (beautilities) | **£32.99** | £34.98 | Ad + organic | GB | 1 | 2026-12-17 |
| 9 | Matrixyl 3000 Peptide Face Cream (ESQSkinRituals) | £56.12 | £105.88 | Ad | — | — | — |
| 10 | SKINIST Revitalist Matrixyl 3000 Day Cream (SKINIST) | £18.38 (from £24.51) | £37.98 | Ad | — | — | — |

Other price points on page 1: tallow + copper-peptide balms at £29–75; DIY GHK-Cu serum at £7; "Herbal Hugs… Menopausal Skin" cream (NaturalSkinCareStuff) at £9.00 [G27] DATA.

**Key find: our exact product is already on Etsy UK under two other labels.**
- Listings 7 and 8 use the same product name as our locked product: "Peptide Ageless AM/PM Cream", 50 ml.
- **GLOWJAN's description is Selfnamed's own B2B wording.** It reads: *"Peptide Ageless AM/PM Cream with HA is a strong addition for beauty brands looking to tap into the growing demand for peptide-powered skincare…"* [G28] VERBATIM
- beautilities' listing carries the same supplier boilerplate (*"formulations are developed, applying the concept of green formulation… no GMO ingredients"*). It is "Made to Order", "FOR UK DELIVERY ONLY", and its terms say *"No Returns - No Exchanges… All Sales Final"* [G29] VERBATIM.
- INFERENCE: both are Selfnamed white-label sellers. That puts a **public UK price anchor of £18–£32.99 on the identical cream**. A shopper who searches the product name will find it. Both listings are new (created 2026-09 and 2026-12) and have almost no favourites (0–1), so there is no traction yet.
- **Implication for §0B / offer**: do not reuse Selfnamed's catalogue name or stock copy. Rename the product and write original copy. Expect price comparison if the name leaks. INFERENCE

Sources
- [G27] https://www.etsy.com/uk/search?q=peptide+face+cream · Etsy UK via Firecrawl scrape (page markdown + JSON-LD ItemList numberOfItems 4495) · 2026-12-19 · DATA
- [G28] https://www.etsy.com/uk/listing/4579317126/peptide-ageless-ampm-cream · Etsy via Firecrawl etsy-com listings/listing · 2026-12-19 · VERBATIM
- [G29] https://www.etsy.com/uk/listing/4556766776/peptide-ageless-ampm-cream · Etsy via Firecrawl etsy-com listings/listing · 2026-12-19 · VERBATIM
- [G30] https://www.etsy.com/uk/listing/4639763839 and https://www.etsy.com/uk/listing/4539359127 · Etsy via Firecrawl etsy-com listings/listing · 2026-12-19 · DATA (favourites, ships-from, created; no review counts exposed)

---

## Tools log (one line per tool)
- WH `check_credits` ×1: 13,243 credits remaining at start.
- WH `find_similar_shops` ×2 (tryscarlette.com, koseonskincare.com): name-matched only, low value.
- WH `brief_competitor` ×2 (tryscarlette.com, koseonskincare.com): OK.
- WH `get_store_top_ads` ×6: tiktok ×3 empty; google ×3 silently fell back to Meta, so no Google data.
- WH `search_google_ads` ×3 (domain filter for each of the 3 stores): OK.
- WH `search_tiktok_ads` ×1 ("froya"): 0 results.
- WH `search_facebook_ads` ×7 (GB; The Ordinary / Olay / CT / SiO by page name and landing URL): OK; SiO and Olay UK returned 0.
- Meta connector `ads_library_search` ×7 (client_conversation_id TwkRes1812UkNfx7Qa2B; countries GB): name search was fuzzy and unusable; page_ids search worked.
- curl (Shopify `/products.json`, `/products/<h>.js`, `/policies/refund-policy.json`, homepages): Nip+Fab, Biotulin, Tatcha OK; Plexaderm and Clarins homepage only; vitayes.com / plumpinglips.com / priaclinic.co.uk returned 000; revented.nl TLS error (not bypassed); velamo.com 404.
- Firecrawl `firecrawl_scrape` ×4: Wrinkles Schminkles shop (wrong store); revented.nl (TLS error); plumpinglips.com (down); Etsy UK search (OK).
- Firecrawl `firecrawl_search` ×2: Wrinkles Schminkles price and PRIA snippets.
- Firecrawl `alexandria_library_search` ×2 (free): amazon-co-uk and etsy-com contracts.
- Firecrawl `alexandria_library_read` ×2: amazon-co-uk products/product ×3 ASINs (15 credits); etsy-com listings/listing ×4 (20 credits).
- No logins, captchas or bot checks were bypassed. No carts were filled and no orders or personal data were entered. Nothing was published.
