# Lane 3 — rising one-product / few-product Shopify stores

Run date: 2026-12-22. All numbers below come from tool results in this run. "WH est" = WinningHunter estimate (30-day revenue range, monthly visits, growth %) — these are estimates, not real sales. WH does not state the currency of its revenue estimate; I give the store's trading currency next to it.

Working files (raw data): `/tmp/claude-0/-home-user-NG/7e294311-f113-54e1-bb5f-02ca3c896260/scratchpad/hunt/l3/`
- `master.json` — 588 stores from all sweeps (domain → estimates, countries, ads, created)
- `adcounts.txt` — every Meta ad count with query, country, window and the advertisers seen
- `manual_notes.txt` — results that came back inline, store top-ads notes, AliExpress sourcing notes
- `pj/<domain>.json` — each store's /products.json (hero product + price)

## 1. What was run

WinningHunter calls used: about 84 of the ~120 budget (including calls that failed on the 2-in-flight limit).

### Store sweeps (`search_shopify_stores`, 2026-12-22)
Filters: `product_count_max 25`, `aov_min 55` (45 for the GBP sweep), `min_revenue 40000`, `max_revenue 2500000`, `language en`, `size 50`.
- Health × visitor country AU / GB / US × sort m1 growth / m3 growth / revenue (9 calls)
- Beauty: AU m1 (23 rows = whole set), GB m1 (34 rows = whole set), US m1, US m3
- Pet Supplies: AU m1 (10 rows = whole set), US m1 (47 rows = whole set)
- "Other": 0 rows (category returns nothing)
- No category, visitor_main AU: 4 rows
- Currency AUD sweep: m3 page 1+2, revenue; currency GBP sweep: m3 page 1+2, revenue — these gave the best local AU/UK one-product stores
- No category, AU-among m3 page 1+2; GB-among m3
- Created 2026-03-01..2026-12-22 pass: only 6 stores in the whole index match (2 with AU visitors)
- NOT run: Electronics category, Pet GB, Beauty US by revenue, no-category US

Tool quirks: `category: "Other"` returns nothing; min/max revenue filters are loose; the created-date filter matches almost nothing; `product_taxonomy_l1` option list is empty.

### Ad counts (`search_facebook_ads`, `searchkeyword: adtext`, one country, last seen 2026-11-22..2026-12-22)
The keyword behaves as an exact phrase match, so each count is "ads whose text contains this exact phrase". It undercounts a product sold under other wording.

| phrase | GB | AU | US | what the top rows showed |
|---|---|---|---|---|
| red light therapy for dogs | 12 | 5 | 6 | GB: 10 of 12 are LumaPet persona pages (started 11 Nov 2026 onward), Fur and Solace coat (18 Dec), Hunters Doggy Shop. AU: Dundies, Hunters Doggy Shop, PetEase — all started Dec 2026. US: LumaPet funnel, kildepet.com $89.95, petwren.com $79.99 |
| red light therapy + niche code PS (pet/horse hits) | 241 | 180 | not counted | GB first 20 rows: 14 LumaPet funnel pages (ads from 17 Jun 2026), Fur and Solace x4, horse products. AU first 20: Dundies x14, LumaPet x4, Megelin (human), Horseware |
| dog knee brace | 19 | 80 | 129 | GB: ZoRixey x10, Canine Health Blog→holtpets.com x9. AU: ZoRixey x17, Sweet Home Australia x3 (A$89.99). US: Tailwindpets, Wag Wize, ZoRixey |
| knee brace for dogs | — | — | 28 | Tailwindpets x20 of 20, ads started 2023-10-17..2026-12-03, $149.95 |
| sensory swing | 1 | 56 | 43 | GB: one Immuvi balance-board ad that only mentions the phrase. AU: NeuroCalm, Starfish, Harkla, Jellystone Designs, My Diffability. US: Harkla x15 ($99.99), Abby & Noah Co ($135) |
| compression pod | 335 | 644 | not counted | top 20 rows in both countries are all Nesti (page has ~2,034 active ads) |
| dog car seat | 118 | 154 | not counted | AU: DOOG, Indie Boho, Pup Safari A$149, Buddy & Joy A$199 hammock, clone stores. GB: Jacko & Co, Stowli €117.95, Grab Hype £39.99, clone stores |
| TMJ | 146 | 107 | not counted | mixed bag: Callixe neck tool £125 (page 1,699 ads), Lullasmile mouthguards, Pocket Physio $175, HorseHalo (horses), saddlery. yourTMJ not in the first 20 rows of either country |
| mattress vacuum | 22 | 77 | not counted | GB: Hoover UK x4, Nexora £89.99, Homeviu $119, clone stores at £26–50. AU: Uwant x8, Home & Garden Trend $119.97 x8 (ads 2026-06-08..2026-11-06), Temu |
| eczema cream | 70 | not counted | not counted | MooGoo UK x11, Eczema Honey Co, Grahams Natural, Silva Cosmetics |
| rosacea | 1,073 | not counted | not counted | Rosalique x12, Melya Skin x7, Féline Skincare |
| knee massager | 2,308 | 2,152 | not counted | dozens of clone stores at £10–70 |
| anti barking | not counted | 24 | not counted | Aussie Pet A$32.95, Onypets €36.95 |
| senile purpura | 222 | 29 | 611 | GB: The Healthy Living Diary→novarobrand.com x16 of 20, Skinova advertorial, Zaevox. AU: gethielalabs.com gummies, senaveli.com arnica mist (15 Dec), Novaro, renuvale.com Fadewell. US: Doriela x14 ($44.95 capsules), Reunoa x6 |
| bruising | 2,650 | not counted | 3,992 | too generic a word (matches lip plumpers, knives, fruit bowls); GB first 20 rows are all Novaro's quiz page. Not usable as a count |

Benchmarks from the brief: hair loss = 12,636 GB ads/30d; "joint supplement" = 1,349.

### Store top ads (`get_store_top_ads`, Meta, sorted by rank)
- **lumapet.co** — pages "Vet. Audrey Wystrach" and "Vet. Audrey Wystrach Bennett"; top ads started 2026-06-17..2026-10-28 (top ad live about 6 months). Angles: "done watching dog owners waste money on red light devices that don't work" (wrong wavelength; Librela / gabapentin dose going up); "your dog is sitting on a coin flip" (IVDD in long-backed breeds — dachshund, Frenchie, corgi; paralysis fear); German Shepherd back legs sliding on the kitchen floor; "where the light goes, pills cannot follow". Buyer addressed: US owners of long-backed breeds and large senior dogs, through a vet persona.
- **myneurocalm.com.au** — page "NeuroCalm"; ads started 2025-10-23..2026-11-04 (13+ months). Angles: "$100 off + free shipping", "15 mins of swinging = 8 hrs of calm", "loved by families, therapists & educators", influencer discount codes. Offer-led; no condition named. Buyer: Australian mums.
- **marloandco.com** — page "Marloandco"; ads 2026-08-12..2026-11-19. Angles: hard-base seat cover holds 150kg, installs in under 60 seconds, waterproof, "$150 off + free travel pack", single travel seat "doesn't take over your whole back seat", "Aussie dog owners", AU & NZ shipping. Buyer: AU/NZ owners with messy cars.
- **wagwize.com** — page "Wag Wize"; ads 2026-08-23..2026-12-11. Angles: "only brace that supports both hind legs at once — when one knee goes, the other carries everything", "other brands charge $200+ for one leg", "fraction of surgery", "almost 10,000 dogs are already wearing one" (their claim), 50% off + free gift. Buyer: US owner avoiding surgery.
- **yourtmj.com** — page "My TMJ Relief"; ads 2025-08-26..2026-11-17 (16 months). Founder says the pen "is my invention", "13,000+ customers" (their claim), 90-day guarantee, Gen 2 pre-order. Buyer: US Instagram audience with TMJ.
- **smilesandjoys.com** — page "Smiles And Joys" (124 active ads; page created 2019-09-21) plus second page "Eczema & Psoriasis Blog" (104 active ads). Top ads started 2026-08-28..2026-10-30, running 53–116 days, WH est EU spend $257–$1,056 per ad. All about "the tube is replaced by a bigger 50g jar, same herbal formula", "steroid-free", "200,000+ happy customers" (their claim).

### Sourcing (Firecrawl Alexandria `aliexpress-com products/search`, 2026-12-22, single unit, storefront price for that country)
- Dog red light pad (GB): £25.89 free shipping, 358 sold, 4.7 (id 1005008826187181); £23.49 free, 278 sold, 4.7 (1005012621232379); belt wrap £25.89 free, 180 sold, 4.9 (1005008825981767); 660/850nm mat £22.69–29.59 free, 25 sold each.
- Sensory swing (GB): £16.09 free, 118 sold (1005012384793218); £18.80, 93 sold, 4.2; double-layer cuddle swing with 360° swivel £27.79, 82 sold, 5.0 (1005008561934434); £26.39 free, 48 sold.
- Hard-bottom dog back-seat extender (AU): A$43.89–85.39 free shipping (A$49.99 free, 49 sold, id 1005012821209080; A$83.19 "supports 400lbs", id 1005013453009712). Low sold counts.
- Mattress vacuum (GB): £24.19 free, 697 sold, 4.9 (1005007010069551); £29.69 free, 529 sold, 4.9 (1005013010736589).
- Dog knee brace (GB): single hind-leg braces £19.49–25.69 free (best: £20.79 free, 84 sold, 4.3, id 1005012071842048). A dual-leg hinged harness like WagWize/ZoRixey was NOT found in the first 14 results.
- Heated jaw / TMJ massager (GB): page 1 is all face-lifting beauty devices — no matching product found.
- Heated cat bed (GB): USB heated beds £20.79–25.89 free, sold counts 1–12. An orthopedic "therapeutic" bed like KneadCats was not identified.
- CJ Dropshipping and Selfnamed: not checked.

## 2. Candidate stores by product type (WH estimates, products.json prices)

**Dog red light therapy pad / wrap**
- lumapet.co — Red Light Pad $79 (was $155), Joint Wrap $79, Pad for Cats $79, battery $39. WH est 310–520k/30d (USD store); visits Jun 28.2k → Oct 112.0k → Nov 64.4k (m1 −42%, m3 +87%); US 74% AU 12% MX 9% ES 5%; 4 products; 88 ads; store created 2025-08; Trustpilot 4.5 / 405 reviews (as shown by WH).
- heliopet.com — cold laser device $450; WH est 60–105k; 207 ads; m3 −13%.
- wagwize.com — red light device $299.98, Pro Laser $1,199.98.
- Seen in ads only: kildepet.com Kilde Pad $89.95; petwren.com $79.99; dundies.com.au leg strap A$169.99 / coat A$196–208; huntersdoggyshop.com SoothePaws wrap A$209.90; furandsolace.com coat £249.99.

**Dog knee (CCL) brace**
- wagwize.com — Dual-Leg Hinged Knee Support Harness $149.98 (was $299.98), hip brace $69.98, elbow brace $69.98, hock brace $49.98, lifting sling $34.98. WH est 42–75k/30d; visits 5.4k; m3 +58%; US 97%; 65 store ads (page shows 503 active in the ad search); created 2024-12.
- Seen in ads only: tailwindpets.com hinged brace $149.95 (ads since 2023-10-17); zorixey.com dual-leg harness $126.95–129.99 (ads from 2026-10-15, targeting CA/AU/US/GB); holtpets.com Holt Stride CCL brace A$85; cutehomeaustralia.com A$89.99 or two for A$139.99.

**Hard-base dog car seat / back-seat extender**
- marloandco.com — Single Travel Seat A$139.95, Dog Seat Cover A$149.95, Front Car Seat A$129.95, bundles A$179.95–189.95. WH est 240–390k/30d (AUD store); visits 36.7k; m1 +249%, m3 +662%; AU 56% US 44%; 87 ads; created 2025-03.
- ruffnroam.com.au — Comfy Cruiser A$189.99–224.99, Comfy Cushion A$134.99. WH est 85–170k; visits 15.2k; m3 +95%; AU 100%; 80 ads.
- petsvetsupply.com — K9 Cruiser $109.99. WH est 300–520k; visits 45.9k; m1 +49%, m3 +98%; US 100%; 129 ads.

**Sensory swing / sensory products for neurodivergent kids**
- myneurocalm.com.au — Premium Sensory Swing A$109.90 (was A$219.80), ceiling mount A$19.90, swing stand A$329, Cozy Pod A$95.90, lap blanket A$69.23. WH est 330–570k/30d (AUD store); visits 50.7k; m3 +247%; AU 100%; 94 ads; created 2024-07.
- nestishop.com — Compression Pod £49.99 (was £69.99). WH est 675k–1.15M (GBP store); visits 106k; 1,717 ads; GB 66%.
- clubneuro.com — Stim Hoodie £75. WH est 120–200k; GB 100%; 129 ads.

**TMJ heated jaw massage pen**
- yourtmj.com — Pen $249 (was $279), Gen 2 pre-order $189–199, Release Oil $29. WH est 300–540k/30d; visits 48.5k; m1 +44%, m3 −25%; US 80% AU 4%; 405 ads; created 2024-01.

**Eczema / psoriasis herbal cream**
- smilesandjoys.com — cream £36.99 single up to £209.99 bundle, scalp shampoo £34.99. WH est 150–285k/30d; visits 27.7k; m1 +312%, m3 +75%; GB 100%; 3 products; 124 ads; store created 2019-09.

**Bruise / thin-skin (senile purpura) serum**
- serenyn.com — Bruise Defense & Repair Serum $39.99 + ebooks $19.99. WH est 23–42k/30d; visits 4,429 (November only); ads 0 → 57 (31 Oct) → 92 (23 Nov); created 2026-09; US 100%.
- novarobrand.com — Bruise Reduction Derma Restore Serum with arnica, vitamin K & ceramides $53.17–61.46 (store currency USD, store based in NSW Australia per `get_store_details`); WH has no revenue or traffic estimate (all zeros); 4 products; uses Kaching bundles + subscriptions.
- doriela.com — "Superfruit — eliminates senile purpura" capsules $44.95–49.95 (was $69.95) — a supplement, 18 products.

**Therapeutic cat bed**
- kneadcats.com — Therapeutic Bed $159–185, Orthopedic bed $99–129. WH est 190–330k/30d; visits 35.7k; m1 +105%, m3 +50%; US 100%; 412 ads; created 2023-08.

**Mattress (dust-mite) vacuum**
- teantus.com — $99.99–109.99. WH est 40–70k/30d; visits 9.4k; m3 +391%; GB 59% US 41%; 0 ads; created 2025-08.

**Others seen (not taken forward)**
- kenrelief.com red-light knee wrap $159.95 (WH est 80–150k, m1 +997%, 148 ads); forthiq.com knee massager $109–129 (45–75k, 1 ad); levidecupp.com knee device $189.99–199.99 (350–525k, 1,896 ads)
- rosalique.co.uk anti-redness cream £32.99–34.99 (220–380k, 132 ads)
- au.perifit.co pelvic floor trainer A$229–259 (90–175k, 328 ads); uk.perifit.co £119–139
- stunick.com anti-bark SB1 $129.95 per WH bestsellers (250–450k, m3 +47%, 22 ads; no products.json so price not verified)
- castleflexx.com stretching device $159–279 (480–850k, m3 +90%, 164 ads)
- snugwell.com.au sciatica pillow A$64.95 (52–85k, m3 +824%, 229 ads; also sells a belt)
- pillowpod.com.au A$134 / pillowpod.co.uk £66 support pillow (~145 ads each)
- solebrace.com WorkFit insoles A$59 (115–195k, 276 ads)
- truhear.shop OTC hearing aids $97–297 (145–265k, m3 +2,271%, 578 ads)
- bumzzy.com body shaver $84.99 (400–700k, m1 −48%, 813 ads)
- veloma.store antifungal soap $61 (1.12–1.87M, 1,189 ads)
- arcfomor.com heated gloves $98 (0 ads, m3 +638%); onequietmind.com weighted pillow $169; calmy.com.au handheld calm device A$76.99–79.99 (30–55k, 21 ads); pawfectpawz.com.au nail grinder A$64.95; dog-g8.com door gate £69.95+; medcline.co.uk £299; babybub.com.au maternity pillow (1,653 ads); au.steadyfreddy.com delay spray; newbeing.com "Daily Essentials" £54.99 (product unclear, looks like a supplement)

## 3. Read of the evidence

Strongest signal in this lane: dog mobility for old dogs. Three separate product types (red light pad, knee brace, hard-base car seat) all show rising small stores, and Meta ad counts in AU and GB are low on every phrase tested (5–241). LumaPet is the one to watch: it started GB/CA persona pages in the second half of 2026 and Dundies launched an Australian red light range in November–December 2026, so the AU/UK gap is closing.

Second: sensory swing — a 13-month-old Australian winner with effectively zero UK ads on the exact phrase, and a £16–28 delivered cost.

Third: bruise serum for thin older skin — no store with a solid revenue estimate yet, but at least seven unrelated advertisers appeared between September and December 2026, and AU has only 29 ads on the phrase.

## 4. Not checked
- US ad counts for dog car seat, TMJ, mattress vacuum, eczema cream, compression pod; any count for cat bed, stretching device, pelvic floor trainer, insoles.
- CJ Dropshipping prices; Selfnamed catalogue for an arnica / vitamin K serum or an eczema-type cream.
- Whether the AliExpress red light pads really emit 660/850nm at useful power (titles only).
- Dual-leg hinged dog knee brace supplier (not found in one search).
- Hard-base construction of the AliExpress car seat listings (titles only), parcel size and shipping time to AU/UK.
- Amazon / marketplace sales counts for any of these (other lanes).
- UK demand for sensory swings beyond the ad gap (no UK store found selling them at scale).
- Novaro, Doriela, Reunoa revenue (WH has no estimate for Novaro; others not looked up).
- stunick.com price (no products.json).
- Whether "niche PS" is exactly "Pet Supplies" — inferred from hits being pet and horse products; label not confirmed.
- Electronics category sweep, Pet GB sweep, no-category US sweep were not run.
