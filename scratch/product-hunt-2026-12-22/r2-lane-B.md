# Round 2, lane B — skincare / body-care / hair-care consumables

Run date: 23 Dec 2026. Every number below came from a tool call in this run.
Ad counts: WinningHunter `search_facebook_ads`, `searchkeyword: adtext`, one country, last seen 22 Nov – 22 Dec 2026; `total` is the count.
Store revenue: WinningHunter `search_shopify_stores` 30-day estimate (an estimate, not a fact).
Prices: each store's public `/products.json`.
Working files: `hunt/rB/` (counts.tsv, pj/ product JSON, sup/ supplier pages).

## Bottom line

- No supplier beats Selfnamed for UK or Australian delivery. The two usable no-minimum own-label suppliers (Blanka, Supliful) are US warehouses: US delivery US$5–10, but UK US$20–26 and Australia US$25–26 per order, shipped duties-unpaid.
- So a leave-on cream/serum brand with US$60 left per first order is only reachable in the US with these suppliers. For UK/AU the workable route in this lane is non-leave-on items from AliExpress (patches).
- Two positions survive: men's skin corrector/concealer (US, Blanka) and reusable silicone wrinkle patches (AU/UK, AliExpress). Both have a real doubt. Everything else failed on crowding, price or supplier.

## HALF 1 — suppliers

| Supplier | Minimum | Unit cost (30–50 ml serum/cream) | Shipping per customer order | Monthly fee | Label printed per order | Shopify | Ships to | Source |
|---|---|---|---|---|---|---|---|---|
| Blanka (US/Canada made, ships from Dallas) | none | serums US$14.50–19.60 (hyaluronic 14.90, niacinamide 16.80–18.10, collagen+retinol 18.50); creams 19.60–28.70; concealing cream 8.30; concealer stick 11.40; tinted moisturiser 12.10; lip plumper 13.20; beard growth oil 10.90; natural soap 8.90; body butter 19.10 | flat: US 9.99, Canada 19.99, UK 25.99, Oceania 25.99, rest of world 25.99 (standard). Duties unpaid: customer pays VAT/duty | Free (3 products), 39, 79, 149 (cheaper annual) | yes, made to order, 5–9 business days for 1–10 units | yes (also Woo, Wix, TikTok) | US, CA, UK, AU, NZ, IE; not Spain/Italy/Portugal | blankabrand.com products.json, /pages/our-pricing, help articles 4880229 and 5923743 |
| Supliful (US) | none | not checked (prices behind login). 45 cosmetics incl. kojic+turmeric soap, dark spot serums, snail mucin, peptide eye gel, hair serums | US USPS 5.29 (≤0.5 lb) to 9.99 (1–2 lb); Canada 19; UK 20 (EORI needed); AU/NZ 25–27; duties unpaid. Plus fulfilment 1.99 first unit + 1.29 each extra, and 2.99% processing | 69 (48 annual) needed to fulfil store orders | yes | yes | US; international by product (soap bars: AU/UK not confirmed) | supliful.com page data + help centre |
| Selfnamed (round 1 figures) | none | US$12–18 | US 7.77–9.80; UK £9.76 + VAT; no AU/NZ/CA | Pro 34 | yes | yes | EU, UK, US | round-1 notes |
| DR.HC Cosmetic Lab (US) | none (per a third-party guide) | not checked | not checked | 120 + 100 setup (third-party guide) | yes (per guide) | yes (per guide) | not checked | dragonfulfill guide; own site returned 404 |
| viaGlamour (Canada) | "zero minimum" | not checked | not checked | membership needed to apply logo; price not checked | yes | not checked | not checked | viaglamour.com home page |
| BeautyBoss (US) | none ("never pre-buy inventory") | not checked (pages 404) | not checked | membership; price not checked | yes | not checked | not checked | home page only |
| Onoxa (Florida) | 12 units | not checked | n/a (ships stock to you) | none seen | yes | no per-order dropship | US | onoxa.com |
| DLAB Cosmetics (Portugal) | 100–200 units | not checked | apply by form | — | yes | no | EU | dlabcosmetics page |
| Pravada Private Label | 50 / 250 / 2,500 per item | not checked | — | — | yes | no | — | pravada page |
| Australia: Australian Private Label (NSW) and other makers found | contract manufacturing minimums | — | — | — | — | — | — | search results; no per-order own-label dropshipper found in AU |
| UK: Kingdom Kreations, Chemence, Scentish (min £75) | not confirmed | — | — | — | — | — | — | search results; no per-order own-label dropshipper confirmed |
| K-beauty | 500+ pieces at every maker found | — | — | — | — | — | — | search results |
| HR Dropship Cosmetics & Soaps (Shopify app, from $8/mo, 1.4★ on 3 reviews), "Dropship Beauty" app (~$16.67/mo, 2.8★), MagicSoaps Toronto (site returned 423) | not checked | not checked | not checked | as shown | not checked | yes (apps) | not checked | app listing pages |
| Jubilee, AOP+, a Dripshipper-style skincare supplier | not found / not checked (jubilee domain guess wrong; aopplus.com returned an empty page) | | | | | | | |
| AliExpress (non-leave-on only) | 1 | reusable silicone face/neck/chest patch sets: GB £1.30–2.70, AU A$2.63–4.99 (most-sold listings, 2K–5K+ sold, 4.5–4.9★) | AU: free over A$15 order; single-unit shipping fee not shown. GB: not shown | none | no (plain pack) | via DSers-type apps (not checked) | all six markets | Alexandria aliexpress-com products/search, ship-to GB and AU, 23 Dec 2026 |

Compliance flag: Blanka and Supliful give no UK/EU Responsible Person, CPNP/SCPN notification or safety report; the seller carries that. A leave-on cream from an unbranded AliExpress seller has no safety paperwork at all for UK/EU sale. Silicone patches are not a leave-on cosmetic, so that problem does not apply to them.

## HALF 2 — positions

### Ad counts (30 days to 22 Dec 2026)

| keyword | GB | AU | US | who fills the first page |
|---|---|---|---|---|
| concealer for men | 5 | not counted | not counted | all Klyr Men |
| skin corrector | 112 | 257 | 300 | all 20 sampled rows in each country are Klyr Men |
| makeup for men | not counted | not counted | 4 | Obge Global, Renée (India), Obsid Skin, Kaven (hair) |
| silicone patches | 58 | 118 | 165 | Wrinkles Schminkles (incl. Boots), Dermaclara, SoSmooth, Typology |
| ingrown hair | 109 | 149 | 214 | Aurlux, Bushbalm, First Aid Beauty, Completely Bare |
| beard growth | 72 | 444 | 1,004 | Odenson (GB); The Beard Club via many pages (US/AU) |
| lip plumper | 308 | 397 | 714 | Lipvia, Dr.Melaxin, Osmotics, Nelux |
| antifungal soap | 907 | 858 | 1,097 | Veloma through several pages; Neseki |
| stretch marks | 941 | 1,579 | not counted | Striā Lab, Pure Mama, The Booty Co. |
| back acne | 1,006 | not counted | not counted | Ecloura |
| kojic | 1,392 | 3,558 | not counted | Seaessence, Freshenty, Ember & Root, Glow Skincare |
| curl cream | not counted | 612 | not counted | DefineCurls, Blak, Little Lane |
| frizzy hair | 1,565 | not counted | not counted | hot tools, keratin |
| castor oil | 4,559 | not counted | not counted | Holistic Glow, Vexivo |

### Candidate 1 — men's skin corrector / concealer (US launch)

- Problem: redness, dark circles, blotchy tone that make a man look tired or older. Mass market (any man 30–65).
- Proof: klyrmen.com, tool estimate US$330–575k in 30 days, 58,357 visits, 88% US / 9% AU, 138 active ads on the page. Its "skin corrector" ads total 300 (US), 257 (AU), 112 (GB) in 30 days.
- Prices (klyrmen.com products.json): Skin Corrector Pro $69 (ad price $59, buy-one-get-one), Conceal & Repair Routine $74, All-in-One Bundle $99, blending sponges $19.
- New entrant: obsidskin.com, one product "Color-Adapting Skin Corrector", 1 bottle $68, 2 for $68, 4 for $136; ad started 18 Dec 2026, 13 active ads, copy speaks to a 52-year-old husband.
- Who the ads talk to: Klyr — younger gym-going men ("nobody at the gym has noticed"). Obsid — married men in their 50s.
- Who nobody talks to (from the rows read): men with rosacea/redness specifically, men covering acne scars or shaving rash, men on camera for work. Not confirmed across all 300 ads; only the first 20 rows per country were read.
- Supplier: Blanka. Concealing Cream $8.30 (or stick $11.40), Tinted Moisturizer $12.10, Blender $4.90.
- First-order maths, US: bundle at $99 → goods 8.30 + 12.10 + 4.90 = 25.30, shipping 9.99, landed $35.29 → $63.71 left before payment fees and ads. Two correctors at $69 (matching the competitors' buy-one-get-one) → 16.60 + 9.99 = 26.59 → $42.41 left.
- UK/AU with Blanka: same bundle lands at 25.30 + 25.99 = $51.29, and the customer is billed VAT/duty on delivery → not workable.
- 10-second video: yes, half-face before/after.
- Doubts: (1) Blanka's concealer comes in fixed shades; both competitors sell a "goes on white, adapts to your tone" product, which removes shade choice. Whether Blanka has a colour-adapting formula was not checked. (2) One brand (Klyr) owns the phrase in all three markets and a second is copying it now. (3) 5–9 business days production before shipping.

### Candidate 2 — reusable silicone wrinkle patch set (AU or UK launch)

- Problem: sleep creases and lines on forehead, around the mouth, neck and chest. Mass market, women 35–65.
- Proof: dermaclara.com, tool estimate US$70–120k in 30 days; sosmooth.com.au running "9 reusable silicone patches for face, neck & chest" at A$90 since 28 Oct 2026 (25 active ads); Wrinkles Schminkles stocked at Boots and running 129 active ads. Store estimates for SoSmooth and Wrinkles Schminkles were not pulled.
- Prices: Dermaclara face $72, neck & décolleté $72, C-section $56, Skin ReSet $144. SoSmooth bundles A$74, A$107, A$112, A$117, A$185.
- Ad counts: GB 58, AU 118, US 165.
- Who the ads talk to: women worried about chest and face wrinkles, "sleep ugly, wake up pretty".
- Who nobody talks to (rows read): side sleepers, post-surgery/C-section scar buyers on Meta (Dermaclara sells the product but no scar ad seen in the rows read), men's forehead lines.
- Supplier: AliExpress. Sets at £1.30–2.70 (GB) and A$2.63–4.99 (AU), 2K–5K+ sold.
- First-order maths, AU: sell a face + neck + chest kit at A$90; three AliExpress sets ≈ A$10.60–15 which reaches the A$15 free-shipping line → roughly A$75 left before fees and ads (all AUD; no exchange rate was looked up). GB: three sets ≈ £3.90–8.10 plus shipping not shown.
- 10-second video: yes, peel-off morning reveal.
- Doubts: (1) it is anti-ageing, the same buyer as the client's existing face-cream brand, and round 1 rejected a chest cream; it may fit better as an add-on to that brand than as a new one. (2) Anyone can buy the same patches for A$4, so the price holds only with branding and a kit. (3) Reusable-patch quality (adhesion after washing) not checked.

### Looked at and dropped

See "Rejected and why" in the hand-back; details:
- Antifungal / tea tree soap: veloma.store est. US$1.12–1.87M/30d, soap 1 for $61, 3 for $132, 5 for $199. 858–1,097 ads in every market, Veloma runs most through several pages; round 1 already found jock itch saturated; "antifungal" is a medicinal claim.
- Beard growth kit: GB only 72 ads (Odenson $57.90; Copenhagen Grooming kit $99–209), but US 1,004 and AU 444 with The Beard Club everywhere. Blanka beard growth oil $10.90 ships to GB at $25.99 duties unpaid. Result takes months; close to the excluded hair-growth area.
- Ingrown hair / razor bumps: 109 / 149 / 214, but sellers price at $11–45; no $80 offer found.
- Lip plumper: 308 / 397 / 714; Lipvia $34.99–44.99, Osmotics $74. Blanka lip plumper $13.20; three plus US shipping = $49.59, leaves about $40 on a $90 bundle.
- Kojic / turmeric soap, stretch marks, back acne, curl cream, frizz, castor oil: crowded (see table).
- Men's two-step skincare (yoprettyboy.com est. $310–520k), toner pads (jiyuskin.com est. $1.26–1.99M), micro-infusion (seranova.com), lash serum, PDRN bundles: seen in store search, not counted; face skincare close to the client's existing brand.

## Not checked

- Supliful unit prices (login), and whether its soap bars ship to UK/AU.
- Whether Blanka sells a colour-adapting (shade-free) corrector; Blanka sample quality.
- "concealer for men" in AU and US; "makeup for men" in GB and AU.
- Klyr Men and Obsid full ad sets (only 20 rows per query read); Obsid store revenue.
- SoSmooth and Wrinkles Schminkles revenue estimates; AliExpress single-unit shipping fee to GB; patch quality.
- viaGlamour, BeautyBoss, DR.HC real prices and shipping; Jubilee; AOP+.
- `search_markets` and the long-running-ads query with niche codes were not run (the niche code list was not returned by the tool); positions came from store search plus keyword counts.
- Exchange rates: none looked up, so AUD and GBP figures are left in local currency.
- WinningHunter calls used in this lane: about 45.
