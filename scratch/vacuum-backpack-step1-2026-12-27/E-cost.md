# E-cost: landed cost, GST, card fees and KPI tables
Read 27 Dec 2026. A$. FX used: A$1 = US$0.65. One bag per order. All supplier prices are listing prices for one unit, not new-customer deals.

## 1. Landed cost
| Bag | Product | Shipping | Landed | Pump |
|---|---|---|---|---|
| #1 1005011945309724 | 61.99 | 0 | **61.99** | hand |
| #2 1005012519577093 | 64.99 | 0 | **64.99** | electric |
| #3 1005010228568462 | 55.39 | 0 | **55.39** | hand |
| CJ bag, low / high | 75.05 / 115.95 | about 100 (owner's figure) | **175.05 / 215.95** | none |

Whether the listing price already includes Australian GST, and whether each colour costs the same, is NOT PROVEN. Check at checkout before launch.

## 2. GST
| Point | Finding | Tag |
|---|---|---|
| Must register | when turnover reaches A$75,000 (current or projected 12 months); register within 21 days | SNIPPET [1] |
| Goods worth A$1,000 or less | a registered seller charges GST at the sale | SNIPPET [2][3] |
| Imported sales | count towards turnover when sold to Australian consumers | SNIPPET [2] |
| Voluntary registration | allowed | SNIPPET [1] |
| GST inside a GST-inclusive price | price / 11, at a 10% rate | arithmetic |
| Credit for GST paid to the supplier | NOT PROVEN; not counted below | |

[1] https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/registering-for-gst
[2] https://www.ato.gov.au/businesses-and-organisations/international-tax-for-business/gst-for-non-resident-businesses/gst-on-low-value-imported-goods
[3] https://www.abf.gov.au/importing-exporting-and-manufacturing/importing/cost-of-importing-goods/gst-and-other-taxes/gst-on-low-value-goods

A$75,000 is about 419 orders at A$179, or 35 a month. **A brand that works will cross it, so plan on the WITH-GST tables.** Ask an accountant: where the seller lives and is registered can change the treatment.

## 3. Card fees
| Provider | Domestic | International | At A$179 domestic |
|---|---|---|---|
| Playbook default | 3% | 3% | 5.37 |
| Shopify Basic (VERBATIM https://www.shopify.com/au/pricing) | from 1.7% + A$0.30 | NOT PROVEN, sources disagree | 3.34 |
| Stripe Australia (VERBATIM https://stripe.com/au/pricing) | 1.65% + A$0.30 | 3.5% + A$0.30 | 3.25 |

Tables use the 3% default, about A$2 an order on the safe side. Shopify Basic is A$56 a month, or A$50 paid yearly; it is not in the per-order figures.

## 4. KPI tables

### Bag #1: 1005011945309724 (hand pump, women's colours)
**WITH GST (plan on this)**

| Metric | A$149 | A$169 | A$179 | A$199 |
|---|---|---|---|---|
| Selling price | 149.00 | 169.00 | 179.00 | 199.00 |
| Landed cost | 61.99 | 61.99 | 61.99 | 61.99 |
| Processing 3% | 4.47 | 5.07 | 5.37 | 5.97 |
| GST (price / 11) | 13.55 | 15.36 | 16.27 | 18.09 |
| **CM $ = break-even CPA** | **68.99** | **86.58** | **95.37** | **112.95** |
| **CM %** | **46.3%** | **51.2%** | **53.3%** | **56.8%** |
| **Break-even ROAS** | **2.16** | **1.95** | **1.88** | **1.76** |
| Target CPA, 10% net | 54.09 | 69.68 | 77.47 | 93.05 |
| Target ROAS, 10% net | 2.75 | 2.43 | 2.31 | 2.14 |
| **KILL line: CPA, 20% net** | **39.19** | **52.78** | **59.57** | **73.15** |
| Kill line ROAS | 3.80 | 3.20 | 3.01 | 2.72 |
| **SCALE line: CPA, 30% net** | **24.29** | **35.88** | **41.67** | **53.25** |
| Scale line ROAS | 6.13 | 4.71 | 4.30 | 3.74 |
| Price / landed | 2.40x | 2.73x | 2.89x | 3.21x |

**Without GST (only while not registered)**

| Metric | A$149 | A$169 | A$179 | A$199 |
|---|---|---|---|---|
| Selling price | 149.00 | 169.00 | 179.00 | 199.00 |
| Landed cost | 61.99 | 61.99 | 61.99 | 61.99 |
| Processing 3% | 4.47 | 5.07 | 5.37 | 5.97 |
| GST (price / 11) | 0 | 0 | 0 | 0 |
| **CM $ = break-even CPA** | **82.54** | **101.94** | **111.64** | **131.04** |
| **CM %** | **55.4%** | **60.3%** | **62.4%** | **65.8%** |
| **Break-even ROAS** | **1.81** | **1.66** | **1.60** | **1.52** |
| Target CPA, 10% net | 67.64 | 85.04 | 93.74 | 111.14 |
| Target ROAS, 10% net | 2.20 | 1.99 | 1.91 | 1.79 |
| **KILL line: CPA, 20% net** | **52.74** | **68.14** | **75.84** | **91.24** |
| Kill line ROAS | 2.83 | 2.48 | 2.36 | 2.18 |
| **SCALE line: CPA, 30% net** | **37.84** | **51.24** | **57.94** | **71.34** |
| Scale line ROAS | 3.94 | 3.30 | 3.09 | 2.79 |
| Price / landed | 2.40x | 2.73x | 2.89x | 3.21x |

### Bag #2: 1005012519577093 (electric pump)
**WITH GST (plan on this)**

| Metric | A$149 | A$169 | A$179 | A$199 |
|---|---|---|---|---|
| Selling price | 149.00 | 169.00 | 179.00 | 199.00 |
| Landed cost | 64.99 | 64.99 | 64.99 | 64.99 |
| Processing 3% | 4.47 | 5.07 | 5.37 | 5.97 |
| GST (price / 11) | 13.55 | 15.36 | 16.27 | 18.09 |
| **CM $ = break-even CPA** | **65.99** | **83.58** | **92.37** | **109.95** |
| **CM %** | **44.3%** | **49.5%** | **51.6%** | **55.3%** |
| **Break-even ROAS** | **2.26** | **2.02** | **1.94** | **1.81** |
| Target CPA, 10% net | 51.09 | 66.68 | 74.47 | 90.05 |
| Target ROAS, 10% net | 2.92 | 2.53 | 2.40 | 2.21 |
| **KILL line: CPA, 20% net** | **36.19** | **49.78** | **56.57** | **70.15** |
| Kill line ROAS | 4.12 | 3.40 | 3.16 | 2.84 |
| **SCALE line: CPA, 30% net** | **21.29** | **32.88** | **38.67** | **50.25** |
| Scale line ROAS | 7.00 | 5.14 | 4.63 | 3.96 |
| Price / landed | 2.29x | 2.60x | 2.75x | 3.06x |

**Without GST (only while not registered)**

| Metric | A$149 | A$169 | A$179 | A$199 |
|---|---|---|---|---|
| Selling price | 149.00 | 169.00 | 179.00 | 199.00 |
| Landed cost | 64.99 | 64.99 | 64.99 | 64.99 |
| Processing 3% | 4.47 | 5.07 | 5.37 | 5.97 |
| GST (price / 11) | 0 | 0 | 0 | 0 |
| **CM $ = break-even CPA** | **79.54** | **98.94** | **108.64** | **128.04** |
| **CM %** | **53.4%** | **58.5%** | **60.7%** | **64.3%** |
| **Break-even ROAS** | **1.87** | **1.71** | **1.65** | **1.55** |
| Target CPA, 10% net | 64.64 | 82.04 | 90.74 | 108.14 |
| Target ROAS, 10% net | 2.31 | 2.06 | 1.97 | 1.84 |
| **KILL line: CPA, 20% net** | **49.74** | **65.14** | **72.84** | **88.24** |
| Kill line ROAS | 3.00 | 2.59 | 2.46 | 2.26 |
| **SCALE line: CPA, 30% net** | **34.84** | **48.24** | **54.94** | **68.34** |
| Scale line ROAS | 4.28 | 3.50 | 3.26 | 2.91 |
| Price / landed | 2.29x | 2.60x | 2.75x | 3.06x |

### Bag #3: 1005010228568462 (hand pump, 2K+ sold)
**WITH GST (plan on this)**

| Metric | A$149 | A$169 | A$179 | A$199 |
|---|---|---|---|---|
| Selling price | 149.00 | 169.00 | 179.00 | 199.00 |
| Landed cost | 55.39 | 55.39 | 55.39 | 55.39 |
| Processing 3% | 4.47 | 5.07 | 5.37 | 5.97 |
| GST (price / 11) | 13.55 | 15.36 | 16.27 | 18.09 |
| **CM $ = break-even CPA** | **75.59** | **93.18** | **101.97** | **119.55** |
| **CM %** | **50.7%** | **55.1%** | **57.0%** | **60.1%** |
| **Break-even ROAS** | **1.97** | **1.81** | **1.76** | **1.66** |
| Target CPA, 10% net | 60.69 | 76.28 | 84.07 | 99.65 |
| Target ROAS, 10% net | 2.45 | 2.22 | 2.13 | 2.00 |
| **KILL line: CPA, 20% net** | **45.79** | **59.38** | **66.17** | **79.75** |
| Kill line ROAS | 3.25 | 2.85 | 2.71 | 2.50 |
| **SCALE line: CPA, 30% net** | **30.89** | **42.48** | **48.27** | **59.85** |
| Scale line ROAS | 4.82 | 3.98 | 3.71 | 3.33 |
| Price / landed | 2.69x | 3.05x | 3.23x | 3.59x |

**Without GST (only while not registered)**

| Metric | A$149 | A$169 | A$179 | A$199 |
|---|---|---|---|---|
| Selling price | 149.00 | 169.00 | 179.00 | 199.00 |
| Landed cost | 55.39 | 55.39 | 55.39 | 55.39 |
| Processing 3% | 4.47 | 5.07 | 5.37 | 5.97 |
| GST (price / 11) | 0 | 0 | 0 | 0 |
| **CM $ = break-even CPA** | **89.14** | **108.54** | **118.24** | **137.64** |
| **CM %** | **59.8%** | **64.2%** | **66.1%** | **69.2%** |
| **Break-even ROAS** | **1.67** | **1.56** | **1.51** | **1.45** |
| Target CPA, 10% net | 74.24 | 91.64 | 100.34 | 117.74 |
| Target ROAS, 10% net | 2.01 | 1.84 | 1.78 | 1.69 |
| **KILL line: CPA, 20% net** | **59.34** | **74.74** | **82.44** | **97.84** |
| Kill line ROAS | 2.51 | 2.26 | 2.17 | 2.03 |
| **SCALE line: CPA, 30% net** | **44.44** | **57.84** | **64.54** | **77.94** |
| Scale line ROAS | 3.35 | 2.92 | 2.77 | 2.55 |
| Price / landed | 2.69x | 3.05x | 3.23x | 3.59x |

**Formulas**
- CM $ = Price - (landed x units) - (3% x Price) - GST - other per-order costs (0 here)
- GST = Price / 11 if registered, otherwise 0
- CM % = CM $ / Price
- Break-even ROAS = Price / CM $; break-even CPA = CM $
- Target CPA at n% net = CM $ - (n x Price); target ROAS = Price / target CPA
- ROAS uses the price the customer pays, GST included, because that is what Meta reports.

## 5. CJ bag at A$199
| | Low price | High price |
|---|---|---|
| Landed | 175.05 | 215.95 |
| CM $ without GST | 17.98 | -22.92 |
| CM $ with GST | -10.71 | -41.01 |
| 20% net | impossible | impossible |

"Sell at $200 and it is still a good margin" does not hold for the CJ bag: at most A$18 is left to buy the ad click and pay for everything else.

## 6. Not in these numbers
| Cost | Effect |
|---|---|
| Refunds and returns | NOT PROVEN rate. One fully refunded, unreturned order loses the landed cost and any fee kept |
| Broken pump or zip replacement | NOT PROVEN; several buyers report both |
| Discount codes | a 10% code at A$179 cuts the price by A$17.90 |
| Apps, samples, ad creative | fixed costs |
| Currency movement | the AliExpress price can change |
| Your income tax | not included |

## 7. Price reading
| Price | For | Against |
|---|---|---|
| A$149 | nearest to Amazon's A$58-76 | 30% net CPA is only A$21-31 with GST |
| A$169 | middle | no direct evidence |
| **A$179** | bag #1: break-even CPA A$95, kill line A$60 with GST | above most Amazon rivals |
| A$199 | most room; near Airback FLY (US$149, about A$229) | weakest value story for an unbranded bag |

**So What → do this:** test A$179 first (INFERENCE; no price test exists), with A$149 as the second price if the add-to-cart rate is weak. For bag #1 at A$179 with GST: scale at a CPA of A$42 or less, stop or fix if it stays above A$60, and never pay more than A$95. Whether Meta can deliver those CPAs here is NOT PROVEN.
