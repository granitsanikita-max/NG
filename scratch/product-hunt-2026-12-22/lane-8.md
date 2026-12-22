# Lane 8 — high-margin supplements (run 22 Dec 2026)

Rule change for this lane: supplements allowed, margin rule strict (about US$45 left per first order before ads,
after product + shipping + ~3% payment fee, no minimum order, supplier connects to Shopify).

FX used (open.er-api.com, 22 Dec 2026 00:02 UTC): US$1 = £0.7825 = A$1.5414.
Ad counts: WinningHunter search_facebook_ads, searchkeyword=adtext, one country, last seen 2026-11-22..2026-12-22,
field `total` (all came back total_relation "eq"). ~26 WinningHunter calls used.

## 1. Suppliers

### Supliful (US) — the only supplier with usable numbers
- Source: supliful.com/blog/cost-of-starting-a-supplement-company (Supliful's own article, data to 27 Nov 2026), curl.
  - "The median product is about $11 at Tier 1. A brand on Pro pays under $9 from its first unit."
  - Pro plan $69/month ($48/month billed yearly). "A membership unlocks commercial orders."
  - The article also names "fulfillment" and a "processing fee" charged per order; amounts NOT shown. Not checked.
  - Median sample order $43 incl. shipping and fees.
- supliful.com home page FAQ example: "$12 base price sold at $30".
- Per-product prices are behind login ("View price") on every catalogue page. NOT seen for any single product.
- Catalogue: 189 items (supliful.com/sitemap/sitemap-catalog.xml). Problem-specific ones:
  ox-bile-complex-capsules, vision-support-capsules, liver-support-capsules, respiratory-lung-health-drops,
  dental-oral-health-chewables, iron-strips, coq10-ubiquinone-capsules, bone-heart-support-capsules,
  methylene-blue-drops, normal-blood-sugar drops/capsules, magnesium-glycinate, digestive-enzyme-pro-blend,
  libido-support-strips, hangover-strips. No tart cherry, no nattokinase, no D-mannose, no pet supplements.
- Ox Bile Complex page: artichoke extract 500 mg, proprietary blend 300 mg, ox bile powder (40% cholic acid) 125 mg,
  DigeZyme 50 mg, slippery elm 40 mg; 60 capsules; gross weight 2.4 oz / 0.15 lb. Three bottles = 0.45 lb.
- Iron strips: iron 19 mg (ferric saccharate) + folate 400 mcg, 30 strips, gross 0.14 lb.
- Shipping (given by coordinator, not re-checked): US $5.29 to 0.5 lb, $6.19 to 0.75 lb, $7.49 to 1 lb; UK $20;
  AU/NZ $25, duties unpaid.

### Specialist Supplements Ltd (UK, dropshipwebhosting.co.uk)
- No minimum order. Dropship per order to the customer, worldwide. No dropship fee: "all you pay is the postage".
- Own label: one-off setup fee (amount behind login), label printing free on every order, labels applied to dropship orders.
- Shopify: yes but semi-manual. "The Shopify API ... syncing orders to a secondary website where you can then transfer
  and pay for them." Free; self-install from their guide. Own Label must be bought first to use the API.
- Trade Member PLUS £18.50/month (paid 6 or 12 months ahead) = 17% off all product orders.
- Trade prices, postage rates and setup fee are ALL behind a (free) trade account login. NOT checked — no login allowed.
- Their own retail shop (specialistsupplements.com, WooCommerce store API, 63 products) gives retail prices, which are
  a ceiling on trade price: D-Mannose Power Complex £18.99, Nattokinase Power Complex £17.98, SPOREgone £13.99,
  CherryBeet £13.99, WATERgo £12.55, Nat-Lax TNT £13.99, EyeNourish £14.25, Liver Clear £13.99, MENOstage £12.99,
  DIGESTIVEaid £15.10, Magnesium 3 Complex £11.99, Liposomal D3+K2 drops £29.99.
- Dispatch 1–2 working days.

### Nutribl (UK, nutribl.com)
- Minimum 10 units per product (stock range of 120+ formulas). So NOT no-minimum.
- "Dropship Light 3PL": they hold your 10+ units and post per order. Prices "Please register to view prices". Not checked.
- No Shopify app found on the site. Fails the supplier rule (minimum order).

### Others looked at
- Selfnamed: no supplements on the site (cosmetics only).
- chancetobrand.de (Germany): print-on-demand supplements, no minimum; German site, prices not public. Not checked.
- bigarena.net (Bulgaria): EU print-on-demand supplements with Shopify integration, cash-on-delivery focus. Prices not public.
- Australia: no no-minimum own-label supplement dropshipper found (one search; australianprivatelabel.com.au is a
  manufacturer). Treat as "none found", not "none exists".
- shopisupp.com (US, "no minimum order") blocked the fetch (403). Not checked.

## 2. Ad counts (30 days)
| keyword | GB | AU | US |
|---|---|---|---|
| gallbladder | 394 | 563 | 1,781 |
| ox bile | – | – | 197 |
| candida | 446 | – | – |
| low iron | – | – | 1,189 |
| UTI | 1,348 | – | – |
| d-mannose (run with min_copy_length 400, so undercounts) | 797 | – | – |
| gout | 1,738 | 1,528 | – |
| restless legs | – | – | 1,787 |
| macular | – | – | 4,759 |
| bone density | – | – | 5,070 |
| fatty liver | – | – | 8,977 |
| dry mouth | – | – | 8,987 |
| mullein | – | – | 10,225 |
| water retention | 10,923 | – | – |
| bad breath | – | – | 13,242 |
| nattokinase | 15,285 | – | – |
| statin | – | – | 22,925 |
"–" = not counted.

## 3. Sellers and prices seen (store product JSON unless noted)
Gallbladder / ox bile:
- shop.drberg.com: Gallbladder Formula with Ox Bile 90 caps $36.99; Gallbladder Bundle $88.17; Gallbladder Bundle Complete $78.27.
  Store est. revenue $2.3–3.9M/30d, 377,570 visits/month (WinningHunter estimate); "Gallbladder Formula Extra Strength"
  is one of its three listed bestsellers. 114 products.
- store.drlivingood.com: Liver + Gallbladder Cleanse or Support $47.95, 2-pack $95.90, 3-pack $143.85. Store est. $2.2–3.9M/30d.
  17 of the 20 AU "gallbladder" ads sampled were Dr. Livingood (ad since 2026-09-27).
- cnpusa.com: "Gallbladder Complete" $48.95 is its first listed bestseller; store est. $240–430k/30d, visits +25% m1, +87% m3.
- bodybio.com: TUDCA 60 caps $59.99 (ads in US since 2026-08-24 and GB since 2026-09-18 with "no gallbladder" copy).
- drprimal.com: TUDCA 500mg $50 (GB ads since 2026-11-25, page has 1–4 ads).
- Small testers on the angle in US: Nukumo "Gut Calm" (since 2026-11-26), Betterbrand (2026-12-05),
  The Digestive Healing Circle / Brightwell Naturals Gut Control (2026-11-17), Liver Insider listicle (2026-11-03).
Candida (GB): Twenty First Century Herbs Candida Complex $12.95; "CandiClean" funnel (Nordic Wellness Trends, ad running
  since 2026-01-14); "Candicleanse" advertorial (healthbloguk.com, since 2026-11-20). Prices of the two funnels not read.
Low iron (US): pharmanutra-us.com SiderAL Forte $89 (store est. $85–150k/30d, visits +25% m1); nivara-shop FerraVital €66.95;
  loveyagutsbox lactoferrin (AU-priced, ad since 2026-04-13); Ferosom.
Other price proof from search_shopify_stores (Health, ≤12 products, AOV ≥ $50, keyword "supplement"):
  trygoodgrove.com tart cherry $49.99 / 2 for $79.99 / 3 for $99.99, est. $500–850k/30d (visits −44% m1);
  takeletloose.com Daily Regularity $52 / $104 / $156, est. $220–410k/30d; breathium.shop mullein $54.99 single,
  3-pack $74.99, est. $70–125k/30d; tokuhealth.com nattokinase $179.97, est. $180–290k/30d.

## 4. First-order maths
Formula: left = price − units×unit cost − shipping − 3% of price. Break-even ROAS = price ÷ left.

A. Post-gallbladder capsule, Supliful Ox Bile Complex, US customer
- Unit cost used: $11 (Supliful's stated MEDIAN Tier 1 product; this product's own price not seen). Pro: "under $9".
- 1 bottle at $49.99: 49.99 − 11 − 5.29 − 1.50 = $32.20 left. Fails.
- 2 bottles at $79.99: 79.99 − 22 − 5.29 − 2.40 = $50.30 left. ROAS 1.59.
- 3 bottles at $99.99 (default): 99.99 − 33 − 6.19 − 3.00 = $57.80 left. ROAS 1.73. (0.45 lb gross; $6.19 used in case
  packaging tips it over 0.5 lb.) On Pro at $9: $63.80 left, ROAS 1.57.
- Unknown per-order fulfilment/processing fee would come off these.
- Same bundle to Australia ($25 shipping): 99.99 − 33 − 25 − 3 = $38.99 (Tier 1) or $44.99 (Pro $9). Borderline, duties unpaid,
  and import rules for bovine bile not checked. To UK ($20): $43.99 / $49.99 but VAT and duty land on the customer. US only.
- Fixed: Supliful $69/month + Shopify.

B. Candida / yeast capsule, Specialist Supplements SPOREgone, UK customer
- Trade price not seen. Retail £13.99 is the ceiling.
- 3 bottles at £59.99 ($76.66): to leave $45 (£35.21) the three units plus postage must total £22.98 or less
  (59.99 − 1.80 fee − 35.21). With postage of, say, £4 that needs about £6.30 a unit, i.e. 45% of retail. Unverified.
- At the retail ceiling (3 × £13.99 = £41.97) it leaves £12–16. Fails unless trade is far below retail.

C. Low-iron strips, Supliful Iron Strips, US customer
- 3 packs at $89 (PharmaNutra sells one box at $89): 89 − 33 − 5.29 − 2.67 = $48.04 left at $11. ROAS 1.85.
- 2 packs at $69: 69 − 22 − 5.29 − 2.07 = $39.64. Fails.

## 5. Claims notes
- US (FDA/FTC + Meta): structure/function wording only ("supports fat digestion"); no "treats/cures diarrhea, bile acid
  malabsorption, anemia". Meta personal-attributes rule: do not write "you had your gallbladder removed" as an assertion
  about the viewer; competitors do it, it is still a rejection risk. DSHEA disclaimer on page.
- UK (ASA/CAP, GB Nutrition and Health Claims register): only authorised claims; no claim to prevent, treat or cure
  thrush/candida/UTI. "Candida cleanse" wording itself is a risk.

## 6. Verdict
Supplements are crowded almost everywhere I counted. Only one position came in under the 400 line with real supplier
numbers behind it: post-gallbladder digestive support (GB 394; "ox bile" US 197). The UK supplier route cannot be
costed without a trade login.
