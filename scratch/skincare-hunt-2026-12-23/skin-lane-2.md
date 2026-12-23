# skin-lane-2 — what a dropshipper can source in skincare / body / scalp with no minimum and own label

Run date: 23 Dec 2026 (UTC). Every figure below came from a page or feed fetched in this run unless marked otherwise. Nothing was logged into, ordered or signed up for.

Files
- Inventory CSV (222 rows: Selfnamed 125, Blanka 52, Supliful 45): `skin-supplier-actives.csv` in this folder. Columns include full INCI, position of each flagged active in the list, fragrance-free flag, stock flag, ships-to.
- Raw pages and parsers: `s2/` (Selfnamed pages `s2/sn/`, Blanka feed `s2/bl/all.json`, Supliful pages `s2/sup/pg/`, other supplier pages `s2/sup/*.txt`, `s2/oth/`).
- Full active table (343 rows): section 3 below, also `s2/active_table.md`.

## 1. Corrections to the "known facts"

1. Supliful is NOT US-only. 40 of its 45 cosmetics list GB, AU, NZ and CA in the product's availability data; 5 are US-only (Hydro Balancing Gel-Cream, PDRN Brightening Serum, Skin Firming Cream, Skin Hydration Cream, Sleep Plus Collagen Cream). International shipping is FedEx 3–5 business days, duties unpaid: UK up to 1 lb US$20, 1–2 lb US$21; Australia/NZ up to 1 lb US$25, 1–2 lb US$27 (help article 6721922). UK orders need the seller's EORI number. Unit prices are still behind login.
2. Selfnamed UK express under 1 kg is £12.25 (US$16.40), not £16.57 (lane-7 notes mixed it with an EU figure). Standard UK is still £9.76 flat under 5 kg.
3. Blanka's free plan does not auto-fulfil store orders: free = connect a store, publish up to 3 products, order samples (max 3 units per SKU). Fulfilment needs a paid plan: US$39 / 79 / 149 a month (US$26 / 49 / 74 billed yearly).
4. Blanka states it does NOT act as UK/EU Responsible Person and supplies no PIF/CPSR (faq 13623902).
5. Printful and Printify: no skincare found in either catalogue on 23 Dec 2026 (Printful skincare URLs 404 or redirect to the blog; catalogue search for lotion/serum/shampoo returned 0 at both). A search result still shows a Printful "create your own skincare brand" page title, but the page itself did not load.
6. Selfnamed Pro confirmed on its pricing page: US$34/month or US$348/year (US$29/month); 15% off dropship orders, rising to 18% at US$4,000/month spend.

## 2. Supplier table

| Supplier | Minimum | Unit cost | Shipping per order | Monthly fee | Shopify | UK/EU Responsible Person | Verdict |
|---|---|---|---|---|---|---|---|
| Selfnamed (selfnamed.com, Latvia; US hub North Carolina) | None | Face US$11.00–20.70 (median 15.70, 71 products); body US$4.20–18.20 (median 12.00, 32); hair US$8.40–18.10 (median 13.30, 22) | UK £9.76 flat under 5 kg, 4–7 days; US US$7.77 under 0.5 kg / 9.54 to 1 kg / 9.80 to 2 kg, 2–5 days; EU core €7.38 under 2 kg. No AU/NZ/CA | Free; Pro US$34 (US$29 yearly) = 15% off | Yes (app) | Yes: Nord Beauty SIA (EU), MyPure Ltd (UK), POD Skincare Lab Inc (US) — help 10034150 | Only supplier found that is no-minimum + own label + UK-legal out of the box |
| Blanka (blankabrand.com, ships from Dallas) | None "for most products" | Skincare/body/hair US$6.00–28.70 (median 16.65, 52 products) | US US$9.99; Canada 19.99; UK, France, Oceania, rest of world US$25.99. On-demand delivery 8–14 business days N. America, 10–23 global, 12–31 AU/NZ | US$39 / 79 / 149 (needed for fulfilment) | Yes | No (stated). No PIF/CPSR | Usable for US only. UK/AU: slow, US$25.99, no RP |
| Supliful (supliful.com, US) | None | Not public (login) | US by weight: US$5.29 up to 0.5 lb, 6.19, 7.49 to 1 lb, 9.99 to 2 lb. UK US$20–21, AU/NZ US$25–27, duties unpaid | Pro US$69 (US$48 yearly) required for store orders; plus fulfilment fee US$1.99 first unit + US$1.29 each extra | Yes | Not stated anywhere seen | 45 cosmetics with full INCI public. Cost unknown until an account is opened |
| DR.HC Cosmetic Lab (drhc-cosmetics.com, US) "YOURS" dropship programme | None | 50% of its public prices: serums 15 g about US$29–32, creams 40 g about US$29–45, soaps about US$14.50 | Ships worldwide from US by USPS; retail table shows US from US$12.99, international about US$28–31 on small orders (not confirmed these apply to dropship orders) | US$120/month or US$1,200/year, plus US$100 setup, plus about US$40/month ordering app | Its own store is Shopify; auto-ordering via third-party app | Not seen | Too expensive: unit cost about double Selfnamed and a US$120 monthly fee |
| BeautyBoss (beautyboss.com, Shopify app, US) | "No minimums" | Home page shows a US$12 cost-of-goods example on a US$60 sale; real price list not public | Not public. Free-shipping offer is "within the US only" | App listing US$67/month; home page shows a US$297 storefront offer | Yes | Not seen | US only as far as can be seen; prices unverified |
| viaGlamour (viaglamour.com, Canada) | None | Hyaluronic serum US$15.80, clay mask US$8.25, face scrub US$8.99 | Not captured | Membership needed for logo; price not captured | Yes (app) | Not seen | Almost all makeup; a handful of skincare items |
| Options Ltd (optionsltd.co.uk, East Sussex, UK) | 12 units per order (can be 12 different products); tubes 25 | Not public (new site, login). Order delivery £9.45 UK mainland | Stock is bought first, stored free at Options, then sent per order: £5.75 PER PRODUCT (3 items to one customer = £17.25). UK only. Lead time 2–5 weeks for stock | None stated | Plugin link to their shipping software ("we would need to log into your website") | Says it "has all the required paperwork"; RP not named | Real UK option but not zero-stock, and per-item fee kills bundles |
| Private Label Skin Care Pty Ltd (privatelabelskincare.com.au, Gold Coast) | 1 unit (1–9 units at full price) | Face range 29 products: A$18–20 each at 1–9 units (sheet mask A$7.75); A$10 at 1,000. Label printing adds A$15 per small order | Not checked | None | Its own store is Shopify | n/a (Australia) | NO dropshipping: its terms say "We do not have drop shipping services". Good only for holding own stock in Australia |
| ACPharm Private Label Skincare (Mermaid Waters, Qld) | 5 units (directory listing, not its own site) | Not checked | Not checked | — | — | — | Lead only, unverified |
| Serum Works (serumworks.com.au) | Small batch | Not captured | No per-order dropship terms seen | — | — | — | Not a dropshipper as far as seen |
| Onoxa (onoxa.com) | Earlier lane: 12 units, stock shipped to you | — | — | — | — | — | Not re-verified this run (FAQ page returned almost no text) |
| Printful / Printify | — | — | — | — | — | — | No skincare in catalogue on 23 Dec 2026 |
| UK contract labs (Herrco 3,000/SKU, Hera Beauty 1,000, Natural Spa Factory 500) | High | — | No dropship | — | — | — | From Selfnamed's own blog comparison (a competitor source); not verified on their own sites |

Plain reading: for the UK there is one real no-stock route (Selfnamed). For the US there are three (Selfnamed, Blanka, Supliful) plus two unverified/expensive ones. For Australia there is no local no-stock own-label supplier found; the only routes are Supliful (US$25–27 shipping, duties unpaid, price unknown) and Blanka (US$25.99, 12–31 business days).

## 3. What is in the catalogues

Scope: Selfnamed face/body/hair pages (125 unique products after removing duplicate variants; gift boxes, sample sets and sachets have no ingredient list on the page and are left out), Blanka skincare/body/hair/men (52 of 134 feed products; makeup left out), Supliful Facial Care/Bath/Body Care/Hair Care (45).

Fragrance: Selfnamed 17 fragrance-free, 4 with essential oils only, 104 perfumed. See CSV for Blanka and Supliful.

Stock flags on Selfnamed pages: 18 of the 125 in-scope products show OutOfStock (incl. Acne Spot Care, SPF products, bath bombs).

Actives found in NONE of the three catalogues: mandelic acid, tranexamic acid, benzoyl peroxide, piroctone olamine, zinc pyrithione, sulfur, aluminium antiperspirant salts, hypochlorous acid, willow bark. Also effectively missing: keratolytic urea (only a trace in one Blanka moisturiser, #29 of its list; Selfnamed has 5% hydroxyethyl urea, which is a humectant, not the same thing), true ceramides (one Supliful cream only; Selfnamed's "Ceramide Barrier Night Cream" uses glycosphingolipids), azelaic acid (one Supliful serum at #20 of its list), colloidal oatmeal as a named active (oat extracts only), any anti-dandruff active except climbazole in one Blanka rinse-off shampoo (#12 of its list).

What that means: the no-minimum catalogues cover "cosmetic" positions (hydration, glow, anti-age peptides, mild exfoliation with glycolic/lactic acid, niacinamide, kojic/arbutin dark-spot, bakuchiol, sensitive fragrance-free, zinc PCA oil control, caffeine eye, scalp serum, beard, baby). They do NOT cover the medicated-feeling problem solvers: dandruff/seb derm, acne with benzoyl peroxide or 2% salicylic (Selfnamed's acne product is not sold in the US and is out of stock), keratosis pilaris/cracked heels (no urea or strong lactic body product), antiperspirant, fungal, eczema with colloidal oatmeal.

Reading the table: "#3 of 21" means the active is the 3rd ingredient of 21, so near the top = meaningful amount; near the bottom = trace (lactic acid and ascorbyl palmitate are mostly pH adjuster / antioxidant at the end of the list). FF = fragrance-free, EO = essential oils but no perfume, frag = perfumed, ? = no ingredient list on page.

| Active | Supplier | Product (size) | Unit price | Position in ingredient list | Fragrance | Ships to |
|---|---|---|---|---|---|---|
| salicylic acid | Blanka | Volumizing Hair Spray (not stated on page) | US$19.90 | #13 of 14 | frag | US; UK/AU at $25.99 duties unpaid |
| salicylic acid | Selfnamed | Purifying Toner (200 ml) | US$12.00 / £8.70 | #9 of 15 | EO | US, UK, EU |
| salicylic acid | Selfnamed | Acne Spot Care (Limited Edition) (15 ml) (page: out of stock) | US$15.10 | #10 of 40 | frag | NOT US; UK, EU |
| glycolic acid | Blanka | Glycolic Acid Serum (not stated on page) | US$16.30 | #2 of 10 | FF | US; UK/AU at $25.99 duties unpaid |
| glycolic acid | Blanka | Night Renewal Creme (not stated on page) | US$19.60 | #3 of 33 | frag | US; UK/AU at $25.99 duties unpaid |
| glycolic acid | Selfnamed | Glycolic Acid Exfoliating Toner (250 ml) | US$16.00 / £11.60 | #2 of 12 | FF | US, UK, EU |
| lactic acid | Blanka | Coconut Moisture Conditioner (not stated on page) | US$12.90 | #16 of 29 | frag | US; UK/AU at $25.99 duties unpaid |
| lactic acid | Selfnamed | AHA Peeling Concentrate (30 ml) | US$15.90 / £11.50 | #2 of 9 | FF | US, UK, EU |
| lactic acid | Selfnamed | Scalp Care Exfoliating Serum (30 ml) | US$13.30 | #2 of 8 | FF | US, UK, EU |
| lactic acid | Selfnamed | Cleansing Foam (150 ml) | US$11.70 | #7 of 14 | frag | US, UK, EU |
| lactic acid | Selfnamed | 3-in-1 Curly Hair Treatment (200 ml) | US$11.70 | #7 of 18 | frag | US, UK, EU |
| lactic acid | Selfnamed | Keratin Shine Leave-In Hair Mist (100 ml) | US$12.70 | #7 of 17 | frag | US, UK, EU |
| lactic acid | Selfnamed | Sensitive Skin Face & Body Cleanser (390 ml) | US$12.50 | #8 of 15 | frag | US, UK, EU |
| lactic acid | Selfnamed | Fresh Conditioner, Citrus Cocktail (370 ml) | US$12.90 | #8 of 23 | frag | US, UK, EU |
| lactic acid | Selfnamed | Blemish Purifying Face Wash (140 ml) | US$15.50 | #9 of 25 | frag | US, UK, EU |
| lactic acid | Selfnamed | Clay Mask for Pores and Blackheads (90 ml) | US$17.70 / £12.80 | #9 of 27 | FF | US, UK, EU |
| lactic acid | Selfnamed | Curly Hair Shampoo (390 ml) | US$13.30 | #10 of 20 | frag | US, UK, EU |
| lactic acid | Selfnamed | Keratin Intensive Rescue Hair Mask (170 ml) | US$18.10 / £13.10 | #10 of 35 | frag | US, UK, EU |
| lactic acid | Selfnamed | Baby Foaming Wash (150 ml) | US$12.40 | #11 of 12 | FF | US, UK, EU |
| lactic acid | Selfnamed | Hydrating Toner (200 ml) | US$12.00 / £8.70 | #11 of 12 | FF | US, UK, EU |
| lactic acid | Selfnamed | Micellar Cleansing Water (200 ml) | US$12.00 / £8.70 | #11 of 13 | frag | US, UK, EU |
| lactic acid | Selfnamed | Purifying Mousse (190 ml) (page: out of stock) | US$13.30 / £9.60 | #11 of 25 | frag | US, UK, EU |
| lactic acid | Selfnamed | Radiant Glow Facial Wash (145 ml) | US$15.70 / £11.30 | #11 of 26 | frag | US, UK, EU |
| lactic acid | Selfnamed | Gloss Conditioner, Smoky Green Vetiver (370 ml) | US$14.10 / £10.20 | #11 of 24 | frag | US, UK, EU |
| lactic acid | Selfnamed | BiPhasic Make-up Remover, Fragrance Free (100 ml) | US$17.50 / £12.60 | #13 of 23 | FF | US, UK, EU |
| lactic acid | Selfnamed | Double Hydration Boost Gel + HA (30 ml) | US$14.10 / £10.20 | #14 of 20 | frag | US, UK, EU |
| lactic acid | Selfnamed | Hyaluronic Hydrogel Lip Mask (7 g) | US$20.70 | #16 of 28 | frag | US, UK, EU |
| lactic acid | Selfnamed | Exosome & Niacinamide Serum (30 ml) | US$16.30 / £11.80 | #16 of 21 | FF | US, UK, EU |
| lactic acid | Selfnamed | Moisturising Conditioner (290 ml) (page: out of stock) | US$14.10 / £10.20 | #16 of 24 | frag | US, UK, EU |
| lactic acid | Selfnamed | Caffeine + Vitamin C Energizing Hydrogel Eye Patches (7 g) | US$16.35 | #17 of 19 | FF | US, UK, EU |
| lactic acid | Selfnamed | Anti-Age Hydrogel Eye Patches (7 g) | US$16.35 | #18 of 24 | FF | US, UK, EU |
| lactic acid | Selfnamed | Gentle Cleansing Milk (190 ml) | US$11.90 / £8.60 | #18 of 32 | frag | US, UK, EU |
| lactic acid | Selfnamed | Pigment Perfecting Serum (30 ml) | US$17.40 / £12.50 | #18 of 34 | frag | US, UK, EU |
| lactic acid | Selfnamed | Retinol Alternative Serum (30 ml) | US$16.50 / £11.90 | #19 of 34 | frag | US, UK, EU |
| lactic acid | Selfnamed | Icelandic Volcano Face & Body Scrub (170 ml) | US$15.20 | #20 of 27 | frag | US, UK, EU |
| lactic acid | Selfnamed | 5% Hydroxyethyl Urea + 2% Panthenol Body Cream (280 ml) | US$16.40 | #20 of 34 | frag | US, UK, EU |
| lactic acid | Selfnamed | Baby Body Lotion (190 ml) | US$12.60 | #21 of 22 | frag | US, UK, EU |
| lactic acid | Selfnamed | Silk Skin Hand Cream, Spices & Sandalwood (270 ml) | US$14.10 / £10.20 | #22 of 35 | frag | US, UK, EU |
| lactic acid | Selfnamed | Silk Skin Hand Cream, Woody Amber & Leather (270 ml) | US$14.10 / £10.20 | #23 of 33 | frag | US, UK, EU |
| lactic acid | Selfnamed | Keratin Volume Boost Conditioner (390 ml) | US$14.60 / £10.50 | #23 of 29 | frag | US, UK, EU |
| lactic acid | Selfnamed | Sensitive Skin Body Cream (190 ml) | US$14.90 | #25 of 30 | frag | US, UK, EU |
| lactic acid | Selfnamed | Nourishing Rich Cream, Fragrance Free (50 ml) | US$18.00 / £13.00 | #25 of 25 | FF | US, UK, EU |
| lactic acid | Selfnamed | Light Moisturising Day Cream (50 ml) | US$17.40 / £12.50 | #28 of 42 | frag | US, UK, EU |
| lactic acid | Selfnamed | Anti-Age Night Cream (50 ml) | US$17.60 | #30 of 34 | frag | US, UK, EU |
| lactic acid | Selfnamed | Ceramide Barrier Night Cream (50 ml) | US$17.60 / £12.70 | #31 of 47 | frag | US, UK, EU |
| lactic acid | Supliful | Peptide Hair Growth Serum (1 fl oz) | login | #15 of 26 | FF | US; UK, AU (DDU) |
| lactic acid | Supliful | Botanical Hair Growth Serum (2 fl oz) | login | #16 of 23 | FF | US; UK, AU (DDU) |
| urea | Blanka | Oil-Free Daily Moisturizer (not stated on page) | US$16.00 | #29 of 34 | FF | US; UK/AU at $25.99 duties unpaid |
| hydroxyethyl urea | Selfnamed | 5% Hydroxyethyl Urea + 2% Panthenol Body Cream (280 ml) | US$16.40 | #4 of 34 | frag | US, UK, EU |
| niacinamide | Blanka | Niacinamide Vitamin Boost Serum (not stated on page) | US$18.10 | #4 of 12 | FF | US; UK/AU at $25.99 duties unpaid |
| niacinamide | Blanka | Hair & Scalp Renewal Serum (not stated on page) | US$14.50 | #5 of 18 | FF | US; UK/AU at $25.99 duties unpaid |
| niacinamide | Blanka | Active Eye Cream (15mL) | US$23.80 | #19 of 30 | FF | US; UK/AU at $25.99 duties unpaid |
| niacinamide | Selfnamed | Niacinamide Gel Moisturiser (50 ml) | US$15.50 / £11.20 | #3 of 15 | frag | US, UK, EU |
| niacinamide | Selfnamed | Exosome & Niacinamide Serum (30 ml) | US$16.30 / £11.80 | #8 of 21 | FF | US, UK, EU |
| niacinamide | Selfnamed | Anti-Age Hydrogel Eye Patches (7 g) | US$16.35 | #11 of 24 | FF | US, UK, EU |
| niacinamide | Supliful | 10% Niacinamide Serum (1 fl oz) | login | #3 of 14 | FF | US; UK, AU (DDU) |
| niacinamide | Supliful | Vitamin Glow Serum ((oz/lbs/ml): 1 fl oz) | login | #6 of 18 | FF | US; UK, AU (DDU) |
| niacinamide | Supliful | Watermelon Hydration Moisturizer (1.7 fl oz (50ml)) | login | #9 of 34 | EO | US; UK, AU (DDU) |
| niacinamide | Supliful | Dark Spot Serum for Normal Skin (1 fl oz) | login | #12 of 30 | frag | US; UK, AU (DDU) |
| azelaic acid | Supliful | Dark Spot Serum for Normal Skin (1 fl oz) | login | #20 of 30 | frag | US; UK, AU (DDU) |
| alpha arbutin | Blanka | Active Eye Cream (15mL) | US$23.80 | #12 of 30 | FF | US; UK/AU at $25.99 duties unpaid |
| alpha arbutin | Selfnamed | Pigment Perfecting Serum (30 ml) | US$17.40 / £12.50 | #9 of 34 | frag | US, UK, EU |
| kojic acid | Selfnamed | Targeted Dark Spot Care, 1% Kojic Acid (15 ml) | US$14.20 / £10.30 | #9 of 30 | frag | US, UK, EU |
| kojic acid | Selfnamed | Brightening Face & Hand Exfoliator with Kojic Acid (150 ml) | US$14.30 / £10.30 | #11 of 34 | frag | US, UK, EU |
| kojic acid | Selfnamed | Dark Spot Face Cream with Kojic Acid (50 ml) | US$14.90 / £10.80 | #12 of 33 | frag | US, UK, EU |
| kojic acid | Supliful | Dark Spot Serum for Normal Skin (1 fl oz) | login | #13 of 30 | frag | US; UK, AU (DDU) |
| vitamin C form | Blanka | Niacinamide Vitamin Boost Serum (not stated on page) | US$18.10 | #3 of 12 | FF | US; UK/AU at $25.99 duties unpaid |
| vitamin C form | Blanka | Tanning Drops (not stated on page) | US$19.90 | #17 of 21 | EO | US; UK/AU at $25.99 duties unpaid |
| vitamin C form | Blanka | Active Eye Cream (15mL) | US$23.80 | #17 of 30 | FF | US; UK/AU at $25.99 duties unpaid |
| vitamin C form | Blanka | Men's Under Eye Cream (not stated on page) | US$24.20 | #19 of 26 | frag | US; UK/AU at $25.99 duties unpaid |
| vitamin C form | Blanka | Age Defying Serum (not stated on page) | US$19.60 | #20 of 22 | EO | US; UK/AU at $25.99 duties unpaid |
| vitamin C form | Blanka | Men's Face Moisturizer (not stated on page) | US$24.00 | #32 of 41 | frag | US; UK/AU at $25.99 duties unpaid |
| vitamin C form | Selfnamed | Vitamin C Serum (30 ml) | US$16.60 / £12.00 | #7 of 45 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Targeted Dark Spot Care, 1% Kojic Acid (15 ml) | US$14.20 / £10.30 | #14 of 30 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Caffeine + Vitamin C Energizing Hydrogel Eye Patches (7 g) | US$16.35 | #15 of 19 | FF | US, UK, EU |
| vitamin C form | Selfnamed | Youthful Glow Serum (30 ml) | US$16.20 | #16 of 24 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Pigment Perfecting Serum (30 ml) | US$17.40 / £12.50 | #17 of 34 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Baby Body Lotion (190 ml) | US$12.60 | #18 of 22 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Brightening Face & Hand Exfoliator with Kojic Acid (150 ml) | US$14.30 / £10.30 | #18 of 34 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Dark Spot Face Cream with Kojic Acid (50 ml) | US$14.90 / £10.80 | #18 of 33 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Hyaluronic Acid Face Cream for Men (50 ml) | US$16.20 / £11.70 | #18 of 34 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Moisturising Day Cream (50 ml) | US$16.20 / £11.70 | #18 of 34 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Moisturising Day Cream (15 ml) | US$12.00 / £8.70 | #18 of 34 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Silk Skin Body Serum, Spices & Sandalwood (270 ml) | US$12.10 | #19 of 38 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Silk Skin Body Serum, Woody Amber & Leather (270 ml) | US$12.10 / £8.70 | #19 of 35 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Hydrating Serum (30 ml) | US$17.40 / £12.50 | #19 of 37 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Sensitive Skin Moisturiser, Fragrance Free (50 ml) | US$14.20 / £10.30 | #19 of 22 | FF | US, UK, EU |
| vitamin C form | Selfnamed | Deep Cleanse Scalp Scrub, Rosemary & Mint (170 ml) | US$17.00 / £12.30 | #19 of 32 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Blemish Care Moisturiser (50 ml) | US$15.30 | #20 of 43 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Calming Eye Cream (15 ml) | US$15.80 / £11.40 | #20 of 36 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Peptide Anti-Aging Serum (30 ml) | US$15.80 / £11.40 | #20 of 37 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Smoothing Eye Cream (15 ml) | US$13.60 | #20 of 35 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Sensitive Skin Body Cream (190 ml) | US$14.90 | #21 of 30 | frag | US, UK, EU |
| vitamin C form | Selfnamed | 3-in-1 Eye Cream for Men (15 ml) | US$15.80 / £11.40 | #21 of 37 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Gentle Cleansing Milk (190 ml) | US$11.90 / £8.60 | #21 of 32 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Light Moisturising Day Cream (50 ml) | US$17.40 / £12.50 | #21 of 42 | frag | US, UK, EU |
| vitamin C form | Selfnamed | 5% Hydroxyethyl Urea + 2% Panthenol Body Cream (280 ml) | US$16.40 | #22 of 34 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Sensitive Skin Overnight Cream, Fragrance Free (50 ml) | US$15.10 / £10.90 | #22 of 24 | FF | US, UK, EU |
| vitamin C form | Selfnamed | Anti-Age Day Cream (50 ml) | US$16.50 / £11.90 | #23 of 42 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Anti-Age Day Cream (15 ml) (page: out of stock) | US$13.80 / £10.00 | #23 of 42 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Brightening Eye Cream (15 ml) | US$13.50 / £9.70 | #23 of 37 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Nourishing Rich Cream, Fragrance Free (50 ml) | US$18.00 / £13.00 | #23 of 25 | FF | US, UK, EU |
| vitamin C form | Selfnamed | Peptide Age - Defying Eye Cream (15 ml) | US$11.00 / £8.00 | #23 of 40 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Silk Skin Hand Cream, Spices & Sandalwood (270 ml) | US$14.10 / £10.20 | #24 of 35 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Acne Spot Care (Limited Edition) (15 ml) (page: out of stock) | US$15.10 | #24 of 40 | frag | NOT US; UK, EU |
| vitamin C form | Selfnamed | Keratin Intensive Rescue Hair Mask (170 ml) | US$18.10 / £13.10 | #24 of 35 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Silk Skin Hand Cream, Woody Amber & Leather (270 ml) | US$14.10 / £10.20 | #25 of 33 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Peptide Ageless AM/PM Cream (50 ml) | US$14.60 / £10.50 | #25 of 40 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Retinol Alternative Eye Serum (15 ml) | US$15.20 / £11.00 | #26 of 41 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Retinol Alternative Moisturiser (50 ml) | US$12.90 / £9.30 | #27 of 39 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Anti-Age Night Cream (50 ml) | US$17.60 | #28 of 34 | frag | US, UK, EU |
| vitamin C form | Selfnamed | Ceramide Barrier Night Cream (50 ml) | US$17.60 / £12.70 | #29 of 47 | frag | US, UK, EU |
| vitamin C form | Supliful | Vitamin C Serum (1 fl oz) | login | #3 of 18 | frag | US; UK, AU (DDU) |
| vitamin C form | Supliful | Botanical Hair Growth Serum (2 fl oz) | login | #8 of 23 | FF | US; UK, AU (DDU) |
| vitamin C form | Supliful | Vitamin Glow Serum ((oz/lbs/ml): 1 fl oz) | login | #9 of 18 | FF | US; UK, AU (DDU) |
| retinol/retinal | Blanka | Collagen and Retinol Serum (not stated on page) | US$18.50 | #3 of 14 | FF | US; UK/AU at $25.99 duties unpaid |
| retinol/retinal | Blanka | Night Renewal Creme (not stated on page) | US$19.60 | #22 of 33 | frag | US; UK/AU at $25.99 duties unpaid |
| retinol/retinal | Blanka | Men's Under Eye Cream (not stated on page) | US$24.20 | #22 of 26 | frag | US; UK/AU at $25.99 duties unpaid |
| retinol/retinal | Blanka | Men's Face Moisturizer (not stated on page) | US$24.00 | #34 of 41 | frag | US; UK/AU at $25.99 duties unpaid |
| retinol/retinal | Supliful | Retinol and Peptide Face Serum ((oz/lbs/ml): 1 fl oz) | login | #4 of 13 | FF | US; UK, AU (DDU) |
| retinol/retinal | Supliful | Anti Aging Moisturizer (not stated) | login | #11 of 19 | frag | US; UK, AU (DDU) |
| bakuchiol | Selfnamed | Natural Retinol Alternative Oil Serum (30 ml) | US$16.80 / £12.10 | #7 of 19 | frag | US, UK, EU |
| retinol alternative (bidens pilosa) | Selfnamed | Pigment Perfecting Serum (30 ml) | US$17.40 / £12.50 | #12 of 34 | frag | US, UK, EU |
| retinol alternative (bidens pilosa) | Selfnamed | Retinol Alternative Serum (30 ml) | US$16.50 / £11.90 | #12 of 34 | frag | US, UK, EU |
| retinol alternative (bidens pilosa) | Selfnamed | Retinol Alternative Moisturiser (50 ml) | US$12.90 / £9.30 | #14 of 39 | frag | US, UK, EU |
| retinol alternative (bidens pilosa) | Selfnamed | Retinol Alternative Eye Serum (15 ml) | US$15.20 / £11.00 | #16 of 41 | frag | US, UK, EU |
| ceramides | Supliful | Anti Aging Moisturizer (not stated) | login | #13 of 19 | frag | US; UK, AU (DDU) |
| ceramide-like lipids (glycosphingolipids) | Selfnamed | Smoothing Eye Cream (15 ml) | US$13.60 | #21 of 35 | frag | US, UK, EU |
| ceramide-like lipids (glycosphingolipids) | Selfnamed | Sun Protection SPF50 Stick, no tint (12 g) (page: out of stock) | US$14.20 / £10.30 | #23 of 29 | frag | NOT US; UK, EU |
| ceramide-like lipids (glycosphingolipids) | Selfnamed | Sun Protection SPF50 Stick, with tint (12 g) (page: out of stock) | US$12.70 | #23 of 29 | frag | NOT US; UK, EU |
| ceramide-like lipids (glycosphingolipids) | Selfnamed | Ceramide Barrier Night Cream (50 ml) | US$17.60 / £12.70 | #25 of 47 | frag | US, UK, EU |
| colloidal oatmeal / oat | Blanka | Embrace Collagen Moisturizer (50mL) | US$28.70 | #9 of 17 | frag | US; UK/AU at $25.99 duties unpaid |
| colloidal oatmeal / oat | Blanka | Extreme Moisture Blend (30 mL; 1 fl oz) | US$8.90 | #10 of 19 | FF | US; UK/AU at $25.99 duties unpaid |
| colloidal oatmeal / oat | Selfnamed | Flexible Hold Hair Gel with Plant Protein (100 ml) | US$11.90 | #9 of 17 | EO | US, UK, EU |
| colloidal oatmeal / oat | Supliful | Oat Milk Honey Soap (not stated) | login | #4 of 5 | frag | US; UK, AU (DDU) |
| panthenol | Blanka | Niacinamide Vitamin Boost Serum (not stated on page) | US$18.10 | #5 of 12 | FF | US; UK/AU at $25.99 duties unpaid |
| panthenol | Blanka | Volumizing Hair Spray (not stated on page) | US$19.90 | #6 of 14 | frag | US; UK/AU at $25.99 duties unpaid |
| panthenol | Blanka | Luxe Leave-In Conditioner (not stated on page) | US$20.90 | #6 of 14 | frag | US; UK/AU at $25.99 duties unpaid |
| panthenol | Blanka | Bounce Boost Mousse (not stated on page) | US$20.90 | #6 of 14 | frag | US; UK/AU at $25.99 duties unpaid |
| panthenol | Blanka | Mild Toning Elixir (not stated on page) | US$14.90 | #9 of 19 | frag | US; UK/AU at $25.99 duties unpaid |
| panthenol | Blanka | Foaming Beard Wash (not stated on page) | US$10.40 | #10 of 15 | FF | US; UK/AU at $25.99 duties unpaid |
| panthenol | Blanka | Oil-Free Daily Moisturizer (not stated on page) | US$16.00 | #14 of 34 | FF | US; UK/AU at $25.99 duties unpaid |
| panthenol | Blanka | Tanning Mousse (5 fl. oz; 148 ml) | US$20.60 | #15 of 21 | FF | US; UK/AU at $25.99 duties unpaid |
| panthenol | Blanka | Daily Curl Conditioner (not stated on page) | US$15.80 | #16 of 21 | frag | US; UK/AU at $25.99 duties unpaid |
| panthenol | Blanka | Night Renewal Creme (not stated on page) | US$19.60 | #17 of 33 | frag | US; UK/AU at $25.99 duties unpaid |
| panthenol | Blanka | Hair & Scalp Renewal Serum (not stated on page) | US$14.50 | #18 of 18 | FF | US; UK/AU at $25.99 duties unpaid |
| panthenol | Selfnamed | Hyaluronic Hydrogel Lip Mask (7 g) | US$20.70 | #4 of 28 | frag | US, UK, EU |
| panthenol | Selfnamed | Anti-Age Hydrogel Eye Patches (7 g) | US$16.35 | #4 of 24 | FF | US, UK, EU |
| panthenol | Selfnamed | Caffeine + Vitamin C Energizing Hydrogel Eye Patches (7 g) | US$16.35 | #4 of 19 | FF | US, UK, EU |
| panthenol | Selfnamed | Anti-Fatigue Hydrogel Eye Patches (7 g) | US$16.35 | #5 of 18 | EO | US, UK, EU |
| panthenol | Selfnamed | Gloss Conditioner, Smoky Green Vetiver (370 ml) | US$14.10 / £10.20 | #6 of 24 | frag | US, UK, EU |
| panthenol | Selfnamed | 5% Hydroxyethyl Urea + 2% Panthenol Body Cream (280 ml) | US$16.40 | #7 of 34 | frag | US, UK, EU |
| panthenol | Selfnamed | Flexible Hold Hair Gel with Plant Protein (100 ml) | US$11.90 | #8 of 17 | EO | US, UK, EU |
| panthenol | Selfnamed | Non-Aerosol Hairspray with Plant Protein (100 ml) | US$8.40 | #8 of 12 | FF | US, UK, EU |
| panthenol | Selfnamed | Quick Refresh Dry Shampoo Spray (100 ml) | US$11.60 | #8 of 11 | frag | US, UK, EU |
| panthenol | Selfnamed | Fresh Conditioner, Citrus Cocktail (370 ml) | US$12.90 | #9 of 23 | frag | US, UK, EU |
| panthenol | Selfnamed | Aluminum-free Roll-on Deodorant (50 ml) | US$12.60 | #14 of 37 | frag | US, UK, EU |
| panthenol | Supliful | PDRN Brightening Serum ((oz/lbs/ml/g): 1 fl oz) | login | #4 of 12 | FF | US only |
| panthenol | Supliful | Gentle Cleansing Gel (6 fl oz) | login | #6 of 20 | FF | US; UK, AU (DDU) |
| panthenol | Supliful | Vitamin Glow Serum ((oz/lbs/ml): 1 fl oz) | login | #7 of 18 | FF | US; UK, AU (DDU) |
| panthenol | Supliful | Snail Mucin Face Serum ((oz/lbs/ml): 1 fl oz) | login | #13 of 23 | FF | US; UK, AU (DDU) |
| allantoin | Blanka | Mild Toning Elixir (not stated on page) | US$14.90 | #11 of 19 | frag | US; UK/AU at $25.99 duties unpaid |
| allantoin | Blanka | Nourish Hand Cream (120mL) | US$17.00 | #20 of 21 | frag | US; UK/AU at $25.99 duties unpaid |
| allantoin | Supliful | Snail Mucin Face Serum ((oz/lbs/ml): 1 fl oz) | login | #6 of 23 | FF | US; UK, AU (DDU) |
| allantoin | Supliful | Hydro Balancing Gel-Cream (1.7 fl oz) | login | #7 of 24 | EO | US only |
| allantoin | Supliful | 10% Niacinamide Serum (1 fl oz) | login | #8 of 14 | FF | US; UK, AU (DDU) |
| allantoin | Supliful | Watermelon Hydration Moisturizer (1.7 fl oz (50ml)) | login | #17 of 34 | EO | US; UK, AU (DDU) |
| zinc PCA | Selfnamed | Oil-Free Hydrating Gel (50 ml) | US$15.70 | #7 of 25 | frag | US, UK, EU |
| zinc PCA | Selfnamed | Oil-Free Zinc Face Gel for Men (50 ml) | US$15.70 | #7 of 25 | frag | US, UK, EU |
| zinc PCA | Selfnamed | Keratin Volume Boost Conditioner (390 ml) | US$14.60 / £10.50 | #9 of 29 | frag | US, UK, EU |
| zinc PCA | Selfnamed | Blemish Care Moisturiser (50 ml) | US$15.30 | #10 of 43 | frag | US, UK, EU |
| zinc PCA | Selfnamed | Keratin Volume Boost Shampoo (390 ml) | US$14.70 / £10.60 | #10 of 28 | frag | US, UK, EU |
| zinc oxide | Selfnamed | Sun Protection SPF50 Stick, no tint (12 g) (page: out of stock) | US$14.20 / £10.30 | #1 of 29 | frag | NOT US; UK, EU |
| zinc oxide | Selfnamed | Sun Protection SPF50 Stick, with tint (12 g) (page: out of stock) | US$12.70 | #1 of 29 | frag | NOT US; UK, EU |
| zinc oxide | Selfnamed | Sunscreen SPF30, with tint (30 ml) (page: out of stock) | US$17.50 / £12.60 | #1 of 40 | frag | NOT US; UK, EU |
| climbazole | Blanka | Keratin Smoothing Shampoo (not stated on page) | US$12.90 | #12 of 36 | frag | US; UK/AU at $25.99 duties unpaid |
| tea tree | Blanka | Cleansing Oil (not stated on page) | US$18.50 | #17 of 21 | EO | US; UK/AU at $25.99 duties unpaid |
| tea tree | Selfnamed | Acne Spot Care (Limited Edition) (15 ml) (page: out of stock) | US$15.10 | #5 of 40 | frag | NOT US; UK, EU |
| tea tree | Supliful | Charcoal Soap (not stated) | login | #3 of 5 | EO | US; UK, AU (DDU) |
| tea tree | Supliful | Charcoal Facial Cleanser (2 oz) | login | #9 of 10 | EO | US; UK, AU (DDU) |
| tea tree | Supliful | Exfoliating Luffa Bar (not stated) | login | #9 of 15 | EO | US; UK, AU (DDU) |
| caffeine | Blanka | Hair & Scalp Renewal Serum (not stated on page) | US$14.50 | #9 of 18 | FF | US; UK/AU at $25.99 duties unpaid |
| caffeine | Blanka | Age Defying Serum (not stated on page) | US$19.60 | #18 of 22 | EO | US; UK/AU at $25.99 duties unpaid |
| caffeine | Selfnamed | Caffeine Gel Booster (30 ml) | US$14.70 / £10.60 | #4 of 11 | frag | US, UK, EU |
| caffeine | Selfnamed | Caffeine Gel Booster (20 ml) | US$13.70 / £9.90 | #4 of 11 | frag | US, UK, EU |
| caffeine | Selfnamed | Caffeine Dewy Hydra Stick (11.5 g) (page: out of stock) | US$15.30 | #10 of 15 | frag | US, UK, EU |
| caffeine | Selfnamed | Caffeine + Vitamin C Energizing Hydrogel Eye Patches (7 g) | US$16.35 | #11 of 19 | FF | US, UK, EU |
| caffeine | Selfnamed | Keratin Volume Boost Conditioner (390 ml) | US$14.60 / £10.50 | #12 of 29 | frag | US, UK, EU |
| caffeine | Selfnamed | Keratin Volume Boost Shampoo (390 ml) | US$14.70 / £10.60 | #15 of 28 | frag | US, UK, EU |
| peptides | Blanka | Hair & Scalp Renewal Serum (not stated on page) | US$14.50 | #6 of 18 | FF | US; UK/AU at $25.99 duties unpaid |
| peptides | Blanka | Firm Serum (20mL) | US$25.10 | #10 of 14 | FF | US; UK/AU at $25.99 duties unpaid |
| peptides | Blanka | Extreme Moisture Blend (30 mL; 1 fl oz) | US$8.90 | #10 of 19 | FF | US; UK/AU at $25.99 duties unpaid |
| peptides | Selfnamed | Peptide Anti-Aging Serum (30 ml) | US$15.80 / £11.40 | #16 of 37 | frag | US, UK, EU |
| peptides | Selfnamed | Peptide Ageless AM/PM Cream (50 ml) | US$14.60 / £10.50 | #19 of 40 | frag | US, UK, EU |
| peptides | Selfnamed | Peptide Age - Defying Eye Cream (15 ml) | US$11.00 / £8.00 | #21 of 40 | frag | US, UK, EU |
| peptides | Supliful | Anti Aging Moisturizer (not stated) | login | #4 of 19 | frag | US; UK, AU (DDU) |
| peptides | Supliful | Peptide Eye Gel-Cream (1 fl oz) | login | #7 of 11 | FF | US; UK, AU (DDU) |
| peptides | Supliful | PDRN Brightening Serum ((oz/lbs/ml/g): 1 fl oz) | login | #8 of 12 | FF | US only |
| peptides | Supliful | Peptide Hair Growth Serum (1 fl oz) | login | #10 of 26 | FF | US; UK, AU (DDU) |
| peptides | Supliful | Retinol and Peptide Face Serum ((oz/lbs/ml): 1 fl oz) | login | #10 of 13 | FF | US; UK, AU (DDU) |
| centella | Blanka | Daily Repair Shampoo (not stated on page) | US$17.10 | #12 of 18 | frag | US; UK/AU at $25.99 duties unpaid |
| centella | Selfnamed | 0.3% Spicule PDRN Centella Asiatica Serum (30 ml) | US$15.70 | #12 of 15 | FF | US, UK, EU |
| centella | Selfnamed | Exosome & Niacinamide Serum (30 ml) | US$16.30 / £11.80 | #18 of 21 | FF | US, UK, EU |
| centella | Supliful | Snail Mucin Face Serum ((oz/lbs/ml): 1 fl oz) | login | #14 of 23 | FF | US; UK, AU (DDU) |
| squalane | Blanka | Oil Control Hydrator (30 mL; 1 fl oz) | US$9.20 | #5 of 16 | FF | US; UK/AU at $25.99 duties unpaid |
| squalane | Blanka | Age Defying Serum (not stated on page) | US$19.60 | #5 of 22 | EO | US; UK/AU at $25.99 duties unpaid |
| squalane | Blanka | Night Renewal Creme (not stated on page) | US$19.60 | #8 of 33 | frag | US; UK/AU at $25.99 duties unpaid |
| squalane | Blanka | Mint Exfoliating Facial Polish (120mL) | US$24.20 | #9 of 22 | FF | US; UK/AU at $25.99 duties unpaid |
| squalane | Blanka | Hemp Infused Beard Growth Oil (not stated on page) | US$10.90 | #9 of 11 | FF | US; UK/AU at $25.99 duties unpaid |
| squalane | Blanka | All-In-One Body Wash (not stated on page) | US$24.00 | #10 of 19 | frag | US; UK/AU at $25.99 duties unpaid |
| squalane | Blanka | Hyaluronic Moisturizer (50mL) | US$28.70 | #11 of 23 | FF | US; UK/AU at $25.99 duties unpaid |
| squalane | Blanka | Cleansing Oil (not stated on page) | US$18.50 | #12 of 21 | EO | US; UK/AU at $25.99 duties unpaid |
| squalane | Blanka | Oil-Free Daily Moisturizer (not stated on page) | US$16.00 | #12 of 34 | FF | US; UK/AU at $25.99 duties unpaid |
| squalane | Blanka | Men's Face Moisturizer (not stated on page) | US$24.00 | #19 of 41 | frag | US; UK/AU at $25.99 duties unpaid |
| squalane | Selfnamed | Sunscreen SPF30, with tint (30 ml) (page: out of stock) | US$17.50 / £12.60 | #5 of 40 | frag | NOT US; UK, EU |
| squalane | Selfnamed | Light Moisturising Day Cream (50 ml) | US$17.40 / £12.50 | #15 of 42 | frag | US, UK, EU |
| squalane | Supliful | Nourishing Jojoba Face Oil (1 fl oz) | login | #2 of 7 | FF | US; UK, AU (DDU) |
| squalane | Supliful | Moisturizing and Strengthening Hair Oil (1 fl oz) | login | #6 of 15 | frag | US; UK, AU (DDU) |
| shea | Blanka | Beard Butter (not stated on page) | US$10.20 | #1 of 7 | FF | US; UK/AU at $25.99 duties unpaid |
| shea | Blanka | Soothing Emulsion (not stated on page) | US$13.30 | #3 of 33 | FF | US; UK/AU at $25.99 duties unpaid |
| shea | Blanka | Vegan Lip Balm (4.5g) | US$6.00 | #3 of 8 | FF | US; UK/AU at $25.99 duties unpaid |
| shea | Blanka | Hyaluronic Moisturizer (50mL) | US$28.70 | #4 of 23 | FF | US; UK/AU at $25.99 duties unpaid |
| shea | Blanka | Natural Soap (not stated on page) | US$8.90 | #6 of 13 | EO | US; UK/AU at $25.99 duties unpaid |
| shea | Blanka | Nourish Hand Cream (120mL) | US$17.00 | #8 of 21 | frag | US; UK/AU at $25.99 duties unpaid |
| shea | Blanka | Lip Butter (not stated on page) | US$12.80 | #10 of 37 | FF | US; UK/AU at $25.99 duties unpaid |
| shea | Blanka | Leave-in Hair Mask (not stated on page) | US$13.90 | #19 of 20 | frag | US; UK/AU at $25.99 duties unpaid |
| shea | Blanka | Define & Hold Curl Cream (not stated on page) | US$13.50 | #21 of 22 | frag | US; UK/AU at $25.99 duties unpaid |
| shea | Blanka | Active Eye Cream (15mL) | US$23.80 | #24 of 30 | FF | US; UK/AU at $25.99 duties unpaid |
| shea | Blanka | Coconut Moisture Conditioner (not stated on page) | US$12.90 | #27 of 29 | frag | US; UK/AU at $25.99 duties unpaid |
| shea | Selfnamed | Gentle Cleansing Milk (190 ml) | US$11.90 / £8.60 | #8 of 32 | frag | US, UK, EU |
| shea | Selfnamed | Anti-Age Night Cream (50 ml) | US$17.60 | #9 of 34 | frag | US, UK, EU |
| shea | Selfnamed | Anti-Age Day Cream (50 ml) | US$16.50 / £11.90 | #10 of 42 | frag | US, UK, EU |
| shea | Selfnamed | Anti-Age Day Cream (15 ml) (page: out of stock) | US$13.80 / £10.00 | #10 of 42 | frag | US, UK, EU |
| shea | Selfnamed | Ceramide Barrier Night Cream (50 ml) | US$17.60 / £12.70 | #11 of 47 | frag | US, UK, EU |
| shea | Selfnamed | Nourishing Rich Cream, Fragrance Free (50 ml) | US$18.00 / £13.00 | #11 of 25 | FF | US, UK, EU |
| shea | Selfnamed | Smoothing Eye Cream (15 ml) | US$13.60 | #13 of 35 | frag | US, UK, EU |
| shea | Selfnamed | Sensitive Skin Body Cream (190 ml) | US$14.90 | #14 of 30 | frag | US, UK, EU |
| shea | Selfnamed | Deep Cleanse Scalp Scrub, Rosemary & Mint (170 ml) | US$17.00 / £12.30 | #14 of 32 | frag | US, UK, EU |
| shea | Selfnamed | Leave-In Conditioner Spray (100 ml) | US$13.30 | #14 of 34 | frag | US, UK, EU |
| shea | Selfnamed | Baby Body Lotion (190 ml) | US$12.60 | #15 of 22 | frag | US, UK, EU |
| shea | Selfnamed | Brightening Eye Cream (15 ml) | US$13.50 / £9.70 | #15 of 37 | frag | US, UK, EU |
| shea | Selfnamed | Brightening Face & Hand Exfoliator with Kojic Acid (150 ml) | US$14.30 / £10.30 | #15 of 34 | frag | US, UK, EU |
| shea | Selfnamed | Keratin Intensive Rescue Hair Mask (170 ml) | US$18.10 / £13.10 | #25 of 35 | frag | US, UK, EU |
| shea | Supliful | Breathe Clear Soap (not stated) | login | #1 of 2 | frag | US; UK, AU (DDU) |
| shea | Supliful | Coconut Beach Soap (4 oz/113g) | login | #1 of 2 | frag | US; UK, AU (DDU) |
| shea | Supliful | Oat Milk Honey Soap (not stated) | login | #1 of 5 | frag | US; UK, AU (DDU) |
| shea | Supliful | Raw Shea Butter (not stated) | login | #1 of 1 | FF | US; UK, AU (DDU) |
| shea | Supliful | Slumber Soap (not stated) | login | #1 of 5 | EO | US; UK, AU (DDU) |
| shea | Supliful | Rich Sandalwood Soap (4 oz/113g) | login | #4 of 5 | FF | US; UK, AU (DDU) |
| shea | Supliful | Kojic Acid & Turmeric Soap (3.5 oz) | login | #5 of 7 | FF | US; UK, AU (DDU) |
| shea | Supliful | Recovery Cream (not stated) | login | #5 of 15 | FF | US; UK, AU (DDU) |
| shea | Supliful | Anti Aging Moisturizer (not stated) | login | #9 of 19 | frag | US; UK, AU (DDU) |
| shea | Supliful | Exfoliating Luffa Bar (not stated) | login | #10 of 15 | EO | US; UK, AU (DDU) |
| shea | Supliful | Moisturizing and Strengthening Hair Oil (1 fl oz) | login | #13 of 15 | frag | US; UK, AU (DDU) |
| lanolin | Supliful | Moisturizing and Strengthening Hair Oil (1 fl oz) | login | #12 of 15 | frag | US; UK, AU (DDU) |
| dimethicone | Blanka | Luxe Leave-In Conditioner (not stated on page) | US$20.90 | #2 of 14 | frag | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Bounce Boost Mousse (not stated on page) | US$20.90 | #2 of 14 | frag | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Oil Control Hydrator (30 mL; 1 fl oz) | US$9.20 | #3 of 16 | FF | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Volumizing Hair Spray (not stated on page) | US$19.90 | #4 of 14 | frag | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Age Defying Serum (not stated on page) | US$19.60 | #4 of 22 | EO | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Night Renewal Creme (not stated on page) | US$19.60 | #5 of 33 | frag | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Extreme Moisture Blend (30 mL; 1 fl oz) | US$8.90 | #5 of 19 | FF | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Coconut Moisture Conditioner (not stated on page) | US$12.90 | #6 of 29 | frag | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Leave-in Hair Mask (not stated on page) | US$13.90 | #6 of 20 | frag | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Soothing Emulsion (not stated on page) | US$13.30 | #9 of 33 | FF | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Men's Under Eye Cream (not stated on page) | US$24.20 | #9 of 26 | frag | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Men's Face Moisturizer (not stated on page) | US$24.00 | #9 of 41 | frag | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Hyaluronic Moisturizer (50mL) | US$28.70 | #10 of 23 | FF | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Daily Curl Conditioner (not stated on page) | US$15.80 | #11 of 21 | frag | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Keratin Smoothing Shampoo (not stated on page) | US$12.90 | #14 of 36 | frag | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Oil-Free Daily Moisturizer (not stated on page) | US$16.00 | #15 of 34 | FF | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Blanka | Define & Hold Curl Cream (not stated on page) | US$13.50 | #17 of 22 | frag | US; UK/AU at $25.99 duties unpaid |
| dimethicone | Supliful | Snail Mucin Face Serum ((oz/lbs/ml): 1 fl oz) | login | #18 of 23 | FF | US; UK, AU (DDU) |
| deodorant active (triethyl citrate / zinc ricinoleate / bicarbonate) | Blanka | Glow mask (not stated on page) | US$23.00 | #2 of 12 | frag | US; UK/AU at $25.99 duties unpaid |
| deodorant active (triethyl citrate / zinc ricinoleate / bicarbonate) | Selfnamed | Bath Bomb, Bergamot & Pine (125 g) (page: out of stock) | US$4.20 | #1 of 13 | frag | US, UK, EU |
| deodorant active (triethyl citrate / zinc ricinoleate / bicarbonate) | Selfnamed | Bath Bomb, Vanilla & Cinnamon (125 g) (page: out of stock) | US$4.20 | #1 of 15 | frag | US, UK, EU |
| deodorant active (triethyl citrate / zinc ricinoleate / bicarbonate) | Selfnamed | Bath Bomb, Eucalyptus & Wild Mint (125 g) | US$4.20 | #1 of 12 | EO | US, UK, EU |
| deodorant active (triethyl citrate / zinc ricinoleate / bicarbonate) | Selfnamed | Bath Bomb, Neroli & Orange (125 g) (page: out of stock) | US$4.20 | #1 of 18 | frag | US, UK, EU |
| deodorant active (triethyl citrate / zinc ricinoleate / bicarbonate) | Selfnamed | Aluminum-free Roll-on Deodorant (50 ml) | US$12.60 | #4 of 37 | frag | US, UK, EU |
| deodorant active (triethyl citrate / zinc ricinoleate / bicarbonate) | Selfnamed | 5% Hydroxyethyl Urea + 2% Panthenol Body Cream (280 ml) | US$16.40 | #13 of 34 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Blanka | Collagen and Retinol Serum (not stated on page) | US$18.50 | #4 of 14 | FF | US; UK/AU at $25.99 duties unpaid |
| probiotic / ferment / prebiotic | Blanka | Soothing Emulsion (not stated on page) | US$13.30 | #5 of 33 | FF | US; UK/AU at $25.99 duties unpaid |
| probiotic / ferment / prebiotic | Blanka | Hydrating Facial Cleanser (not stated on page) | US$15.00 | #20 of 26 | FF | US; UK/AU at $25.99 duties unpaid |
| probiotic / ferment / prebiotic | Blanka | Night Renewal Creme (not stated on page) | US$19.60 | #30 of 33 | frag | US; UK/AU at $25.99 duties unpaid |
| probiotic / ferment / prebiotic | Selfnamed | 3-in-1 Curly Hair Treatment (200 ml) | US$11.70 | #4 of 18 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Microbiome Prebiotics Face Mist (100 ml) | US$13.60 / £9.80 | #5 of 17 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Bioactive Prebiotics Jelly Serum (30 ml) | US$16.00 / £11.60 | #7 of 14 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Curly Hair Shampoo (390 ml) | US$13.30 | #7 of 20 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Keratin Shine Leave-In Hair Mist (100 ml) | US$12.70 | #10 of 17 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Leave-In Conditioner Spray (100 ml) | US$13.30 | #12 of 34 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Sensitive Skin Face & Body Cleanser (390 ml) | US$12.50 | #15 of 15 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Exosome & Niacinamide Serum (30 ml) | US$16.30 / £11.80 | #15 of 21 | FF | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Sensitive Scalp Shampoo (400 ml) | US$15.20 / £11.00 | #17 of 17 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Hyaluronic Hydrogel Lip Mask (7 g) | US$20.70 | #18 of 28 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Keratin Volume Boost Shampoo (390 ml) | US$14.70 / £10.60 | #22 of 28 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Keratin Volume Boost Conditioner (390 ml) | US$14.60 / £10.50 | #24 of 29 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Hydrating Serum (30 ml) | US$17.40 / £12.50 | #25 of 37 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Deep Cleanse Scalp Scrub, Rosemary & Mint (170 ml) | US$17.00 / £12.30 | #25 of 32 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Sensitive Skin Body Cream (190 ml) | US$14.90 | #26 of 30 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Anti-Age Night Cream (50 ml) | US$17.60 | #26 of 34 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Peptide Anti-Aging Serum (30 ml) | US$15.80 / £11.40 | #26 of 37 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Peptide Age - Defying Eye Cream (15 ml) | US$11.00 / £8.00 | #28 of 40 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Anti-Age Day Cream (50 ml) | US$16.50 / £11.90 | #30 of 42 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Anti-Age Day Cream (15 ml) (page: out of stock) | US$13.80 / £10.00 | #30 of 42 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Peptide Ageless AM/PM Cream (50 ml) | US$14.60 / £10.50 | #30 of 40 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Keratin Intensive Rescue Hair Mask (170 ml) | US$18.10 / £13.10 | #30 of 35 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Retinol Alternative Eye Serum (15 ml) | US$15.20 / £11.00 | #33 of 41 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Selfnamed | Retinol Alternative Moisturiser (50 ml) | US$12.90 / £9.30 | #33 of 39 | frag | US, UK, EU |
| probiotic / ferment / prebiotic | Supliful | Witch Hazel Pore Perfecting Toner (not stated) | login | #3 of 18 | FF | US; UK, AU (DDU) |
| probiotic / ferment / prebiotic | Supliful | Hydro Balancing Gel-Cream (1.7 fl oz) | login | #5 of 24 | EO | US only |
| probiotic / ferment / prebiotic | Supliful | 10% Niacinamide Serum (1 fl oz) | login | #6 of 14 | FF | US; UK, AU (DDU) |
| probiotic / ferment / prebiotic | Supliful | Recovery Cream (not stated) | login | #8 of 15 | FF | US; UK, AU (DDU) |
| probiotic / ferment / prebiotic | Supliful | Watermelon Hydration Moisturizer (1.7 fl oz (50ml)) | login | #27 of 34 | EO | US; UK, AU (DDU) |
| menthol | Blanka | Hair & Scalp Renewal Serum (not stated on page) | US$14.50 | #11 of 18 | FF | US; UK/AU at $25.99 duties unpaid |
| menthol | Blanka | Mint Exfoliating Facial Polish (120mL) | US$24.20 | #19 of 22 | FF | US; UK/AU at $25.99 duties unpaid |
| menthol | Selfnamed | Bath Bomb, Eucalyptus & Wild Mint (125 g) | US$4.20 | #10 of 12 | EO | US, UK, EU |
| menthol | Selfnamed | Rosemary Hair & Scalp Strengthening Oil (30 ml) | US$11.90 | #13 of 31 | frag | US, UK, EU |
| menthol | Selfnamed | Hand & Body Wash, Grapefruit (490 ml) (page: out of stock) | US$11.90 / £8.60 | #21 of 22 | frag | US, UK, EU |
| menthol | Selfnamed | Brightening Face & Hand Exfoliator with Kojic Acid (150 ml) | US$14.30 / £10.30 | #24 of 34 | frag | US, UK, EU |
| menthol | Selfnamed | Deep Cleanse Scalp Scrub, Rosemary & Mint (170 ml) | US$17.00 / £12.30 | #26 of 32 | frag | US, UK, EU |
| menthol | Selfnamed | Keratin Volume Boost Conditioner (390 ml) | US$14.60 / £10.50 | #26 of 29 | frag | US, UK, EU |
| menthol | Selfnamed | Pigment Perfecting Serum (30 ml) | US$17.40 / £12.50 | #32 of 34 | frag | US, UK, EU |
| menthol | Selfnamed | Acne Spot Care (Limited Edition) (15 ml) (page: out of stock) | US$15.10 | #35 of 40 | frag | NOT US; UK, EU |
| menthol | Supliful | Recovery Cream (not stated) | login | #15 of 15 | FF | US; UK, AU (DDU) |
| magnesium (salt as active) | Blanka | Foaming Beard Wash (not stated on page) | US$10.40 | #6 of 15 | FF | US; UK/AU at $25.99 duties unpaid |
| magnesium (salt as active) | Blanka | Glow mask (not stated on page) | US$23.00 | #9 of 12 | frag | US; UK/AU at $25.99 duties unpaid |
| magnesium (salt as active) | Blanka | Coconut Moisture Conditioner (not stated on page) | US$12.90 | #24 of 29 | frag | US; UK/AU at $25.99 duties unpaid |
| magnesium (salt as active) | Blanka | Men's Face Moisturizer (not stated on page) | US$24.00 | #30 of 41 | frag | US; UK/AU at $25.99 duties unpaid |
| magnesium (salt as active) | Selfnamed | Creamy Coconut & Warm Amber Mineral Bath Salt (500 g) | US$9.10 | #1 of 12 | frag | US, UK, EU |
| magnesium (salt as active) | Selfnamed | Orange Zest & Soft Vanilla Mineral Bath Salt (500 g) | US$9.10 | #1 of 8 | frag | US, UK, EU |
| magnesium (salt as active) | Selfnamed | Magnesium Lavender Bath Salt (500 g) | US$10.90 | #1 of 14 | frag | US, UK, EU |
| magnesium (salt as active) | Selfnamed | Sandalwood & Patchouli Mineral Bath Salt (500 g) | US$9.10 | #1 of 13 | frag | US, UK, EU |
| magnesium (salt as active) | Selfnamed | Bath Bomb, Bergamot & Pine (125 g) (page: out of stock) | US$4.20 | #5 of 13 | frag | US, UK, EU |
| magnesium (salt as active) | Supliful | Peppermint Coffee Scrub (not stated) | login | #5 of 7 | EO | US; UK, AU (DDU) |
| magnesium (other compound, not an active) | Blanka | Tanning Drops (not stated on page) | US$19.90 | #15 of 21 | EO | US; UK/AU at $25.99 duties unpaid |
| magnesium (other compound, not an active) | Blanka | Tanning Mousse (5 fl. oz; 148 ml) | US$20.60 | #19 of 21 | FF | US; UK/AU at $25.99 duties unpaid |
| magnesium (other compound, not an active) | Blanka | Coconut Moisture Conditioner (not stated on page) | US$12.90 | #25 of 29 | frag | US; UK/AU at $25.99 duties unpaid |
| magnesium (other compound, not an active) | Blanka | Night Renewal Creme (not stated on page) | US$19.60 | #26 of 33 | frag | US; UK/AU at $25.99 duties unpaid |
| magnesium (other compound, not an active) | Selfnamed | Anti-Age Day Cream (50 ml) | US$16.50 / £11.90 | #32 of 42 | frag | US, UK, EU |
| magnesium (other compound, not an active) | Selfnamed | Anti-Age Day Cream (15 ml) (page: out of stock) | US$13.80 / £10.00 | #32 of 42 | frag | US, UK, EU |
| magnesium (other compound, not an active) | Supliful | Vitamin C Serum (1 fl oz) | login | #10 of 18 | frag | US; UK, AU (DDU) |

## 4. Bundle maths

Rules used: unit prices are the list prices on the supplier's pages on 23 Dec 2026. Selfnamed GBP prices are from its own price table where listed. Selfnamed UK shipping is flat £9.76 under 5 kg, so a 2- or 3-product parcel costs the same to send. Selfnamed charges VAT on orders delivered to the UK whether the merchant is in the UK or outside the EU (help 15029272); the 20% rate is the standard UK rate and is my assumption, the article does not print the rate. A VAT-registered UK merchant reclaims it; a non-registered one cannot. Selfnamed US shipping depends on parcel weight and Selfnamed does not publish product weights, so two bands are shown (single 30–400 ml items all quote US$7.77; 490 ml washes and 500 g salts quote US$9.54). Whether Pro's 15% also applies to shipping was not checked; it is applied to units only. "Retail needed" = landed cost + £48 or US$60, before payment fees, ads, refunds and the monthly plan fee.

FX used: Selfnamed own table $13.07 = £9.76 -> £1 = $1.339

| Route | Parcel | Plan | Units | Shipping | Landed | Retail needed |
|---|---|---|---|---|---|---|
| Selfnamed UK | 2 products: Niacinamide Gel Moisturiser 50 ml £11.20 + Exosome & Niacinamide Serum 30 ml £11.80 | no plan | £23.00 | £9.76 | ex-VAT £32.76; inc 20% VAT £39.31 | £80.76 (ex-VAT basis) / £87.31 (VAT paid, not reclaimed) |
| Selfnamed UK | 2 products: Niacinamide Gel Moisturiser 50 ml £11.20 + Exosome & Niacinamide Serum 30 ml £11.80 | Pro -15% on units | £19.55 | £9.76 | ex-VAT £29.31; inc 20% VAT £35.17 | £77.31 (ex-VAT basis) / £83.17 (VAT paid, not reclaimed) |
| Selfnamed UK | 3 products: the two above + Purifying Toner 200 ml £8.70 | no plan | £31.70 | £9.76 | ex-VAT £41.46; inc 20% VAT £49.75 | £89.46 (ex-VAT basis) / £97.75 (VAT paid, not reclaimed) |
| Selfnamed UK | 3 products: the two above + Purifying Toner 200 ml £8.70 | Pro -15% on units | £26.95 | £9.76 | ex-VAT £36.70; inc 20% VAT £44.05 | £84.70 (ex-VAT basis) / £92.05 (VAT paid, not reclaimed) |
| Selfnamed UK | 2 products (cheapest sensible pair): Sensitive Skin Moisturiser FF 50 ml £10.30 + Sensitive Skin Overnight Cream FF 50 ml £10.90 | no plan | £21.20 | £9.76 | ex-VAT £30.96; inc 20% VAT £37.15 | £78.96 (ex-VAT basis) / £85.15 (VAT paid, not reclaimed) |
| Selfnamed UK | 2 products (cheapest sensible pair): Sensitive Skin Moisturiser FF 50 ml £10.30 + Sensitive Skin Overnight Cream FF 50 ml £10.90 | Pro -15% on units | £18.02 | £9.76 | ex-VAT £27.78; inc 20% VAT £33.34 | £75.78 (ex-VAT basis) / £81.34 (VAT paid, not reclaimed) |
| Selfnamed UK | 3 products (dark-spot set): Dark Spot Face Cream kojic £10.80 + Targeted Dark Spot Care 1% kojic £10.30 + Pigment Perfecting Serum £12.50 | no plan | £33.60 | £9.76 | ex-VAT £43.36; inc 20% VAT £52.03 | £91.36 (ex-VAT basis) / £100.03 (VAT paid, not reclaimed) |
| Selfnamed UK | 3 products (dark-spot set): Dark Spot Face Cream kojic £10.80 + Targeted Dark Spot Care 1% kojic £10.30 + Pigment Perfecting Serum £12.50 | Pro -15% on units | £28.56 | £9.76 | ex-VAT £38.32; inc 20% VAT £45.98 | £86.32 (ex-VAT basis) / £93.98 (VAT paid, not reclaimed) |
| Selfnamed US | 2 products: Niacinamide Gel Moisturiser $15.50 + Exosome & Niacinamide Serum $16.30 | no plan | $31.80 | $7.77 or $9.54 (weight band, weight not published) | $39.57–41.34 | $99.57–101.34 |
| Selfnamed US | 2 products: Niacinamide Gel Moisturiser $15.50 + Exosome & Niacinamide Serum $16.30 | Pro -15% on units | $27.03 | $7.77 or $9.54 (weight band, weight not published) | $34.80–36.57 | $94.80–96.57 |
| Selfnamed US | 3 products: the two above + Purifying Toner 200 ml $12.00 | no plan | $43.80 | $9.54 or $9.80 (weight band, weight not published) | $53.34–53.60 | $113.34–113.60 |
| Selfnamed US | 3 products: the two above + Purifying Toner 200 ml $12.00 | Pro -15% on units | $37.23 | $9.54 or $9.80 (weight band, weight not published) | $46.77–47.03 | $106.77–107.03 |
| Selfnamed US | 3 small products: Peptide Ageless Cream 50 ml $14.60 + Peptide Anti-Aging Serum 30 ml $15.80 + Peptide Eye Cream 15 ml $11.00 | no plan | $41.40 | $7.77 or $9.54 (weight band, weight not published) | $49.17–50.94 | $109.17–110.94 |
| Selfnamed US | 3 small products: Peptide Ageless Cream 50 ml $14.60 + Peptide Anti-Aging Serum 30 ml $15.80 + Peptide Eye Cream 15 ml $11.00 | Pro -15% on units | $35.19 | $7.77 or $9.54 (weight band, weight not published) | $42.96–44.73 | $102.96–104.73 |
| Blanka US | 2 products: Niacinamide Vitamin Boost Serum $18.10 + Oil-Free Daily Moisturizer $16.00 | paid plan required | $34.10 | $9.99 flat | $44.09 | $104.09 |
| Blanka US | 3 products: the two above + Hydrating Facial Cleanser $15.00 | paid plan required | $49.10 | $9.99 flat | $59.09 | $119.09 |
| Blanka US | 2 products: Glycolic Acid Serum $16.30 + Night Renewal Creme $19.60 | paid plan required | $35.90 | $9.99 flat | $45.89 | $105.89 |
| Blanka US | 3 products: Hair & Scalp Renewal Serum $14.50 + Keratin Smoothing Shampoo $12.90 + Daily Repair Conditioner $17.10 | paid plan required | $44.50 | $9.99 flat | $54.49 | $114.49 |
| Blanka UK (reference) | 2 products as first row | paid plan required | $34.10 | $25.99 | $60.09 = £44.87 before any UK import VAT/duty (not stated by Blanka this run) | retail for £48 left: £92.87+ |

Short version:
- Selfnamed UK, 2 products: landed about £31–33 ex-VAT (£37–39 with VAT); needs a £79–87 retail price to leave £48. With Pro: £76–83.
- Selfnamed UK, 3 products: landed about £41–43 ex-VAT (£50–52 with VAT); needs £89–100. With Pro: £85–94.
- Selfnamed US, 2 products: landed about US$40–41; needs about US$100. 3 products: landed US$49–54; needs US$109–114. Pro takes about US$5–7 off.
- Blanka US, 2 products: landed about US$44–46; needs about US$104–106. 3 products: landed US$54–59; needs US$114–119. Plus US$39/month minimum.
- So a US$60 / £48 first-order margin needs a bundle sold at roughly £80–100 or US$100–120. A single product cannot do it: one Selfnamed cream lands at about £20–24 in the UK, so it would need a £68–72 price.

## 5. Not checked / not verified

- Supliful unit prices (login only) and its payment-processing fee rate.
- Selfnamed product weights, so US weight band for multi-item parcels is an estimate; whether Pro discount covers shipping; concentrations of actives (only list position is known, apart from the few products that print a % in the name).
- Blanka: duties/VAT handling on UK/AU parcels (not stated on the pages read this run); sizes for many products ("not stated on page"); 3 hair products have no ingredient list.
- Supliful, DR.HC, BeautyBoss, viaGlamour: UK/EU Responsible Person — nothing seen either way. A UK seller using any of them would need their own RP, safety report and UK-compliant label.
- BeautyBoss real unit prices, shipping rates and countries; viaGlamour membership price and shipping.
- DR.HC: whether the retail shipping table applies to dropship orders; exact international region labels on that table.
- Options Ltd: product prices (behind registration on its new site), who its Responsible Person is, whether the £5.75 fee is plus VAT.
- Onoxa (not re-verified), Jubilee, AOP+, Gelato, HR Dropship / Dropship Beauty apps, CJ Dropshipping private-label skincare, Korean small-batch platforms: searched for but no no-minimum own-label per-order supplier confirmed; individual sites not opened.
- ACPharm (Australia, 5-unit minimum per a directory): its own site not opened. Private Label Skin Care Pty Ltd shipping rates not checked.
- DuckDuckGo and Shopify App Store search pages were blocked or failed to load; not worked around.
- Stock flags are what the Selfnamed page showed on 23 Dec 2026; not confirmed with Selfnamed.

## 6. Sources (all fetched 23 Dec 2026)

- Selfnamed: product pages via https://www.selfnamed.com/sitemap-products.xml ; help.selfnamed.com articles 10037681 (countries), 13368163 (shipping rates), 10034150 (Responsible Person), 18696206 (FDA), 10272351 (US naming), 17349899 (Pro discounts), 18870465 (Dec 2026 price table), 15029272 (VAT); pricing page.
- Blanka: https://blankabrand.com/products.json?limit=250 ; faq.blankabrand.com articles 4880229 (shipping), 4879946 and 12824003 (plans), 12822190 (free plan), 13623902 (Responsible Person).
- Supliful: https://supliful.com/sitemap/sitemap-catalog.xml and each catalogue page; help article 6721922 (shipping).
- DR.HC: https://drhc-cosmetics.com (private-label page, shipping page, products.json).
- Options Ltd: https://optionsltd.co.uk/dropshipping , /faq , /hair-loss , /beauty.
- Private Label Skin Care: https://privatelabelskincare.com.au/products.json ; terms PDF https://cdn.shopify.com/s/files/1/0034/8897/2900/files/Working_Together_T_C_2023.pdf
- BeautyBoss: https://beautyboss.com/ and https://apps.shopify.com/beautyboss
- viaGlamour: https://viaglamour.com (products.json)
- Australian directory: https://www.stayathomemum.com.au/work-at-home-ideas/list-of-white-label-skincare-and-beauty-companies/
- UK lab comparison: https://www.blog.selfnamed.com/business/best-private-label-cosmetics-manufacturers-in-uk
