# GAPFILL · §20 C gap-fill (gaps 1, 2, 3, 6) · Dog Lift Harness · 2026-11-28

Ready-to-insert blocks. Tags [G#] are local to this file; the orchestrator renumbers them. Raw notes: `verify/g_work/notes.md`. Raw files: `verify/g_work/raw/`.
Docs were NOT edited. Nothing was published. No carts, logins or bot checks were touched.

---

### §1 add-on: traffic (SimilarWeb)

**Help 'Em Up (helpemup.com) — the only one SimilarWeb measures**
- **44.9K visits/month** (SimilarWeb page dated "October 2026"). Down 18.03% on the month before. Bounce rate 40.66%, 3.06 pages a visit, 1 min 34 s per visit. [G1] DATA
- Top countries (desktop): **US 81.73%** · Canada 5.53% · UK 3.69% · Brazil 2.5% · Netherlands 2.14% · others 4.42%. **Australia is not in the top 5.** [G1] DATA
- **Age and gender: "No Data to Display"** (both charts are empty). [G1] DATA
- Channels: organic search is #1 (26.84% of desktop visits), then direct, then paid search. Keyword split is 68.25% organic / 31.75% paid, across 86 keywords; the top one is "help em up harness". All social traffic is from Facebook. [G1] DATA
- SimilarWeb lists **dogsinmotion.com.au** (AU rehab stockist) as a similar site, at 78% affinity. [G1] DATA
- This matches Nikita's handoff (~45K/mo, 82% US).

**Pawwie (pawwie.store) · Canine Assist (getcanineassist.com) · Viroku (viroku.com): not available**
- Why: none of the three is in SimilarWeb's index.
  - The Firecrawl page scrape failed for pawwie.store and getcanineassist.com ("All scraping engines failed"). [G2]
  - For viroku.com, SimilarWeb sent us to its generic "/website/" page, with no domain page. [G3]
  - The SimilarWeb data API (Firecrawl Alexandria `similarweb web/traffic` + `web/geography`, Oct 2026) returned `not_found` for all three: "below its traffic threshold or not yet measured." [G4] DATA
- WH fallback: `get_store_details` returns not_found for pawwie.store (re-checked today), and earlier for Canine Assist and Viroku. [G5] DATA
- **Read: each of the three is under SimilarWeb's traffic floor.** That fits stores that are 1–4 months old and run low-spend ads (INFERENCE).

**§3 demographics impact.** SimilarWeb was tried and has no age/gender data for any of the four domains. So the Doc 2 §3 age field stays **INFERENCE (SimilarWeb tried, no data)** — it is no longer "not tried".

**So What → do this:** Help'Em Up's ~45K visits a month are almost all North American, and none of the AU-facing rivals is big enough to measure. No one owns AU web traffic for this product. Size the AU test from the Meta numbers, not from web traffic.

**Sources**
- [G1] https://www.similarweb.com/website/helpemup.com/ · SimilarWeb (firecrawl_scrape, cached 2026-11-28, data month "October 2026") · DATA
- [G2] https://www.similarweb.com/website/pawwie.store/ + /getcanineassist.com/ · Firecrawl scrape error, 2026-11-28 · blocked/failed
- [G3] https://www.similarweb.com/website/viroku.com/ → redirected to https://www.similarweb.com/website/ · 2026-11-28 · not indexed
- [G4] Firecrawl Alexandria `similarweb` web/traffic (×3) + web/geography (×2), month 2026-10, 2026-11-28 · DATA (not_found)
- [G5] WH `get_store_details` pawwie.store, 2026-11-28 (not_found); Canine Assist / Viroku not_found per data/offers.md · DATA

---

### §1 add-on: TikTok + Google ads

**TikTok (WH `search_tiktok_ads`, min_likes 0, sorted by likes)**
- **AU:** "dog lift harness" **0** · "dog sling back legs" **0** · "senior dog harness" **0**. [G6] DATA
- **US:** "dog lift harness" **0** · "dog sling back legs" **0** · "senior dog harness" **0**. [G7] DATA
- Control check: the index does cover AU ("dog" in AU = 525 ads). [G8] DATA
- Broader terms also turn up no lift or mobility products:
  - "lift harness", all countries = 11 ads, and none is a dog lift harness (Adobe Firefly, soap, Insta360…). [G8] DATA
  - "dog harness" in AU = 43 ads. The top 10 by likes are all no-pull walking harnesses (e.g. anodicproducts.com 5,768 likes; dogharnessaustralia.com; rogueroyalty.com.au). [G9] DATA
  - One indirect rival does run TikTok in AU: a Dog Friendly Co. creator ad to its harness collection, "Use my code “ELLADF” for $$ off @Dog Friendly Co" (AU, NZ, 2025-07-29). [G9] DATA
- Store top ads on TikTok: **pawwie.store = 0 · getcanineassist.com = 0**. Help'Em Up = 0 was already logged (Doc 1). [G10] DATA

**Google (WH `search_google_ads` / `get_store_top_ads` google)**
- Domain search: **getcanineassist.com 0 · pawwie.store 0 · viroku.com 0 · dogsinmotion.com.au 0**. [G11] DATA
- `get_store_top_ads` with platform google sent back Meta ads for both Pawwie and Canine Assist, which means WH holds no Google creatives for either. [G11] DATA
- The AU keyword sweep ("dog lift harness", AU) is **unusable**. WH keyword matching is fuzzy: 13,394 hits, and the top 8 are Life Interiors furniture. That is not proof either way. [G12] DATA
- HEU Google ads (helpemup.com domain) were already logged in Doc 1.

**Gap-2 line for Doc 1 §0B / §1 / §2 and Doc 4 §15:** In this market, TikTok ads are white space in both AU and US: 0 lift / sling / senior-harness ads, and 0 TikTok ads from Pawwie, Canine Assist or HEU. Google is also empty for Pawwie, Canine Assist, Viroku and Dogs in Motion. The fight is on Meta only.

**So What → do this:** The ad evidence confirms Meta as the only contested channel, which matches Nikita's Meta-only plan. TikTok stays an open lane for later. Don't spend research time on it now.

**Sources**
- [G6] WH `search_tiktok_ads` countries=AU, keywords "dog lift harness" / "dog sling back legs" / "senior dog harness", 2026-11-28 · DATA
- [G7] WH `search_tiktok_ads` countries=US, same three keywords, 2026-11-28 · DATA
- [G8] WH `search_tiktok_ads` AU "dog" (total 525) + all-country "lift harness" (total 11), 2026-11-28 · DATA
- [G9] WH `search_tiktok_ads` AU "dog harness" (total 43, top 10 read; DFC ad 7504352096629932049), 2026-11-28 · DATA
- [G10] WH `get_store_top_ads` platform=tiktok, pawwie.store + getcanineassist.com, 2026-11-28 · DATA
- [G11] WH `search_google_ads` domain = getcanineassist.com / pawwie.store / viroku.com / dogsinmotion.com.au + `get_store_top_ads` platform=google (fell back to meta), 2026-11-28 · DATA
- [G12] WH `search_google_ads` keyword "dog lift harness", country AU, country_only=false, 2026-11-28 · DATA (fuzzy, discarded)

---

### §1 add-on: Pawwie + Canine Assist (WH)

**Pawwie (pawwie.store)** — WH has a Meta brand page for it but no Shopify store record.
- `find_similar_shops`: the seed comes back empty. The 10 "similar" shops are name lookalikes only (pawlie.com.au leggings, pauliepocket.com…), all with similarity_score 0. **No new competitors found.** [G17] DATA
- `brief_competitor`: the store candidates are irrelevant (pawde.store, partie.store, pawsiee.store) and there are 0 top scaling ads. [G16] DATA
- #1 Meta ad by rank is ad 1997667844529075:
  - Started 2026-11-18, last seen 2026-11-23. Video. Caption "Is Your Dog Losing Mobility?". WH score "Testing" (EU spend US$2.20). [G13] DATA
  - Copy opens: "Your dog isn't "just slowing down." 😔 … Most help stops at the clinic door. One rehab session a week. … The other twenty-three hours a day, your dog lies on the floor. ❌". [G13] VERBATIM (WH ad text)
  - Offer line in the ad: "60-day money-back guarantee. Free shipping. ✅". [G13] VERBATIM (WH ad text)
  - Lands on pawwie.store/pages/copy-of-7-reasons-why-100-000-dog-parents-have-chosen-pawwie. [G13] DATA
  - Page: 12 active ads, page created 2026-07-16, store currency USD (kdqjtp-j9.myshopify.com). [G13] DATA

**Canine Assist (getcanineassist.com)** — not in the WH store index.
- `find_similar_shops` returned 0 results. [G17] DATA
- `brief_competitor` (page 1394755763716013): **13 active ads; +10 in 1 week; +35 in 1 month** (growing). [G15] DATA
  - Its 7 top scaling ads target **US + NZ or NZ only, with none tagged AU**.
  - #1 since 2026-10-29 is ad 1153408497343750 (NZ, video, started 2026-10-24, Shopify price US$79.99).
  - The 2026-11-13 image ads target US+NZ at US$119.99.
- Its top-10 Meta ads (all to /products/full-body-lift-harness): 7 "Winning", 3 "Testing". Start dates fall into three groups: 2026-10-24 (34 days), 2026-11-13 (14 days) and 2026-11-25 (Black Friday). [G14] DATA
- Main body copy, the same in all 7: "Your dog is doing worse than before, but you can still slow the damage." … "Nothing under the belly, so it stays on for potty breaks." … "Recommended by more than 120 vets." … "Free size exchange, and 60 days to change your mind." Caption: "Get Them Moving Again!" [G15] VERBATIM (WH ad text)
- Black Friday ad (1117907724376215, 2026-11-25): "Black Friday: save up to $60 on the Canine Assist harness, plus a free lifting strap ($24.99 value). Ends Saturday at midnight ET." [G14] VERBATIM (WH ad text)
- A second ad (1937110323933241) leads with "Why do vets recommend the Canine Assist harness for older dogs?" [G14] VERBATIM (WH ad text)
- Compliance flag: the "vets recommend" and "slow the damage" claims are exactly what WRITER-COMMON says we must NEVER copy (ACL s29 / s18). Note them as a risk the rival is taking. Do not model creative on them.

**So What → do this:** WH adds no new AU competitors here: both expansion tools come back empty or with noise, so the Doc 1 §1 long-list stands as it is. Canine Assist is scaling in **NZ + US, not AU**. Pawwie's AU ads are still at "Testing" spend. Both rivals sell on a 60-day guarantee plus a free extra (strap or shipping). In AU, that is the bar our offer has to meet.

**Sources**
- [G13] WH `get_store_top_ads` pawwie.store (platform google → returned meta), ad 1997667844529075, 2026-11-28 · DATA / ad text VERBATIM
- [G14] WH `get_store_top_ads` getcanineassist.com (platform google → returned meta, top 10), saved `verify/g_work/raw/ca_top_google.json`, 2026-11-28 · DATA / ad text VERBATIM
- [G15] WH `brief_competitor` "getcanineassist.com", 2026-11-28 · DATA / ad text VERBATIM
- [G16] WH `brief_competitor` "pawwie.store", 2026-11-28 · DATA
- [G17] WH `find_similar_shops` pawwie.store + getcanineassist.com, 2026-11-28 · DATA

---

### §15 add-on: the 13 §1 sellers not walked

**Why no carts were walked, for all 13 (this pass):**
- A direct GET of each `/products/<handle>.js` on 2026-11-28 returned HTTP 403 "Verifying your connection..." (a bot challenge) for kildepet, canbloom, beautidollee, quirkycrates, rabbitgoo, dogyears.co.nz, dogfriendlyco, pawprintlab, wheels4dogs and rehabfuryourpet.
  - furorra.com and shopelevano.com didn't connect at all.
  - gingerlead.com returned 406 (Mod_Security).
- **We did not bypass the challenge.** A Firecrawl re-fetch of the .js was refused by this session's permission policy, and we did not try to route around it.
- Prices therefore come from WH ad data (Shopify price field) or search snippets; guarantees come from search snippets of each store's policy page. [G18]
- Only selenepets.com answered the .js directly. [G35]
- Every line below reads **cart not walked — bot challenge**. Confirm the wording at the URL before using it in live creative.

**Lift / sling sellers**
- **Rabbitgoo** — Lift Assist Escape Proof Dog Harness (walking harness with a lift handle): "from $39.99" [G19] SNIPPET · WH price US$39.99 [G20] DATA
  - Best offer: "New customers get an EXTRA 15% OFF their first order through month's end" (ad 1511889254178278; AU/CA/US; from 2026-11-18) [G20] VERBATIM (WH ad text)
  - Returns: "within 60 calendar days after delivery" (US) · "Does not support the exchange for Canada and Australia" [G21] SNIPPET
  - URL: https://www.rabbitgoo.com/products/lift-assist-escape-proof-dog-harness
- **Quirkycrates** — Walk & Lift Harness (cats and small dogs): US$29.99 [G22] DATA
  - Best offer: none in the ad text.
  - Returns: "you must return the product within 14 days" [G23] SNIPPET
  - URL: quirkycrates.com/products/🐱🐶-walk-lift-harness-for-cats-and-dogs-✨-full-body-support… (ad 1682147453644124)
- **Beautidollee** — rear-leg sling clone, Swedish copy: 439 SEK [G22] DATA
  - Best offer: none captured.
  - Returns: "returnera produkten inom 30 kalenderdagar" · guarantee only covers damaged/defective items: "Om dina artiklar anländer skadade eller blir defekta inom 30 dagar…" [G24] SNIPPET
  - URL: https://beautidollee.com/products/protective-hind-leg-support-1
- **Furorra** — "Closer Is Kinder™ Dog Sling" (a carrier sling): US$47.99 [G37] DATA
  - Best offer: "Free shipping" (ad 1290000629805091, US, 1 day, 2025-10-14) [G37] DATA
  - Guarantee/returns: **not captured.** The store didn't connect and search returned 0 results.
  - URL: https://furorra.com/products/closer-is-kinder™️-dog-sling
- **OrthoLift / Elevano** — rehab-system offer for giant breeds: **price, offer and guarantee not captured.**
  - Why: the store didn't connect, search returned no store pages, and the ad (4178706825715805, US/CA, 2026-02-28 → 03-14) carries no price. [G37] DATA
  - URL: https://shopelevano.com/pages/rehab-system-offer
- **Wheels4Dogs** (UK) — Walkin' Wheels wheelchairs: MINI "£219.00" · MEDIUM (11–30 kg) "£445.00" [G38] SNIPPET
  - The long-list says £325 for Walkin' Wheels; this pull shows £219–445 by size, so replace the single figure.
  - Guarantee: "The Walkin' Wheels wheelchair frame is guaranteed for five years from the date of purchase" [G38] SNIPPET
  - Returns: not captured.
  - URL: https://wheels4dogs.co.uk/products/ww-medium-dog-wheelchair
- **Rehab Fur Your Pet** (CA) — HEU reseller: "Help 'Em Up Harness From $129.99" (CAD per the long-list) [G39] SNIPPET
  - Best offer and returns: not captured.
  - URL: https://rehabfuryourpet.com/products/help-em-up-harness
- **GingerLead** (product URL now captured) — Medium/Large unisex support sling (fits medium to giant breeds): "$69.95" (USD) [G40] SNIPPET
  - Site-wide: "Money-Back Guarantee · Free U.S. Shipping" (homepage, Doc 4 block 30). AU via the IVDD shop: Mini A$77.
  - URL: https://www.gingerlead.com/dog-slings/dog-support-harness-large-male.htm

**Indirect sellers (knee brace / chews / beds / fountain)**
- **KildePet** — Kilde knee device: US$89.95 (most ads) · US$119.95 (persona-page ads) [G26] DATA
  - Best offer: "The Knee Recovery Set comes with the Kilde Lift Harness at 50% off, so you're not hoisting 90 pounds into the truck anymore, plus free shipping" (ad 1646513576884324, AU) · code HALLOWEEN10 for an extra 10% · "100 days to try · Free shipping on the Mirror Knee Set" [G26] VERBATIM (WH ad text)
  - Guarantee: "100-Day Guarantee… request a refund within 100 days of delivery" [G25] SNIPPET
  - Note: Kilde sells **its own lift harness as a half-price add-on**.
  - URL: https://kildepet.com/products/kilde-knee
- **Canbloom** — hip & joint chews: US$49.99 / US$39.99 [G27] DATA
  - Best offer: none in the ad text.
  - Guarantee: the refund policy says "30-Day Money-Back Guarantee", but the homepage says "60-day guarantee". They conflict, so confirm before citing. [G28] SNIPPET
  - URL: https://canbloomstore.com/products/hip-and-joints
- **Dog Years** (NZ, ships AU) — Joint & Mobility chews: NZ$45 / US$26 [G29] DATA
  - Best offer: "Get 20% Off Your First Order" (ad 2060097581478161, AU/NZ; code WELCOME20) [G29] VERBATIM (WH ad text)
  - Returns: "30-day return policy" · "we don't guarantee results… our Taste Guarantee has you covered" [G30] SNIPPET
  - URL: https://dogyears.co.nz/products/joint-mobility
- **Pawprint Lab** — NAD+ drops (advertorial funnel): **price not captured** (the ads carry no Shopify price; the funnel is an advertorial).
  - Best offer: "PRIME TIME SALE - 20% OFF · 48 hours only · Free shipping included · 90-day money-back guarantee" (ad 1245107550415980, US, 2025) [G31] VERBATIM (WH ad text)
  - Guarantee: "Pawprint Lab backs official-site orders with a 90-day money-back guarantee" [G32] SNIPPET
  - URL: https://pawprintlab.com/pages/reasons
- **Dog Friendly Co.** — Premium Orthopedic Memory Foam Dog Bed: "Regular price $215.00 Sale price… $140.00" (Charcoal) · Grey Bouclé "$194.00" (was $299.00). The currency symbol shows only "$". [G34] SNIPPET
  - Best offer: "+ Free Spare Cover" (senior-pain listicle) [G34] SNIPPET
  - Guarantees: "Try them risk-free today with our 60-Day Money-Back Guarantee" (paw pads, ad 989329537567261) · "Enjoy 10-Year No-Sag Guarantee!" (beds, ad 2369835223791151) [G33] VERBATIM (WH ad text)
  - URL: https://www.dogfriendlyco.com/products/premium-orthopedic-memory-foam-dog-bed-charcoal-v2
- **Selene Pets** — The Doggy Fountain™: **69.98–109.98, compare-at 139.98–179.98** (currency not in the JSON). Every size has a "With Free Gifts" / "Without Free Gifts" variant, and the product carries the tag "28-days-rebill" (likely a subscription — INFERENCE). [G35] VERBATIM (Shopify .js)
  - Best offer: "save 50% OFF + get FREE GIFTS" (Black Friday, ad 4363157223905629) [G36] VERBATIM (WH ad text)
  - Guarantee: "365-day money-back guarantee" (ad 835095982657006) [G36] VERBATIM (WH ad text)
  - URL: https://selenepets.com/products/doggy-fountain-s2-sp

**So What → do this:** The 13 add no new price rung for a full-body harness. The real lift/sling sellers are cheap substitutes (US$30–70), or wheelchairs and HEU resellers (£219–445 / C$130). The risk-reversal bar across the senior-dog space is **60–365 days** (Dog Friendly Co. 60, Pawprint Lab 90, Kilde 100, Selene 365). Pawwie and Canine Assist both offer 60, so a 30-day guarantee would look weak in AU. Kilde's "lift harness at 50% off" add-on shows a harness can also work as an AOV add-on next to a brace or chews.

**Sources**
- [G18] Direct HTTPS GET of `/products/<handle>.js` for the 13 stores, 2026-11-28 → 403 bot challenge / no connection / 406 (not bypassed; Firecrawl re-fetch refused by session policy) · log
- [G19] https://www.rabbitgoo.com/products/lift-assist-escape-proof-dog-harness · Google-index snippet via firecrawl_search · 2026-11-28 · SNIPPET
- [G20] WH ad 1511889254178278 (data/ads/raw/US_dlh_p1.json) · Meta · 2026-11-18 → 11-23 · DATA / ad text VERBATIM
- [G21] https://www.rabbitgoo.com/pages/rabbitgoo-returns-refund + /pages/rabbitgoo-international-shipping-returns · firecrawl_search · 2026-11-28 · SNIPPET
- [G22] WH ads 1682147453644124 (Quirkycrates) + 2536804596797728 (Beautidollee) in refs/p1a_ads_merged.json · Meta · 2026-11 · DATA
- [G23] https://quirkycrates.com/pages/faq · firecrawl_search · 2026-11-28 · SNIPPET
- [G24] https://beautidollee.com/pages/retur-och-aterbetalningspolicy + /pages/var-garanti · firecrawl_search · 2026-11-28 · SNIPPET
- [G25] https://kildepet.com/pages/refund-policy · firecrawl_search · 2026-11-28 · SNIPPET
- [G26] WH KildePet / "Jessica Pet Insider" ads (refs/p1a_wh/au_liftharness_lastseen.json; ads 1646513576884324, 4191333821164915; data/adlog_au.csv) · Meta · 2026-10-27 → 11-06 · DATA / ad text VERBATIM
- [G27] WH Canbloom persona-page ads (Lisa Anderson / Margaret Holloway; data/adlog_au.csv, refs WH files) · Meta · 2026-08 → 11 · DATA
- [G28] https://canbloomstore.com/policies/refund-policy + https://canbloomstore.com/ · firecrawl_search · 2026-11-28 · SNIPPET
- [G29] WH ad 2060097581478161 (data/ads/raw/AU_mob_p2.json) · Meta AU/NZ · 2026-02-07 → 10-29 · DATA / ad text VERBATIM
- [G30] https://dogyears.co.nz/policies/refund-policy + /pages/faqs · firecrawl_search · 2026-11-28 · SNIPPET
- [G31] WH ad 1245107550415980 (refs/p1b/dom_pawprintlab.json) · Meta US · 2025-07-21 → 08-28 · DATA / ad text VERBATIM
- [G32] https://pawprintlab.com/pages/pawprint-protocol-japanese-vet · firecrawl_search · 2026-11-28 · SNIPPET
- [G33] WH ads 989329537567261 + 2369835223791151 (refs/p1b/kw_seniordog_active.json) · Meta AU/NZ/CA/US · 2026-11 · DATA / ad text VERBATIM
- [G34] https://www.dogfriendlyco.com/products/premium-orthopedic-memory-foam-dog-bed-charcoal-v2 + /pages/bed-listicle-senior-dog-pain-szy-free-cover-checkout · firecrawl_search · 2026-11-28 · SNIPPET
- [G35] https://selenepets.com/products/doggy-fountain-s2-sp.js · Shopify JSON (direct GET 200, `verify/g_work/raw/selene.js`) · 2026-11-28 · VERBATIM
- [G36] WH ads 4363157223905629 + 835095982657006 (refs/p1b/dom_selenepets.json) · Meta AU/CA/NZ/US · 2026-06-29 → 11-26 · DATA / ad text VERBATIM
- [G37] WH ads 1290000629805091 (Furorra) + 4178706825715805 (OrthoLift/Elevano) in refs/p1b/kw_senior_dog_harness.json · Meta US/CA · DATA
- [G38] https://wheels4dogs.co.uk/pages/about-dog-wheelchairs + /products/ww-medium-dog-wheelchair + /pages/terms-conditions · firecrawl_search · 2026-11-28 · SNIPPET
- [G39] https://rehabfuryourpet.com/ · firecrawl_search · 2026-11-28 · SNIPPET
- [G40] https://www.gingerlead.com/dog-slings/dog-support-rehabilitation-harnesses.htm + /dog-support-harness-large-male.htm · firecrawl_search · 2026-11-28 · SNIPPET

---

### Tools log (for §20 A)
- **SimilarWeb (via firecrawl_scrape)** ✅ helpemup.com (visits + countries; age/gender "No Data") · 🔁 pawwie.store / getcanineassist.com failed and viroku.com isn't indexed, so we tried the Firecrawl Alexandria SimilarWeb API → not_found (below threshold) ×5.
- **Winning Hunter `get_store_details`** — pawwie.store not_found (fallback for SimilarWeb).
- **Winning Hunter `search_tiktok_ads`** ✅ 6 keyword×country sweeps (AU + US) = 0, plus 3 control searches.
- **Winning Hunter `get_store_top_ads`** ✅ tiktok ×2 (0) · google ×2 (fell back to meta = no Google ads; used as Meta top-10 data).
- **Winning Hunter `search_google_ads`** ✅ domain ×4 = 0 · AU keyword ×1 (fuzzy, discarded).
- **Winning Hunter `find_similar_shops`** ✅ ×2 (Pawwie = name noise; Canine Assist = 0).
- **Winning Hunter `brief_competitor`** ✅ ×2.
- **Winning Hunter `check_credits`** ✅ 13,377 left before the run; ~19 calls made.
- **Shopify `/products/<handle>.js` (plain GET)** — 1 of 14 answered (Selene). The rest hit a bot challenge (403), didn't connect, or got 406. Not bypassed. A Firecrawl re-fetch was refused by session policy → 🔁 WH ad price fields + firecrawl_search policy snippets.
- **firecrawl_search** ✅ 15 queries (store policy / price snippets).
- **playwright-skill** — not run this pass (carts not walked, because of the bot challenges above).
