# E-audit: Kakiyu's main US landing page
**Page:** https://kakiyucare.com/products/kakiyu-persimmon-soap, read 23 Dec 2026 [S1]. All quotes VERBATIM from that page unless marked.

**Why this page:** Kakiyu had the most November visits of the five rivals (216,401, about 89-98% US; DATA). 17 of 20 Kakiyu ads sampled land here; the other 3 land on `/pages/is-your-persimmon-soap-real-v2`. Swarva is close behind (196,491, 92% US).

**Tools:** Playwright with an iPhone 14 profile and 1440px desktop. Files in `audit/`: `kakiyu-desktop-fold.png`, `kakiyu-desktop-full.png`, `kakiyu-mobile-fold.png`, `kakiyu-mobile-full.png`, `kakiyu-mobile-contact.png`, plus page text. Nothing was added to the cart.

## Section by section
| # | Section | What it says | What is weak (visible on the page) |
|---|---|---|---|
| 1 | Top bar | "Holiday Sale · 60% OFF + FREE GIFTS", countdown | Bundle savings shown are 33%, 50% and 58%. No bundle shows 60%. |
| 2 | Scrolling strip | "RATED 4.8 BY 100,000+ CUSTOMERS" | The review widget lower down shows **4.3 from 695 reviews**. |
| 3 | Hero image | "ENDS AGING ODOR · 90%+ EXTRACT · SOFTENS SKIN · JAPANESE METHOD" | "90%+ extract" reads as 90% of the bar. The linked page says it is an extract "certified at over 90% tannin", which says nothing about how much is in the bar. |
| 4 | Headline and price | "Eliminates the stubborn aging odor that regular soap can't remove." "$12.45 Per-bar" | Absolute claim with no study beside it. The large price is the 8-bar rate; order totals are not shown on the bundle cards. |
| 5 | Bundles | 2 bars $19.95 each, 4 bars $14.95, 8 bars $12.45 | No single bar on the cards. A cautious first buyer starts at about $39.90. |
| 6 | Subscription | "Harvest Reservation. Save 20%" | **Ticked by default** (`aria-checked="true"` on load). The comparison table then claims "No Subscription Traps". |
| 7 | Gifts | Soap dish, pouch, travel tin | Headline "FREE GIFTS IN EVERY BUNDLE", next line "Unlock all three with Full Season". |
| 8 | Add to cart | "ADD TO CART / TRY IT FREE FOR 60 DAYS" | On the phone it sits 1,615px down a 664px screen, about 2.4 screens. The buyer is charged today; the FAQ says so ("Your card is charged today"). |
| 9 | Scarcity | "2025 Harvest Stock · 87% claimed" | It is December 2026. The page also says "Fewer than 50,000 bars" per harvest while claiming 100,000+ customers. |
| 10 | Mechanism | "It is not your hygiene. It is a compound called nonenal." Greasy-pan comparison | Clear and kind; the strongest section. But "Regular soap does the same thing with this oil" has no source, and soap is what removes grease from a pan. |
| 11 | Origin story | "Why nobody makes it like Kakiyu." One harvest a year | Does not say where the bar is made. "Japanese method" is not "made in Japan". |
| 12 | Testimonials | Margaret 61, Diane 58, Robert 67, Elena 62, Janet 67, Christine 71 | Janet's story matches Swarva's "Janet R." (67, grandmother's house, "as a precaution", "My daughter says I smell wonderful", "total peace of mind"). Do not treat either as customer evidence. |
| 13 | Comparison table | Kakiyu against persimmon soap, normal soap, body wash | Kakiyu gets every tick and there is no test behind any row. "Moisturizes Mature Skin" is crossed for all other persimmon soap. |
| 14 | Ingredients | Tannin, shea butter, olive fruit oil, glycerin | Only "four ingredients"; no full ingredient list on the page. |
| 15 | Guarantee | "Try it free. Pay only if it works." | It is a refund, not a trial. Good terms though: no forms, no return shipping. |
| 16 | FAQ | Smell, bar life, men, sensitive skin, delivery | "Free shipping on the multi-bar deals" conflicts with the shipping policy: "United States $4.99 tracked or $7.99 priority tracked" [S2]. |
| 17 | Delivery | "you are reserving a bar from the next one" | Policy says 7 to 15 business days [S2]. Neither time appears near the button. |
| 18 | Live reviews | 4.3, 695 reviews | One of the five newest says "No comment on my body odor so far" and another that "you have to work it to get a lather". |

Outside the page: a Kakiyu ad running since 16 Sep 2026 is captioned "We do not sell on Amazon", while its own page says it has "the Kakiyu Care Store on Amazon US" [S3].

## What works and is worth learning from
1. Removes blame first ("It is not your hygiene").
2. Explains why she has not noticed ("You cannot smell it on yourself").
3. Tells her where to wash: behind the ears, back of the neck, chest, back.
4. One benefit is about closeness: "Hug your loved ones with complete confidence".
5. The linked page tells her how to check any bar at home.

**So What → do this:** Beat Kakiyu on honesty, which is visible and cheap to do: one-time purchase by default, real order totals, one rating that matches the reviews, full ingredient list, delivery time beside the button. Do not copy its claims, story or testimonials.

## Sources
- [S1] https://kakiyucare.com/products/kakiyu-persimmon-soap
- [S2] https://kakiyucare.com/policies/shipping-policy
- [S3] https://kakiyucare.com/pages/is-your-persimmon-soap-real-v2
