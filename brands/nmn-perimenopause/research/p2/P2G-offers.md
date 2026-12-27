# P2G — Offers not walked before (gap-fill for playbook §15)

**Scope:** one problem, no product of ours. US women in perimenopause who are exhausted. Same block format as `P2A2-offers.md`.
**All pages read 27 Dec 2026**, in a New Year sale week (most stores had a sale banner up).
**Tags:** V = VERBATIM (page opened, text copied) · D = DATA (tool or page feed) · I = INFERENCE · NOT PROVEN = looked, not found.
**How walked:** headless Playwright (product page → add to cart → cart → checkout; stopped at the payment step; nothing typed, nothing submitted). Shopify feeds (`/products/<handle>.js`) and `/policies/refund-policy`, `/policies/shipping-policy` read with plain curl. "Apps (page sniff)" = app names found in the page's own scripts. Post-purchase upsells cannot be seen without ordering.
**Which sellers:** SPNutrition (named in the task) plus the next 10 advertisers by active ads in `P2A-longlist.md` that had no block in `P2A2-offers.md`: Frøya Organics 10,293 · mindbodygreen 2,687 · Elavate 2,574 · Pridola's Design 2,300 · Megelin 1,882 · The Collagen Co. 1,872 · Neubrain 1,573 · Arctic Goddess 1,571 · BrickHouse Nutrition 1,467 · IM8 Health 1,384. Haima (6,651 active ads) is added because P2A2 listed it as "Not walked".
**Read this first:** ranking by active ads pulls in big advertisers whose ads reached the perimenopause searches in lane A1, not sellers of a perimenopause-tiredness fix. Of the 12, only Haima, the IM8 menopause lander and Arctic Goddess speak to menopause on the page. **None of the 12 leads its product page with tiredness.** Active-ad counts show how much is running, not profit.
**Buyer label:** PERI = page names perimenopause · MENO = names menopause only · GENERAL = names neither. Word counts are counts on the captured page text.

---

## A. Sellers whose page speaks to menopause

**1. Haima — hematite bracelet** · MENO (peri 2, meno 9, tired 3, fatigue 3, energy 12, exhaust 2, sleep 12)
- Pages: https://myhaima.com/products/haima-bracelet (every one of the store's top 10 ads lands here, D WinningHunter `get_store_top_ads`)
- Page type and steps: product page → cart page → checkout. 3 steps.
- One-time: V "ADD TO CART — $39.90" (V "$39.90 $79.90"). No subscription.
- Pre-selected: 1 bracelet, colour Original. Cart line V "Haima Hematite Bracelet | Your Natural Menopause Solution" × 1 = $39.90.
- Ad vs cart: ads say V "1+1 FREE TONIGHT" and "buy one get one free two bracelets for $39.90" (image text and video transcript, see `P2G-creatives.md`). The cart shows quantity 1 at $39.90 with no second line. How the second bracelet is delivered: NOT PROVEN.
- Gifts: none in cart. Cross-sell on page V "BEST VALUE · 2 SURPRISES Christmas Gift Bundle $79.90 $338.50 SEE THE BUNDLE"; second product V "$19.90" (Jojoba Ritual Oil, D WH).
- Guarantee — page: V "30-day money-back guarantee" · V "If you're not satisfied, we offer a 30-day return guarantee. Just reach out at contact@myhaima.com."
- Guarantee — policy (https://myhaima.com/policies/refund-policy, V "Last updated: May 2026"): V "The product must be unused, in its original packaging, and in the same condition in which you received it. Hygiene products, opened items, or personalized products are not eligible for return" · V "Return shipping costs are the responsibility of the customer unless the product arrived defective". **Mismatch:** the page promises money back if not satisfied; the policy takes back only unused items, at her cost.
- Shipping: page V "Order before 5PM → ships today." Policy V "The estimated delivery time is 6 to 12 business days from order confirmation." Cost at checkout NOT PROVEN (Shop Pay page failed to load: "Something went wrong").
- Urgency: V "HOLIDAY SEASON · STOCK IS LIMITED, NEXT RESTOCK IN JANUARY" · V "Restocks aren't guaranteed".
- Proof on page: V "1,246 reviews" with 5 stars 811 (65%), 4 stars 435 (35%), and 0 reviews at 3, 2 or 1 star (brand-hosted; a zero low-star count is not believable as an unfiltered feed — I).
- Bumps/upsells: none seen before checkout. Post-purchase NOT PROVEN (AfterSell is installed — I: likely a post-purchase offer).
- Apps (page sniff): aftersell, klaviyo, okendo, loox, judgeme, yotpo, kaching, intelligems, triplewhale, shop_pay.
- Size (D, WinningHunter `brief_competitor`, Nov 2026 — includes Black Friday): 102,848 visits (Oct 24,508; Sep 1,583), US 92.12%; est. revenue $650K–1.3M / 30 days; 6,432 active ads.
- Weak: a jewellery item sold on an iron-"flow" claim; 6–12 business days delivery against "ships today"; refund only if unused; reviews show no rating under 4.

**2. IM8 Health — Daily Ultimate Essentials (menopause lander)** · MENO (peri 1, meno 7, tired 0, fatigue 0, energy 10, sleep 6)
- Pages: https://im8health.com/pages/menopause?view=menopause-nov3
- Page type and steps: long sales lander with buy box → checkout. 2 steps. Pop-up after ~13 s: V "Try your luck — Match 3 cards to see what you win." (game pop-up).
- One-time: V "One-Time Purchase · Billed $112.00 USD once · $3.73 USD / SERVING".
- Pre-selected: subscription V "30-Day Supply SAVE 20% $89 $112 /mo · Billed $89.00 USD every 4 weeks · $2.97 USD / SERVING". Checkout V "Recurring subtotal $89.00 every 4 weeks".
- Gifts: V "FREE Christmas Welcome Kit (US$123 in value)"; the same page also says V "free Welcome Kit (US$87 value)". Checkout lines: V "WELCOME GIFT (-$45.00)", V "WELCOME GIFT (-$25.00)", V "TOTAL SAVINGS $70.00". Three different gift values on one path.
- Guarantee — page: V "30 full days to experience the difference. If you don't feel it, you get a complete refund, no questions asked."
- Guarantee — policy: V "Every eligible first order is backed by our money-back guarantee: 90 days on quarterly plans and 30 days on monthly plans and one-time orders from delivery." First order only.
- Shipping: V "Your first box ships free"; policy V "Shipping is free on every IM8 subscription to all 46 countries and regions we ship to." US 4 to 6 business days from dispatch.
- Urgency: V "LIMITED OFFER — Save 20% and get a free Welcome Kit".
- Proof: V "4.8 22,104 reviews" · V "Rated 4.5 / 5 based on 2,210 reviews on Trustpilot" · claim V "16+ supplements can be replaced with a single serving, from $2.97 a day".
- Apps (page sniff): rebuy, skio, klaviyo, triplewhale, northbeam, trustpilot, truemed, shop_pay, afterpay, klarna, gorgias.
- Weak: $89 a month; tiredness and fatigue never named on the menopause lander (0 and 0); guarantee covers the first order only.

**3. Arctic Goddess — "Ancestral Waist & Thighs Slimmer for Mature Women"** · MENO (meno 5, fatigue 1, energy 9, sleep 4)
- Pages: https://arcticgoddess.com/products/ancestral-waist-thighs-slimmer-for-mature-women · quiz https://arcticgoddess.com/pages/hormone-quiz
- Page type and steps: product page with bundle picker → cart → checkout. 3 steps. Quiz funnel also runs: V "LET'S BUILD YOUR HORMONE PLAN — What is your age? … Question 1 of 9" (not answered).
- Bundles: V "STARTER ORDER 1 Jar $125 $74" · V "MOST POPULAR 🔥 Buy 2 Jars, Get 1 FREE $250 $124 $62.50/jar 🎁 1 FREE GIFT" · V "BEST VALUE 🔥 Buy 4, Get 1 Free + 2 Free Gifts $500 $199 $50.00/jar 🎁 3 FREE GIFTS".
- Pre-selected: Buy 2 **and** subscription. Cart line V "Deliver every 48 days" $124.99 with a free jar (−$125.00). Page V "First shipment: 72-day supply. Then 2 jars every 48 days with 34% off. Cancel anytime." · V "$164 Refill Ships Every 48 Days". Checkout V "Renews automatically at your cart total until you cancel."
- Gifts: pop-up V "New Year Sale! Free gifts worth up to $203" and V "+$213 In Free Gifts. Plus An Extra 10% Off." (two values).
- Guarantee — page: V "30-DAY MONEY-BACK GUARANTEE" · V "If it doesn't work for you, you're fully covered. Less than 2% of customers ever ask for a refund".
- Guarantee — policy: V "We have a 30-day return policy, which means you have 30 days after receiving your item to request a return." The policy still carries template text: V "returns will need to be sent to the following address: [INSERT RETURN ADDRESS]". Shipping policy page: 404.
- Shipping: V "FREE SHIPPING ON BUY 2 & BUY 4" · V "🚚 Order now and it ships first thing Monday".
- Urgency: countdown V "NEW YEAR SALE ENDS IN:" · V "SAVE 50%".
- Proof: V "Real Reviews From 49,581+ Customers".
- Same operator as Frøya (I): cart line properties carry `_froya_promo_id`, the same promo field as Frøya Organics' cart.
- Apps (page sniff): klaviyo, okendo, loox, yotpo, intelligems, shop_pay.
- Weak: sells weight, not tiredness; first order is a 72-day subscription at $124.99; return policy is an unfinished template.

---

## B. Sellers that reach this buyer through ads but do not name perimenopause or menopause on the page

**4. SPNutrition — Maximum Absorption Magnesium Bisglycinate Gummies** · GENERAL (perimenopause 0, menopause 0, tired 4, fatigue 0, energy 7, exhaust 2, sleep 42, "3am"/"3 am" 14)
- Pages: https://spnutrition-us.com/products/maximum-absorption-magnesium-bisglycinate-gummies · ad landers (D, WH top ads): /pages/magnesium-deficiency, /pages/advertorial-magnesium, /pages/consumer-tested-men-listicle
- How read: in the headless browser the product and advertorial pages showed V "Access Restricted — For security reasons, using browser developer tools is not permitted on this site." That was not worked around. The public page source and product feed loaded by plain curl (status 200), so bundles, guarantee wording and word counts below come from the page source (D/V). Cart and checkout were reached by the store's public add-to-cart address with the default variant. The advertorial and listicle landers were not read.
- Page type and steps: product page with bundle widget → cart drawer/cart → checkout. 3 steps.
- Bundles (D, product feed): "Buy 1 Bag" $40.00 (compare $50.00) · "Buy 2 Bags" $80.00 ($100.00) · "Buy 3 Bags" $120.00 ($150.00).
- Pre-selected (D, widget config in page source): V "Get 3 Bags + Free Gift — 3 Months Supply", badge V "Most Popular", with V "Free D3 + K2 Gummies", V "Free & Fast Shipping", V "90-Day Money Back". Widget text V "74% of customers get 3 bags".
- Subscription default (D): every deal bar has `sellingPlanEnabled: true` and `"subscriptionMode":"always-subscription"`; the one-time choice is labelled V "Buy Once - No Savings and Gifts". So the page opens on 3 bags, on subscription. (The default-variant cart I reached without the widget was 1 bag, one-time, $40.00 — that is the feed default, not what a shopper sees first.)
- Gifts: V "Holiday Sale: Buy 3 Magnesium Bags Get Free D3 + K2".
- Guarantee — page: V "If you don't feel a real difference within 30/60 or 90 days, email us and we'll refund every penny" · V "If you don't sleep better, feel calmer, or notice a difference — just email us and we will refund you*" · V "Less than 2% of customers claim our Money Back Guarantee". Ad line (D, WH top ad): "Last month we received 1,140 refund requests…".
- Guarantee — policy (https://spnutrition-us.com/policies/refund-policy): V "We have a 30/60/90-day refund policy, which means you have 30/60/90 days after receiving your item to request a refund based on the variant you choose (1/2/3 bags of magnesium) and return it." · V "To be eligible for a refund, your item must be in the same condition that you received it, unworn or unused, with tags, and in its original packaging." **Mismatch:** the page says just email us; the policy says return it, unused.
- Shipping: cart V "Spend $10.00 more and receive Free Shipping"; policy V "Shipping cost: $6.99 for orders below $50 USD." · V "USA Shipping : 3 - 5 Business Days". One bag ($40) pays $6.99; two bags or more ship free.
- Urgency: checkout V "Your items are reserved for the next 10 minutes".
- Bumps/upsells: cart V "Frequently bought together": Probiotic Gummies $19.99, D3 + K2 Gummies $19.99. Checkout bumps V "Save Up To 50% And Complete Your Routine": V "SPNutrition D3 + K2 Gummies (90 Day Supply) $29.99 $60.00", V "x3 Magnesium Lotion with Arnica (For Feet Before Bed) $29.99 $60.00". Duplicate storefronts add V "Shipping Protection" $3.99–4.99 (D, WH `find_similar_shops`).
- Message on page: V "Unlike regular magnesium, SPNutrition breaks the cortisol loop that's keeping you up at 3am" · V "That wired-but-tired feeling — exhausted all day, but the moment your head hits the pillow your brain starts replaying every conversation". Proof V "Rated 4.8 Excellent 12,470+ Reviews".
- Apps (page sniff): klaviyo, okendo, loox, judgeme, yotpo, kaching, upcart, funnelish, gempages, triplewhale, trustpilot, shop_pay.
- Size (D, WinningHunter `brief_competitor`, Nov 2026 — includes Black Friday): 1,657,287 visits (Jun 164,965), US 72.27%, AU 10.94%, VN 5.13%; est. revenue $9.0M–15.5M / 30 days; AOV $44.92. Ads run from 15 pages; the brand page has 577 active ads, persona pages more (Alice Williams 3,378; Wellness Tips 2,201; Jacob Nash 985).
- Weak: never names perimenopause or menopause; sells sleep, with tiredness as a by-product ("exhausted all day"); page guarantee and policy disagree; opens on a 3-bag subscription; five look-alike storefronts (owner country NZ, D).

**5. Frøya Organics — The Complete System for Mature Women's Skin** · GENERAL (menopause 1) — skincare, not a tiredness product
- Pages: https://froyaorganics.com/products/the-complete-system-for-mature-women-s-skin
- Page type and steps: product page → cart → checkout. 3 steps. Pop-up after ~13 s: V "WANT 46% OFF? Pick your biggest concerns & save extra!" (decline button V "I want to pay full price").
- One-time: $200 list. Gift ladder shows one-time thresholds $137+ / $169+ / $202+.
- Pre-selected: subscription V "40-Day Supply SAVE 40% $200 $119 /mo · $119 billed on your first order · $2.98/ DAY · $139 every 40 days after (30% off) · FREE welcome kit ($68 in value)". Cart $119.25 V "Deliver every 40 days". Checkout V "By continuing with your payment, you agree to the future charges listed on this page and the cancellation policy".
- Gifts: V "🎁 NEW YEAR'S SALE: UP TO 3 FREE GIFTS" · V "Spend $105 on subscription (or $137 one time) to unlock your first FREE gift"; cart added a Massage Balm ($39 → Free).
- Guarantee — page: V "BETTER SKIN IN 60 DAYS MONEY-BACK GUARANTEE" · V "Use it daily. If your skin hasn't improved, we refund you."
- Guarantee — policy: V "We have a 30-day return policy, which means you have 30 days after receiving your item to request a return if unopened." · V "You will also have to cover the cost of the return shipping." · V "Only first orders are eligible for return." **Mismatch:** 60 days used on the page; 30 days unopened in the policy. (A separate /pages/guarantee exists; not read.)
- Shipping: V "Free US shipping on $40+ orders" · V "US orders ship from our Florida warehouse and usually arrive in 3 to 5 days".
- Apps (page sniff): aftersell, klaviyo, okendo, loox, judgeme, yotpo, junip, intelligems, octane_quiz, trustpilot, shop_pay.
- Weak for this buyer: sells skin. Largest advertiser on the list (10,293 active ads) but not a rival for tiredness.

**6. mindbodygreen — magnesium+ rest & recovery** · GENERAL (menopause 0, sleep 62, tired 1, energy 2)
- Pages: https://shop.mindbodygreen.com/products/magnesium-rest-recovery · ad lander https://shop.mindbodygreen.com/pages/lp-magnesium-listicle (V "Why doctors recommend magnesium+ for long-term sleep challenges*")
- Page type and steps: listicle lander with buy box, or product page → cart → checkout.
- One-time: V "One Time Purchase $49.99 + shipping".
- Pre-selected — product page: V "3 Month Supply $119.98 every 90 days · 3 boxes • 90 servings · Free shipping · SAVE 20% · $50 $39 /mo". Others: V "$224.96 every 180 days SAVE 25%", V "$44.99 every month SAVE 10%".
- Pre-selected — listicle lander: V "3 Month Supply $107.98 every 90 days FREE shipping SAVE 28% $50 $36 /mo"; V "$202.46 every 180 days SAVE 32%"; V "$40.49 every month SAVE 19%". The lander is cheaper than the product page for the same plan.
- Gifts: none. Discount pop-up with timer V "you've unlocked 10% off"; code V "FIRSTSUBSCRIPTION15".
- Guarantee — lander: V "If after 30 days you don't experience improved sleep, we'll refund your investment. No questions."
- Guarantee — policy: V "we offer a 30-day money-back guarantee on one-time purchases and first month subscription purchases." · V "you will receive a full refund within 5-7 business days after we receive the product, less the cost of return shipping and handling." · V "returning your order to us does not cancel your subscription." "No questions" on the page; return it at her cost in the policy.
- Shipping: free on subscriptions; one-time cart showed V "Shipping Free" at $49.99 on the day.
- Claim: V "patented ingredients clinically shown to support 84+ minutes of extra sleep.*"
- Walk note: the buy button did not add in the headless browser; the public add-to-cart address put the one-time item in the cart ($49.99) and checkout loaded.
- Apps (page sniff): rebuy, skio, klaviyo, postscript, attentive, okendo, northbeam, wisepops, truemed, shop_pay, afterpay, postpilot.
- Weak for this buyer: a sleep product for everyone; first charge on the default is $107.98–119.98.

**7. Elavate — Multi Collagen Superblend** · GENERAL (menopause 4, energy 6)
- Pages: https://elavate.com/products/collagen (UK operator; country pop-up V "Welcome to Elavate! Please select your country United States / United Kingdom")
- Pre-selected: subscription V "Subscribe and Save: £39.00 per bag + FREE Gifts". US cart: $51.00 V "Delivered every 4 weeks" (V "$51.00 $64.00"). Quantity tiers 20% / 30% / V "MOST POPULAR" 45% / V "BEST VALUE" 50% off.
- Gifts: V "Multi Collagen Superblend + FREE Gifts (Worth £65)".
- Guarantee — page: V "If you do not see visible improvements within 90 days, simply email us and we'll give you your money back." · V "You don't even need to send the product back! Less than 1% of our users make a claim!"
- Guarantee — policy: V "The first 3 bags of your order are covered in full under the 90-day guarantee and do not need to be returned"; extra items V "will need to be returned to us unopened"; V "Return shipping costs must be covered by the customer - a label can be purchased cheaply at https://send.royalmail.com/". Page and policy agree for up to 3 bags.
- Urgency: V "BEST PRICE EVER + FREE GIFTS TODAY ONLY! 🎁" · V "WINTER SPECIAL SALE UP TO 50% OFF".
- Proof: V "4.8 from 39,367 reviews" · V "the UK's highest-rated collagen blend on Trustpilot".
- Shipping at checkout: NOT PROVEN (Shop Pay page failed to load). Page V "Ships Free Every 4 Weeks".
- Apps (page sniff): aftersell, loop_subs, klaviyo, okendo, loox, yotpo, gempages, intelligems, triplewhale, trustpilot, shop_pay, klarna, superfiliate.
- Worth noting: the strongest guarantee of the 12 — keep-the-product, 90 days, and the policy backs it.

**8. Neubrain — Smart Coffee + Free Starter Kit** · GENERAL (energy 16)
- Pages: https://drinkneubrain.com/products/smart-coffee-free-starter-kit
- One-time: $60.00 for a 30-day bag (D, cart via public add-to-cart address).
- Pre-selected: subscription V "Flexible Plan + Free Starter Kit $34.99 Total Bag ($1.17/serving)" (V "Save $25 · 30 Day Supply"). Others V "Save $60 $1.00/Serving", V "Save $132 $0.90/Serving BEST VALUE". Button V "$34.99 - TRY IT NOW".
- Gifts: free starter kit, V "+$135 VALUE".
- Guarantee — page: V "RISK-FREE GUARANTEE" · V "30-day guarantee".
- Guarantee — policy: refund only if V "made within 30 days of your order date", V "The order is your first order with Neubrain (subscription refills are not eligible)", V "You have not previously received a refund from us"; V "Annual plans, subscription refills, and orders placed more than 30 days ago are not eligible for refund." The clock starts at order, not delivery.
- Shipping: V "FREE SHIPPING"; policy delivery 3–7 business days.
- Urgency: V "HOLIDAY SAVINGS · UP TO 55% OFF + FREE GIFTS". Proof V "6,000+ 5-Star Reviews".
- Checkout: Shop Pay page failed to load; NOT PROVEN.
- Apps (page sniff): zipify, recharge, klaviyo, okendo, loox, yotpo, junip, upcart, pagefly, intelligems, triplewhale, trustpilot, shop_pay, gorgias.
- Worth noting: the only one of the 12 that sells energy outright (energy 16 on the page), at the lowest entry price ($34.99). It never mentions menopause.

**9. BrickHouse Nutrition — CreaTone (creatine for women)** · GENERAL (menopause 1, fatigue 1, energy 14)
- Pages: https://brickhousenutrition.com/products/creatone-creatine-for-women
- One-time: V "Buy once $69.95".
- Pre-selected: V "MOST POPULAR · Subscribe SAVE 10% $62.96 $69.95" · V "3% cash back, free gifts, and up to 25% off. See subscriber benefits". Cart: $62.96, V "1 month subscription with 10% discount".
- Guarantee — page: V "60-day money-back guarantee".
- Guarantee — policy: V "just send us the bottle and we'll refund you, no questions asked." · V "We must receive the canister within 60 days from the date of original purchase for the refund to be valid." The 60 days include delivery and return post.
- Shipping: V "FREE SHIPPING ON ALL U.S. ORDERS"; V "Ships in 3 to 5 business days"; policy USPS 5–8 business days.
- Proof: V "Rated 4.8 out of 5 stars Based on 151 reviews". A visible 1★ title on the page: V "I USED TO LOVE CREATONE, BUT THEY CHANGED THE FORMULA AND GIVE YOU LESS AND DIDN'T TELL SUBSCRIBERS!"
- Checkout: Shop Pay page failed to load; NOT PROVEN.
- Apps (page sniff): aftersell, klaviyo, postscript, attentive, okendo, loox, yotpo, replo, intelligems, triplewhale, truemed, shop_pay, afterpay, gorgias, postpilot.

**10. The Collagen Co. — HydraGlow (hydration sachets)** · GENERAL (menopause 4, energy 13)
- Pages: https://us.thecollagen.co/pages/hydraglow (ad lander)
- Page type and steps: lander with buy box → slide cart → checkout. Pop-up after ~6 s: V "New Year, New Glow — Match 3 cards to reveal your offer." (game pop-up).
- Pre-selected: one-time, V "2 PACKS | 20% OFF · 28 SACHETS · 32.00 USD → 25.60 USD each" = $51.20, tagged V "MOST POPULAR". Others: 1 pack 15% off; 3 packs 30% off V "BEST VALUE" V "FREE SHIPPING". Tick-box add-on V "Add Shaker & Save 25% 13.00 USD 9.75 USD".
- Guarantee — checkout: V "30 Day Money Back Guarantee".
- Guarantee — policy: V "If you're not satisfied with your first order, you can request a refund within 30 days of receiving it." · V "applies to your first order with The Collagen Co and is limited to one claim per customer." · V "We may ask you to return the product before your refund is processed."
- Shipping: V "ENJOY FREE SHIPPING ON ORDERS OVER $69" (the default 2-pack at $51.20 is under the line); V "Ships in 24 hours".
- Urgency: V "📢 SITEWIDE SALE | NO CODE NEEDED · UP TO 35% OFF".
- Apps (page sniff): upsellcom, recharge, klaviyo, okendo, yotpo, intelligems, triplewhale, northbeam, shop_pay, gorgias.

**11. Megelin — WrapLux laser/LED wrap** · GENERAL (fatigue 1, energy 1) — pain device, not a tiredness product
- Pages: https://megelin.com/products/megelin-wraplux-laser-led-wear-for-neck-shoulder
- One-time only: V "WrapLux $159.00" (was $299.00). Cart $159.00.
- Guarantee — page: V "60-Day Money Back" · V "60-Day Price Guarantee — Our lowest price of 2026, guaranteed. If it drops within 60 days, we'll refund the difference."
- Guarantee — policy: V "We will charge a restocking fee of 10% - 20% for non-product quality-related returns."
- Shipping: US free on orders of $98 and above. Checkout pre-lists V "Shipping protection ($4.03)".
- Urgency: V "2026 Christmas Sale · Lowest Price & Limited Gifts" with countdown V "ENDS IN". V "Accept HSA/FSA Payments".
- Apps (page sniff): reconvert, shop_pay, afterpay, klarna.

**12. Pridola's Design — muslin blanket** · GENERAL — home goods, not health
- Pages: https://pridola.co/products/muslin-blanket
- One-time only: V "MUSLIN BLANKET (BUY 1 GET 1 FREE)" $130.00 → $69.00. Cart $69.00.
- Guarantee — policy: V "You have 30 days from the date you receive your item to request a return." · V "All sale items and promotional offers are final sale. They are not eligible for refunds, only for store credit if they meet return conditions." Everything on the page was on sale that day.
- Urgency: V "🎄Holiday Sale - Up to 50% OFF" · V "High demand, only a few left in stock!"
- Checkout: Shop Pay page failed to load; NOT PROVEN.
- Apps (page sniff): skio, seal, klaviyo, okendo, loox, yotpo, stamped, kaching, gempages, intelligems, triplewhale, shop_pay, afterpay, klarna.
- Why it is on the list: 2,300 active ads matched lane A1's searches. It does not sell to the problem. Kept only so the selection rule is honest.

---

## Summary table

| Seller | Speaks to | Default pick (pre-selected) | One-time | Guarantee on page | What the policy says | Tiredness named on page |
|---|---|---|---|---|---|---|
| Haima bracelet | Menopause | 1 bracelet $39.90, one-time | $39.90 | 30-day money-back | Unused only; she pays return | tired 3, fatigue 3 (not the lead) |
| IM8 (menopause lander) | Menopause | Subscription $89 / 4 weeks | $112 | 30 days, no questions | First order only; 90 days on quarterly | 0 |
| Arctic Goddess | "Mature women" | Buy 2 get 1, subscription $124.99, then $164 / 48 days | 1 jar $74 | 30-day money-back | Template with "[INSERT RETURN ADDRESS]" | fatigue 1 |
| SPNutrition | Sleep, "wired but tired" | 3 bags + free D3/K2, subscription mode | 1 bag $40 (+$6.99 shipping) | 30/60/90 days, "email us" | Return it, unused, in packaging | tired 4, exhaust 2 (sleep 42) |
| Frøya Organics | Mature skin | Subscription $119 first, $139 / 40 days | $200 | 60-day money-back | 30 days, unopened, first order | 0 |
| mindbodygreen | Sleep | 3 months $107.98–119.98 / 90 days | $49.99 | 30 days, no questions | Return at her cost; first month only | tired 1 |
| Elavate | Skin, joints | Subscription $51 / 4 weeks | $64 | 90 days, keep the product | Same, up to 3 bags | 0 |
| Neubrain | Energy, focus | Subscription $34.99 first bag + kit | $60 | 30-day risk-free | First order, 30 days from order date | energy 16 |
| BrickHouse CreaTone | Women's strength | Subscription $62.96 / month | $69.95 | 60-day money-back | Bottle must arrive back inside 60 days | fatigue 1 |
| The Collagen Co. | Hydration, skin | 2 packs $51.20, one-time | 1 pack $32 list, 15% off (I: $27.20) | 30-day money-back | First order, one claim per customer | 0 |
| Megelin | Pain device | $159 one-time | $159 | 60-day money-back | 10–20% restocking fee | fatigue 1 |
| Pridola | Home goods | $69 one-time (2 blankets) | $69 | none on page | Sale items are final sale | 0 |

## What the 12 show (counts)

- **Subscription is the pre-selected choice at 8 of 12** (IM8, Arctic Goddess, SPNutrition, Frøya, mindbodygreen, Elavate, Neubrain, BrickHouse). One-time default at 4 (Haima, Collagen Co., Megelin, Pridola).
- **The page promise is looser than the written policy at 8 of 12** (Haima, SPNutrition, Frøya, mindbodygreen, Neubrain, BrickHouse, Megelin, Arctic Goddess's unfinished template). Page and policy agree at Elavate, and roughly at IM8 and Collagen Co. (first order only is stated in the policy, not next to the badge). Pridola shows no guarantee.
- **Gift ladders at 5** (SPNutrition, Frøya, Arctic Goddess, IM8, Elavate) plus Neubrain's starter kit. Stated gift values disagree with themselves at IM8 ($87 / $123 / $70) and Arctic Goddess ($203 / $213).
- **Game pop-ups ("match 3 cards") at 2** (IM8, Collagen Co.); quiz pop-up or quiz funnel at 2 (Frøya, Arctic Goddess).
- **Countdown or stock pressure at 7** (Haima, SPNutrition checkout timer, Arctic Goddess, Megelin, Pridola, Elavate "today only", IM8 "limited offer").
- **Tiredness as the lead promise: 0 of 12.** Neubrain leads with energy for everyone; SPNutrition leads with 3 a.m. waking and mentions being "exhausted all day"; Haima leads with belly weight and stuck iron.
- **Perimenopause named: 2 of 12**, both in passing (Haima 2 mentions, IM8 lander 1).
- Entry price to try once ranges from $34.99 (Neubrain, subscription) and $39.90 (Haima) to $159 (Megelin).

## What was not reached

- Shop Pay checkout pages failed to load ("Something went wrong") for Haima, Elavate, Pridola, Neubrain and BrickHouse → shipping cost at checkout NOT PROVEN for those five; shipping lines above come from the page or the policy.
- SPNutrition's pages refused the headless browser; read by plain curl instead. Its advertorial, "magnesium deficiency" and listicle landers were not read.
- Frøya's /pages/guarantee and its shipping policy (empty body), Arctic Goddess's shipping policy (404), mindbodygreen's shipping policy (empty body).
- Post-purchase upsells: not visible without ordering, at any store.
- No address, email or payment detail was entered anywhere, so tax and address-based shipping were not shown.

## Tool log for this file

| Tool | Use | Result |
|---|---|---|
| Headless Playwright (local) | 12 product pages → cart → checkout | 11 pages read; SPNutrition refused; 7 checkouts reached, 5 Shop Pay pages failed |
| curl | `/products/<handle>.js`, `/policies/refund-policy`, `/policies/shipping-policy`, SPNutrition page source | 200 on all refund policies; 3 shipping policies empty or 404 |
| WinningHunter `brief_competitor`, `get_store_top_ads`, `find_similar_shops` | Size and ad landers for Haima and SPNutrition | See `P2G-tools.md` |
| Firecrawl | not used for this file | 0 credits |
