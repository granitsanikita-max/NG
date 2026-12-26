# E-cost: landed cost, KPIs and the 3x rule (26 Dec 2026)

**Result: at Oravia's price for this exact unit (A$89.95), it sells for 2.30x landed cost and fails the owner's 3x rule.** It passes in AU only at A$117.36 or more. All non-US figures use a placeholder for shipping.

## Inputs

| Input | Value | Status |
|---|---|---|
| Unit | A$27.96 | REAL: CJ listing, owner's screenshot. Not a welcome deal |
| Shipping, US | A$11.16 | REAL: same screenshot |
| Shipping, AU, UK, CA, NZ | A$11.16 | **UNKNOWN. US figure used as a placeholder** |
| 50 heads in the box | included | Shown on CJ's image and by Oravia; listing text does not confirm |
| Extra 50-head box | A$7.39 (US$4.82) | INFERENCE from the reseller's markup, see E-supplier.md |
| Extra shipping, head box | A$3.00 | **ASSUMED** |
| Extra shipping, second unit | A$6.00 | **ASSUMED** |
| Payment processing | 3% of price | Given in the task |
| US import charge | 16.7% of goods (4.2% + 12.5%) | 4.2% read on the US tariff schedule; 12.5% read in the official US notice of 28 July 2026; whether this product code is exempt was not checked; whether CJ's price already includes it is **UNKNOWN** |
| CA import charge | 5% of goods | ASSUMED federal GST only. Provinces can add more |
| UK VAT | one-sixth of price | gov.uk: due from the first sale for sellers outside the UK |
| AU, NZ GST | zero in the main rows | Due once turnover passes A$75,000 or NZ$60,000; last row shows the effect. **If the business is already GST-registered, use the last row now** |
| Refunds, apps, samples | zero | Not included, so real margins are lower |
| Currency, per US$1 | AUD 1.533599, GBP 0.781931, CAD 1.434862, NZD 1.855426 | https://open.er-api.com/v6/latest/USD , updated 26 Dec 2026 00:02 UTC |

Order (a) is one unit as boxed. Order (b) adds one head box. Order (c) is two units, which already carry 100 heads.

## Landed cost per order

| Order | A$ base | AU | UK | CA | NZ | US |
|---|---|---|---|---|---|---|
| (a) unit + 50 heads, goods + shipping | 39.12 | A$39.12 | £19.95 | C$36.60 | NZ$47.33 | US$25.51 |
| (a) unit + 50 heads, plus import charge modelled | - | A$39.12 | £19.95 | C$37.91 | NZ$47.33 | US$28.55 |
| (a) unit + 50 heads, lowest price that passes 3x | - | A$117.36 | £59.84 | C$113.73 | NZ$141.99 | US$85.66 |
| (b) unit + 100 heads, goods + shipping | 49.51 | A$49.51 | £25.24 | C$46.32 | NZ$59.90 | US$32.28 |
| (b) unit + 100 heads, plus import charge modelled | - | A$49.51 | £25.24 | C$47.98 | NZ$59.90 | US$36.13 |
| (b) unit + 100 heads, lowest price that passes 3x | - | A$148.53 | £75.73 | C$143.93 | NZ$179.70 | US$108.40 |
| (c) 2 units + 100 heads, goods + shipping | 73.08 | A$73.08 | £37.26 | C$68.37 | NZ$88.42 | US$47.65 |
| (c) 2 units + 100 heads, plus import charge modelled | - | A$73.08 | £37.26 | C$70.99 | NZ$88.42 | US$53.74 |
| (c) 2 units + 100 heads, lowest price that passes 3x | - | A$219.24 | £111.78 | C$212.97 | NZ$265.25 | US$161.23 |

If the box does **not** contain 50 heads, order (a) costs what order (b) shows, and order (b) needs a second head box.

## KPI tables at prices rivals charge

Rival packs differ from ours in head count, brand and warranty. These prices show what the market asks, not what an unknown brand will get.

### AU

| Metric | (a) unit + 50 heads | (a) unit + 50 heads | (b) unit + 100 heads | (c) 2 units + 100 heads |
|---|---|---|---|---|
| Price | A$58.94 | A$89.95 | A$119.94 | A$179.90 |
| Whose price | Amazon AU Chilmax | Oravia, same unit | Oravia unit + 50 heads | 2 x Oravia |
| Landed cost, incl. modelled import charge | A$39.12 | A$39.12 | A$49.51 | A$73.08 |
| Payment fee 3% | A$1.77 | A$2.70 | A$3.60 | A$5.40 |
| VAT inside price | A$0.00 | A$0.00 | A$0.00 | A$0.00 |
| Contribution margin $ | A$18.05 | A$48.13 | A$66.83 | A$101.42 |
| Contribution margin % | 30.6% | 53.5% | 55.7% | 56.4% |
| Break-even ROAS | 3.27 | 1.87 | 1.79 | 1.77 |
| Break-even CPA | A$18.05 | A$48.13 | A$66.83 | A$101.42 |
| 20% net: target CPA (kill line) | A$6.26 | A$30.14 | A$42.84 | A$65.44 |
| 20% net: target ROAS | 9.41 | 2.98 | 2.80 | 2.75 |
| 30% net: target CPA (scale line) | A$0.37 | A$21.15 | A$30.85 | A$47.45 |
| 30% net: target ROAS | 159.38 | 4.25 | 3.89 | 3.79 |
| Owner rule: price / landed | 1.51x FAIL | 2.30x FAIL | 2.42x FAIL | 2.46x FAIL |
| Margin once GST-registered | A$12.69, 21.5% | A$39.95, 44.4% | A$55.93, 46.6% | A$85.07, 47.3% |

### UK

| Metric | (a) unit + 50 heads | (a) unit + 50 heads | (b) unit + 100 heads | (c) 2 units + 100 heads |
|---|---|---|---|---|
| Price | £29.99 | £49.99 | £89.99 | £99.98 |
| Whose price | Amazon UK Aeroflexa | Beam site | Tahir with 12 months of heads | 2 x Beam site |
| Landed cost, incl. modelled import charge | £19.95 | £19.95 | £25.24 | £37.26 |
| Payment fee 3% | £0.90 | £1.50 | £2.70 | £3.00 |
| VAT inside price | £5.00 | £8.33 | £15.00 | £16.66 |
| Contribution margin $ | £4.15 | £20.21 | £47.05 | £43.06 |
| Contribution margin % | 13.8% | 40.4% | 52.3% | 43.1% |
| Break-even ROAS | 7.23 | 2.47 | 1.91 | 2.32 |
| Break-even CPA | £4.15 | £20.21 | £47.05 | £43.06 |
| 20% net: target CPA (kill line) | impossible | £10.21 | £29.05 | £23.06 |
| 20% net: target ROAS | impossible | 4.89 | 3.10 | 4.34 |
| 30% net: target CPA (scale line) | impossible | £5.22 | £20.05 | £13.06 |
| 30% net: target ROAS | impossible | 9.58 | 4.49 | 7.65 |
| Owner rule: price / landed | 1.50x FAIL | 2.51x FAIL | 3.56x PASS | 2.68x FAIL |
| Margin once GST-registered | n/a | n/a | n/a | n/a |

### CA

| Metric | (a) unit + 50 heads | (a) unit + 50 heads | (b) unit + 100 heads | (c) 2 units + 100 heads |
|---|---|---|---|---|
| Price | C$75.99 | C$181.82 | C$75.99 | C$151.98 |
| Whose price | Amazon CA no-name | Amazon CA Flaus | no-name, 100 heads given | 2 x no-name |
| Landed cost, incl. modelled import charge | C$37.91 | C$37.91 | C$47.98 | C$70.99 |
| Payment fee 3% | C$2.28 | C$5.45 | C$2.28 | C$4.56 |
| VAT inside price | C$0.00 | C$0.00 | C$0.00 | C$0.00 |
| Contribution margin $ | C$35.80 | C$138.46 | C$25.73 | C$76.43 |
| Contribution margin % | 47.1% | 76.2% | 33.9% | 50.3% |
| Break-even ROAS | 2.12 | 1.31 | 2.95 | 1.99 |
| Break-even CPA | C$35.80 | C$138.46 | C$25.73 | C$76.43 |
| 20% net: target CPA (kill line) | C$20.60 | C$102.09 | C$10.54 | C$46.03 |
| 20% net: target ROAS | 3.69 | 1.78 | 7.21 | 3.30 |
| 30% net: target CPA (scale line) | C$13.00 | C$83.91 | C$2.94 | C$30.84 |
| 30% net: target ROAS | 5.84 | 2.17 | 25.87 | 4.93 |
| Owner rule: price / landed | 2.00x FAIL | 4.80x PASS | 1.58x FAIL | 2.14x FAIL |
| Margin once GST-registered | n/a | n/a | n/a | n/a |

### NZ

| Metric | (a) unit + 50 heads | (a) unit + 50 heads | (b) unit + 100 heads | (c) 2 units + 100 heads |
|---|---|---|---|---|
| Price | NZ$139.00 | NZ$108.83 | NZ$178.00 | NZ$278.00 |
| Whose price | Orthoclean kit | Oravia price converted, not a NZ price | Orthoclean + 40 heads | 2 x Orthoclean |
| Landed cost, incl. modelled import charge | NZ$47.33 | NZ$47.33 | NZ$59.90 | NZ$88.42 |
| Payment fee 3% | NZ$4.17 | NZ$3.26 | NZ$5.34 | NZ$8.34 |
| VAT inside price | NZ$0.00 | NZ$0.00 | NZ$0.00 | NZ$0.00 |
| Contribution margin $ | NZ$87.50 | NZ$58.23 | NZ$112.76 | NZ$181.24 |
| Contribution margin % | 63.0% | 53.5% | 63.3% | 65.2% |
| Break-even ROAS | 1.59 | 1.87 | 1.58 | 1.53 |
| Break-even CPA | NZ$87.50 | NZ$58.23 | NZ$112.76 | NZ$181.24 |
| 20% net: target CPA (kill line) | NZ$59.70 | NZ$36.47 | NZ$77.16 | NZ$125.64 |
| 20% net: target ROAS | 2.33 | 2.98 | 2.31 | 2.21 |
| 30% net: target CPA (scale line) | NZ$45.80 | NZ$25.58 | NZ$59.36 | NZ$97.84 |
| 30% net: target ROAS | 3.03 | 4.25 | 3.00 | 2.84 |
| Owner rule: price / landed | 2.94x FAIL | 2.30x FAIL | 2.97x FAIL | 3.14x PASS |
| Margin once GST-registered | NZ$69.37, 49.9% | NZ$44.04, 40.5% | NZ$89.54, 50.3% | NZ$144.98, 52.2% |

### US

| Metric | (a) unit + 50 heads | (a) unit + 50 heads | (b) unit + 100 heads | (c) 2 units + 100 heads |
|---|---|---|---|---|
| Price | US$59.49 | US$79.99 | US$119.00 | US$190.00 |
| Whose price | Amazon US Voraiya | Slate Origin | Flaus kit one-time | Flaus duo |
| Landed cost, incl. modelled import charge | US$28.55 | US$28.55 | US$36.13 | US$53.74 |
| Payment fee 3% | US$1.78 | US$2.40 | US$3.57 | US$5.70 |
| VAT inside price | US$0.00 | US$0.00 | US$0.00 | US$0.00 |
| Contribution margin $ | US$29.15 | US$49.04 | US$79.30 | US$130.56 |
| Contribution margin % | 49.0% | 61.3% | 66.6% | 68.7% |
| Break-even ROAS | 2.04 | 1.63 | 1.50 | 1.46 |
| Break-even CPA | US$29.15 | US$49.04 | US$79.30 | US$130.56 |
| 20% net: target CPA (kill line) | US$17.25 | US$33.04 | US$55.50 | US$92.56 |
| 20% net: target ROAS | 3.45 | 2.42 | 2.14 | 2.05 |
| 30% net: target CPA (scale line) | US$11.30 | US$25.04 | US$43.60 | US$73.56 |
| 30% net: target ROAS | 5.26 | 3.19 | 2.73 | 2.58 |
| Owner rule: price / landed | 2.08x FAIL | 2.80x FAIL | 3.29x PASS | 3.54x PASS |
| Margin once GST-registered | n/a | n/a | n/a | n/a |

NZ column 2 is Oravia's Australian price converted, not a price seen in New Zealand. Flaus's kit contains 45 heads, not 100. Canada has no low-price rival selling 100 heads, so column 3 shows giving the extra box away.

**Formulas**
- Contribution margin = price - landed cost - 3% of price - VAT inside price
- Contribution margin % = contribution margin / price
- Break-even ROAS = price / contribution margin; break-even CPA = contribution margin
- Target CPA at n% net = contribution margin - n x price; target ROAS = price / target CPA
- 30% net = scale line; 20% net = kill line. "Impossible" = margin is at or below the target

## The 3x rule

| Country | Minimum price, one unit | Nearest real price | Result |
|---|---|---|---|
| AU | A$117.36 | Novora A$109.90; Oravia A$89.95; Amazon A$58.94 | 2.81x, 2.30x, 1.51x: all fail |
| UK | £59.84 | Beam £49.99; Amazon £29.99; Tahir £89.99 with about 12 months of heads | Only Tahir's bundle passes, at 3.56x |
| CA | C$113.73 | Flaus C$181.82; no-name C$75.99 | Passes only at Flaus's price |
| NZ | NZ$141.99 | Orthoclean NZ$139 | Fails narrowly, 2.94x |
| US | US$85.66 with duty; US$76.52 without | Flaus $119 or $99; Slate Origin $79.99; Amazon $59.49 | Passes at Flaus's price; Slate Origin passes only if duty is already included |

**How cheap must shipping be?** To pass 3x at A$89.95, landed cost must be A$29.98 or less. That leaves A$2.02 for shipping. **No realistic shipping quote fixes the AU price of A$89.95.** At A$109.90, shipping must be A$8.67 or less. At A$119, it must be A$11.70 or less.

## So What -> do this
Sell one unit in AU at A$119 or more, or do not sell it there. Getting that price needs a reason beyond the device, because the same unit is listed at A$89.95. The second lever is supply: 1688 units at ¥45 (about US$6.73) show the cost could fall, but that means buying stock. Replace the four placeholder shipping cells before any decision.
