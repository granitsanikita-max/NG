# Product hunt brief (shared by every lane) — 22 Dec 2026

You are one lane of a product hunt for a solo dropshipper who builds one small brand per product and sells with
Meta ads. He has little money, so the FIRST order has to make a profit after ad cost. Your job in this lane is to
FIND candidate products and bring back evidence. A later step verifies and ranks. Be a sceptic: a candidate you
cannot back with a tool result from this run is not a candidate.

## What a good candidate looks like (all must hold)
1. **Real problem.** It fixes something painful, embarrassing or limiting (pain, mobility, sleep, skin, body shame,
   leaks, an ageing parent, an old or sick pet). Not a novelty, not fashion, not decor, not a "nice to have".
2. **Physical product, not swallowed.** NO supplements, gummies, powders, drinks, vitamins or anything eaten.
3. **Proven.** Someone already sells this product type at real volume: a store with visible revenue or traffic, ads
   that have run 60+ days, a marketplace listing with thousands sold. Say who and show the number.
4. **Category not saturated.** The benchmark for "saturated" is hair loss: 12,636 Meta ads in Great Britain in 30
   days. A mid-crowded reference is "joint supplement": 1,349. We want product types with roughly under 400 ads in
   30 days in at least one of AU, GB or US, and no single brand owning the launch market. A crowded *angle* is fine
   if the product type itself still has room and a specific buyer nobody talks to.
5. **Margin.** Sells for US$60 or more (ideally $70–150), and one unit lands at the customer's door for 30% of the
   price or less. Target: at least US$45 left per order before ads. A cheaper product only counts if a natural
   bundle takes the order to $70+.
6. **Easy supplier.** One unit at a time, no minimum order, from a supplier that plugs into Shopify:
   AliExpress or CJ Dropshipping for devices and physical goods, or Selfnamed (EU private-label cosmetics, no
   minimum, about £10.50 a unit + £9.76 UK shipping) for creams. No sample orders, no minimums, no agents to email.
7. **Brandable.** One brand can be built around it: a clear buyer, a repeat purchase or a small product family.
8. **Markets:** Australia, UK, US, NZ, Canada, Ireland. English ads on Meta.

Buyers he has said yes to before: women 45–65, men 40–65, adult children of an ageing parent, owners of big or old
dogs, people with one specific condition. Products he said yes to: a skin-fold rash cream, a men's compression
tank, a women's anti-snoring mouthpiece, a stand-assist cane, a full-body dog lift harness, a peptide face cream
positioned against clinic injections.

## Already tried or already reviewed — do NOT bring these back
hand rehab / robotic glove · face stick or anti-ageing face cream · menopause joint cream or joint supplement ·
pheromone perfume · tallow balm · TENS / EMS pods · magnesium cream · dog lift harness · stand-assist cane ·
snoring mouthpiece · men's compression tank · skin-fold (intertrigo) cream · intimate/arousal serum ·
women's cardholder · dental appliance / retainer cleaner · scalp scrub · back or sciatica belt · collagen ·
prostate supplement · creatine · personal safety alarm · dog cooling mat · neck pillow · vibrating alarm watch ·
parasite cleanse · sinus mask · vitamin C face serum · menopause hip wrap · anything for hair loss.

## Rules for evidence
- Every number you report must come from a tool result in this run. Write where it came from (tool + query + date
  window). If a figure is the tool's estimate (revenue, traffic), call it an estimate.
- If you could not check something, write "not checked" and why. Never fill a gap with a guess or with memory.
- Count ads the same way every time: WinningHunter `search_facebook_ads`, `searchkeyword: "adtext"`, one `country`,
  `last_seen_from: "2026-11-22"`, `last_seen_to: "2026-12-22"`. The response field `total` is the ad count
  (`total_relation: "gte"` means "at least"). Results are large and get saved to a file; read `total` and the
  advertisers with a short Python script (`python3 -I`), do not paste raw results into your context.
  Useful ad fields: pageName, link, started, lastSeen, countries, total_active_ads_on_page, shopify_productprice,
  shopify_currency, copy.
- Do not invent product names, store names or URLs. Copy them from results.

## Tools (load schemas first with ToolSearch `select:<name>,<name>`)
- WinningHunter (Meta ads, Shopify stores, markets, TikTok Shop): `mcp__WinningHunter__search_facebook_ads`,
  `find_winning_products`, `search_shopify_stores`, `get_store_details`, `get_store_top_ads`, `search_markets`,
  `get_market`, `list_market_products`, `list_market_stores`, `search_tiktok_products`, `search_exploding_topics`.
  Keep it under about 120 WinningHunter calls for your lane.
- Firecrawl: `mcp__Firecrawl__firecrawl_search`, `firecrawl_scrape`, and `alexandria_library_read` for typed data.
  Alexandria providers that work here: `aliexpress-com` (`products/search` with a ship-to `country`, `products/product`),
  `amazon-com`, `amazon-co-uk`, `amazon-com-au` (`products/bestsellers`, `products/search`, `products/product`).
  Read a capability's contract first: `mcp__Firecrawl__alexandria_library_search` with
  `cat /library/shopping/aliexpress-com/products/search.md`.
- Shopify stores often expose `https://<store>/products/<handle>.json` and `/products.json` for prices (use curl).
- Never log in anywhere, never place an order, never enter personal details, never try to get past a bot check.
  Do not send the client's name or email to any service.

## What to hand back
Write your full notes to `/tmp/claude-0/-home-user-NG/7e294311-f113-54e1-bb5f-02ca3c896260/scratchpad/hunt/lane-<N>.md`
and return ONLY this, as your final message:

A table of your best candidates (aim for 8–12; fewer is fine if that is all that holds up; never pad), one row each:
`product type | the problem it fixes | proof it sells (who, number, source) | who sells it + price | ad count GB / AU / US (30d) if you counted | cheapest single-unit source + landed cost if you checked | the buyer or angle nobody seems to own | biggest doubt`

Then: "Rejected and why" (one line each, max 15), and "Not checked" (what a verifier still has to confirm).
