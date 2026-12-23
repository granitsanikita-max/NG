# Round 2 — Lane C — Mass-market pain fixes (run 23 Dec 2026)

## Method and limits
- Ad counts: WinningHunter `search_facebook_ads`, `searchkeyword: adtext`, one country, last seen 2026-11-22 to 2026-12-22; `total` = count. "Page 1" = the first 20 ads returned (relevance order).
- 38 keywords counted (brief asked 40–50; stopped at the ~120-call WinningHunter budget, ~114 used). Full map: `r2-lane-C-counts.csv` (82 rows, GB + AU, US for 10 shortlisted).
- Store numbers: WinningHunter estimates (`search_shopify_stores`, `list_market_stores`, `get_store_details`), 23 Dec 2026. All are estimates.
- Seller prices: store `/products.json` (23 Dec 2026) or the price field on the ad.
- Supplier prices: Alexandria `aliexpress-com` `products/search`, sort `orders`, country GB (GBP) and AU (AUD), first 11 rows read per query. Many rows carry a "bundle" promo type, so those prices are conditional deal prices, not confirmed regular prices. Shipping cost is blank on rows not marked free shipping. Variants (size, battery included or not) were not opened.
- Currency conversion uses ASSUMED rates, not checked: £1 = US$1.27, A$1 = US$0.65, €1 = US$1.08.
- "Money left per first order" = selling price minus AliExpress price (plus a US$5 allowance where shipping was not shown). Before ads, payment fees, VAT/GST, returns.
- A count can be inflated by non-local advertisers: several AU/GB page-1 results are Indian, Pakistani or UAE stores (foot massager, massage pillow).

## Stores found (step 2) — hero product, price, estimate
- artuvate.co — FisioBack 3-in-1 back massager $89 / FisioRest $89 — est $2.6–4.6M/30d, visits +143.7% over 3 months, 990 ads, US 65%.
- snoozeband.co.uk — silk Bluetooth sleep-mask headphones, €99 in ads, sets £59.99–119 — est $4.9M/3 months, 762 ads.
- shaktimat.com — acupressure mat $74–89 — est $850k–1.5M/30d.
- mycorehero.com — 3-in-1 neck massage pillow $99–109, lumbar $84–119 — est $85–145k/30d, 2 products.
- hizoo.co — neck pillow / decompression massager, AOV ~$199 — est $258k/3 months.
- mihigh.com — infrared sauna blanket £126 (uk store) — est $300–600k/30d.
- neurivolab.com — hand massager $89.98–89.99 — est $68–112k/30d, AOV $102, Trustpilot 2.5 (38 reviews; complaints: weak massage, poor fit for large hands, slow delivery).
- polarwear.co — heated socks/gloves $120–129, jacket $215 — est only $9–16k/30d (weak proof).
- serenviv.com — HeatHalo period belt $99.99–115 — est $0 (no proof).
- noxamassager.com — neck and shoulder massager — est $240k/3 months, visits +256%; trytherapexa.com $248k/3 months.
- breescape.com — cooling sheets/comforter $120–130 — est $850k–1.5M/30d.
- comfytemp.com — heating pads incl. weighted — est $540k/3 months.
- Others seen: castleflexx.com $149–239; yanasleep.com body pillow $199; onequietmind.com weighted pillow $169; hugsleep.com; medcline.com; uprightpose.com $79; pulsetto.tech; nurosym.com; cean.com $139; embrlabs.com $299; getsnooz.com $99.99; gravityblankets.com $189; ergodriven.com $119; staci.com.au; mylivia.com; period-cramp-simulator.com.
- Markets (3 months to Nov 2026): Sleep & Snoring $130M / 1,470 stores; Electric Stimulators $83.4M; Massage Devices $44.6M / 441 stores (top 3 hold 56%); Heated & Thermal Apparel $18.8M, visits +122% (ororo $8.26M); Sleep Masks $13.5M; Manual Massage Tools $9.9M; Red Light Therapy Devices $8.9M.

## Crowding map (GB / AU / US)
acupressure mat 32 / 178 / 197 · back massager 162 / 338 / 510 · back stretcher 38 / 21 · body pillow 166 / 792 · cervical pillow 197 / 94 · compression socks 6,962 / 12,872 · cooling blanket 21 / 375 / 291 · cooling pillow 94 / 173 · eye massager 1,110 / 1,035 · foot massager 323 / 347 / 1,061 · grounding sheet 515 / 1,276 · hand massager 243 / 316 / 401 · heated blanket 863 / 534 · heated socks 299 / 149 / 603 · heated vest 219 / 199 / 1,036 · heating pad 2,212 / 3,149 · light therapy lamp GB 1 · lumbar support 1,095 / 1,422 · massage gun 892 / 1,326 · massage pillow 15 / 23 · migraine cap 122 / 18 · neck massager 728 / 568 · night sweats 1,164 / 1,718 · period cramps 263 / 275 / 685 · plantar fasciitis 2,048 / 4,761 · posture corrector 254 / 554 · restless legs GB 1,134 · sauna blanket 309 / 206 / 977 · scalp massager GB 864 · shoulder massager 199 / 871 · sleep headphones 90 / 13 / 139 · sleep mask 1,458 / 5,765 · tension headache GB 104 · vagus nerve 672 / 1,266 · weighted blanket 919 / 1,513 · weighted heating pad 4 / 8 · weighted pillow 0 / 3 · white noise 2,979 / 5,630.

## Candidates (6) — none passes every rule cleanly

### 1. Heated vest / heated workwear
- Counts: GB 219, AU 199, US 1,036. GB page 1: Polarwear ($120), RIDEIRON (€82.49, motorcycle), Zarkie AU (running since May 2026). US page 1: VentureHeat (ad since 2026-02-03) and generic "15 heat zones" stores ($69.90).
- Proof: Heated & Thermal Apparel market est $18.8M/3 months, visits +122%; ororo est $8.26M/3 months. Polarwear itself is tiny (est $9–16k/30d).
- AliExpress: GB £13.19–24.19 free shipping (20,000 sold on the top row); AU A$22.19–41.79 free shipping. Battery pack inclusion not checked.
- Money left at US$109: about US$65–80 (allowing ~US$12 for a power bank if not included).
- Angle not seen on page 1: tradies and outdoor workers (site, warehouse, market stall), women's fit. Page 1 talks to bikers, skiers, gift buyers.
- Doubts: seasonal (AU summer now; UK winter half over by launch); sizing returns; lithium battery shipping/returns (a Polarwear Trustpilot complaint); US crowded.

### 2. Bluetooth sleep-mask headphones
- Counts: GB 90 (all 20 page-1 ads are SnoozeBand), AU 13, US 139 (17 of 20 SnoozeBand).
- Proof: snoozeband.co.uk est $4.9M/3 months; its GB ad has run since 2025-10-16. Symphonyband AU A$59.95, ad since 2026-01-14.
- AliExpress: GB £2.30–6.48 (bundle-deal prices, shipping not shown); AU A$8.23–18.43. These are basic headband types; a silk version comparable to SnoozeBand was not found or checked.
- Money left: at US$69 about US$55; at US$89 about US$75. Only SnoozeBand proves a price above US$80; Symphonyband sells at ~US$39.
- Angle not seen on page 1: night-shift workers (nurses) sleeping in daylight; side sleepers who cannot wear earbuds appears only in one small advertiser (Woobiliy). SnoozeBand already sells an "Anti-Snore Set".
- Doubts: one brand owns GB and US; cheap item needs a real quality step-up to hold US$80; Amazon sells these cheaply (not checked).

### 3. Hand massager (air compression + heat)
- Counts: GB 243, AU 316, US 401. AU page 1 is almost all Neurivo and its advertorial pages; GB page 1 has 10 advertisers at £8.99–15.99 plus Neurivo.
- Proof: neurivolab.com est $68–112k/30d, AOV $102; AU ad since 2025-11-06. Try Smitten $79.99, US ad since 2026-03-16.
- AliExpress (airbag glove type): GB £18.88 (bundle) – £24.34 free shipping; AU A$34.79–45.99 free shipping. Premium version £41.39 / A$70.19.
- Money left at US$89: about US$58–65.
- Angle not seen on page 1: people who work with their hands all day (hairdressers, typists, tradies, new mums with wrist pain). Neurivo talks to arthritis and Dupuytren's.
- Doubts: sits close to the hand rehab glove the client already tried and rejected; Neurivo reviews say the massage is weak and the fit is poor; current buyers skew older.

### 4. Cordless neck-and-shoulder shiatsu massager
- Counts: neck massager GB 728 / AU 568; shoulder massager GB 199 / AU 871.
- Proof: noxamassager.com est $240k/3 months (+256% visits); trytherapexa.com est $248k/3 months; Swirise sells at $169.
- AliExpress: GB £19.39–26.99 free shipping (20,000 sold); AU A$26.39–52.69 free shipping.
- Money left at US$99: about US$65–75.
- Angle: none clearly open; "tech-neck" desk-worker copy and Christmas gift copy are already on page 1.
- Doubts: generic stores sell the same unit at £15.99–59.99; only just under the 600 line in one country; no clear untold buyer.

### 5. Cooling blanket / cooling comforter
- Counts: GB 21, AU 375, US 291. AU: Australian Evolution A$129.99, Polveyra, Relivo €49.95; US: Comfy Sleepers $99.99.
- Proof: breescape.com (cooling sheets/comforter $120–130) est $850k–1.5M/30d.
- AliExpress: GB £8.93–29.59; AU A$17.69–47.90 (top seller £22.09 / A$30.79, shipping not shown).
- Money left at US$89: about US$50–65.
- Angle: "night sweats" is already crowded (GB 1,164 with BrrrSleep €124.95 on all 20 page-1 ads; AU 1,718), so menopause is taken. Not seen: men who sleep hot, couples who fight over the duvet.
- Doubts: GB count of 21 in December may just be winter; fabric quality claims are hard to prove; bulky parcel.

### 6. Cordless period heat-and-massage belt
- Counts: GB 263, AU 275, US 685. Sellers: MY OBI €139 (heat + TENS), Serenviv HeatHalo $99.99–115, Hollier Terra weighted pad $79–99, Princess Treatment $69.99, My Period Comfort €59.95, Comforly A$59.99.
- Proof: thin. Serenviv est $0. Period-pain device stores sell (period-cramp-simulator.com est $516k/3 months, mylivia.com $242k/3 months, staci.com.au $119k/3 months) but those are other mechanisms. Mello (mellorelief.com, 891 page ads) was not checked.
- AliExpress: GB £8.30–12.55; AU A$10.99–23.39.
- Money left at US$69–79: about US$50–65.
- Angle not seen on page 1: women who cannot lie down with a hot water bottle (nurses, teachers, retail), worn under clothes at work.
- Doubts: no revenue proof for the belt itself; most sellers price under US$80; TENS versions are on the do-not-bring list.

## Rejected and why
- 3-in-1 lumbar back massager (artuvate FisioBack $89): best proof of the lane, but AliExpress £29.69–43.39 / A$54.99–71.99 leaves about US$40–55 at $89–99, and WoolleyHug sells it at £44.99 in GB.
- Sauna blanket (GB 309 / AU 206): cheapest real unit on AliExpress £114–118 / A$150 against MiHIGH £126 and Nordikal A$149.90. No margin.
- Shiatsu foot massager (GB 323 / AU 347 / US 1,061): supplier cost fine (£29.79 / A$48.59 free shipping) but no GB/AU/US store proof found; page 1 is Indian and UAE advertisers. Bulky returns. Worth a proof check.
- Weighted heating pad (GB 4 / AU 8): comfytemp proves demand, Hollier started 2026-12-11 at $79–99, but the AliExpress search returned no true weighted pad.
- Acupressure mat (GB 32 / AU 178 / US 197): Shakti Mat owns page 1 everywhere; price $71–89; supplier not checked.
- Migraine cap (GB 122 / AU 18): sells at £34.95 / A$49–56. Too cheap.
- Back stretcher (GB 38 / AU 21): sells at about $79; cheap plastic item, weak proof.
- Cervical pillow (GB 197 / AU 94): on the do-not-bring list as neck pillow; $60–90.
- Body pillow (GB 166 / AU 792): bulky; babybub and Pilloway heavy.
- Posture corrector (GB 254 / AU 554): 13–14 advertisers at £30–55. Too cheap.
- Heated socks (GB 299 / AU 149 / US 603): $26–60 norm; best treated as an add-on to the heated vest.
- Massage pillow (GB 15 / AU 23): near-empty keyword but page 1 is non-local stores; mycorehero proof is US only.
- Crowded: sleep mask, white noise, weighted blanket, massage gun, eye massager, compression socks, lumbar support, heating pad, plantar fasciitis, night sweats, restless legs, grounding sheet, vagus nerve, heated blanket.

## Not checked
- AliExpress: regular (non-deal) prices, shipping fees on rows without free shipping, variants, battery inclusion on heated vests, delivery times beyond the card text, VAT/GST treatment.
- Exchange rates (assumed).
- Amazon prices for any candidate.
- Whether a silk Bluetooth sleep mask can be bought single-unit.
- Revenue for Mello, MY OBI, Symphonyband, Try Smitten, Swirise, Zarkie, VentureHeat.
- Ad copy beyond page 1, so "angle not seen" means not seen in the first 20 ads only.
- NZ, CA, IE counts. Planned keywords not counted: insoles, toe spacers, heated insoles, hand warmer, blue light glasses, anti-fatigue mat, posture bra, red light panel, cold plunge, hip flexor, wedge pillow, teeth grinding, footrest, side sleeper pillow.
- 10-second video fit was judged by product type, not tested.
