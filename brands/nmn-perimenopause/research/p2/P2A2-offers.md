# P2A2 — Competitor offers (playbook §15)

**Scope:** one problem, no product of ours. US women in perimenopause who are exhausted. "Competitor" here = anyone who sells her a fix online.
**All pages read 27 Dec 2026** unless a line says otherwise. Prices are what the page showed that day, in a New Year sale week (most stores had a sale banner up).
**Tags:** V = VERBATIM (page opened, text copied) · D = DATA (tool estimate) · I = INFERENCE · S = SNIPPET · NOT PROVEN = looked, not found.
**How walked:** headless Playwright (product page → add to cart → cart → checkout, stopped at the payment step; nothing typed, nothing submitted). Shopify feeds (`/products/<handle>.js`, `/policies/refund-policy`) read with curl. "Apps (page sniff)" = app names found in the page's own scripts; "Apps (WH)" = WinningHunter `get_store_details`. Post-purchase upsells cannot be seen without ordering, so they are INFERENCE from installed apps.
**Buyer label on each block:** PERI = page names perimenopause · MENO = names menopause only · GENERAL = names neither (sold to this buyer only through ad targeting, per lane A1 ad log).

Word counts in each block are counts of the word on the captured page text (case-insensitive): peri = "perimenopaus…", tired = "fatigue/tired/exhaust/drained/wiped", energy = "energy/energi…".

---

## A. Supplements and products that name perimenopause

**1. Primal Queen — beef organ capsules** · PERI (lander: peri 20, tired 7, energy 24)
- Pages: https://primalqueen.com/pages/beef-organs-for-perimenopause (ad lander) · https://primalqueen.com/products/primal-queen-superfood-organs
- Page type and steps: long sales lander with buy box → button goes straight to checkout. There is no cart page. 2 steps.
- A second lander carries more ads in lane A1's log (23 rows vs 14, `P2A-ad-log.csv`): https://primalqueen.com/pages/tiktok, headline V "For Low Energy, Hormonal Chaos, and Feeling Like a Stranger in Your Own Body" (read by curl; perimenopause 1, energy 22). Same offer stack. Not walked to checkout.
- Price: subscription only on both pages. No one-time option shown. V
- Pre-selected: V "3 Month Supply Delivered every 3 months $117 $78 SAVE 33%". Checkout line: V "First payment $78.00, then $117.00 every 90 days". Other tier: V "1 Month Supply Delivered monthly $39".
- Gifts and claimed value: V "New Years Sale: Get $93 FREE" = V "Free 3rd Bag On First Order $39 · Free bamboo lid glass jar $24 · Free on-the-go pill case $9 · Free mystery gift · Free USA Shipping on 1st Order $12".
- Guarantee: V "365-Day Money Back Guarantee". Conditions on the same page: V "To be eligible for a refund, your last order must be within 365 days from the purchase date, and your product must be shipped back (We don’t cover return shipping). Only your most recent order qualifies for a refund (not all orders over time)." Refund policy also says V "Unfortunately, we cannot accept returns on sale items or gift cards." (https://primalqueen.com/policies/refund-policy)
- Shipping: V "Free Shipping+" · V "Ships today, December 27 if ordered within 9hr 34mins 17sec".
- Urgency: countdown clock on lander; V "🚨 New Year sale has a high risk of selling out 4,168 purchases made today."; V "December has a very high risk of selling out ⚠️"; checkout timer V "Don’t wait! Products in your cart are selling fast. 14:51 minutes".
- Bumps/upsells: none shown at checkout. Post-purchase: NOT PROVEN.
- Other: V "Save With HSA/FSA"; pop-up V "Interested In The Latest 3rd Party Testing Results?".
- Apps (WH): Amped pop-ups, Intelligems, Klaviyo, Postscript, OrderEditing, Snowball affiliate, Tatari, AppLovin, Trustpilot. Apps (page sniff): rebuy, skio, okendo, loox, truemed, triplewhale. I: Skio = subscription billing; Rebuy = cross-sell.
- Size (D, WinningHunter, Nov 2026): 849,823 visits, US 48.79%; est. revenue $3.2M–5.2M; AOV $55.95. Visits fell every month from 3,933,675 (Jan 2026).
- Weak: no way to buy once. First charge is 3 months. Guarantee needs her to post the product back at her cost and covers only the latest order. Own study note on the product page says V "the placebo group also improved, and differences between groups were not statistically significant." Tool-listed complaint themes (D, WH Trustpilot summary: rating 4, 1,567 reviews): subscription cancellation / unauthorized charges 4 mentions, subscription inflexibility 4, ineffective 5.

**2. Needed — Perimenopause Multivitamin (and Perimenopause Supplement Plan)** · PERI (peri 28, tired 0, energy 3)
- Pages: https://thisisneeded.com/products/perimenopause-multivitamin · https://thisisneeded.com/products/perimenopause-supplement-plan
- Steps: product page → cart drawer/cart → checkout. 3 steps.
- One-time: V "Buy Once - $37.99 + $7 US Shipping".
- Pre-selected: V "Most Popular 90-Day Supply 15% Off One-time price $113.97 $96.87 Ships every 12 weeks $32.29/mo". Checkout: V "$96.87 every 84 days". Other tiers: 30-day $34.19/mo (10% off), 180-day $182.35 = $30.39/mo (20% off).
- Plan (4 products): pre-selected V "30-Day Supply Bought separately $133.97 $80.25 Ships every 4 weeks 40% Off 1st Order Renews automatically at $107.00". 90-day: $240.75 (was $401.91).
- Gifts: none. Cross-sell block V "Complete Your Nutritional System".
- Guarantee: none on the page. Policy: V "Unopened, sealed products may be returned for a refund within 30 days of purch ase, less a $10 return shipping charge that will be deducted from your refund." (https://thisisneeded.com/policies/refund-policy)
- Shipping: V "Free shipping. Pause or cancel anytime." on subscriptions.
- Discounts: V "New customers get an EXTRA 20% off the first order of a subscription with code HELLONEEDED"; banner code NEWYEAR 25% V "Ends 12/31"; pop-up quiz V "Claim Your 20% Off Your First Order of Any Subscription Which life stage are you currently in?".
- Apps (WH): Recharge, Klaviyo, Gorgias, Refersion, Tolstoy, MNTN, Tatari. Page sniff adds okendo, truemed.
- Size (D, WH Nov 2026): 300,903 visits, US 84.73%, est. revenue $1.5M–3.0M, AOV $168.90. Top 8 bestsellers in the tool are all prenatal; this product is not among them.
- Weak: no money-back promise at all; an opened bottle cannot be returned. Default pushes a 3-month charge. "Energy" is one word in a list, tiredness is not named.

**3. Ritual — Perimenopause Health** · PERI (peri 18, tired 3, energy 0)
- Page: https://ritual.com/collections/perimenopause-support/products/perimenopause-health
- Steps: product page → cart drawer with upsell dialog (`?modals=cart-drawer-upsell-dialog`) → checkout. 3 steps.
- One-time: V "Buy once — $44.32 + $10.99 Shipping".
- Pre-selected: monthly subscription. Cart: $23.40 first order (was $39.00), V "Delivered every 30 days". Sale: V "New Year Sale—Get 40% off sitewide + 2 free gifts with Starter Sets".
- Bundles in feed: perimenopause bundles at $128 (https://ritual.com/products.json).
- Guarantee: V "30-day money-back guarantee. Free shipping." Policy: first order only, V "we'll refund the purchase price of your first order in full, with proof of purchase, within 30 days".
- Upsells: cart drawer add-ons (other Ritual products at 40% off), V "You May Also Like".
- Apps (page sniff): klaviyo, okendo, truemed, superfiliate. WH not run for this store.
- Size (D, SimilarWeb Nov 2026): 771.3K visits. Amazon listing of the same product: $30.09, list $42.98, 68 ratings, "1K+ bought in past month" (V, https://www.amazon.com/s?k=perimenopause+supplement).
- Weak: one-time buyer pays $55.31 with shipping. Claims list hot flashes first; tiredness appears as V "ease physical & mental fatigue" inside a list.

**4. The 'Pause Life (Dr. Mary Claire Haver) — MenoMulti** · PERI+MENO (peri 4, meno 12, tired 0, energy 6)
- Page: https://thepauselife.com/products/meno-multi
- Steps: product page → cart → checkout. 3 steps.
- One-time: $45.00. Volume: V "Buy 2, save 5%. Buy 3, save 10%."
- Pre-selected: subscription, 2 units. V "Recommended Build the Habit (Save up to 15%) 60 Servings (2 units) $76.94 USD $90.00". Cart: MenoMulti ×2 at $40.50, "Every 8 Weeks".
- Guarantee: V "30-day satisfaction guarantee". Policy: contact within 30 days of receipt.
- Shipping: V "Spend $99 and Get FREE Shipping on 'Pause Products"; cart V "YOU ARE $22.04 AWAY FROM FREE SHIPPING! (U.S. ORDERS ONLY)". The default selection does not ship free.
- Cross-sell: V "You may also like"; cart V "Add 1 more item to get 10% off your order!". Feed also lists Welcome Bundle $70, Day+Night $66.50, Pause Strong Online Program $99.
- Apps (WH): Recharge, Klaviyo, Postscript, EComposer, Global-e, MNTN. No post-purchase app listed.
- Size (D, WH Nov 2026): 236,452 visits, US 85.63%, est. revenue $1.4M–2.45M, AOV $63.93. Bestsellers in tool: Turmeric, Fiber GDX, Creatine, Collagen, Sleep, Omega; MenoMulti is #7–8.
- Weak: nothing on the page is aimed at tiredness. Shipping is charged on the default pick.

**5. Happy Mammoth — Hormone Harmony** · MENO+PERI (lander: peri 1, meno 4, tired 6, energy 8)
- Pages: https://store.happymammoth.com/pages/feel-balanced (ad lander) · https://store.happymammoth.com/products/hormone-harmony-new-capsules
- Steps: lander → button V "BUY NOW - $69.99" → checkout (2 steps). Product page → cart → checkout (3 steps).
- Pre-selected: one-time, 1 jar, $69.99. Subscription V "Subscribe & Save 15%" = $59.49, V "Delivered every 30 days". 2 jars $59.99 each; 4 jars $52.49 each.
- Guarantee: V "60 day money back guarantee". Policy: V "We are happy to accept returns on unopened products within 60 days of purchase, provided they are returned in their original, unused and sealed condition." and V "once products have been opened or used, we cannot accept them back".
- Shipping: V "FREE SHIPPING on orders over $99"; one jar: V "SPEND $29.01 MORE AND GET FREE SHIPPING!"; V "4-7 Day US Delivery".
- Upsell product found in feed earlier: handle `new-hormone-harmony-upsell-otp`, 3 jars $140 (I: post-purchase offer).
- Apps (page sniff): recharge, klaviyo, attentive, okendo, gempages, intelligems, postpilot. WH (earlier pass, AU record): Recharge, auto free gift, Rivo, Okendo.
- Size (D, SimilarWeb Nov 2026): happymammoth.com 380.5K visits, US 43%.
- Weak: the "60 day money back guarantee" on the page does not match the policy (unopened only). $69.99 for one month is the highest single-bottle price among capsule sellers here.

**6. O Positiv — MENO** · MENO (peri 3, meno 30, tired 0, energy 0)
- Page: https://opositiv.com/products/meno-menopause-vitamin-capsule
- Steps: product page → cart. `/checkout` sent the browser back to the home page in this walk: checkout not walked — store redirected the scripted checkout to "/".
- Pre-selected: V "One-Time Purchase", button V "Add to Cart - $41.99". Subscription $34.99, V "Easily Edit, Skip, or Cancel Anytime".
- Gifts: V "FREE MYSTERY GIFT ($31.99 Value)" V "available for orders above $45"; V "Free Shipping Always ($4.99 value)".
- Cart upsell: V "Add a Bottle, Save $10".
- Guarantee: V "30-Day Money-Back Guarantee"; V "Less than 4% return this product." Policy: V "you can request to be refunded for up to two bottles within 30 days of your very first purchase" and V "shipping is non-refundable".
- Urgency: V "ONLY 39:48 to get 20% OFF! Use Code NEW20"; pop-up V "SPIN TO WIN Unlock up to 20% OFF".
- Apps (page sniff): klaviyo, yotpo, afterpay, superfiliate. WH (earlier pass): Klaviyo, Superfiliate.
- Size (D, SimilarWeb Nov 2026): 2.1M visits (whole store, all products).
- Weak: page is about hot flashes (41 mentions) and sleep. Zero tiredness or energy words. A one-bottle order sits under the $45 gift line, which pushes a second bottle.

**7. Black Girl Vitamins — Peri Meno-Chill** · PERI+MENO (peri 7, meno 6, tired 1, energy 1)
- Page: https://blackgirlvitamins.co/products/peri-meno-chill
- Steps: product page → cart → checkout. 3 steps.
- One-time: $35.70 (compare-at $40.00).
- Pre-selected: V "RECOMMENDED FOR CONSISTENT RESULTS SUBSCRIBE SAVE 15% $35.70 $30.35 1 MONTH AUTO-DELIVERY Cancel or Pause anytime".
- Guarantee: none on the page. Policy is a 30-day return template that still contains V "[INSERT RETURN ADDRESS]".
- Shipping: V "FREE SHIPPING ON ORDERS OVER $55"; cart V "You are $9.65 away from free shipping!".
- Checkout upsells (seen on the checkout page): V "Elderberry Immune Support (28% OFF)", V "Dream Girl Sleep (25% OFF)", V "Creatine Powder (17% OFF)".
- Apps (page sniff): rebuy, aftersell, upsellcom, recharge, stay_ai, upcart, octane_quiz, truemed. I: AfterSell = post-purchase offer.
- Size (D, SimilarWeb Nov 2026): 3.6M visits (whole store), 83.47% female. WH (earlier pass): est. $27M–44M, AOV $48.25.
- Weak: no guarantee. One claim line on tiredness: V "Naturally Boosts Energy And Helps Fight Fatigue".

**8. Bonafide — Thermella (hot flashes) and Noctera (sleep)** · MENO (Thermella: hot-flash words 50, tired 0)
- Pages: https://hellobonafide.com/products/thermella · https://hellobonafide.com/products/noctera
- Steps: product page → cart → checkout. 3 steps.
- Pre-selected: V "3-month plan $40/mo Free shipping + cancel anytime Subscribe & save - $120 paid quarterly"; cart $120.00 (was $180.00). Monthly plan $45/mo. One-time $60. Noctera: $29.99/mo ($89.97 quarterly), $33.99/mo monthly, $39.99 one-time.
- Gift: V "A free Thermella travel pack is included with any purchase of Thermella."
- Cart nudge: V "1 product away from 15% off".
- Checkout: consent tick box V "I understand that I'm agreeing to a subscription. It will renew at the price and frequency listed".
- Guarantee: none on page (link "Return Policy").
- Apps (page sniff): ordergroove, klaviyo, attentive, yotpo, truemed.
- Size (D, SimilarWeb Nov 2026): 282.4K visits.
- Weak for this problem: no product for tiredness. Sold by symptom, and exhaustion is not one of the symptoms it sells.

**9. Amberen — Perimenopause** · PERI
- amberen.com returned HTTP 403 to the browser and to curl: cart not walked — site refused the request. Not worked around.
- Retail prices (V): Amazon "Amberen Perimenopause Supplement, Multi-Symptom Relief, 30 Day Supply" $21.81, 1,333 ratings, "1K+ bought in past month"; 90-day $64.99 (https://www.amazon.com/s?k=amberen+perimenopause). CVS "Amberen Perimenopause Relief Capsules, 60 CT" $29.49 (https://www.cvs.com/search?searchTerm=perimenopause).
- Guarantee, subscription terms on own site: NOT PROVEN.

**10. Estroven — Stress Relief & Energy Boost; Pre-Menopause** · MENO (energy 22, tired 4, "perimenopause" 0 — the brand says "Pre-Menopause")
- Pages: https://estroven.com/products/menopause-stress-relief-energy-boost · https://estroven.com/products/pre-menopause-relief-body-cycle-changes
- Steps: product page → cart → checkout. 3 steps.
- One-time $18.99 (28 or 30 count). Pre-selected: V "$17.09 Subscribe & Save 10%"; checkout V "$17.09 every 30 days". Other items in feed: Complete + Ashwagandha $34.99, Stage Indicator Test $26.48.
- Guarantee: none on the page. Policy: V "you may request a refund of your payment (less any applicable shipping fees) or a replacement within 30 days of receipt."
- Shipping: V "Free shipping on orders over $30!" and V "All Subscribe & Save Orders Ship Free!".
- Pop-up: V "20% OFF Your First Order".
- Apps (page sniff): rebuy, recharge, klaviyo, okendo, slidecart.
- Size: site 23.1K visits (D, SimilarWeb Nov 2026) — it sells mostly through retail. Amazon: Stress Relief & Energy Boost 6,184 ratings, "6K+ bought in past month"; Complete Multi-Symptom $19.97, 19,985 ratings, "20K+ bought in past month" (V, Amazon search pages).
- Weak: cheapest branded option, but it is the drugstore name and says "menopause" on the box.

**11. WelleCo — The Perimenopause Pack (two powders)** · PERI (peri 7, tired 0, energy 4)
- Page: https://www.welleco.com/products/the-perimenopause-pack
- Steps: product page → cart → checkout. 3 steps.
- Pre-selected: V "SUBSCRIBE & SAVE $101.15 Delivered Every 1 month subscription Pause or cancel at any time Free shipping every order + samples"; regular price $158.00. One-time $119.00.
- Gift: auto-added at checkout V "FREE THE EVENING ELIXIR® GOLD TEASPOON (-$25.00)".
- Guarantee: V "30-day Money Back Guarantee".
- Pop-up: V "Try your luck Scratch below to see what you win You've Got A Mystery Discount". Checkout offer: V "Try The Goddess Elixir for 20% off."
- Apps (page sniff): rebuy, recharge, klaviyo, okendo, intelligems, northbeam.
- Weak: $101–119 a month. Australian brand; US store.

**12. Ferritin Fish — cast-iron fish for the water jug** · PERI (advertorial: peri 6, tired 2; product page: tired 12, energy 10)
- Pages: https://www.ferritinfish.com/pages/perifati5rsns (advertorial) · https://www.ferritinfish.com/products/ferritin-fish-starter-kit
- Steps: advertorial → product page → cart → checkout. 4 steps.
- Pre-selected: V "Most popular The Iron Morning Fish pair + 1L jug $70 $120 Buy once. No subscription FREE Shipping". Other tiers: $80 (was $170), $110 (was $250); V "Just the fish pair, $30.00".
- Bump in cart: Shipping Protection $4.95; cross-sell block V "Complete your ritual".
- Guarantee: V "If you don't love it within 60 days of delivery, email us for a full refund or a free replacement. No need to send…" (product page). The advertorial says V "If it's not for you, send it back for a full refund, no questions asked." The two pages disagree on whether she must send it back.
- Urgency: V "HOLIDAY SALE – SAVE $50".
- Apps (page sniff): loop_subs, klarna. Traffic: NOT PROVEN (SimilarWeb page came back empty twice).
- Weak: one sale, no refill, so nothing recurring. A medical-sounding claim with no dose stated. Brand is new and has no review count on the advertorial.

**13. Glov — NAD+ Advanced** · GENERAL with one perimenopause bullet
- Page: https://glovbeauty.com/products/nad-advanced-anti-aging-support-capsules — today returned HTTP 429 with a Cloudflare check (V page title "Just a moment..."): cart not walked today — bot check, not worked around.
- From the earlier pass (same date, before the block): Buy 1 $44 (was $59); Buy 2 Get 1 $88; Buy 3 Get 2 $132; Subscribe & Save 25% pre-set; 60-day guarantee, customer pays return shipping. One bullet named the buyer: V "Supports hormonal balance through perimenopause and beyond, promoting steady energy…". Policy today (curl): V "We stand behind every product with a money-back guarantee, even if you've used it." V "Supplements and Hair Renewal shampoos and conditioners: 60 days."
- Size (D, SimilarWeb Nov 2026): 1.4M visits; largest age group 55–64 (29.54%).

**14. Wile** · NOT PROVEN that it still sells
- wilewomen.com did not resolve (DNS failure). Amazon search "wile perimenopause support" returned no Wile product with a price; the old Wile ASIN B09P2CJ85M now carries a generic title at $14.99 (V, https://www.amazon.com/s?k=perimenopause+supplement).

**15. Perry** · PERI, not a product seller
- https://heyperry.com/ — V "Perimenopause care should not be this hard." It is a provider directory, community and training academy (V "Find a provider · Join the community · Join Perry Academy"). No product, no price on the home page. Cart not walked — nothing to buy.

**16. Beam — Glow (hormone drink powder)** · GENERAL/MENO (peri 0, energy 5–6)
- Pages: https://shopbeam.com/pages/glow-5rw (ad lander) · https://shopbeam.com/products/glow-hormone-balance
- Steps: lander → buy box on the same page → checkout. Product page → cart drawer → checkout.
- Pre-selected: V "NEW YEARS SALE: GET 42% OFF Subscribe + Save $64.99 $37.44 SAVE 42% Save 42% today, 20% future orders Pause or cancel anytime". Checkout: V "$51.99 every 30 days". Small size 15 servings $26.25 (was $35.00) on the lander; $34.99 in feed.
- Guarantee (lander): V "Feel balanced hormones in 30 days or your money back."
- Claim aimed at this problem: V "Steady Energy From Morning to 3pm and Beyond".
- Apps (page sniff): rebuy, klaviyo, postscript, okendo, junip, intelligems, truemed, superfiliate, friendbuy.
- Size (D, SimilarWeb Nov 2026): 177.5K visits. Amazon: "BEAM Glow Hormone Balance for Women, Cortisol Drink… 15 Ct" $35.99, 694 ratings, "4K+ bought in past month" (V).
- Weak: first box $37.44, second box $51.99 — the price jumps 39% on the first renewal.

**17. Mixhers** · CLOSED
- https://mixhers.com/ redirects to a password page that says V "With heavy hearts, Mixhers is discontinuing operations. We are no longer accepting orders or processing subscriptions." Cart not walked — store closed. (D, SimilarWeb Nov 2026: 19.8K visits.)

**18. NNABI — Peri Essential 5** · PERI (peri 20, tired 2, energy 6)
- Page: https://nnabilife.com/products/peri-essential-5-perimenopause-support
- Pre-selected: V "SAVE 21% Subscribe & Save RECOMMENDED 1 pouch delivered every 30 days Free Starter Kit ( Glass Jar & Travel Vial ) Free Shipping Pause Or Cancel Anytime $99.00 / Month $125.00 $3.30 / Day". Cart: V "New Customer 40% OFF(-$39.60)" → $59.40 today, V "$99.00 every month" after. 3-month $300 (was $375).
- Guarantee: page says V "Money back guarantee". Policy says V "To be eligible for a return, your item must be in the same condition that you received it, unopened and in its original packaging."
- Proof line: V "In our 60-day physician-led study of 30 women in perimenopause… 83% in sleep and energy*".
- Apps (page sniff): seal (subscriptions), klaviyo, okendo, privy.
- Weak: $99 a month after the first box. Guarantee wording and policy do not match.

**19. MyPause — Hormone Balance Plus; Women's B Energy Complex** · PERI+MENO (peri 7 / 3, energy 8 / 26)
- Pages: https://mypause.com/products/hormone-balance-plus · https://mypause.com/products/womens-b-energy-complex
- One-time: $59.00 V "1 bottle · + $9.95 shipping". Pre-selected: V "Subscribe & Save SAVE $15.85 $53.10 $59.00 per bottle"; 3 bottles every 3 months $150.45 with V "FREE cooling eye mask (worth $26), first order". B Energy: $49.00 / $44.10.
- Guarantee: V "No results in 60 days? We’ll refund you!". Policy: V "Opened and part-used products are covered."
- Seller is Australian (checkout title V "MyPause Health Pty Ltd"); prices shown in USD.
- Apps (page sniff): recharge, klaviyo, okendo, octane_quiz, afterpay.
- B Energy headline: V "BEAT THE AFTERNOON SLUMP."

**20. Perelel — Perimenopause Support Pack** · PERI (peri 29, tired 1, energy 6)
- Page: https://perelelhealth.com/products/peri-support-pack
- One-time $69.35. Pre-selected: subscription V "Save 30% your first 3 months Save 15% every following month Free shipping Pause or cancel anytime CURRENT PRICE $48.55". Feed: Perimenopause Duo $116.35.
- Guarantee: V "30-Day Guarantee". Policy: V "We're happy to refund your first vitamin pack within 30 days of your first delivery less a $10 shipping charge."
- Checkout bump (one-time path): V "Upgrade to a subscription & save 15% on every order."
- Proof line: V "Based on cross sectional (498) and full analysis of a Perelel sponsored 6-wk RCT in perimenopausal women (389)…occasional tiredness (149)… are findings from exploratory analysis in women under 50."
- Apps (page sniff): rebuy, klaviyo, okendo, octane_quiz, truemed. Size (D, SimilarWeb Nov 2026): 207.4K visits; largest age group 25–34 (30.54%) — a pregnancy brand first.
- Note: the walker's click did not register; it added the default variant through the cart endpoint without a plan, so the checkout seen was the one-time path.

**21. Thorne — Perimenopause Complete** · PERI (peri 29, tired 2)
- Page: https://www.thorne.com/products/dp/perimenopause-complete
- V "$52 /60 Capsule(s)" · V "or $46.80 with subscription (10% off)"; one-time is the default. V "Free shipping only available within the contiguous United States". Cart not walked — not a Shopify cart; add-to-cart stayed on the page in the script.
- Line that names the buyer's state: V "Shifting hormones during this stage often leave women feeling confused, exhausted, and unheard."
- Amazon: $52.00, 80 ratings, "1K+ bought in past month" (V).

**22. Mira — Ultra4 Kit for Perimenopause (hormone monitor + test wands)** · PERI (peri 40)
- Page: https://shop.miracare.com/products/mira-hormone-monitor-menopause-transitions-kit
- One-time, no subscription. V "20 x Ultra4 Wands $249.00 $186.75"; larger kit $269.00 → $201.75. Banner V "Last chance to treat yourself 🎁 25% OFF Kits".
- Checkout bump: V "Free Unlimited Returns for $2.98"; without it V "Currently liable for return shipping". Policy: return within 20 days of delivery.
- Shipping: V "You’re $199.00 away from free shipping!".
- Apps (page sniff): rebuy, klaviyo, okendo, intelligems, octane_quiz, superfiliate. Size (D, SimilarWeb Nov 2026): miracare.com 370K visits.
- For this problem: it measures, it does not treat. V "Ultra4 for Perimenopause helps you spot potential imbalances affecting mood, energy, and wellness."

**23. Pique — perimenopause listicle → Skin + Hair Longevity Protocol** · PERI lander (peri 4, tired 0, energy 14)
- Page: https://www.piquelife.com/pages/listicle-shlp-womens-health-perimenopause
- Pre-selected: V "1-MONTH SUPPLY SAVE 25% $228/mo Regular price $304" · V "Billed $228 every 4 weeks" · V "Free Starter Kit - $110 value" · V "5 FREE GIFTS WITH YOUR FIRST ORDER". Button V "ADD TO CART • $228".
- Guarantee: V "90-day money-back guarantee".
- Apps (page sniff): aftersell, recharge, klaviyo, postscript, attentive, okendo, intelligems, northbeam.
- Cart drawer opened on the lander; checkout not opened by the script.
- For this problem: the perimenopause page sells skin and hair. Highest monthly price in the set.

**24. Elix — Menopause Trio (herbal tinctures)** · MENO (peri 1, meno 8)
- Page: https://www.elixhealing.com/products/menopause-trio
- Pre-selected: V "Subscribe & Save 10% Original Price: $97.00 Subscription Price: $87.30" · V "3 bottles delivered every 28 days". Banner V "NEW YEAR: 27% OFF + $80 FREE GIFTS WITH NEWYEAR27"; gift V "Free 1:1 with a Doctor of Chinese Medicine ($40 value)".
- Checkout bump: SavedBy package protection $4.47 (V "SavedBy 100% Satisfaction Guarantee").
- Guarantee: policy V "Our 90-Day Promise" with conditions V "Take Cycle Balance daily for 3 consecutive months Attend one FAQ chat within the first 30 days".

**25. Better Body Co — Provitalize; inergyPLUS** · MENO (Provitalize: peri 1, meno 15; inergyPLUS: energy 25, tired 7)
- Pages: https://thebbco.com/products/provitalize · https://thebbco.com/products/inergyplus (betterbody.co redirects)
- Pre-selected: 3 bottles on subscription. Provitalize V "$159.00 $107.33 for your first 3 months" · V "Then $119.25 Every 3 Months (3 Free Bottles a Year)"; one-time 3 bottles $114.30; single bottle $53.00. inergyPLUS V "Pay $99.22 for your first 3-month supply ($33.07 per month), then $110.24 ($36.75 per month) every 3 months thereaf…"; single $49.
- Guarantee: V "90-Day Money-Back Guarantee"; policy: first purchase of each product. Checkout tick box: V "I understand all new first-time orders are backed by a 90-day money-back guarantee. Subscriptions will renew at the…".
- Discount: code auto-applied in cart V "Discount: Q52026QTRSUB10 (- $11.92)"; banner V "New Year Sale: Extra 10% off your first order!".
- Apps (page sniff): zipify, klaviyo, okendo, intelligems. SimilarWeb for betterbody.co: failed twice.
- inergyPLUS is the one product here titled as a menopause energy product: V "Best Menopausal Support and Energy Booster Supplement".

**26. MenoLabs — MenoFit** · MENO (peri 1, meno 10)
- Page: https://menolabs.com/products/menofit-probiotic-menopause-relief-supplement-plus-metabolism-support
- One-time $49.99; subscription pre-selected $39.99 (V "30 day subscription with 20% discount"). Checkout upsell: V "3 Pack - $127.99". V "30-day money back guarantee". V "FREE Shipping on Subscriptions & Orders $50+". Code WELCOME10.

**27. Kindra; Womaness** · MENO
- Both returned HTTP 429 Cloudflare checks today: cart not walked — bot check, not worked around. Feed prices (curl, https://ourkindra.com/products.json and https://womaness.com/products.json): Kindra MenoRelief $39 / $99; Womaness Me.No.Pause $46.99, 90-day $129. Kindra policy: first purchase, one unit, 90 days.

**28. Midi's own supplement shop** · sold to Midi's clinic visitors
- https://shop.joinmidi.com/products.json (curl): Daily Brain Boost $34.99; Daily Cortisol Support $49.99; Creatine+ $49.99; Daily Omega-3+ $49.99; Daily Fiber+ $54.99; bundles "The Brain Fog Bundle" $166.46, "Menopause Survival Kit" $125.97, "Cognitive Clarity Bundle" $121.47. No product named for tiredness or energy in the 14 items listed. Cart not walked.

## B. Sellers that reach this buyer through ads but do not name perimenopause on the page

**29. Timeline — Mitopure** · GENERAL (peri 0, meno 0, tired 0, energy 4)
- Page (ad lander from A1 log): https://www.timeline.com/promotions-v2/muscle-meta. Headline V "The key to better aging? More muscle strength".
- Pre-selected: V "CLINICALLY RECOMMENDED 4-month supply $74/mo Save 25% Price $295.97 Was $396 4-month supply delivered every 4 months Modify or cancel anytime". 2-month $79/mo ($158, was $198). 1-month $89/mo (was $99). V "ONE-TIME PURCHASE · $99".
- V "30 day money-back guarantee · Free US Shipping · Modify or cancel anytime".
- Checkout not walked — the button did not leave the lander in the script; curl got HTTP 403. SimilarWeb for timeline.com failed twice.
- For this problem: sold on muscle, not on tiredness.

**30. Happy Aging — Women's Advanced Protocol** · GENERAL women (peri 0, meno 2, tired 3, energy 11)
- Page: https://happyaging.com/products/nad-women-longevity-formula
- Pre-selected: 3-month subscription, button V "ADD TO CART $360 $158.00", V "Delivered every 12 weeks" ($52.67/month). 1-month V "$79.00/month" (was $120). V "Or try once for $99.00".
- Gifts auto-added at checkout: V "ADVANCED PROTOCOL FREE GIFT (-$39.00)" (Molecular Hydrogen) and V "(-$20.00)" (Golden Glass Jar); page says V "($64 VALUE)".
- Guarantee: V "30-day money-back guarantee. Free US shipping." Policy: V "30-Day Money-Back Guarantee (First Order Only)… your first order qualifies whether or not the product has been opened".
- Pop-up: V "YOU'VE UNLOCKED an exclusive gift To claim your gift, share what problem you're trying to solve: BLOATING SKIN DULLNESS LOW ENERGY & FATIGUE BRAIN FOG STRESS & ANXIETY".
- Claim aimed at this problem: V "No more 2pm crashes."
- Apps (page sniff): rebuy, aftersell, stay_ai, klaviyo, okendo, truemed. Size (D, earlier pass): 22,451 visits; est. $130K–190K.
- New in feed: "Women's Estrogen Harmony" $65, created 10 Dec 2026 (https://happyaging.com/products.json).

**31. Avantera — Elevate (nootropic)** · GENERAL (peri 0, energy 11)
- Page: https://avanterahealth.com/pages/elevate-shop. $24.98 with V "NEW YEAR SALE! 50% OFF WITH CODE NEWYEAR†"; regular $49.95; V "28-day supply delivered every 4 weeks." V "30-Day 100% Money-Back Guarantee"; policy: first order of that product only.
- V "Supports sharp, all-day focus and clean energy, without the jitters or afternoon crash."
- Checkout not walked — no add-to-cart button was found by the script on this lander.

**32. Loaded Rush — energy drink sticks** · GENERAL (peri 0)
- Page: https://drinkloadedrush.com/products/loaded-water. 1 pack $49.99; checkout applied V "35% OFF (1 PACK) (-$17.55)" → $32.44. Multi-pack ladder $25.99 → $20.99 each. V "Enjoy 30 days of free returns, with less than 1% of customers asking for their money back."
- Lines aimed at this problem: V "No woman should have to nap in her car just to get through the afternoon." · V "5 supplements. 1 stick. $1 a day."
- Apps (page sniff): aftersell, seal, klaviyo, okendo.

**33. Haima — hematite bracelet, advertised from a page called "Dr. Ellen Hart Perimenopause & Hormone Health"** · PERI+MENO (peri 2, tired 8, energy 11)
- Page: https://myhaima.com/products/haima-bracelet (read by curl; product feed `/products/haima-bracelet.js`). Title V "Haima Hematite Bracelet | Your Natural Menopause Solution".
- Price: $39.90, compare-at $67.00, four colours, no subscription plan in the feed. One-time.
- Guarantee: V "30-day money-back guarantee" · V "If you're not satisfied, we offer a 30-day return guarantee."
- Urgency: V "Restocks aren't guaranteed".
- Problem block: V "Fatigue. Brain fog. Mood swings. Constant cravings. Your labs say "normal", but you don't feel normal." · V "They were tired of being tired". Claim: V "Your iron isn't low, it stopped flowing." Its own FAQ says V "It doesn't add iron to your body and doesn't replace any treatment prescribed by your doctor."
- Size: D (WinningHunter `search_landers`, 27 Dec 2026) myhaima.com 102,848 monthly visits, +319.65% in a month, est. 30-day revenue $650K–1.3M; lander https://myhaima.com/pages/lp-meno-unaware-7-reasons 27 active ads, 91 days running. In lane A1's log this product page is the most-advertised landing URL (35 of 650 rows, `P2A-ad-log.csv`).
- Cart not walked (found late; page and feed read only). Bundles, bumps, apps: NOT PROVEN.
- Weak: a claim about iron "flow" from a bracelet with one cited paper and no test; 30 days only.

## C. Telehealth clinics (hormone therapy by prescription)

**34. Midi Health** · PERI+MENO (home page: peri 1, meno 10, tired 0, energy 1)
- Pages: https://www.joinmidi.com/ · https://www.joinmidi.com/pricing-insurance
- Steps: home → V "Book a visit" → registration app (https://app.prod.joinmidi.com/registration/welcome/). Stopped before registration; no account made.
- Price: insurance first. V "Expert care, in-network with most major insurance providers". Self-pay on the pricing page: V "Self-pay $250" (first visit) and V "Self-pay $150" (follow-up). Medicines and labs are billed separately (S, third-party summary of the same page: "Labs and medications not included", https://www.findmyhrt.com/blog/midi-health-review-2026).
- No membership fee stated. No guarantee. V "Medicare is out of network with Midi."
- Size (D, SimilarWeb Nov 2026): 3.1M visits, 80.06% female, US 87.08%.

**35. Alloy** · MENO (home page: peri 2, meno 17, tired 0, energy 0)
- Pages: https://www.myalloy.com/ · https://www.myalloy.com/hrt · https://www.myalloy.com/drconsult
- Steps: home → "Get Started" → login/intake at secure.myalloy.com. Stopped at login.
- Price: V "One time $49 doctor fee" · Estradiol Pill V "Starting at $39.99 /month" · gel V "$69.99 /month" · patch V "$100 /month". V "Easy cash-pay, no insurance headaches, and FSA/HSA cards accepted". Banner V "LAST SALE OF THE YEAR: 20% off new customer orders!… Code: CHEERS20".
- Size (D, SimilarWeb Nov 2026): 533.8K visits; largest age group 55–64.

**36. Winona** · PERI+MENO (home page: peri 6, meno 26, tired 1, energy 3)
- Page: https://bywinona.com/ (title V "Winona | Online HRT for Perimenopause & Menopause"). CTA V "Start My Free Visit". Intake not entered.
- Price list on the home page (V): Progesterone Capsules $39/month · Estrogen Tablets $54/month · Estrogen Body Cream $89/month · Estrogen Patch $149/month · DHEA $27/3 months · Deep Sleep $119/month.
- Terms: V "Free shipping" · V "Free, unlimited follow-ups with a healthcare professional" · V "Pause or cancel anytime". Insurance: V "No. We do not currently work directly with insurance companies".
- Symptom tiles include V "Low energy" and V "Brain fog". V "Winona does not require any type of bloodwork or hormone testing to be prescribed an HRT treatment plan."
- SimilarWeb for bywinona.com: failed twice.

**37. Evernow** · MENO+PERI (home page: peri 4, meno 24, tired 1)
- Pages: https://www.evernow.com/ · https://www.evernow.com/faq
- Price: V "Month-to-month plan: $49 a month" · V "3-month plan: $129 for 3 months of Evernow ($43 a month)" · V "12-month plan: $420 for 12 months of Evernow ($35 a month)" · V "we offer a self-pay rate of $150 per visit". Medicine cost on top: NOT PROVEN from these pages.
- Home page rotates symptom words in the hero, including V "for fatigue".
- Size (D, SimilarWeb Nov 2026): 53.6K visits.

**38. Joi + Blokes** · GENERAL women's hormones (peri 0, meno 0, energy 3)
- Page: https://joiandblokes.com/ → https://joiandblokes.com/holiday-a → https://joiandblokes.com/checkout (stopped: the checkout asks for name, email, phone and date of birth before payment; nothing typed).
- Price (V): Testosterone Therapy for Women V "Starting at $79/mo first 90 days*$99" · V "$238 for your first 90 days, then $297 billed and shipped quarterly" · Progesterone V "Starting at $34/mo" · Estrogen V "Starting at $49/mo" · NAD+ V "Starting at $129/mo$150" · Complete Hormone Panel V "Starting at $99$284". V "$0 membership fee". Checkout cross-sell: V "Pairs well with your order Sermorelin… $285 / 12 weeks".
- Size (D, SimilarWeb Nov 2026): 70.3K visits, 63% male — not mainly this buyer.

**39. Hers, Gennev, Elektra** · partly read
- Hers https://www.forhers.com/menopause (Firecrawl): V "Menopause is a major hormonal shift that can affect everything—from your energy, sleep, and weight, to how you feel about yourself." V "Insurance isn’t required". No price on that page; the perimenopause page returned HTTP 403 to curl. Price NOT PROVEN.
- Gennev https://gennev.com/: V "Gennev is covered by insurance companies." Symptom tiles include V "Fatigue" and V "Brain Fog". Pricing page 404. Price NOT PROVEN.
- Elektra https://www.elektrahealth.com/: membership with clinician and coach. Pricing page 404. Price NOT PROVEN.

---

## Summary table

| Competitor | Price (default pick) | Best offer on the page | Gap for an exhausted perimenopausal buyer |
|---|---|---|---|
| Primal Queen | $78 first 3 months, then $117 / 90 days | 3rd bag free + jar + pill case + mystery gift; 365-day guarantee | Subscription only; refund needs return at her cost; own study not significant |
| Needed Peri Multi | $96.87 / 84 days | 20–25% off first subscription order by code | No guarantee; opened bottle not returnable; tiredness not named |
| Ritual Perimenopause Health | $23.40 first, then $39 / month | 40% off first order; 30-day money-back | Hot flashes lead; one-time costs $55.31 with shipping |
| The 'Pause Life MenoMulti | $76.94 for 2 units / 8 weeks | 15% off subscription; doctor founder | Nothing on tiredness; shipping charged under $99 |
| Happy Mammoth | $69.99 one-time | 4 jars at $52.49 each | Guarantee is unopened-only in policy; highest capsule price |
| O Positiv MENO | $41.99 one-time | 20% code + mystery gift over $45 | Zero tiredness words |
| BGV Peri Meno-Chill | $30.35 / month | 15% subscription | No guarantee; template refund policy |
| Bonafide Thermella | $120 / quarter ($40/mo) | 33% off on 3-month plan | No product for tiredness |
| Amberen Perimenopause | $21.81 (Amazon) | 90-day $64.99 | Own site blocked; terms NOT PROVEN |
| Estroven Stress & Energy | $17.09 / month | 10% subscription; 20% email code | "Menopause" on the box; drugstore brand |
| WelleCo Perimenopause Pack | $101.15 / month | 36% off + free teaspoon | Price |
| Ferritin Fish | $70 one-time | Fish pair + jug, "Buy once. No subscription" | No refill; pages disagree on returns |
| Beam Glow | $37.44 first, then $51.99 / month | 42% off first box | Renewal jumps 39% |
| NNABI Peri Essential 5 | $59.40 first, then $99 / month | 40% off first order + starter kit | Policy says unopened only |
| MyPause Hormone Balance Plus | $53.10 / month | 3 bottles $150.45 + eye mask; 60-day, opened covered | Foreign seller; small proof |
| Perelel Peri Support Pack | $48.55 / month for 3 months | 30% off first 3 months | Refund first pack only, less $10 |
| Thorne Perimenopause Complete | $52 one-time | 10% subscription | No offer at all beyond price |
| Better Body inergyPLUS / Provitalize | $99.22–107.33 first 3 months | 90-day guarantee; "3 Free Bottles a Year" | Menopause framing; 3-month first charge |
| MenoLabs MenoFit | $39.99 / month | 20% subscription | Weight and hot flashes lead |
| Mira Ultra4 Kit | $186.75 one-time | 25% off kits | Measures only; returns cost extra |
| Pique peri listicle | $228 / 4 weeks | $110 starter kit + 5 gifts; 90-day | Sells skin and hair |
| Elix Menopause Trio | $87.30 / 28 days | $80 gifts incl. 1:1 call | Guarantee has homework |
| Timeline Mitopure | $295.97 / 4 months ($74/mo) | 25% off 4-month | Muscle story, not tiredness |
| Happy Aging Women's Protocol | $158 / 12 weeks | $64 of gifts; try once $99 | Perimenopause never named |
| Avantera Elevate | $24.98 first (code), $49.95 regular | 50% off code | Perimenopause never named |
| Loaded Rush | $32.44 one pack | 35% off auto-applied | Perimenopause never named |
| Haima bracelet | $39.90 one-time (was $67.00) | 30-day money-back | Not walked; iron-"flow" claim from jewellery |
| Midi (clinic) | Insurance copay, or $250 first visit self-pay | In-network with insurers | Medicines extra; a visit, not a product |
| Alloy (clinic) | $49 doctor fee + from $39.99 / month | 20% off new customers | Hot-flash framing; cash only |
| Winona (clinic) | Free visit + $39–149 / month per medicine | Free visit, free follow-ups, cancel anytime | No insurance; costs stack per medicine |
| Evernow (clinic) | $35–49 / month membership, or $150 / visit | 12-month plan at $35 / month | Medicine cost on top NOT PROVEN |
| Joi (clinic) | From $34–79 / month per medicine | Labs 65% off; $0 membership | 63% male traffic; not a perimenopause brand |

## The three lines

Base for counts: the 26 product offers whose page I read with prices and terms (blocks 1–8, 10–13, 16, 18–26 counting Better Body once, 29–32; Glov from the earlier read). Clinics are counted separately (5 with prices).

**Table stakes (at least half do it):**
- Subscription is the pre-selected option: 19 of 26 confirmed (Primal Queen, Needed, Ritual, 'Pause Life, BGV, Bonafide, Estroven, WelleCo, Glov, Beam, Happy Aging, NNABI, MyPause, Perelel, Better Body, MenoLabs, Pique, Elix, Timeline). One-time is the default at 6 (Happy Mammoth, O Positiv, Ferritin Fish, Thorne, Mira, Loaded Rush). Avantera's lander prices a 4-week subscription.
- A money-back promise is printed on the page: 19 of 26. Length: 30 days at 11, 60 days at 4, 90 days at 2, 365 days at 1, no length printed at 1 (NNABI).
- Free shipping on the pre-selected option: at least 19 of 26.
- A sale or limited-time banner: 13 of 26 (New Year / holiday week).
- "Cancel / pause / skip anytime" wording on the page: 16 of the 18 subscription-default pages read today (not found on Ritual and Estroven by text search).

**Best-in-class:**
- Longest guarantee: Primal Queen, 365 days (with return-at-her-cost and latest-order-only conditions).
- Easiest guarantee: Ferritin Fish product page (full refund or replacement, no return) and MyPause (V "Opened and part-used products are covered.") and Glov (V "even if you've used it").
- Biggest front-loaded first order: Primal Queen (1 of 3 bags free + 3 gifts, stated value $93); Happy Aging ($64 of gifts on a 3-month plan); Pique ($110 starter kit).
- Lowest-friction funnel: Primal Queen and Happy Mammoth landers go from page to checkout in one click (2 steps).
- Only offers built around a no-subscription first purchase: Ferritin Fish (V "Buy once. No subscription"), Thorne, Happy Mammoth, O Positiv.
- Clinics: Winona is the only one with a free first visit and a public price list; Midi is the only one leading with insurance.

**Nobody offers (0 found):**
- 0 of 26 product pages make tiredness or energy the outcome named in the guarantee. (Closest: MyPause V "No results in 60 days? We’ll refund you!"; Beam V "Feel balanced hormones in 30 days or your money back.")
- 0 of 26 product offers include a blood test or any way to check a cause of the tiredness before or with the product. (Tests are sold apart: Mira $186.75, Everlywell $249, Joi panel from $99.)
- 0 of 26 pair a guarantee longer than 90 days with "keep it, no return".
- Few lead with exhaustion. Of 23 page titles captured for perimenopause- or menopause-named products, 1 is about exhaustion (Ferritin Fish advertorial, V "…for Perimenopausal Women Running on Empty"). Two more pages read by curl open on tiredness: Haima's problem block starts V "Fatigue." and Primal Queen's /pages/tiktok headline starts V "For Low Energy" (that page says perimenopause once). "Energy" appears in 4 of the 23 titles (Ferritin Fish, NNABI V "Perimenopause Supplement for Sleep, Mood & Energy", Estroven V "Stress Relief & Energy Boost", Better Body inergyPLUS V "Best Menopausal Support and Energy Booster Supplement"). The other 19 titles lead with the product name, hormone balance, hot flashes, weight or mood.
- 0 of 5 priced clinics show a money-back promise.
- 0 of 7 clinic home pages read make tiredness the headline reason to book; "Low energy" / "Fatigue" is one entry in a symptom list (Midi, Winona, Gennev) or one rotating hero word (Evernow).

Other counts that shape the picture:
- Guarantee conditions that shrink the promise, found in policy text: 11 of 26 (Primal Queen, Needed, Happy Mammoth, O Positiv, Happy Aging, Perelel, NNABI, Avantera, Better Body, Elix, Ritual).
- Multi-month supply pre-selected: 7 of 26 (Primal Queen, Needed, 'Pause Life, Bonafide, Happy Aging, Better Body, Timeline).
- Free gift with first order: 10 of 26.
- Countdown clock or sell-out claim: 3 of 26 (Primal Queen, O Positiv, Ferritin Fish).
- Entry pop-up with a discount or gift: 7 of 26 (Needed, O Positiv, Estroven, WelleCo, Happy Aging, Perelel quiz, MenoLabs code bar).
- Order bump at cart or checkout: 6 of 26 (Ferritin Fish shipping protection $4.95; Elix SavedBy $4.47; Mira returns $2.98; BGV checkout add-ons; MenoLabs 3-pack; Perelel subscribe upgrade).
- HSA/FSA app (Truemed) on the page: 11 stores (page sniff, INFERENCE that it is switched on).
- Sellers on the brief's list that are gone or not selling: Mixhers (closed, V), Wile (domain dead), Perry (directory, no product).

## Offer inputs for Step 2 (no product chosen — these are facts the offer must answer, not an offer)

1. **Problems the offer stack must solve** (each seen above): fear of a subscription she cannot leave (19 of 26 default to one; Primal Queen complaint themes); paying for 3 months before she knows it works (7 of 26); guarantees that vanish once the bottle is opened (11 of 26 carry conditions); price jump on the second order (Beam +39%, NNABI $59.40 → $99, Ritual $23.40 → $39); nobody helping her find out why she is tired (0 of 26).
2. **Guarantee gap:** the common promise is 30 days (11 of 19). The strongest printed number is 365 days but it costs her postage and only covers the last order. A promise that is long, covers an opened product, needs no return and names the result she wants is not on any page read.
3. **Natural bundles seen:** day + night pairs ('Pause Life Day+Night $66.50); multi + sleep/stress "plans" (Needed Plan $107/4 weeks; Midi "Brain Fog Bundle" $166.46); product + container gifts (Primal Queen jar and pill case; NNABI glass jar; Happy Aging jar); product + test is absent.
4. **Price points in use for a monthly perimenopause product:** drugstore $17–22; Amazon perimenopause brands $21–30; DTC capsules $30–54 a month on subscription with the cluster at $35–45 (Primal Queen $39, Ritual $39, 'Pause Life $40.50, Bonafide $40, MenoLabs $39.99, Needed $32–38, BGV $30–36); premium $59–119; first-order price is usually 25–42% under the renewal. A price to test belongs to Step 2; the data only says where the crowd is.
5. **Front-loaded subscription vs bundle vs pop-up (Offer Build reference types):** front-loaded subscription is the dominant type (Primal Queen, Needed, Bonafide, Happy Aging, Better Body, Timeline, Perelel); quantity bundles at Happy Mammoth, Glov, Ferritin Fish, Loaded Rush; first-order pop-up at Needed, O Positiv, Estroven, WelleCo.

## Tool log for this file
- playwright-skill: ✅ ran as a Node script on the installed Playwright (47 pages; 3 Cloudflare 429 checks today — Glov, Kindra, Womaness; Amberen 403; Mixhers closed; Wile DNS; O Positiv and Timeline checkouts not reached). The generic mode pressed a "Subscribe" button on the Midi home page with the email field empty; nothing was entered or sent.
- browser-use: ➖ not needed.
- Shopify `.js` / policies: 🔁 curl instead of firecrawl_scrape (public endpoints, cheaper).
- WinningHunter get_store_details: ✅ 3 this pass (primalqueen.com, thepauselife.com, thisisneeded.com); other stores use the earlier pass's 7 calls or the page sniff, labelled.
- WinningHunter search_landers: ✅ 2 calls (keyword "perimenopause"): first returned 0, second returned 6 landers, all Haima.
- Reddit: not used. No paid social provider used.
- Raw captures: /tmp/claude-0/s/723280983650/scratchpad/peri2/raw/A2/ (one folder per store: page text, screenshots, cart JSON, checkout text, walk log).
