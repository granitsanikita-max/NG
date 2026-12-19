# Product spec — Selfnamed "Peptide Ageless AM/PM Cream" 50 ml (locked product) — collected by F1, 19 Dec 2026

Method: Selfnamed product page rendered headless with Playwright (INCI / Certification / Packaging / Fulfilment tabs clicked) + Firecrawl scrape (JSON-LD) + curl of Selfnamed Help Center articles + Selfnamed product sheet PDF (Oct 2026). All lines below are VERBATIM from the cited page unless tagged otherwise. Raw captures saved in `refs/f1/` (cream_page.txt, cream_tabs.txt, serum_page.txt, serum_tabs.txt, sheet.pdf/sheet.txt).

## Sources
- [P1] https://www.selfnamed.com/en/private-label-products/face-care/peptide-ageless-am-pm-cream-o7VB3 · Selfnamed product page · opened 19 Dec 2026 (page shows USD to a non-logged-in visitor; GBP figures appear in the page's "suggested routine" widget)
- [P2] https://www.selfnamed.com/en/private-label-products/face-care/peptide-serum · Selfnamed product page (bundle partner) · 19 Dec 2026
- [P3] https://www.selfnamed.com/en/pricing · Selfnamed pricing page · JSON-LD dateModified 2026-10-27
- [P4] https://help.selfnamed.com/en/articles/10009962-what-is-selfnamed-s-shipping-time-and-costs · Help Center
- [P5] https://help.selfnamed.com/en/articles/15678727-are-peptide-and-collagen-claims-clinically-tested-and-what-can-i-say-in-my-store · Help Center · 27 Jun 2026
- [P6] https://help.selfnamed.com/en/articles/18696209-what-can-i-say-about-my-products-using-our-claims-study-results-and-free-from-statements · Help Center
- [P7] https://help.selfnamed.com/en/articles/18696204-can-i-get-the-cpsr-pif-notification-copies-or-test-reports-for-my-products · Help Center
- [P8] https://help.selfnamed.com/en/articles/18696203-responsible-person-details-for-your-product-pages-and-marketplaces-eu-uk-us · Help Center
- [P9] https://help.selfnamed.com/en/articles/10034210-what-is-the-shelf-life-of-selfnamed-products · Help Center · 23 Oct 2024
- [P10] https://help.selfnamed.com/en/articles/10034322-what-is-the-shelf-life-and-pao-for-airless-packaging-products · Help Center · 23 Oct 2024
- [P11] https://help.selfnamed.com/en/articles/17577511-do-selfnamed-products-have-tamper-evident-seals-batch-numbers-and-expiry-dates · Help Center
- [P12] https://help.selfnamed.com/en/articles/18445056-my-customer-wants-to-return-a-product-who-handles-it · Help Center
- [P13] https://help.selfnamed.com/en/articles/10702027-my-order-is-damaged-or-lost-what-should-i-do · Help Center · 14 Mar 2025
- [P14] https://help.selfnamed.com/en/articles/17577506-how-does-product-sync-work-between-selfnamed-and-shopify · Help Center
- [P15] https://help.selfnamed.com/en/articles/10034375-dropshipping-order-fulfillment-and-billing-process-explained · Help Center · 20 Oct 2026
- [P16] https://help.selfnamed.com/en/articles/17349899-how-do-pro-dropshipping-discounts-work · Help Center · 8 Oct 2026
- [P17] https://help.selfnamed.com/en/articles/10034387-does-selfnamed-offer-discounts · Help Center · 26 Aug 2026
- [P18] https://help.selfnamed.com/en/articles/18973141-can-i-use-selfnamed-s-photos-or-videos-to-market-my-products · Help Center
- [P19] https://help.selfnamed.com/en/articles/14286983-what-information-appears-automatically-on-my-labels · Help Center · 26 Mar 2026
- [P20] https://help.selfnamed.com/en/articles/10031898-design-requirements-for-selfnamed-products · Help Center · 19 Oct 2026
- [P21] https://help.selfnamed.com/en/articles/15678723-which-certificates-do-selfnamed-products-have-and-what-can-i-share-with-customers · Help Center · 27 Jun 2026
- [P22] https://help.selfnamed.com/en/articles/10034230-what-allergens-do-selfnamed-products-contain · Help Center
- [P23] https://help.selfnamed.com/en/articles/17577517-what-should-i-do-if-a-customer-reports-an-allergic-reaction-to-a-product · Help Center
- [P24] https://help.selfnamed.com/en/articles/10034211-how-are-selfnamed-products-tested · Help Center
- [P25] https://help.selfnamed.com/en/articles/15678721-where-are-selfnamed-products-made · Help Center · 27 Jun 2026
- [P26] Selfnamed product sheet "SN Product sheet 2026.10.pdf" linked from https://help.selfnamed.com/en/articles/15011078-selfnamed-product-sheet (copy in refs/f1/sheet.pdf). The help page itself warns it "may not always reflect the latest updates as immediately as the catalog".
- [P27] https://help.selfnamed.com/en/articles/10037681-where-does-selfnamed-ship-to · Help Center · 24 Jul 2026

## 1. Identity
| Field | Value | Tag |
|---|---|---|
| Name | Peptide Ageless AM/PM Cream | [P1] VERBATIM |
| Size | "50 ML / 1.69 FL OZ" | [P1] VERBATIM |
| Made in | "MADE IN LATVIA" | [P1] VERBATIM; sheet "LATVIA" [P26] |
| Maker | Legal name in page JSON-LD: "Cosmetics NORD, SIA", Mārupe, Latvia; "Most of our products are made in the EU, primarily in Latvia, home to our manufacturing through parent company MADARA Cosmetics and its 20 years of formulation heritage." | [P1] JSON-LD; [P25] VERBATIM |
| Status badge | "New" | [P1] VERBATIM |
| Best for / skin type | "Anti-age" / "Mature" | [P1] VERBATIM |
| Star features | "Smoothes fine lines, hydrating, boosts elasticity" | [P1] VERBATIM |
| Aroma | "Delicate floral and soft sweetness aroma" | [P1] VERBATIM |
| Texture / finish | Slider: Creamy (Light↔Rich), Dewy (Weightless↔Occlusive); FAQ: "The texture is lightweight and absorbs easily" | [P1] VERBATIM (slider position not machine-readable) |
| pH | "pH 5.1–5.3" | [P1] VERBATIM |
| Description (supplier copy) | "This firming cream is powered by a clinical-grade peptide complex to help improve skin elasticity and reduce the appearance of fine lines and wrinkles. Designed for both morning and evening use, it delivers balanced hydration and visible plumping benefits in one formula. The lightweight yet nourishing texture absorbs easily… helps promote a firmer, more youthful-looking complexion over time." | [P1] VERBATIM |

## 2. Full INCI (INCI tab, verbatim)
Aqua/Water, Simmondsia Chinensis (Jojoba) Seed Oil*, Glycerin, Pentylene Glycol, Polyglyceryl-6 Stearate, Cetearyl Alcohol, Sodium PCA, Dipalmitoyl Hydroxyproline, Propanediol, Parfum/Fragrance, Dicaprylyl Carbonate, Polyglyceryl-6 Behenate, Mangifera Indica (Mango) Seed Butter*, Caprylic/Capric Triglyceride, Coco-Caprylate, Fragaria Ananassa (Strawberry) Seed Oil, Vaccinium Myrtillus (Blueberry) Seed Oil*, Xanthan Gum, Hexapeptide-11, Phytosterols, Octyldodecanol, Palmitic Acid, Stearic Acid, Tocopherol, Ascorbyl Palmitate, Hydrolyzed Hyaluronic Acid, Sodium Hyaluronate, Sodium Phytate, Potassium Hydroxide, Leuconostoc/Radish Root Ferment Filtrate, Ginkgo Biloba (Ginkgo) Leaf Extract*, Citric Acid, Sodium Benzoate, Potassium Sorbate, CI 77491 (Iron Oxides)***, Linalyl Acetate**, Geranyl Acetate**, Linalool**, Geraniol**, Citronellol**
*Ingredients from organic farming · **From natural essential oils · ***Pure mineral pigments · "99% Natural origin of total" · "9% Organic of total" · "COSMOS NATURAL certified by ECOCERT Greenlife" — [P1] VERBATIM. Matches the brain handoff INCI exactly.

### Key-ingredient call-outs Selfnamed displays
"Peptides" · "Vitamin C" · "Vitamin E" · "0.1% Hyaluronic Acid" · "2% Sodium PCA" — [P1] VERBATIM. **No % is shown for Hexapeptide-11 or Dipalmitoyl Hydroxyproline on the cream page.** (The serum page shows "2%" next to "Hexapeptide-11 (Peptide)" — [P2].)
- INFERENCE (from INCI order): Hexapeptide-11 sits after Xanthan Gum (a thickener normally used <1%), and the "Vitamin C" is Ascorbyl Palmitate listed after Tocopherol, i.e. very low-level, mostly antioxidant/stabiliser. Dipalmitoyl Hydroxyproline sits high (8th, before fragrance).

## 3. Certifications, standards, claims Selfnamed lets you use
- Certification tab: "Ecocert COSMOS Natural. 99% of the total is of natural origin and 9% is organic." [P1]
- "Formula standards" (copy-able claims): "Gluten Free · Nut Free · Vegan · Alcohol Free · Reef Friendly · Clean Ingredients" [P1]. (Serum additionally lists "Natural Certified" and "Cosmeceutical Level" [P2].)
- "Certified partner": "FDA REGISTERED · B CORPORATION · GOOD MANUFACTURING PRACTICE" [P1]
- Product sheet row: Vegan YES · Gluten free YES · Nut free YES · Allergen-label free NO · Fragrance free NO · COSMOS NATURAL · PAO "Refer to expiry date" · pH 5.1–5.3 · Latvia · EU CPNP 5615226 · UK CPNP UKCP78700709 · weight 0.076 kg [P26] VERBATIM (pdftotext; column alignment checked by eye).
- **CLINICAL TESTING — NONE.** "No. Our peptide and collagen formulas, including the Collagen Boost Serum, Peptide Serum, Peptide AM/PM Cream, and Collagen Night Cream, are not backed by clinical studies. That means "clinically proven" and "clinically tested" are not claims to use for them, and neither are medical-sounding promises about what they do to the skin." [P5] VERBATIM
- Not dermatologically tested either (only the Collagen Boost Serum is named as "dermatologically tested and suitable for sensitive skin") [P5].
- What Selfnamed says is safe to say: "Helps improve the appearance of fine lines" · "For smoother, more radiant-looking skin" · "A peptide formula that supports your skincare routine". Avoid: "Clinically proven or clinically tested" · "Claims that the product builds, rebuilds, or increases collagen, or otherwise changes how the skin works" · "Any medical or treatment language" [P5].
- Comparisons: "Comparative claims like "gentler than retinol" or "no adjustment period" need separate evidence, so we can't confirm them." [P6] → **"works like Botox / a tweakment in a jar / alternative to filler" are comparative claims with NO evidence pack.**
- Test results: "You can use the results shown on the product page, with exactly that wording. Please don't add extra numbers, timeframes, or conclusions" [P7]. **The cream page shows NO test results / percentages-of-users.**
- Volunteer/lab testing (generic, all products): "each product is tested by volunteers who share their skin's reaction after testing and provide their subjective evaluation… each product is tested by a qualified chemist… We also send the items to external labs to make sure that the chosen preservatives work well" [P24].
- Cruelty-free: "we don't test (and never will) on animals" [P24].

## 4. Fragrance / allergens (GAP)
- Contains "Parfum/Fragrance" plus declarable EU allergens Linalool, Geraniol, Citronellol (+ Linalyl Acetate, Geranyl Acetate) from essential oils [P1].
- "A product containing allergens should never be described as allergen-free or hypoallergenic." [P23]
- Free-from: Selfnamed formulas are "free from synthetic fragrances, parabens, silicones, microplastics, and artificial colorants" — but "only make a free-from claim when that product's ingredient list confirms it" [P6]. For THIS cream the INCI supports: paraben-free, silicone-free, no synthetic fragrance (natural-origin fragrance). It does **not** support "fragrance-free", "hypoallergenic", "for sensitive skin".
- "Alcohol Free" claim is offered [P1]; INCI has Cetearyl Alcohol (a fatty alcohol, not drying ethanol) — INFERENCE: fine legally but expect sceptic comments.

## 5. Packaging
- "Bottle + Pump: PP (Polypropylene) #5… Paired with a matching PP pump." · "Cap: PP #5" · "Recycling: Because the bottle, cap, and pump are all made from the same PP #5 plastic, there's no need to separate them" [P1].
- The packaging drawing on the page is file `ceramide-night-cream-50ml-01-bottle-and-box` → same 50 ml pump bottle + box as Selfnamed's other 50 ml creams [P1]. Product photo set includes "with its box" [P1].
- So: **airless-style pump bottle, NOT a jar** (PAO = "Refer to expiry date" [P26], consistent with "Airless packaging… the Period After Opening (PAO) is not specified. Instead, you only need to look at the "best before" date" [P10]). → kills the classic "jar = air oxidises actives" objection; but no "swipe/stick" format and no premium glass jar look.
- No tamper seal: "We don't add separate tamper-evident seals, such as seal stickers or shrink bands." "Airless pump products don't have a peel-off seal." Tamper-evident only as custom packaging "starting from 5000 units per SKU" [P11].

## 6. Shelf life / freshness
- "Most Selfnamed products have a general shelf life of 2 years from the date of production. When you receive your products, you can expect them to have no less than a 6-month validity period… on average… 12 to 24 months." [P9]
- Batch number + expiry stamped at fulfilment [P11][P19].
- GAP: no "made fresh to order" claim is made by Selfnamed for the formula itself — orders are "filled and closed in its retail packaging at our production facility" [P11]; the *label* is printed per order. Don't claim "made fresh for you" (INFERENCE / unverified).

## 7. Label / box / design studio constraints
- Auto-printed locked "technical area": INCI, usage + warnings in multiple languages, volume, certification logos (ECOCERT/COSMOS, Vegan), PAO/recycling symbols, batch + expiry placeholders [P19].
- UK Responsible Person printed: "MyPure Ltd." Kent — "The MyPure details appear on your label when the country is set to UK in the Design Studio." Products "notified in the UK via SCPN" [P8].
- Artwork rules: 3 mm safe margin, min text 4.5 pt, 600 dpi images, ≤300% ink, PNG ≤10 MB, AI Design Checker [P20]. "Every design is checked for compliance before production" + free "Pre-Design Check" [P6].
- Box: product photos show a branded box [P1]; Pro adds "Custom gift boxes" and "Custom inserts" (thank-you card / sample sachets in every dropship parcel) [P3].
- Design changes apply to new orders without re-adding the product in Shopify [P14].

## 8. Photos / mockups we get
- "You can't use the photos or videos from our website. You can use the mockups you create in the Design Studio… We generate several mockups of your product that you can download and use in your store, ads, and on social media" [P18].
- Free plan: "Limited free product mockups"; Pro: "Styled mockups for listings", "3D mockup preview" [P3].
- → GAP for ads: **no real texture/model/UGC footage we're allowed to use**; Selfnamed's own texture + model shots on the product page are off-limits [P18]. We must create all lifestyle/texture content ourselves (we never hold the product unless we order samples — "Order sample" button exists on page [P1]).

## 9. Price (cost to us)
| Source | Unit price | Tag |
|---|---|---|
| Product page "suggested routine" widget (GBP) | "PRO price £5.25 £10.50" | [P1] VERBATIM |
| Product page headline (USD) | "Bulk Discount $7.30 · Regular Price $14.60" | [P1] VERBATIM |
| Product sheet Oct 2026 | "€12.90 · £11.40 · $15.80" ex VAT; RRP "€28.38 £25.08 $27.65" | [P26] VERBATIM — **CONFLICT**: older/higher than live page; live catalogue wins per [P26] note |
| Bundle partner Peptide Anti-Aging Serum 30 ml | live page "Bulk Discount $6.32 · Regular Price $15.80"; sheet "£11.30" ex VAT, RRP £24.86 | [P2][P26] VERBATIM (brain says £11.40 — small mismatch; confirm in logged-in GBP dashboard) |
- Prices shown are ex VAT ("Please know that the prices you see below are with the VAT excluded." [P4]). VAT: "We only charge VAT according to the merchant's VAT status, address and shipping address. Any custom taxes or other fees are not covered by Selfnamed." [P15]
- Supplier's own RRP suggestion: £25.08 [P26] → our £39–49 test price is 1.6–2× Selfnamed's suggested RRP (INFERENCE: fine for a brand, but white-label lookalikes may undercut).

## 10. Pricing plans — does Pro lower unit cost? YES (dropship 15% → up to 30%)
- Free $0: "15% off your first order", Design Studio, "Limited free product mockups", Shopify/WooCommerce/Squarespace/Wix, "Automatic order fulfillment", "US and EU fulfillment centers" [P3].
- Pro: "$29 /month ($348 billed yearly)" on card; FAQ text on same page says "Pro is $34/month or $348 annually ($29/month)"; JSON-LD FAQ says "$29/month or $288 annually ($24/month)" → **page contradicts itself; confirm in dashboard** [P3]. Promo "PROFIRST30… 30% off your first month of Pro… Dec 31 last day" [P3].
- Pro dropship discount: "Every Pro subscriber gets 15% off every dropshipping order." Tiers by previous month's net dropship sales (GBP): £0–2,999 → 15% · £3,000–4,499 → 18% · £4,500–8,499 → 20% · £8,500–16,999 → 22% · £17,000–42,499 → 26% · £42,500+ → 30% [P16].
- "PRO price £5.25" on page = the max bulk (25+ units, up to 70% off) price, NOT the dropship price [P1][P3][P17]. Dropship on Pro at launch ≈ £10.50 × 0.85 = £8.93 ex VAT (INFERENCE / arithmetic).
- "Free once you reach $13,500 in orders in a year" [P3].

## 11. Fulfilment + shipping to GB
- Fulfilment: "1–20: 2 working days" [P1][P4].
- UK Standard: "Usually arrives within 4 to 7 working days." <5 kg: "13.07 USD · 11.16 EUR · 9.76 GBP" (ex VAT) [P4]. JSON-LD on product page: GB rate USD 13.07, handling 0–2 days, transit 4–7 days [P1].
- UK Express: "1 working day delivery", <1 kg £16.57 [P4].
- → Customer-facing: ~6–9 working days door-to-door on standard (INFERENCE: 2 + 4–7). Ships from EU (Latvia) — post-Brexit import; "Any custom taxes or other fees are not covered by Selfnamed" [P15] — **GAP: whether UK customers ever get a customs/VAT charge on delivery is not stated; confirm with support.**
- Mainland only: "unable to ship to islands or offshore territories" [P27] → INFERENCE: check Northern Ireland / Scottish islands / Channel Islands handling.
- Landed cost estimate (Free plan): £10.50 + £9.76 = £20.26 ex VAT; Pro launch tier: £8.93 + £9.76 = £18.69 ex VAT (INFERENCE / arithmetic; VAT status unknown).

## 12. Shopify integration
- One-way sync Selfnamed → Shopify; your price/title/description/images edits are kept; "never change the SKU" (orders get declined); "There's no test mode. Every order sent to Selfnamed for fulfillment goes straight into production and is charged, including Shopify test orders"; Shopify Bundles / bundle apps "aren't tested… we can't guarantee they'll be fulfilled correctly"; "Multipacks that sell several units under one listing aren't mapped to our products" [P14].
- → **GAP for the offer: "Buy 2 get 1" / cream+serum bundles must be built as separate line items (qty), not as a multipack SKU — test before launch.**
- Billing: card saved; "charged only when the order comes in"; retries 72 h then auto-cancels [P15]. Shipping profiles must stay active and unaltered [P15].

## 13. Returns / defects
- "You do. Your brand sells to your customers, so you handle their returns and complaints… including the 14-day right of withdrawal that customers in the EU and UK have." "Set up your own return address… Our address can't be used for returns." "we don't accept returns of customized products. We only step in for items that arrived damaged or faulty." [P12]
- Damaged/lost: report within one month of delivery (or est. delivery for lost); reship "within 72 hours" in most cases [P13].
- Allergic reaction: brand collects details, Selfnamed (as RP) investigates and reports to authorities [P23].
- → Any money-back guarantee is 100% on our P&L (INFERENCE).

## 14. GAPS / RED FLAGS (product ↔ positioning)
1. **No clinical or dermatological testing** for this cream [P5] → can't say "clinically proven", "dermatologist tested", or quote % results. Biggest gap vs competitors who show "97% saw…" stats.
2. **"Clinical-grade peptide complex"** appears in Selfnamed's own description [P1] while their help centre bans "clinically tested/proven" [P5] → treat "clinical-grade" as risky wording; don't copy it.
3. **No Argireline (acetyl hexapeptide-8/-3), no Matrixyl, no PDRN/polynucleotides, no retinol** (INCI [P1]) → no "Botox-in-a-jar" ingredient story, no "salmon DNA" story. The only peptide is Hexapeptide-11; % not disclosed on the cream page.
4. **Contains fragrance + 5 essential-oil allergens** [P1] → can't sell as sensitive-skin / fragrance-free; collides with the "skin-care-savvy 45+ woman" who often asks for fragrance-free (to be checked against §2C data).
5. **Comparative claims unsupported** [P6] → "Botox alternative", "like a tweakment", "filler in a jar" = comparison claims with no evidence; plus UK ASA/CAP + POM rules (Botox is a POM name). The frame can only be *situational* (for women who don't want needles), never *equivalence*.
6. **Format:** pump bottle moisturiser, not a balm/stick/patch/device → the "tweakment you swipe" motto doesn't describe the product (it's not swiped). No instant visible effect mechanism (no blurring/tightening polymer, no optical pigment beyond trace CI 77491).
7. **Hyaluronic acid only 0.1%** (stated) — normal for creams but weak vs "filler" metaphors.
8. **No usable lifestyle imagery** [P18]; must produce our own.
9. **Price signals:** Selfnamed's own RRP £25.08 [P26]; anyone can white-label the identical formula (no exclusivity) → INFERENCE: copycat risk; also the same INCI may already be sold by other Selfnamed brands (search the INCI string later).
10. **Pro price contradictions** on pricing page [P3]; product-sheet vs live price conflict [P26 vs P1].
11. **Customs/duties for UK consumers** not addressed by Selfnamed [P15].
12. **No tamper seal** [P11] — minor trust issue for a face product bought online.

## So What → do this
The cream is a legit, COSMOS-Natural, vegan, EU-made peptide + HA day/night moisturiser in an airless pump — but it has **zero clinical/derm testing, fragrance allergens, no Argireline/PDRN, and a supplier ban on comparative or collagen-building claims.** Sell it as *the daily step for women who've decided against needles* (situational frame), never as an injectable substitute; budget to create all imagery; quote only Selfnamed's permitted wording; confirm in the logged-in GBP dashboard: live GBP dropship price, Pro price, UK customs handling, and Hexapeptide-11 %.
