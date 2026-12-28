# E-economics: Pre-0 inputs and KPI table
Read 2026-12-28 unless stated. **No landed cost is proven.** AliExpress and CJ both refused to load (see E-supplier.md). Every dollar result below is INFERENCE from unverified prices.

## Inputs
| Input | Value | Status |
|---|---|---|
| Unit price, lead (1005013497006863) | A$9.40 = US$6.11 | Prior note, not re-verified. Real price or first-order teaser: NOT PROVEN |
| Unit price, backup (1005013577499382) | A$12.59 = US$8.18 | Same |
| Similar dial listings, US$ | $12.27 to $14.33 | SNIPPET, https://inbusiness.aliexpress.com/wholesale/knob-knee-brace.html . Different listings |
| Exchange rate | 1 AUD = 0.65 USD (15 Dec 2026) | SNIPPET, https://journalarta.com/en/2026/12/15/australian-dollar-falls-1-09-as-fed-rba-policy-gap-weighs/ |
| US duty | 12.5% best case, 27% likely | INFERENCE from official rates, see E-supplier.md |
| Shipping to US | taken as $0 | MISSING. Only a search snippet says "free shipping over US $10" |
| Carrier or postal duty-handling fee | $0 used | MISSING. Any fee makes every column worse |
| Packaging, refunds, chargebacks | $0 used | MISSING |
| Processing | 3% | Playbook default |

## Landed cost per sleeve = unit price x (1 + duty) + shipping + handling
| Case | Formula | 1 sleeve | 2 sleeves |
|---|---|---|---|
| Low | US$6.11 x 1.125 | $6.87 | $13.75 |
| Middle | US$8.18 x 1.27 | $10.39 | $20.79 |
| High | US$14.33 x 1.27 | $18.20 | $36.40 |

## KPI table, LOW landed cost ($6.87 each)
| Metric | 1 sleeve, $39.00 (Dialed) | 2 sleeves, $39.99 (Tredvik) | 1 sleeve, $59.99 (PeakFlex) | 2 sleeves, $69.99 (PeakFlex) |
|---|---|---|---|---|
| Price (whole order) | $39.00 | $39.99 | $59.99 | $69.99 |
| Landed cost | $6.87 | $13.75 | $6.87 | $13.75 |
| Processing 3% | $1.17 | $1.20 | $1.80 | $2.10 |
| Contribution margin $ | $30.96 | $25.04 | $51.32 | $54.14 |
| Contribution margin % | 79.4% | 62.6% | 85.5% | 77.4% |
| Break-even ROAS | 1.26x | 1.60x | 1.17x | 1.29x |
| Break-even CPA | $30.96 | $25.04 | $51.32 | $54.14 |
| SCALE line: CPA at 30% net | $19.26 | $13.05 | $33.32 | $33.15 |
| Target ROAS at 30% net | 2.03x | 3.07x | 1.80x | 2.11x |
| KILL line: CPA at 20% net | $23.16 | $17.04 | $39.32 | $40.14 |
| Target ROAS at 20% net | 1.68x | 2.35x | 1.53x | 1.74x |

## KPI table, MIDDLE landed cost ($10.39 each)
| Metric | 1 sleeve, $39.00 (Dialed) | 2 sleeves, $39.99 (Tredvik) | 1 sleeve, $59.99 (PeakFlex) | 2 sleeves, $69.99 (PeakFlex) |
|---|---|---|---|---|
| Price (whole order) | $39.00 | $39.99 | $59.99 | $69.99 |
| Landed cost | $10.39 | $20.79 | $10.39 | $20.79 |
| Processing 3% | $1.17 | $1.20 | $1.80 | $2.10 |
| Contribution margin $ | $27.44 | $18.00 | $47.80 | $47.10 |
| Contribution margin % | 70.4% | 45.0% | 79.7% | 67.3% |
| Break-even ROAS | 1.42x | 2.22x | 1.26x | 1.49x |
| Break-even CPA | $27.44 | $18.00 | $47.80 | $47.10 |
| SCALE line: CPA at 30% net | $15.74 | $6.01 | $29.80 | $26.11 |
| Target ROAS at 30% net | 2.48x | 6.66x | 2.01x | 2.68x |
| KILL line: CPA at 20% net | $19.64 | $10.01 | $35.80 | $33.11 |
| Target ROAS at 20% net | 1.99x | 4.00x | 1.68x | 2.11x |

## KPI table, HIGH landed cost ($18.20 each)
| Metric | 1 sleeve, $39.00 (Dialed) | 2 sleeves, $39.99 (Tredvik) | 1 sleeve, $59.99 (PeakFlex) | 2 sleeves, $69.99 (PeakFlex) |
|---|---|---|---|---|
| Price (whole order) | $39.00 | $39.99 | $59.99 | $69.99 |
| Landed cost | $18.20 | $36.40 | $18.20 | $36.40 |
| Processing 3% | $1.17 | $1.20 | $1.80 | $2.10 |
| Contribution margin $ | $19.63 | $2.39 | $39.99 | $31.49 |
| Contribution margin % | 50.3% | 6.0% | 66.7% | 45.0% |
| Break-even ROAS | 1.99x | 16.72x | 1.50x | 2.22x |
| Break-even CPA | $19.63 | $2.39 | $39.99 | $31.49 |
| SCALE line: CPA at 30% net | $7.93 | impossible | $21.99 | $10.50 |
| Target ROAS at 30% net | 4.92x | impossible | 2.73x | 6.67x |
| KILL line: CPA at 20% net | $11.83 | impossible | $27.99 | $17.49 |
| Target ROAS at 20% net | 3.30x | impossible | 2.14x | 4.00x |

Formulas: CM$ = Price - (landed x units) - 3% x Price - other. CM% = CM$ / Price. Break-even ROAS = 1 / CM%. Break-even CPA = CM$. Target CPA at n% net = CM$ - n x Price. Target ROAS = Price / Target CPA. If CM% is at or under n, the target is impossible.

## Rival prices used
| Rival | Offer | Source |
|---|---|---|
| Dialed | Product page: 1 for $39, 2 for $65. Its ad page says "$49 one brace" and "TWO BRACES FOR $85" | VERBATIM https://www.dialedknee.com/products/the-dialed-knee and https://www.dialedknee.com/pages/adv-2-5-reasons |
| Tredvik | Ad text: "Buy 1 Get 1 Free (2 for $39.99)" | VERBATIM ad text; DATA store record (tredvik.com) lists $39.99 |
| PeakFlex | $59.99 / 1, $69.99 / 2, $89.99 / 4 | Prior note, lane A to confirm |
| Incrediwear (no dial) | $60 | VERBATIM Amazon search page |

## So What -> do this
- Matching Tredvik at 2 for $39.99 leaves $18.00 before ads at the middle cost, and only $2.39 at the high cost. Do not plan on that price until the real cost is known.
- $59.99 for 1 or $69.99 for 2 keeps a workable ad budget in the low and middle cases. That US buyers in our group pay it is NOT PROVEN.
- **Needed from the owner:** checkout screenshot for 1 and for 2 sleeves to a US address (price, shipping, duty line, delivery date). That one screenshot fixes this file.
