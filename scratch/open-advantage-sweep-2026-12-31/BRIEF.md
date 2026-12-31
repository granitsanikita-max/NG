# Open-advantage sweep: which of these products can we enter with a real edge?
We are a small dropshipper (no stock, no minimum order, Meta ads, US$300 tests). We sell the SAME product as the rivals. The edge must come from WHO we sell to, WHICH problem we lead with, or WHICH country. Never "a better/changed product", never "more honest/trustworthy", never price.

## The model to copy (a real approved example)
Emberly's stitch book: 3K visits Jul -> 417K Nov; its store targets busy women glued to phones; nobody's store targeted US women who live alone (16M aged 50+). Proven product + big specific audience no store is built for + a problem the product really solves.

## A pass needs ALL of these
1. Proven: a rival store with 30K+ visits/month and 10+ active ads, not clearly past its peak (give Jun-Nov visits).
2. An opening of ONE type: (a) audience, (b) problem, (c) country.
3. The audience/problem is 5M+ people in the launch country (sourced number; bigger is better).
4. They already have the problem, talk about it and pay to fix it: at least 8 separate real threads/reviews from different people, with links and exact quotes. Not an audience you made up.
5. The product actually fixes that problem.
6. Works all year. No seasonal product or seasonal opening.
7. 3x or better on delivered cost, ideally selling at A$75+ (US$49+) for the main offer. Low-ticket is fine only if a bundle normally gets there.

## How to test an opening (do this properly; earlier runs called gaps "open" that were not)
- Read the homepage + main product page of the top 2-3 stores: who is it built for? Store targeting matters most.
- Then try to DISPROVE the gap: search ads for product words + audience/problem words, several phrasings (Meta `mcp__facebook__ads_library_search`, WinningHunter `search_facebook_ads` with short keywords, default relevance sort, last_seen 2026-12-01 to 2026-12-31). Open what matches. A keyword total is a loose match, not a count of rivals: say so.
- Country opening: compare active ads in the local language/country and local sellers, AND show demand there (local seller already growing, or searches/threads). An empty country with no demand is not an opening. Check Amazon/local shops only as context, never as a reason to drop.
- Generate at least 5 candidate openings per product, start from "what problems does this product physically solve and who suffers most?", then kill the weak ones. Reject gimmicks (left-handed cooks, bored cats were rejected as nonsense). If an angle is only an ad angle and not a whole audience a store could be built on, call it that.
- Words to use: "open" (looked hard, found nobody), "thin" (1-3 small sellers), "taken". "Not found" means not found in the searches you ran.

## Truth rules
Everything is sourced with a link or marked NOT PROVEN. No invented quotes, numbers or audiences. Label estimates. Tool visits/revenue are estimates. Do not drop a product for bad reviews, Amazon, rules or crowding by itself: give the workaround and rank it lower. Say plainly if a product has no opening; do not force one.
No bot-check/captcha bypass; stop at refusals. Do not use the AliExpress provider in Firecrawl's library. Costs: use search results/snippets and label them listing prices. No sign-ups, no messages to anyone, no purchases, no ad account actions. Keep the user's name and email out of every request.

## Tools
Load with ToolSearch. WinningHunter: search_facebook_ads, get_store_details (budget: about 25 WinningHunter calls for your lane). Meta ads_library_search needs client_conversation_id "Hq7Zp2LmX9aTc4RvB8nK", advertiser_job "creative_insights_and_ideas", scheduled_task_run false. Firecrawl search: lane "instant", domainTools false; Reddit via includeDomains ["reddit.com"]. Big results are saved to a tool-results file: parse with python3 -I. Ad grouping helper: python3 -I /tmp/claude-0/s/723280983650/scratchpad/r9/ads.py <files>. 6,478 saved stores: /tmp/claude-0/s/723280983650/scratchpad/r9/stores.json.
Earlier notes: ../product-hunt-round9-2026-12-31/, ../product-hunt-round8-2026-12-31/, ../product-hunt-round7-2026-12-29/, ../product-hunt-round5*/ (grep the product name first; do not redo what is there, but re-check anything you rely on).

## Hand back
Write lane-<letter>.md in this folder. Per product: visits by month, sellers and who each store targets, the 5+ openings considered and why each died, best opening (type, audience size + source, 8+ quotes with links, searches run to disprove it and their results, price, listing cost, multiple), what is still unproven, verdict: PASS / MAYBE / NO OPENING.
Do not commit or push. Final message: under 350 words, one line per product with verdict, best opening, its strongest evidence and its weakest point.
