# Supplier-first skincare hunt — 23 Dec 2026

Client: solo dropshipper, Meta ads, Shopify. Holds NO stock, orders no samples, no minimum orders. Little cash.
Four earlier sweeps found good problems that then died on sourcing (latest: a seborrheic-dermatitis serum no no-stock
supplier can make). So this hunt runs the other way round: START FROM WHAT CAN BE SHIPPED TOMORROW, then find where
buyers are already paying for that exact kind of product.

His rules, in his words:
- "we already want a product that people want, and we just gotta sell it to them" — the market must ALREADY buy this
  product type. Never "a made up market that you think will like it".
- "actually a proven product, but not too saturated" (his benchmark for too saturated: hair loss, GB 12,636 ads/30d).
- "I don't reckon we can compete on price."
- It must solve "an actual problem, like a real problem". The product must honestly help.
- He is sick of dropship staples and of hearing the same products. Never bring back: anti-ageing face/neck/eye creams
  (he already runs one), tallow, castor oil, kojic/turmeric soap, magnesium creams, lash/brow serums, hair growth,
  wrinkle patches, men's concealer, pheromone perfume, anything LED/device, pets, seborrheic dermatitis / dandruff,
  keratosis pilaris, strawberry legs, chest/décolleté cream, bald-head kit, beard growth, lip plumper.
- Money: about £48 (UK) or US$60 (US) left per first order before ads. With these suppliers that means a 2–3 product
  kit sold at roughly £80–100 / US$100–120, so the market must already pay that for a kit or routine.

Read first:
- /home/user/NG/scratch/skincare-hunt-2026-12-23/skin-supplier-actives.csv — 222 products (Selfnamed 125, Blanka 52,
  Supliful 45) with price, size, full INCI, fragrance flag, stock flag, ships-to.
- /home/user/NG/scratch/skincare-hunt-2026-12-23/skin-lane-2.md — supplier terms, shipping, bundle maths.
- /home/user/NG/scratch/skincare-hunt-2026-12-23/skin-problem-counts.csv — Meta ad counts already taken for 97 skin
  keywords (reuse, do not recount).
- /home/user/NG/scratch/product-hunt-2026-12-22/BRIEF.md — evidence rules, WinningHunter ad-count method, tool notes.
- /home/user/NG/scratch/product-hunt-2026-12-22/lane-7.md — an earlier Selfnamed catalogue pass (do not repeat its picks).

Evidence rules (strict): every number, price and quote comes from a tool call in this run, with source. WinningHunter
store revenue is an ESTIMATE; label it. A brand's own numbers are "their claim". Unchecked things go under "Not
checked". Mark your own inferences. Do not get round bot checks or logins. Do not sign up, order or pay.

A candidate must have ALL of:
1. A named supplier product (or 2–3 product kit) that exists today, is in stock, and whose ingredient list genuinely
   suits the job (say where the key ingredient sits in the list; a trace at the end does not count).
2. Proof the market already buys that product type at a price that supports the kit: at least two unrelated DTC
   sellers with real size (revenue estimate, 60+ day ads, big review counts) or strong Amazon monthly sales at £30+/$40+.
3. Meta ads for the plain keyword under roughly 600 in the launch country, with no single brand owning page 1.
4. Kit maths with real supplier prices and shipping that leaves £48 / US$60 at a price competitors already charge.
5. A reason to buy from us that is not price, taken from complaints about the current sellers (quote them with URLs).
6. Safe wording: a cosmetic claim, not a medicine claim.

Hand back a ranked table of candidates that pass all six (3 real ones beat 8 padded), each with: supplier products +
unit prices, the buyer who already buys (from seller ads and reviews, not your guess), sellers + prices + proof, ad
counts, kit maths, the non-price edge with quotes, biggest doubt. Then "Close misses (rule failed)", "Not checked".
If nothing passes, say so plainly. Write notes to /tmp/claude-0/s/723280983650/scratchpad/sf/<lane>.md
