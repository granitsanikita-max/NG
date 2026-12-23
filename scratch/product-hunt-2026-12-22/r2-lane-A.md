# Round 2 · Lane A · Beauty devices and tools — full notes (run 23 Dec 2026)

## Method and limits
- WinningHunter (WH) `search_markets` query "beauty", level 3, 1-month window (data month 2026-11). Level-4 queries returned 0 markets. All revenue figures are WH estimates.
- WH `list_market_stores` on Facial Beauty Devices, Skincare Tools, Hair Removal Devices, Body Beauty Devices.
- WH `search_shopify_stores` with the prescribed filters worked only for US visitors. `visitor_country_main` GB and AU returned nothing; workaround was `currency: GBP` (aov_min 60) and `currency: AUD` (aov_min 90) with no visitor filter (11 GBP stores, 4 AUD stores).
- Meta ad counts: WH `search_facebook_ads`, `searchkeyword: adtext`, one country, last seen 2026-11-22 to 2026-12-22. Matching is phrase-like on ad text and includes incidental mentions. "Page 1" = first 20 results by relevance.
- AliExpress: Firecrawl Alexandria `aliexpress-com products/search`, sort "orders", ship-to GB (GBP) and AU (AUD), page 1 only, run 23 Dec 2026. Prices are the listed regular card price for one unit; variants, plug type and real shipping time were NOT opened per product.
- FX used for the margin maths is an ASSUMPTION, not checked: £1 = US$1.27, A$1 = US$0.65. "Money left" = selling price minus landed unit cost, before ads, payment fees and refunds.
- WH calls used: about 60 of the 120 budget.
- Nothing logged into, ordered or entered anywhere.

## Level-3 markets (WH, month 2026-11, estimates)
| market | revenue/mo | growth | stores | avg daily ads | top-3 share |
|---|---|---|---|---|---|
| Hair Styling Tools | $171.95M | +40.2% | 8,016 | 59,220 | – |
| Facial Beauty Devices | $75.63M | +49.6% | 816 | 28,728 | 31.7% (Omnilux $14.4M, Megelin $5.2M, Qure $4.4M) |
| Skincare Tools | $74.79M | +20.3% | 1,859 | 38,871 | 29.6% (Glov $14.5M, Solawave $4.2M) |
| Oral Care Kits | $29.28M | +58.9% | – | – | Zima Dental $12.75M, Pop On Veneers $4.63M |
| Hair Removal Devices | $26.44M | +2.9% | 433 | 24,184 | 49.8% (Ulike $3.3M, JOVS $2.74M) |
| Hair Dryers | $25.05M | −2.8% | – | – | – |
| Massage Devices | $24.70M | +67.4% | 388 | – | – |
| Teeth Whitening | $20.91M | +0.8% | 562 | 14,636 | 25% |
| Body Beauty Devices | $14.56M | +16.8% | 296 | 5,023 | 48.8% (Dermave $3.75M) |
| Manicure & Pedicure Tools | $12.42M | +41.2% | 399 | 7,296 | 29% |
| Hair Trimmers & Clippers | $8.61M | +21% | – | – | – |
| Curlers & Straighteners | $7.80M | +46.5% | 85 | – | – |
| Foot Treatments & Remedies | $7.04M | +80% | – | – | – |
| Manual Massage Tools | $4.66M | – | – | – | – |

## Stores that matter (WH estimates)
- regenalight.com: $267.5k/mo, +252%, 4 products (wireless LED face mask + neck mask), avg price $122, 0 ads tracked.
- Halio Sonic: $520k/mo, +173.7%, 4-in-1 red light/EMS wand, ~600 ads. auroraskin.us: $45–85k/30d, visits +311% (3 mo), 7-in-1 LED Facial Sculptor $149.99 + serum $99.99, 152 ads. routinebeauty.com.au: A$48–85k/30d, +670%, Routine. Wand A$179, 99 ads. laduora.com: $80–145k/30d, 5-in-1 wand $119.95.
- iluumi.com.au: $410k/mo, +256.5%, IPL avg A$81.56, 175 ads. Elura Skin (eluraskin.co): 18 of the first 20 AU "ipl hair removal" ads, shop price $165.95, ad copy "$179 … your price $116.35", ads started 25 Nov 2026. bondi-body.com (IPL £209). keskine.com £65–105k (IPL £199; visits −41.7%).
- sheskn.com.au: A$85–155k/30d, visits +272% (3 mo), Eye Therapy under-eye LED + EMS device A$101.95, replacement hydrogel pads A$7.95, 6 ads.
- tryhealray.com: $336.5k/mo, visits +102%, red light device for gums + gum gel, avg $70, 113 ads.
- korabeauticals.com: $248–415k/30d, microneedle pen $179.99, about 8–10 ads. nuzzypen.com (GB) $260k/mo, 420 ads.
- Dermachom Pentachom Pro nail fungus device $99.99 (one US ad, started 9 Dec 2026; "50,000+ customers" is the advertiser's own claim). Margaret Dabbs London "Nail Fungus Laser Device, £95": 3 GB ads, earliest started 7 Oct 2026, still seen 20 Dec 2026.
- bumzzy.com: $400–700k/30d, Butt Shaver 2.0 $84.99, 813 ads, visits −27.6%. vortexhaircare.com: $63–105k, high-frequency wand, visits −34.6%. FREYARA: cavitation machines $239–429.

## Meta ad counts, 30 days (22 Nov – 22 Dec 2026)
| keyword | GB | AU | US | who fills page 1 |
|---|---|---|---|---|
| led face mask | 569 | 889 | 2,028 | GB The Thermolab 12/20; AU Megelin 7, NursesChoice 7; US Rosental Organics 11 |
| neck mask | 1,402 | 1,658 | – | The Ayurveda Experience (a cream "neck mask", $36.95) 11–12/20; AU JOVS neck device $859 ×4 |
| ipl hair removal | 261 | 286 | 487 | GB Lola's Beauty 18/20; AU Elura Skin 18/20; US HairStory 10, Nood 8 |
| microcurrent | 3,231 | – | – | INIA 10 |
| red light therapy wand | 5 | – | – | Mivourr (vaginal wand) 3, Halio Sonic 1 |
| face lifting device | 0 | – | – | – |
| nail fungus | 998 | 2,845 | 3,001 | oils and creams at $35–38 (Healing Natural Oils 6–7) |
| nail fungus laser | 3 | – | – | Margaret Dabbs London 3/3, £95 |
| nail fungus device | – | – | 1 | Dermachom $99.99 |
| receding gums | 869 | – | – | GetCureend 10 (gel, $36.95) |
| microneedling pen | 25 | – | 283 | GB ViQure 16; US Dr.Pen stores 17 |
| micro infusion | 2,227 | – | – | Elixa Skincare 13 (phrase hit only 3/20) |
| high frequency wand | not counted (call failed) | – | 67 | Luvia 18 (phrase hit only 2/20) |
| cavitation | 311 | 968 | 512 | FREYARA 20/20 AU, 15/20 US |
| body sculpting | 1,051 | – | – | DermaQ 19 |
| teeth whitening kit | 74 | 264 | – | GB SmileTherapy 14; AU Target 8 |
| water flosser | 695 | – | – | Rollacare 11 |
| scalp massager | 864 | – | – | spread |
| callus remover | 1,021 | – | – | 19 advertisers, ~£26 |
| blackhead remover | 157 | – | – | 11 advertisers, $25–53 |
| dermaplaning | 66 | – | – | Image A.D.S 12, £42–48 |
| lash curler | 79 | – | – | Calisi Beauty 18, £29 |
| heatless curls | 82 | – | – | Kitsch 6, £19–45 |
| back shaver | 45 | – | – | 10 advertisers, £20–46 |
| shower filter | 341 | – | – | Water2skin 14, Qure 6 |
| cold sore | 188 | – | – | Stinky Stuff 17, $19.99 |
| skin tag remover 3 · facial steamer 1 · skin scrubber 0 (GB) | | | | |

## AliExpress single-unit prices (sort: most sold; 23 Dec 2026)
| device | GB listing | AU listing |
|---|---|---|
| LED face + neck mask set | £29.37, 1K+ sold, 4.9 (id 1005008430106265); 8-colour face & neck £40.79, 1K+, 4.9 (1005007805753049); cheapest with neck £18.93, 3K+, 4.7 | A$46.79 / A$69.99 same ids; A$34.30, 1K+, 4.5 |
| IPL handset | ice-cooling £58.99, 2K+, 4.9 (1005011587161721); basic £19.79, 1K+, 4.7 (1005006900982945) | ice-cooling A$56.72, 1K+, 4.7 (1005006463920189) / A$62.69, 4.9; basic A$37.39 |
| EMS + LED face/neck lifting wand | £8.30, 2K+, 4.9 (1005007345195674); face-neck £12.59, 2K+, 4.9 (1005007792066418) | A$14.54, 2K+, 4.6; A$24.23, 1K+, 4.5 |
| Nail fungus light device | single nail £6.48, 2K+, 4.9; multi-toenail wireless £14.93, 385 sold, 4.9 (1005009185013706) | A$9.29, 326 sold, 4.7; wireless A$32.79, 187 sold, 4.5 |
| Gum red light device | £18.79, 605 sold, 4.8 (1005008106716489); £17.59–21.79 others | search returned cold-sore and dental-chair lights instead (A$43–83) — no clean match |
| Under-eye red light / EMS | 3D red light eye massager £15.81, 832 sold, 4.9 (1005012099734236); eye wand £6.30 | A$30.79 same id; A$24.39, 3K+, 4.9 |
| Microneedling pen | generic wireless £14.92, 1K+, 4.8; Dr Pen M8 set £44.39, 2K+, 4.9 | generic A$30.59, 464 sold, 4.8; Dr Pen M8 A$78.56 |
| High-frequency wand | £28.89–30.59, 2K+, 4.8–4.9 | not searched |
| Cavitation handheld | £52.96, 3K+, 4.5; £76.79, 4K+, 4.9 | A$95.25; A$88.69 |
| Teeth whitening LED kit | £5.11, 326 sold, 4.5 | not searched |

## Candidates (order = my strength ranking)
1. LED face + neck mask sold as the neck-and-chest device. Sell US$139. Landed about $37 GB / $30 AU. Left about $100–109.
2. At-home IPL handset. Sell US$129. Landed about $37 AU (ice-cooling); GB $75 ice-cooling or $25 basic. Left about $92 AU; GB $54 or $104.
3. EMS + red light face/neck lifting wand. Sell US$99. Landed about $16. Left about $83.
4. Nail fungus light device. Sell US$89. Landed about $19–21. Left about $68–70.
5. Red light gum device + gel. Sell US$89. Landed about $24 (GB only). Left about $65.
6. Under-eye red light / EMS device with refill pads. Sell A$129 (about US$84). Landed about $20. Left about $64.
7. Microneedling pen. Sell US$139. Landed $19 generic or $51–56 Dr Pen. Left $120 or $83–88.

## Rejected
See hand-back. Also seen and dropped without a count: plasma hair dryer (tideway.shop $69.99, hair dryer market −2.8%), smart cupper (pain lane; "cupping" GB 1,501), vaginal red light wand (intimate category), shower filter (round 1 excluded type).

## Not checked
See hand-back.
