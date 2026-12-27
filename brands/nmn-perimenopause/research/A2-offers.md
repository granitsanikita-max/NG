# A2 — Competitor offers (sec/15), store walks

**Read date for every line: 27 Dec 2026.** Tags: VERBATIM = page opened and text copied; DATA = tool estimate; INFERENCE = my reading, not stated on page. Every store was walked with one headless Playwright script (product page → add to cart → cart → checkout) and **stopped at the payment step; no field was filled, nothing ordered**. Raw text + screenshots: `raw/A2/<store>/`. Shopify `/products/<handle>.js` copies: `raw/A2/<store>/js-*.json`. Refund policies: `raw/A2/_policies/`.
Prices are Christmas / New-Year sale prices (seasonal; expect different numbers in February). "Post-purchase upsell" lines are **INFERENCE from app scripts seen on the page** (and WinningHunter app lists where pulled); no order was placed so no upsell was seen.
"$/500 mg day" = one-time single-unit price ÷ days of 500 mg NMN in the unit. Our plan: US$59.99 for 30 × 500 mg = **$2.00 per 500 mg day**.

---
## PART 1 — NMN / NAD boosters

**Arctic Bio Labs — NMN 500mg (closest product to ours)** · https://get.arcticbiolabs.com/nmn-energy/ · VERBATIM
- Product: "30 easy-to-swallow capsules per bottle, 500mg pure NMN… each. 99% purity, third-party lab tested." "MADE IN THE USA". "Take 1 capsule (500mg) every morning". → same spec as ours.
- Single: $34.99 (compare-at $44.99) = **$1.17 per 500 mg day**.
- Tiers: "Buy 2 Get 1 Free Gift" $69.98 (was $84.99) = $34.99/bottle, sold as "2x NMN (1,000mg/day faster results)", pre-selected "MOST POPULAR"; "Buy 3 Get 2 Free Gifts" = "2x NMN + 1x Resveratrol" $89.97 (was $109.99) "$29.99 / bottle".
- Subscription: the sale price IS the subscription. "Subscribe & Save: $69.98 every 30 days · Stop or cancel anytime" versus "One Time Purchase - No Discount $84.99". Default button "$69.98 $84.99 - Add To Cart" → subscription pre-selected (INFERENCE from button + wording; checkout page text did not render in headless).
- Gifts: "FREE Energy Transformation Guide ($29.99 Value)" PDF with 2 bottles on subscription; "$20 Arctic Bio Labs Gift Card" with the stack; shipping shown as "$4.95 FREE".
- Guarantee: "60-Day Money-Back Guarantee… email support@… for a 100% refund. No hoops, no hassle." Policy: 60 days from delivery, opened bottles covered, unopened extras may need returning, gift card deactivated (https://shop.arcticbiolabs.com/policies/refund-policy).
- Shipping: "Free US shipping on every order… arrives in 2 to 4 business days" from US fulfilment centre.
- Urgency / proof: "CHRISTMAS SALE: UP TO 33% OFF + 2 FREE GIFTS", "87% Sold Out", "4.9/5 · 412 Verified Reviews", "89% reported steadier afternoon energy".
- Buyer named: "Real Energy Shifts After 50", "Most adults 50+"; reviewers aged 54–67, men and women. FAQ: "My doctor said my bloodwork is normal. Why am I still exhausted?" **Word count on page: perimenopause 0, menopause 0, women 0, hormone 0.**
- Cart: reached checkout at shop.arcticbiolabs.com (Shopify, Zipify sniffed); checkout text did not render → **checkout not read - blank in headless**. Bumps/upsells: NOT PROVEN.
- Weak / missing: no woman, no life stage; reviews have first-name-plus-age only; no COA shown; cheapest price needs a subscription; WinningHunter has no record of the store (not found) and Trustpilot page is a 404 → size NOT PROVEN, looks new/small (INFERENCE).

**Rovina — Anti-Aging Bundle (NMN + Astaxanthin)** · https://tryrovina.com/products/anti-aging-bundle-nmn-astaxanthin · VERBATIM
- Product: "NMN 1000mg" = 2 capsules a day + Astaxanthin 12 mg = 4 softgels a day (6 pills a day). 1 set = 30 days.
- Single: $79.99 one-time (.js); page shows "1 Bundle Set — Save 50% — $79.98" (label and price do not match). NMN alone cannot be priced; whole set = $1.33 per 500 mg NMN day including the astaxanthin.
- Tiers: 2 sets $129.98 (was $159.98) "Most Popular" + free shipping, **pre-selected**; 3 sets $179.98 (was $239.97).
- Subscription: "Save 25% With Automatic Refills — Refills every 4 weeks, Cancel anytime!" (opt-in tick box; .js subscription −50% = $40.00).
- Gifts: "FREE GIFTS" in banner; ebook listed in store at $39.99 (.js).
- Bumps: "Checkout+" shipping protection $4.99 (.js). Add-to-cart skips the cart and lands on checkout with 2 sets $129.98.
- Post-purchase: ReConvert, Rebuy, UpCart, Kaching, Intelligems scripts on page → post-purchase upsell likely (INFERENCE; WinningHunter app list shows no dedicated post-purchase app — DATA).
- Guarantee: page "90-DAY GUARANTEE… just send it back"; checkout "backed by our 90-Day Money Back Guarantee… free returns". Policy text: "90-day return policy… item must be in the same condition that you received it, unworn or unused, with tags, and in its original packaging" (https://tryrovina.com/policies/refund-policy) → page promise and policy contradict.
- Shipping: "Ships by Dec. 29 / Fast Express Shipping"; policy: 1–2 days processing + 3–5 days transit.
- Urgency: "CHRISTMAS SALE UP TO 67% OFF + FREE GIFTS / SALE CLOSES IN [timer]", "Selling Fast — Don't Miss Out!", pop-up "TRY YOUR LUCK Match 3 cards".
- Proof: "Rated 4.4 Excellent | Over 100,000 Sold"; reviews on the page are astaxanthin/skin reviews.
- Weak: see A2-audit.md. Perimenopause 0, menopause 0 on page.

**Happy Aging — Women's Advanced Protocol (NAD+ Women Longevity Formula)** · https://happyaging.com/products/nad-women-longevity-formula · VERBATIM
- Product: 6 proprietary blends, 3 capsules a day. "NAD+ Super Booster Longevity Blend™ 600 MG / SERVING: Nicotinamide Riboside, Trans-Resveratrol, Liposomal NAD+ and NMNH" → **contains no NMN**; amount of each ingredient not disclosed.
- Single: "1-Month $79/month" (was $120); "Or try once for $99.00".
- Tier: 3-month "BUY 2 GET 1 FREE / 56% OFF" $158 (was $360) = $52.67/month, "Delivered every 12 weeks" — **pre-selected and it is a 12-week subscription** (cart.json confirms selling plan).
- Gifts: "Free Gifts Included ($64 VALUE)": Golden Glass Jar $25 + Molecular Hydrogen $39. Cart: "Limited-Time Gift Free with orders over $160".
- Bumps: cart cross-sell Liposomal Quercetin $25 (was $42); checkout "Limited time Offer 35% OFF $45.50 $70.00", "Upgrade to subscription and save 40 %", "Get 15% Off Your Next Order!".
- Post-purchase: AfterSell + Rebuy installed (WinningHunter DATA + script sniff) → post-purchase upsell (INFERENCE).
- Guarantee: "30-day money-back guarantee." Policy: "30-Day Money-Back Guarantee (First Order Only)… You're responsible for the cost of return shipping… Returns are accepted only on your first order of each product." (https://happyaging.com/policies/refund-policy).
- Shipping: "Free US shipping"; cart "FREE SHIPPING ON ORDERS $100+ OR WITH SUBSCRIPTION"; 2–4 business days.
- Buyer named: "Designed specifically for women over 40", "Energy, clarity and hormone balance", "No more 2pm crashes", "88% Reported less fatigue". **Perimenopause 0 hits; "postmenopausal" 2.**
- Weak: see A2-audit.md.

**Cata-Kor — NMN Complex "1000MG"** · https://catakor.com/products/nmn · VERBATIM
- Single: "One Time Purchase $55.95 + $6.99 Shipping". NMN mg per capsule not stated in captured page text (label "1000MG") → $/500 mg day NOT PROVEN.
- Subscription (pre-selected, URL carries selling_plan): "MOST POPULAR 30 Days Supply $49.95 /mo $1.67 per serving"; "BEST VALUE 90 Days Supply SAVE 32% $42.95 /mo (was $51.95) $1.43 per serving"; "Cancel or pause anytime". Button "START MY 90-DAY PROGRAM".
- Gifts: "Free Welcome Kit (USD$79 in value)": "FREE $9" / "Free Delivery" / "FREE $30 Biological Age Test" / "FREE $25 NAD+ Core".
- Other products (.js): NMN 4-in-1 $49.99 / 2 for $82.99 / 3 for $119.99; ShipInsure $1.95.
- Guarantee: "60-Day Money Back Guarantee", "Less than 1% of customers claim". Policy: "only the price paid for the unit(s) will be refunded; shipping costs and additional units will not be refunded"; "customers start seeing results after 35–40 days" (https://catakor.com/policies/refund-policy).
- Shipping: "3-6 Day US Delivery"; banner "UP TO 32% OFF YOUR FIRST ORDER + FREE SHIPPING"; pop-up "GET 10% OFF".
- Cart: add-to-cart button not clickable by script; add.js fallback put 3 jars $151.58 in cart; checkout reached. Post-purchase: AfterSell installed (WinningHunter DATA) → upsell INFERENCE.
- Weak: generic "cellular energy" copy, no buyer named (perimenopause 0), subscription by default, refund covers one unit.

**Velrova — NMN Pure Powder** · https://velrova.co/products/nmn-pure-powder · VERBATIM
- Powder, "½ to 1 full scoop (≈ 250–500 mg)". Jar weight not stated in captured text → $/500 mg day NOT PROVEN.
- Single $34.99 (was $49.99). Tiers: "Buy 1 Get 2nd for 50% OFF" $52.42 (was $99.98) = $26.21/jar + free shipping, pre-selected; 3 jars $69.93 = $23.31/jar (was $149.97). No subscription.
- Guarantee: "60 DAYS MONEY BACK GUARANTEE"; policy is the Shopify template (unused, with tags, original packaging) (https://velrova.co/policies/refund-policy).
- Shipping: "Worldwide Shipping that usually takes 7-12 business days" + 1–3 days processing → not US stock (INFERENCE).
- Urgency: "Selling fast before Christmas… Christmas prices already applied". Copy: "After 40, you have half as much of it". Perimenopause 0.
- Weak: slow shipping, powder, policy contradicts guarantee, no reviews count captured.

**AgeMate — Daily Longevity Blend** · https://agemate.com/products/daily-longevity-blend · VERBATIM — Australian store, AUD prices, "Ships from Sydney via AusPost"; not a US offer.
- Subscription pre-selected: "Single Subscription Save 20% $79 $2.63/serve 30 servings… Free Welcome Kit"; Double $149; "Buy Once for $99". "Our 30 Day Guarantee". "Free shipping Aus-wide over $100". Powder blend; NMN mg not captured. Perimenopause 0.

**The Purest Co — Daily Longevity Blend** · https://thepurest.co/products/daily-longevity-blend · VERBATIM — Singapore store, SGD; not a US offer.
- 400 mg NMN + creatine/taurine/mushroom drink, 30-day supply. S$74.90 one-time, S$64.62 subscribe ("13% OFF"); 3 = S$201.50. "90-Day Money-Back Guarantee". Countdown "Sale ends in: 3d 11h 38m"; code WELCOME10.

**Rho Nutrition — Liposomal NAD+ (liquid; NAD+, not NMN)** · https://rhonutrition.com/products/liposomal-nad · VERBATIM
- Single $55.95. Default = Subscribe & Save "3-month supply delivered every 70 days": cart got "Liposomal NAD+ (3 Pack)" $126.65 (regular $167.85) "BILLED EVERY 70 DAYS" → **3-pack subscription pre-selected**.
- Codes: "HOLIDAY SALE—20% OFF SITEWIDE Use Code: HOLIDAY20"; pop-up "ENJOY 30% OFF YOUR FIRST ORDER".
- Guarantee: "60-DAY GUARANTEE"; policy "covers one product (one bottle) per customer, total", refund less discounts, taxes, shipping.
- Shipping: "Free shipping every time", "3-6 DAY US DELIVERY". Cart drawer "Customers Paired With" bundles $160.96–$175.32, spoon $15.99, bottle $19.99. AfterSell sniffed → post-purchase upsell INFERENCE.
- Proof "4.8 (9891 reviews)". Perimenopause 0.

**Simply Nootropics — NMN capsules** · https://simplynootropics.com/products/nmn-capsules · VERBATIM — New Zealand brand ("Made in NZ"), ships to US.
- "30 Delayed Release Capsules (500mg per serve)"; "1 tin will last 15-30 days, depending on whether you take 2 capsules (500mg) or 4 capsules (1000mg)" → 250 mg per capsule, 15 days at 500 mg.
- $44.00 one-time = **$2.93 per 500 mg day**; $35.20 Subscribe & Save monthly (button shows "$44.00 $35.20").
- "60 DAY MONEY BACK GUARANTEE" (policy: must finish bottle, photo required, shipping not refunded). Free shipping; $10-off email pop-up.
- Capsule cart not walked - script fell back to another variant (powder $89); checkout reached for that variant only.

**Vitasave — Pure NMN 500 mg** · https://vitasave.ca/products/vitasave-pure-nmn-500-mg · VERBATIM — Canadian store, CAD.
- 30 servings × 500 mg. CA$39.99 → CA$31.99 ("Boxing Day Sale: 20% off", "≈ $1.33 per serving"). "Final sale, no returns or exchanges", "Best before March 2027". Free shipping CA$99+. "Spend $149 and get a FREE Pure NMN 200 mg ($42.99 value)". 3.90 · 61 reviews.
- Cart reached; **checkout not walked - "Page Not Found" in headless**.

**For Youth — The Base NMN** · https://foryouth.co/products/the-base-nmn · VERBATIM — "Made in France".
- "250 mg Uthever® NMN" per capsule. One-time $34.00 (list $40.00), subscription pre-selected "Add subscription to cart - $30.60 USD", then "$36.00 every month". "$1.02 per day" at 250 mg → **$2.27 per 500 mg day** one-time (30 capsules assumed from "$1.02 per day" × 30 = $30.60 — INFERENCE).
- Packs up to 12 ("$0.80 per day", "at 40% off"); "Year-End Sale: Up to 40% off"; pop-up "Do you want to shop 40% OFF our Year-End Sale?".
- "90-day money-back guarantee. Fewer than 1% of customers ask for their money back. T&Cs apply." Policy: first opened bottle after ≥30 days' use; customer pays return shipping.
- Cart: "Upgrade To 3-Pack", "Commit to a 3 Month Subscription"; free-shipping bar ("$ 75 Away"). "(1654 Reviews)", "200,000+ products sold since 2021".

**AlphaCell Labs — NMN 500mg** · https://alphacell-labs.com/en-us (product URL redirected to home; cart line "NMN 500mg – 60 Veg Caps - 2 Month Supply") · VERBATIM
- 60 caps × 500 mg: $62.80 → $43.96 with "30% OFF NEW YEAR SALE" (auto-applied, "Ends January 6") = **$1.05 (list) / $0.73 (sale) per 500 mg day**. 32 caps × 500 mg: $38.80 → $27.16 = $1.21 / $0.85.
- "Free U.S. delivery when you spend $65 or more", "Free shipping with subscriptions". Checkout bump "Shipping Protection" US$4.99; "Subscribe & Save and Never run out".
- "60-Day Money Back Guarantee"; policy: "If you have purchased 3, only 1 bottle can be opened, and the remaining 2 must be mailed back at your expense."
- Pop-up: "You've Got 30% Off Everything… What's your top wellness priority right now? Energy / Focus / Calm & Sleep / Healthy Aging". "Based on 1,276 verified reviews on Trustpilot". Perimenopause 0.

**Wellness Nest — AgeAura NMN + TMG (skin angle)** · https://us.wellnessnest.co/pages/ageaura-renewal-protocol-k · VERBATIM
- 60 capsules/bottle, 2 a day; NMN mg per serving not in captured text. Headline "Firmer-Looking Skin in 6 Weeks — Just 2 Capsules Each Morning".
- Tiers: 1 bottle $39.99 (was $59.99) + 1 free gift; 2 bottles $21.66/bottle "You save $114.98" + 2 gifts; 3 bottles $16.00/bottle + 3 gifts + $30 store credit. Button "ADD TO CART | $64.99 $179.97".
- Subscription pre-selected: "Auto Refill · Save up to 73%", "2 bottles… Refills every 28 days"; checkout "2 Bottles · Subscribe & Save $64.99", "Switch to one-time purchase · $86.99 · No renewals".
- Gifts: "Skin Protocol Ebook $29.99 (was $49.99)", RestRestore magnesium, HeartHero CoQ10, "$30.00 Store Credit".
- Checkout bumps: "Upgrade to 3 Bottles $79.99 instead of $239.97"; shipping Economy "FREE on subscriptions and orders $55+ (save $6.97)", Standard $9.97, Express $14.97; "Shipping protection / Insured shipping $4.97".
- Guarantee: "90-day money-back guarantee. Not happy? Full refund. Empty bottles are fine."; checkout "on your first order… You do not need to send the bottles back"; "Less than 3% of customers use".
- Urgency/proof: "HOLIDAY SALE · FREE GIFTS + UP TO 73% OFF · Ends in:", "93% sold", "Over 1 Million Happy Customers", "45K+ REVIEWS". Perimenopause 0, menopause 0.

**Youth Labs — ZOOONE Liquid NAD+ (NAD+, not NMN)** · https://youthlabsco.com/products/fb-sn-en-ev60 · VERBATIM
- "1000mg Liquid NAD+ / Serving"; "40 and over: 3 Servings / Day". Subscription pre-selected ("Subscribe, Save 60%", refills every four weeks).
- Tiers $25 (was $70) / $35 (was $140) / "Buy 3, Get 3 FREE! Ends Midnight" $45 (was $210) "+ EXTRA 30% OFF + FREE PACKAGE PROTECTION". ATC → checkout: $45.00 "BONUS DISCOUNT (−$134.85)", "Zooone™ Subscription".
- "90-Day Money-Back Guarantee" and "Try it for 30 days with zero risk"; policy = 30-day unused template. 5–7 business days. "Trusted by 70,000+ Happy Users in the USA", "960 reviews (4.85/5)", "SOLD OUT 5X", "Dr. Alyssa Chan, 47 – Functional Medicine Physician".

**Wonderfeel — Youngr NMN** · https://getwonderfeel.com/product/wonderfeel-youngr-nmn/ · VERBATIM (WooCommerce)
- 900 mg NMN per serving (2 caps), 60 caps = 30 days. $88 one-time = **$1.63 per 500 mg day**; $73 Subscribe & save pre-selected ("Subscribe now", "Auto bills and ships every 30 days").
- "Free Shipping over $70 within US"; checkout showed $73.00 + $5.29 shipping = $78.29. 444 reviews. Guarantee not stated on page (NOT PROVEN).

**Elysium — Basis (NR + pterostilbene, not NMN)** · https://www.elysiumhealth.com/products/basis · VERBATIM
- $65 one-time; $50 monthly subscription; annual $40/pouch = $480 pre-selected (cart got $480 Annual Subscription). "all orders are considered final sale". "1,323 Reviews".

**Tru Niagen — 300 mg (NR, not NMN)** · https://www.truniagen.com/products/tru-niagen-300mg · VERBATIM (Firecrawl page read)
- 30 caps $49.00 ($1.63/serving); 90 caps $127.00; 180 caps $244.00. "Subscribe & Save 20%": $39.20 / $101.60 / $195.20. "Free U.S. shipping on every order, always." "Cancel Subscription Anytime".
- **Cart not walked - Cloudflare bot check ("Just a moment…") on second visit; not bypassed.**

**Renue by Science — Liposomal NMN capsules** · https://renuebyscience.com/products/lipo-nmn-powdered-liposomal-nmn · VERBATIM
- "500mg is a full daily serving, split across two capsules"; 90 caps = 45 days. $64.95 one-time (default) = **$1.44 per 500 mg day**; $58.46 subscribe (10%).
- "FREE shipping on every US order over $45"; "Guaranteed lowest price!"; "Frequently Bought Together"; button read "Back Order". 204 reviews 4.4. Refund/replacement within 60 days. Rebuy sniffed.

**ProHealth — Essentials NMN 500 (exact spec match)** · https://www.prohealth.com/products/prohealth-essentials-nmn-500-500-mg-30-capsules-ph771 · VERBATIM
- 500 mg × 30 capsules. **$24.95 one-time (default) = $0.83 per 500 mg day**; $22.46 Subscribe & Save; 2-pack $47.41, 3-pack $67.37 (.js).
- "Free U.S. Shipping on Orders $30+"; "100 Day Money Back Guarantee" ("Return the unused portion within 100 days"); pop-up "Unlock 20% Off† Your First Order!"; third-party COAs published; "Serving Customers Since 1988"; (4.5 stars)(16 reviews). Checkout "Upgrade to subscription and save up to 10%". Rebuy + Recharge sniffed.

**Toniiq — NMN 1200** · https://www.toniiq.com/pages/nmn-1200 · VERBATIM
- 1,200 mg NMN per serving (2 caps), 30-day supply. $29.97 one-time = **$0.42 per 500 mg day**; $25.47/$24.97 Subscribe & Save. "Free Shipping on Orders Above $49". "60-day money-back guarantee" (policy: one bottle, first order). "Tested by Light Labs". Pop-up "Try Your Luck Match 3 cards".
- **Cart not walked - "Try Risk-Free Now" is an anchor link; no add-to-cart form found by script.**

**Micro Ingredients — NMN Complex 1,000 mg/serving** · https://www.microingredients.com/products/micro-ingredients-nmn-1000mg-per-serving-120-veggie-capsules · VERBATIM
- "500mg of β-nicotinamide mononucleotide (NMN)" per 2-cap serving + blend. 120 caps (60 days) $39.95 = **$0.67 per 500 mg day**; 60 caps $24.95.
- Subscription pre-selected (cart: "1 month subscription with 20% discount" $31.96, "$31.96 every month"). "Free Shipping Over $59". Cart bump "Shipping Protection" $0.98 ("Checkout without shipping protection"). "30 Days Free Return" (policy: unused only, customer pays). 5–7 business days.

**Double Wood — NMN 250 mg** · https://doublewoodsupplements.com/products/nicotinamide-mononucleotide · VERBATIM
- "Each capsule delivers 250mg of NMN". List $48.95; subscription pre-selected $39.16 "every 30 days" (button "Subscribe"). Bottle count not in captured text → $/500 mg day NOT PROVEN. "Double Pack Save 24%", "Triple Pack Save 28%".
- "New Year 2027 Sale! 25% off one-time purchases. Up to 30% off new subscriptions. Code: NY2027"; pop-up "You've Got 25% Off — What's your primary health concern?". "30 Day Money Back Guarantee" (policy: one bottle, customer pays return). Made in USA cGMP. 151 reviews.

**Youth & Earth (US store) — NMN Capsules (added from lane A1's notes: its US ad copy reads "This is what women are taking every morning: a daily NMN cap…")** · https://us.youthandearth.com/products/nmn-capsules · VERBATIM — UK brand, US storefront, USD.
- "Both sizes are 60 capsules, a 30-day supply." "250mg" size = "500mg of NMN a day (2 capsules)" **$39.59 = $1.32 per 500 mg day**; "500mg" size = "1,000mg of NMN a day (2 capsules)" $47.36 = $0.79 per 500 mg day. Bundle with TransResveratrol+ $77.42 / $85.19 (products.json).
- Subscription: "$1.06 a day with subscription · 30-day supply" (20% off), "Subscribe and earn up to $75 in credits"; a selling-plan value is pre-set on the form (subscription appears pre-selected — INFERENCE; script could not click add-to-cart, add.js fallback added the one-time item). Cart: "Switch to Subscribe & Save 20% · save $7.92 per delivery".
- Bumps: cart "PAIR IT WITH YOUR NMN" TransResveratrol+ $37.83; checkout add-on Vitamin D3 + K2 $19.19 (was $23.99).
- Guarantee "60 DAYS MONEY BACK GUARANTEE". Shipping "FREE US SHIPPING ON ORDERS OVER $100" (cart: "Spend $60.41 more"). Pop-up "Sign up now to receive 15% OFF on your first order*".
- Proof: "300,000+ ORDERS SHIPPED", "Tested by Light Labs in NOV 2026 · 12 substances tested".
- Women / menopause: page FAQ "Can NMN reverse menopause? Research indicates that NMN may be effective in slowing down and possibly even reversing menopause…" — a disease-style claim. Perimenopause 0, women 0 on the product page; the "women" wording is in the ad, not the page (ad seen by lane A1, not by me).
- Weak: product page is general "Cellular Energy"; free shipping only at $100; two pills a day; claim above is a compliance risk for them.

**CedarLabs — Pure NMN Powder 1000MG (added from lane A1's notes)** · https://cedarlabs.store/products/pure-nmn-powder-1000mg · VERBATIM
- Powder, "1,000 mg of pure NMN per serving"; jar size not captured → $/500 mg day NOT PROVEN.
- "One-time purchase $39.00"; "Subscribe & Save 30% $26.00" pre-selected (cart: "One or more of the items in your cart is a… subscription"; checkout "First payment $26.00"). Tiers: "Buy 2 Get 1 Free $17.33 per jar $52.00 (was $117.00)"; "Buy 3 Get 2 Free $15.60 per jar $78.00 (was $195.00)".
- "60-Day Money-Back Guarantee"; "Orders ship within 1 business day"; "93% Sold"; countdown "Holiday Sale BUY 3 · GET 2 FREE 20 HRS : 18 MIN"; "Clinician Reviews"; headline quote "…no way she's 52." "Meet the viral anti-aging supplement your favorite celebs have been gatekeeping".
- General store (also sells a heated lunch box — lane A1 DATA). Perimenopause 0, menopause 0. Rebuy, UpCart, Kaching sniffed → upsell INFERENCE.

---
## PART 2 — Products sold for perimenopause / menopause tiredness (not NMN)

**Ferritin Fish — iron cooking fish (names our buyer)** · https://www.ferritinfish.com/products/ferritin-fish-starter-kit and advertorial https://www.ferritinfish.com/pages/perifati5rsns · VERBATIM
- Advertorial title: "5 Reasons Ferritin Fish Is a Game-Changer for Perimenopausal Energy"; H1 "…for Perimenopausal Women Running on Empty". "tiredness that sleep doesn't touch has a second suspect. It isn't only your hormones. Very often, it's your iron." "You don't need another pill or another routine." "Pills Hit Your Stomach All at Once (That's Why You Quit)". "if you were told your bloods were “normal”…".
- Offer: pre-selected "Most popular The Iron Morning — Fish pair + 1L jug $70 (was $120) Buy once. No subscription FREE Shipping"; Iron Cook $80 (was $170); Iron Kitchen Complete $110 (was $250); "Just the fish pair, $30.00".
- Bump: cart "Shipping Protection" $4.95 (.js) + "Complete your ritual". Checkout reached at $70.00.
- Guarantee: "60-Day Money-Back Guarantee… full refund or a free replacement. No need to send…". Shipping: free; "Ships in 1–2 business days · arrives 3–5 business days later".
- Urgency: "HOLIDAY SALE – SAVE $50", "December Batch 86% Sold".
- Weak: one-off product (no refill revenue), needs daily boiling, iron claim invites "get your ferritin tested" objection. Size NOT PROVEN (SimilarWeb page empty, Trustpilot 404).

**Black Girl Vitamins — Peri Meno-Chill** · https://blackgirlvitamins.co/products/peri-meno-chill · VERBATIM
- $35.70 one-time (was $40); subscription pre-selected "RECOMMENDED… SUBSCRIBE SAVE 15% $30.35 1 MONTH AUTO-DELIVERY"; multi-month "Save $9.66 / $26.46 / $40.21". "FREE SHIPPING ON ORDERS OVER $55". "MADE IN USA". (160 REVIEWS).
- Angle: "Irregular cycles. Hot flashes before you expected them. Mood shifts…" → hot flash + mood, not energy. Perimenopause 7 hits.
- Checkout cross-sells: Elderberry 28% OFF, Dream Girl Sleep 25% OFF, Creatine 17% OFF ($18–$35). AfterSell + Rebuy + Recharge (WinningHunter DATA) → post-purchase upsell INFERENCE.
- Guarantee: none on page; policy = 30-day unused template containing literal "[INSERT RETURN ADDRESS]" (https://blackgirlvitamins.co/policies/refund-policy).

**Happy Mammoth — Hormone Harmony (US store)** · https://store.happymammoth.com/products/hormone-harmony-new-capsules · VERBATIM
- 72 capsules/jar, 2 a day. $69.99 one-time (default); Subscribe & Save 15% $59.49; 2 jars $119.99 (was $139.99); 4 jars $209.99 (was $279.99) = $52.49 each.
- "FREE SHIPPING on orders over $99" (cart: "Spend $29.01 more…"); "4-7 Day US Delivery". "60 day money back guarantee" — policy accepts only UNOPENED returns within 60 days. "Rated 4.8… 54,062 Reviews"; "over 3.4 million happy customers". "Designed for women and men of ALL ages". Perimenopause 0 on page.
- Upsell page exists: `new-hormone-harmony-upsell-otp` 3 jars $140 (was $209.99) (.js) → post-purchase upsell (INFERENCE from product handle).

**O Positiv — MENO** · https://opositiv.com/products/meno-menopause-vitamin-capsule · VERBATIM
- 2 capsules/day, 30 servings. $41.99 one-time (default), $34.99 subscribe; 3-bottle subscription $90 (.js). "Free Shipping Always ($4.99 value)"; "FREE MYSTERY GIFT ($31.99 Value)… orders above $45".
- Countdown bar "ONLY 39:52 to get 20% OFF! Use Code NEW20"; pop-up "SPIN TO WIN". "30-Day Money-Back Guarantee", "Less than 4% return this product." Cart: "Add a Bottle, Save $10". 2424 reviews. Hot-flash product (black cohosh). Perimenopause 3 hits.
- **Checkout not walked - /checkout redirected to home in headless.**

**Bonafide — Thermella (hot flashes)** · https://hellobonafide.com/products/thermella · VERBATIM
- Default "3-month plan $40/mo… $120 paid quarterly" (was $180); $45/mo monthly; $60 one-time. "FREE SHIPPING ON ALL SUBSCRIPTIONS"; free travel pack. Checkout has a consent box "I understand that I'm agreeing to a subscription". "TRUSTED BY 42,000+ WOMEN".

**Estroven — Stress Relief & Energy Boost** · https://estroven.com/products/menopause-stress-relief-energy-boost · VERBATIM
- 28 caplets $18.99 one-time; $17.09 Subscribe & Save 10% pre-selected. "Free shipping on orders over $30". Pop-up "20% OFF Your First Order". Refund within 30 days less shipping. Menopause 29 hits, perimenopause 0.
- **Cart not walked - add-to-cart button not matched by script.**

**WelleCo — The Perimenopause Pack** · https://www.welleco.com/products/the-perimenopause-pack · VERBATIM
- Super Elixir greens + Goddess Elixir. Subscription pre-selected $101.15/month; one-time $119.00 (regular $158.00). "30-day Money Back Guarantee". 31 reviews 4.8. Perimenopause 7 hits. **Cart not walked - add-to-cart button not matched.**

**Glov Beauty — NAD+ Advanced capsules (300 mg NAD+ + antioxidants)** · https://glovbeauty.com/products/nad-advanced-anti-aging-support-capsules · VERBATIM
- Buy 1 $44 (was $59); "Buy 2 Get 1 Free" $88 (was $177) "$29 Per Pack"; "Buy 3 Get 2 Free" $132 (was $295) "$26 Per Pack". "Subscribe & Save 25% / Deliver every month" — selling plan pre-set; checkout: "You'll be enrolled in a recurring…".
- "FREE 2-DAY DELIVERY". "60-Day Money-Back Guarantee… We'll refund every penny" — policy: "Return shipping is paid by the customer", RMA needed. "(800 units) SOLD OUT"; "Based on 9,042 Reviews"; "500,000+ Happy Women". Pop-up scratch card "MYSTERY DISCOUNT".
- Names the life stage once: "Hormone Harmony Support — developed with the specific needs of women 40+ in mind. Supports hormonal balance through perimenopause and beyond, promoting steady energy, improved mood, and clearer skin — without stimulants or synthetic hormones." → a NAD+ capsule (not NMN) already carries a perimenopause + steady-energy line, as one bullet on a skin-first page.
- Testimonial: "After menopause, I felt dull and tired no matter what I did." Candy Rack + Kaching (WinningHunter DATA) → upsell INFERENCE.

**Elix — Menopause Trio (herbal tinctures)** · https://www.elixhealing.com/products/menopause-trio · VERBATIM
- $97 one-time; $87.30 Subscribe & Save pre-selected ("3 bottles delivered every 28 days"). "NEW YEAR: 27% OFF + $80 FREE GIFTS WITH NEWYEAR27"; "Free 1:1 with a Doctor of Chinese Medicine ($40 value)". Free shipping $50+. Cart "CHECKOUT+ • $91.77" (protection $4.47 pre-added). "90 day promise". 291 reviews.

**Amberen** · https://amberen.com · site returns 403 to browser and curl; Firecrawl reads a WordPress brochure site (owner shown as Alliance Pharmaceuticals; headline "Try it, love it or your money back"; outbound-link disclaimer). **Cart not walked - bot block (403) and no own-site cart found.** Own-site price NOT PROVEN.

**Perry (heyperry.com)** — community / provider directory, no supplement for sale found. No offer.

**Wile** — wilewomen.com did not resolve (DNS fail in curl and Firecrawl). Search results show Wile Perimenopause Support sold on Amazon (ASIN B09P2CJ85M), Whole Foods and martie.com (SNIPPET, not opened). **Cart not walked - own store unreachable.** Price NOT PROVEN.

---
## Summary table
| Competitor | Price (one-time, single unit) | Best offer | Gap |
|---|---|---|---|
| Arctic Bio Labs NMN 500 mg ×30 | $34.99 (was $44.99) | 2 for $69.98 on subscription + free PDF, 60-day refund, free 2–4 day US shipping | No woman, no perimenopause; sells to "adults 50+"; store size unproven |
| ProHealth Essentials NMN 500 ×30 | $24.95 | 100-day guarantee, COAs, free ship $30+ | Commodity page, no buyer, no story |
| AlphaCell NMN 500 mg ×60 | $62.80 → $43.96 | 30% auto discount, 60-day guarantee | Refund covers 1 opened bottle; generic |
| Rovina NMN + Astaxanthin | $79.99 set | 2 sets $129.98 + free shipping, "90-day" guarantee | 6 pills a day; skin reviews; refund policy contradicts page; subscription complaints |
| Happy Aging Women's Advanced Protocol | $99 once / $79 monthly | 3 months $158 + $64 gifts | No NMN; proprietary blends; 12-week subscription default; refund first order only, customer pays return |
| Cata-Kor NMN Complex | $55.95 + $6.99 ship | $42.95/mo 90-day + "$79" welcome kit | Subscription default; refund one unit; no buyer named |
| Velrova NMN powder | $34.99 | 3 jars $69.93 | 7–12 day shipping; powder |
| Wellness Nest AgeAura | $39.99 | 3 bottles at $16 + 3 gifts + $30 credit, 90-day empty-bottle refund | Skin angle; subscription default; stacked bumps |
| Wonderfeel Youngr | $88 | $73 subscription | High price; guarantee not shown |
| Renue liposomal NMN | $64.95 (45 days) | 10% subscription | Science-nerd page; back order |
| Toniiq NMN 1200 | $29.97 | $24.97 subscription | Commodity; no buyer |
| Micro Ingredients NMN complex | $39.95 (60 days) | 20% subscription | Trustpilot 1.6; unused-only returns |
| Simply Nootropics NMN caps | $44 (15 days at 500 mg) | $35.20 subscription | NZ shipping; small tin |
| For Youth The Base | $34 (250 mg) | $30.60 subscription, 12-pack 40% off | 250 mg; France |
| Double Wood NMN | $48.95 | $39.16 subscription, code NY2027 | 250 mg; 30-day one-bottle refund |
| Youth & Earth NMN caps (US store) | $39.59 (500 mg/day × 30) | $31.67 subscription; 60-day guarantee; Light Labs test | General "cellular energy" page; free ship only at $100; "reverse menopause" FAQ claim |
| CedarLabs NMN powder | $39 ($26 subscription default) | "Buy 3 Get 2 Free" $78 | Powder; general store; celebrity-style hype |
| Rho Liposomal NAD+ | $55.95 | 3-pack $126.65 every 70 days | Not NMN; 3-pack subscription default |
| Youth Labs liquid NAD+ | $25 (was $70) | "Buy 3 Get 3" $45 | Not NMN; subscription default; guarantee text inconsistent |
| Elysium Basis / Tru Niagen | $65 / $49 | $40–$39.20 subscription | NR not NMN; Elysium final sale |
| AgeMate / The Purest / Vitasave | A$99 / S$74.90 / CA$31.99 | — | Not US stores |
| Ferritin Fish | $70 kit ($30 fish only) | One-time, free shipping, 60-day keep-it refund | Iron not NMN; no repeat purchase; **already names perimenopausal exhaustion** |
| Black Girl Vitamins Peri Meno-Chill | $35.70 | $30.35 subscription | Hot flash/mood angle; no guarantee on page |
| Happy Mammoth Hormone Harmony | $69.99 | 4 jars $209.99 | Unopened-only returns; "women and men of ALL ages" |
| O Positiv MENO | $41.99 | $34.99 sub + mystery gift + code NEW20 | Hot flashes; 30-day guarantee |
| Bonafide Thermella | $60 | $40/mo quarterly | Hot flashes only |
| Estroven Stress & Energy | $18.99 | $17.09 subscription | Drugstore product; menopause not perimenopause |
| WelleCo Perimenopause Pack | $119 | $101.15 subscription | Greens powder, premium price |
| Glov NAD+ Advanced | $44 | "Buy 3 Get 2" $132 | NAD+ not NMN; skin-first page with one "perimenopause… steady energy" bullet; customer pays returns |
| Elix Menopause Trio | $97 | $87.30 + "$80 gifts" + free 1:1 | Tinctures; price |

**Table stakes:** a money-back guarantee of 60 days or more (30 days is the low end), free US shipping at or below ~$50–$70 of spend, a crossed-out compare-at price with a seasonal sale banner, a 2- and 3-unit ladder, Subscribe & Save, a star rating with a review count, "third-party tested" and "Made in USA / GMP".
**Best-in-class:** Wellness Nest ("90-day… Empty bottles are fine", 3 gifts + $30 credit, per-bottle price falling to $16); Arctic Bio Labs (same 500 mg × 30 spec at $34.99, free 2–4 day US shipping, 60-day email refund); Ferritin Fish ("Buy once. No subscription", keep-it refund, page written to the perimenopausal buyer); ProHealth (100-day guarantee + published COAs at $24.95).
**Nobody offers:** a plain NMN capsule whose page says "perimenopause" (0 hits on all 24 NMN/NAD pages in Part 1; the only NAD-type page with the word is Glov's NAD+ Advanced, once, in a skin-first page); a one-time purchase as the default on a women's energy supplement (18 of the pages walked pre-select a subscription; 20 counting Arctic and Youth & Earth, where it is inferred); a guarantee that covers every opened bottle of a 3-pack with no return postage (most limit to one bottle, unopened, or customer-paid returns); a perimenopause-specific bonus (symptom/energy tracker, doctor-visit question sheet) instead of a generic ebook; NMN reviews from named women aged 38–50.

---
## Tool log (lane A2)
- ✅ firecrawl scrape of `[domain]/products/[handle].js` — 28 stores, via one Firecrawl batch job (plus curl copies in `raw/A2/_pj/`).
- ✅ playwright-skill — one script `raw/A2/_scripts/walk.js`, headless; the skill's own `run.js` was absent so it ran on the installed Playwright 1.63. 35 store walks; all stopped at checkout, no field filled. ➖ browser-use not used (fallback not needed; bot-blocked stores were left alone as the limits require).
- ✅ WinningHunter get_store_details — 7 stores (2 "not found", not charged); ✅ search_tiktok_products ×1. 10 charged calls.
- ✅ Firecrawl: Amazon search ×2 + 8 /dp/, Walmart, AliExpress, Alibaba, SimilarWeb (20 read, 9 failed, 1 empty), Trustpilot (15 read, 3 = 404). 🔁 iHerb: Firecrawl returned an empty page → read with curl. ≈95 Firecrawl credits.
- ❌ Not walked: Tru Niagen (Cloudflare check), Amberen (403, no own cart), Wile (domain does not resolve), Toniiq / Estroven / WelleCo (add-to-cart not matched), O Positiv and Vitasave (checkout would not open headless), Arctic (checkout blank), Simply Nootropics capsules (wrong variant).
- `A-longlist.md` from lane A1 did not exist when this file was finished (checked 27 Dec 2026); Youth & Earth and CedarLabs were added from `raw/A1/store_details_notes.md`.
