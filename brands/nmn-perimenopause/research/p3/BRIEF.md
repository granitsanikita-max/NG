# P3 — competitor page teardown (28 Dec 2026)

Brand: Rested Lioness (name chosen by the owner, 28 Dec 2026). Product LOCKED: magnesium glycinate capsules (Supliful, 275 mg magnesium from 2,500 mg glycinate per 3 capsules, 90 capsules, taken in the evening). Buyer: US women in perimenopause who are exhausted. Direction: "we fix her nights, and say what this won't fix". Launch plan: one-time purchase first (bundles), no subscription at launch.

## The owner's three questions
1. What offers do they run (bundles, prices, per-day price, gifts, guarantee, shipping, urgency, subscription default) and how could a one-time-purchase brand match them?
2. What sections do their pages have, in what order, and how do they talk to her (voice, words, who is speaking)?
3. On the product page: do they educate first, lead on proof and testimonials, or show a mechanism? How much of each, and where?
Plus: which of these pages is actually working (evidence, not opinion).

## For every seller, record
- Every URL read (the owner will open them): product page, any pre-sell page (advertorial, listicle, quiz) that ads send traffic to, and one ad-library or WinningHunter reference.
- **Is it working:** WinningHunter store estimate (label it "tool estimate"), visits trend if shown, number of active ads, the longest-running active ad and WHERE IT LANDS (product page or pre-sell page). Use mcp__WinningHunter__get_store_details, get_store_top_ads, search_facebook_ads (country US, landing URL or page name). Load schemas with ToolSearch first.
- **Section map of the page ads land on AND of the product page:** every section top to bottom, numbered, each tagged with ONE of: HOOK · EDUCATION (explains the problem) · MECHANISM (how the product works / why others fail) · PROOF-TESTIMONIAL · PROOF-AUTHORITY (doctor, study, press) · PROOF-NUMBERS (ratings, counts) · OFFER · OBJECTION/FAQ · RISK-REVERSAL · COMPARISON · INGREDIENTS · HOW-TO-USE · URGENCY · OTHER. Give the section's headline VERBATIM in quotes.
- **What comes first:** the first three sections after the hero, and a one-line call: "leads with education / proof / mechanism / offer".
- **Counts:** number of testimonials shown on the page, review count and star rating claimed, number of studies cited, number of expert faces, word count of the page (rough).
- **Voice:** 5–8 VERBATIM lines that show how they talk to her (headline, sub-head, a button label, a guarantee line, an FAQ answer). Who is speaking: brand, founder, doctor, customer?
- **Offer block, exactly as shown:** each option, its price, price per bottle, what is pre-selected, subscription default or not, gifts, shipping threshold, guarantee wording and length (and whether the policy page says the same), any timer or stock line. Screenshot-free: copy the text.
- **Above the fold on mobile (390 px wide):** what she sees before scrolling (image type, headline, rating, price, button).

## Method
- Use the installed Playwright (headless Chromium; `require('playwright')` works, do not install anything) to open pages at a 390 px mobile viewport and read the rendered text in order, or mcp__Firecrawl__firecrawl_scrape (onlyMainContent false, mobile true). Read the whole page, not the top.
- No logins, no sign-ups, no purchases, never enter personal data, never go past a cart page. Do not work around a bot check, captcha or block: if a page refuses, write "blocked" and move on. No stealth or enhanced proxy modes.
- Quote exactly. Anything you did not see on a page is "not seen", never guessed. Mark tool revenue figures "tool estimate".
- Never copy their testimonials or claims into recommendations; this is a map of what they do.
- Write for a reader who was not there: plain words, full sentences.

## Output
One markdown file (path in your task), with: a table of all sellers (seller · URL · est. sales · lands on · leads with · offer shape · guarantee), then one block per seller as above, then "What the working pages have in common" (counts across sellers, e.g. "7 of 9 put reviews before any explanation"), then "What nobody does". End with a tool log and anything blocked. Hand back a summary under 250 words. Do not commit to git.
