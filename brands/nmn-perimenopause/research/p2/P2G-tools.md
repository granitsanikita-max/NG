# P2G — Playbook tools that were skipped: what ran, what it returned

**Scope:** one problem, no product of ours. US women in perimenopause who are exhausted.
**All calls made 27 Dec 2026.** Figures from WinningHunter (WH) are tool estimates (DATA), not company numbers. November figures include Black Friday. A long-running or much-duplicated ad shows continued spend, not profit.
**Status words:** RAN = the named tool ran and returned data · SUBSTITUTED = the named tool could not do the job as written, and what stood in is stated · FAILED = no usable result, with the reason.

## Status at a glance

| # | Tool (as the playbook names it) | Status | One-line result |
|---|---|---|---|
| 1 | WH `search_facebook_ads` with `min_duplicates`, US | RAN ×3, FAILED ×1 | Haima and its "Dr. Ellen Hart" page hold most of the top duplicated ads on all three tiredness searches; "perimenopause energy" timed out |
| 2 | WH `find_similar_shops` on the top 3 direct sellers | RAN ×3 (results mostly off-topic) | Similarity score 0 on every row; useful only for finding 5 SPNutrition copy storefronts and Primal Queen's second store |
| 3 | WH `get_store_top_ads` — Haima, Primal Queen, SPNutrition | RAN ×3 | Ad pages and landers per store; SPNutrition runs most of its ads from persona pages |
| 4 | WH `brief_competitor` — Haima, Primal Queen, SPNutrition | RAN ×3 | Visits, revenue range, top products; "opportunities" text is boilerplate |
| 5 | WH `search_tiktok_products` (perimenopause energy / fatigue), US | RAN ×5; 2 of 5 returned 0 | No TikTok Shop product title contains energy, fatigue, tired or exhaust |
| 6 | WH `get_tiktok_product` on the top 3 matches | SUBSTITUTED | No product matched by title, so the three closest menopause-labelled supplements/creams were pulled instead |
| 7 | Etsy search ×3 | SUBSTITUTED (Firecrawl basic scrape of Etsy's public search page; no Etsy tool exists here) | Tiredness appears as humour merchandise, almost never as a remedy claim |
| 8 | WH `get_ad_transcript` (for job 1) | RAN ×3 (already-stored transcripts) | None of the three videos opens on tiredness |
| 9 | WH `search_facebook_ads` by landing address (for job 1 creatives) | RAN ×3 | Midi 4 ads, The 'Pause Life 806, Nutrivance 28 |

---

## 1. `search_facebook_ads` with `min_duplicates` = 2, country US

**Status: RAN for "perimenopause fatigue", "perimenopause exhausted", "perimenopause tired". FAILED for "perimenopause energy" (the request timed out; not retried, to protect the budget).**

What it returned (totals are WH's count of matching ads with 2+ duplicates):

| Search | Matching ads | Who holds the top 20 by duplicates |
|---|---|---|
| perimenopause fatigue | 592 | Haima / Dr. Ellen Hart page: 19 of 20 |
| perimenopause exhausted | 618 | Haima / Dr. Ellen Hart page: 16 of 20 |
| perimenopause tired | 1,379 | Haima / Dr. Ellen Hart page: 13 of 20 |

Most-duplicated single ads:

| Advertiser (page) | Duplicates | Days running | Opening line of the copy (VERBATIM) |
|---|---|---|---|
| Haima | 854 | 36 | "My husband found me crying in the car at 9:47 PM in a Target parking lot." |
| Luminshop | 20 | 34 | AI drama video, unrelated to the product in its thumbnail |
| Dr. Ellen Hart Perimenopause & Hormone Health (→ Haima) | 18 | 94 | "I told hundreds of women over 40 they were 'fine.'…" |
| Latisha Davis (persona page) | 16 | — | — |
| Haima | 14, 13, 10, 9 | 29–94 | product and comparison graphics, one AI video |
| Claire Anderson → healyn.ca | 13 | — | Canadian store |
| "Sarah Mitchell Menopause Joi…" (persona page) | 9 | 0 | medical-bills collage |
| Women's Wellness Daily → nivara-shop.com | 8 | 24 | ferritin explainer video |
| JOVS · Dr. Michelle Sands | 8 each | — | — |
| Amy Wright · Tricia Jenner · Sandra Mitchell / shopeverly (persona pages) | 7 each | — | — |

**Three most useful facts**
1. **One seller owns the duplicated-ad field for perimenopause tiredness: Haima**, a $39.90 bead bracelet, with one image duplicated 854 times and 13–19 of the top 20 on every search.
2. **The story that is duplicated is not about tiredness.** It opens on crying in a car park and resolves into "stuck iron" and belly weight.
3. **The rest of the top list is persona pages** (a first-name-surname or "Dr." page fronting a store): Dr. Ellen Hart, Latisha Davis, Claire Anderson, Sarah Mitchell, Amy Wright, Tricia Jenner, Sandra Mitchell. Established supplement brands do not appear among the most-duplicated ads for these searches.

Limit: `min_duplicates` finds ads copied many times, which favours operators who clone creatives. It under-counts brands that run many different ads once each.

---

## 2. `find_similar_shops` — primalqueen.com, myhaima.com, spnutrition-us.com

**Status: RAN ×3. Reported as asked even though results are mostly off-topic. `similarity_score` was 0 on every row, so the tool is matching on something other than what the store sells.**

| Seed | Returned | What was relevant |
|---|---|---|
| primalqueen.com | 19 shops | 1: mymarrow.com "Marrow by Primal Queen" (4,387 active ads, 12,274 visits Nov). The other 18 are unrelated resellers |
| myhaima.com | 5 shops | 0 |
| spnutrition-us.com | 5 shops | 5: all SP Nutrition copy storefronts — spnutritionsusa.shop (1,803 active ads), sp-nutritionlive.shop (1,252), spnutritionsus.live (678), spnutritionsleep.shop (199), spnutritionwell.shop (199); owner country NZ |

**Three most useful facts**
1. **SPNutrition runs at least six storefronts** for the same gummies. The copies list the bag at $34.99 on subscription and $40.00 "(No Subscription)", and add a "Shipping Protection" line at $3.99–4.99.
2. **Primal Queen has a second store** (mymarrow.com, bone-marrow product) with 4,387 active ads but only 12,274 visits in November — many ads, little traffic so far.
3. **The tool does not find rivals for this problem.** It returned no perimenopause or tiredness seller for any of the three seeds. For rival discovery the ad searches and lane A1's longlist are the working sources.

---

## 3. `get_store_top_ads` — Haima, Primal Queen, SPNutrition (Meta)

**Status: RAN ×3.**

| Store | Pages running its ads (active ads) | Top 10 ads by format | Where the top ads land |
|---|---|---|---|
| Haima | 5 pages: Haima 6,651 · Dr. Ellen Hart Perimenopause & Hormone Health 235 · HAIMA Canada 178 · Claire Donnelly Acupuncture Specialist 0 · Rebecca Caldwell 0 | 8 image, 1 multi-version, 1 video | all 10 → /products/haima-bracelet |
| Primal Queen | 25 pages: Primal Queen 5,186 · Nominal 402 · Well Well Wellness 225 · Nourished Women 175 · Vital Women 169 · Katia Zakarian 157 · Ancestral Living 127 · The Peri Years 121 · Hormonal Harmony 116 · others | 8 video, 2 other | /pages/tiktok · /pages/beef-organs-libido · /pages/beef-organs-for-perimenopause · try.primalqueen.com |
| SPNutrition | 15 pages: Alice Williams 3,378 · Wellness Tips 2,201 · Jacob Nash 985 · SPNutrition 577 · Deborah Rustad 287 · Dr. May Garcia 55 · others | 8 image, 1 multi-version, 1 video | product page · /pages/magnesium-deficiency · /pages/advertorial-magnesium · /pages/consumer-tested-men-listicle |

Top-ad opening lines (VERBATIM, from the ad copy field of the 10 top ads per store):
- **Haima** — 7 of 10 open "My husband found me crying in the car at 9:47 PM in a Target parking lot."; 3 open "I told hundreds of women over 40 they were "fine."" Tiredness is inside both stories: "Eight hours of "sleep" and I was more exhausted than when I lay down." and "And it might explain why 96% of perimenopausal women report crushing fatigue" (the ad's own claim, not a checked figure).
- **Primal Queen** — 7 of 10 open "Not all nutrients are absorbed the same."; 1 opens "You're doing everything right." and goes on "So why do you still feel exhausted, moody, and not like yourself?"; 1 opens "Not desiring sex often has an easy fix most women don't realize"; 1 opens "Ever feel like something is off — but labs come back “normal”?" then "Low energy, mood swings, feeling drained… and no clear answers."
- **SPNutrition** — all 10 run from the "Alice Williams" page as first-person stories: "Last month we received 1,140 refund requests, which is more than we've received in any sin…" (×2) · "I ran the heart-lung machine in open-heart surgery for 34 years." · "The woman next to me in the Target bedding aisle had my husband as her phone wallpaper…" · "If you're taking magnesium and still feeling tired, wired at night, or waking up at 3am — it's probably not a dosage problem."
- Count across the 30: a tiredness word somewhere in the copy in 16 (Haima 10, Primal Queen 3, SPNutrition 3). **Tiredness in the first line: 1 of 30** (SPNutrition).

**Three most useful facts**
1. **SPNutrition's own brand page carries only 577 of its active ads; persona pages carry far more** (Alice Williams 3,378; Wellness Tips 2,201; Jacob Nash 985). The selling is done in a stranger's voice.
2. **Format follows the seller:** Haima's top ads are 8 of 10 still images sent straight to a product page; Primal Queen's are 8 of 10 videos sent to long landers.
3. **Tiredness is in the story but not in the hook.** 16 of the 30 top ads mention it somewhere in the copy; 1 opens with it. Primal Queen has a page named "The Peri Years" (121 active ads) and a lander named for perimenopause, but its biggest landers are /pages/tiktok and a libido page.

---

## 4. `brief_competitor` — myhaima.com, primalqueen.com, spnutrition-us.com

**Status: RAN ×3.** The "opportunities" paragraph the tool writes is the same generic text for each store and is not used.

| Store | Visits Nov 2026 | Earlier months | Est. revenue, 30 days | AOV | US share | Top products |
|---|---|---|---|---|---|---|
| myhaima.com | 102,848 | Jul 3,079 · Aug 14,213 · Sep 1,583 · Oct 24,508 | $650K–1.3M | — | 92.12% | Bracelet $39.90; "Jojoba Ritual Oil" $19.90; 6,432 active ads |
| primalqueen.com | 849,823 | Jun 1,272,133 | $3.2M–5.2M | $55.95 | (48.79% in lane A2's pull) | Starter Kit $44; 3-month $132 |
| spnutrition-us.com | 1,657,287 | Jun 164,965 (+1,929% in 6 months) | $9.0M–15.5M | $44.92 | 72.27% (AU 10.94%, VN 5.13%) | Gummies $40; D3+K2 $19.99; lotion $14.99 |

**Three most useful facts**
1. **SPNutrition grew about twentyfold in six months** on a sleep-and-"wired but tired" magnesium message that never says perimenopause. It is the largest store in this set by a wide margin.
2. **Haima is new and small by traffic but heavy on ads:** about 103K visits in November against 6,432 active ads; four months earlier it had about 3K visits.
3. **Primal Queen is shrinking from its peak** (1.27M visits in June to 0.85M in November) while still the largest seller that names perimenopause on a lander.

Limit: visits and revenue are modelled estimates. November is inflated by Black Friday for every store.

---

## 5. `search_tiktok_products` — US, sorted by 30-day revenue

**Status: RAN ×5. Two searches returned 0 rows: "perimenopause energy" and "menopause fatigue". Multi-word searches appear to need every word in the title.**

| Search | Rows | What came back |
|---|---|---|
| perimenopause | 5 | NeuEve Silver vaginal moisturiser $84.50 ($9.67K / 30 days, 92 sold, 133 reviews) · three armpit-odour masks · "We Do Not Care Club" handbook ($169 / 30 days) |
| perimenopause energy | 0 | — |
| menopause fatigue | 0 | — |
| fatigue | 4 | Off-topic: gaming headset, face brushes, steam eye mask |
| menopause | 10 | UPSA FEM Urovital bladder support $57.06 ($71.01K / 30 days, 1,167 sold) · Kellie's Menopause Bundle (Micro Ingredients) $139.95 ($33.54K, 233 sold) · Gynable Uro Collagen $75.37 ($27.09K) · Advanced Progesto-Life cream $34.95 ($23.34K; lifetime $1,767,422 / 50,570 sold; 3,622 reviews) · DIAGNOX FSH test kit $12.95 ($13.80K) · garnet "Menopause Hormone Balance" bracelet $2.67 · Zenzsual Bye Bye Menopause $67.54 ($1.08K) · Hormone Helper $27 |

**Three most useful facts**
1. **No TikTok Shop product title in any result contains "energy", "fatigue", "tired" or "exhaust"** next to perimenopause or menopause. On this channel, by title, nobody sells to the problem.
2. **What sells under "menopause" on TikTok Shop is bladder, dryness, a progesterone cream and a test kit.** The largest (bladder support) is about $71K in 30 days — small next to the Meta sellers above.
3. **"Perimenopause" as a title word is barely used:** five rows, the best at $9.67K in 30 days.

Limit: title search only. A product can be sold for tiredness in its videos without the word in its title; that was not checked.

---

## 6. `get_tiktok_product` — top 3 products matching perimenopause energy / fatigue

**Status: SUBSTITUTED. No product matched by title (see 5). I pulled the three closest menopause-labelled products a tired buyer could plausibly be sold: one bundle, one supplement, one cream.**

| Product (shop) | Price | Revenue 7d / 30d / 90d / 180d | Lifetime | Creators · videos | Note |
|---|---|---|---|---|---|
| Kellie's Menopause Bundle — collagen, astaxanthin, omega-3, D3K2, pumpkin seed oil, NMN complex (Micro Ingredients) | $139.95 | $2,239 / $33,536 / $128,921 / $294,477 | $372,407 · 2,661 sold · 238 reviews 4.5 | 7 creators; top video 210,400 views | 90-day revenue −26.4%; sales are lumpy (one day $12,735, many zero days) |
| Advanced Progesto-Life cream (SM Nutrition) | $34.95 | $2,062 / $23,338 / $74,003 / $162,835 | $1,767,422 · 50,570 sold · 3,622 reviews 4.5 | 14 creators · 18 videos | 30-day growth −1.1% |
| Zenzsual Bye Bye Menopause (hormone-free supplement) | $67.54 | $203 / $1,081 / $2,894 / $5,168 | $23,166 · 343 sold · 23 reviews 4.5 | 0 creators · 0 videos | Sells a little with no creator push |

**Three most useful facts**
1. **The one menopause product on TikTok Shop with real volume is a $34.95 cream**, about $1.77M lifetime, steady at about $23K a month.
2. **A $139.95 six-item "menopause bundle" can do $33.5K in a month from 7 creators**, driven by a few videos (top 210,400 views). Sample 5★ reviews mention energy ("Already noticing positive changes in energy levels,  digestion,  and overall wellness.") but none states menopause. One reviewer notes "buying single packs gives you more for your money than this bundle."
3. **Without creators the channel gives little:** the supplement with 0 creators made $1,081 in 30 days.

---

## 7. Etsy — "perimenopause fatigue", "perimenopause energy", "perimenopause tired"

**Status: SUBSTITUTED. There is no Etsy tool here; I read Etsy's public search page for each term (first page only) with a basic Firecrawl scrape, plus 3 listing pages for review counts. Review counts do not show on the search grid, so they are known for 3 listings only.**

| Search | Listings on page 1 (ads) | Mix | Price range · median | Listings that name tiredness or energy |
|---|---|---|---|---|
| perimenopause fatigue | 51 (22 ads) | apparel 25 · gifts 14 · remedies 10 · other 2 | $6.87–$160 · median $19.78 | #6 "Perimenopause Fatigue Poster… Battery Low Print" $10.69 (5.0 from 51 reviews, 354 sales) · #42 "Sweaty Moody Exhausting Would Not Recommend Tee" $9.99 · #51 "Hormone Wellness Patch Supplements – Menopause and Fatigue Patch" $16.04 (5 sales) |
| perimenopause energy | 47 (19 ads) | apparel 17 · gifts 12 · remedies 18 | $6.99–$160 · median $22.49 | #46 "Menopause Support Bracelet, Restore Energy Flow" $21.78 only |
| perimenopause tired | 56 (21 ads) | apparel 34 · gifts 14 · remedies 6 · other 2 | $6.87–$160 · median $22.69 | 5 titles, all humour merchandise: "Tired Woman Gift" insomnia mug $16.99 · "Tired Perimenopause Menopause Hat" $48.00 · "Overheating Foggy Sweaty Tired and Feral" shirt $19.99 · "Tired Is My Personality Mug" $24.95 · "Running On Caffeine and Brain Fog" sweatshirt $36.99 |

Remedies that rank: tinctures, teas, roll-ons and kits — Moonflow Balance tincture $22 (5.0 from 32 reviews, 147 sales; appears in all three searches), LaPareaWellness kit $65, MotherandMoon Hot Flash Set $39, a care package at $160.

**Three most useful facts**
1. **On Etsy, perimenopause tiredness is a joke on a T-shirt, not a product claim.** Across 154 first-page listings (the same listing can appear in more than one search), 9 titles carry a tiredness or energy word: 7 are humour merchandise (a poster, shirts, mugs, a hat), 1 is a remedy (a fatigue patch) and 1 is an "energy flow" bracelet.
2. **The best-selling item that names it is a $10.69 "Battery Low" poster** (354 sales, 51 reviews). The one remedy that names fatigue, a patch at $16.04, shows 5 sales.
3. **Roughly 4 in 10 first-page results are paid placements** (62 of 154), so Etsy sellers do pay to be found on these words; they are selling gifts and apparel.

Limit: first page only, one day, and Etsy personalises results. The apparel / gifts / remedies split is a keyword sort of titles and is approximate.

---

## 8. `get_ad_transcript` (support for the creatives job)

**Status: RAN ×3, each returned an already-stored transcript (no new transcription). 1 credit each.**

| Ad | First two spoken lines (VERBATIM as transcribed) |
|---|---|
| Primal Queen 961065613729086 | "it's wild that just a few months ago we were a completely different couple the absolute last thing i wanted was to be touched" / "but it all changed when i started taking primal queen within a month my body literally turned back on" |
| Haima 1615140270363670 | "Reminder to all women over 45, the menno belly that won't budge no matter how little you eat can start coming off in three weeks once your iron flows again." / "And all you need is a hematite bracelet." |
| SPNutrition 2008783436690382 (Alice Williams page) | "Before you buy another magnesium supplement, check the back label." / "I didn't realize this for the longest time, but a lot of magnesium supplements say magnesium glacinate or magnesium complex on the front, and then you turn it around and its ingredient is actually magnesium oxide." |

**Three most useful facts**
1. **None opens on tiredness.** The openers are libido, belly weight, and a label warning.
2. **Haima's video names the buyer's dead ends out loud:** "That's why your blood work looks normal. Your iron isn't low, it's stuck." and "Keto, cardio, supplements, even HRT. None of them gets those parked trucks moving again." It also pre-empts doubt: "You may even think it's one more scam."
3. **SPNutrition sells against the category, not the problem:** "That's why a lot of people take magnesium and feel absolutely nothing."

---

## 9. `search_facebook_ads` by landing address (support for the creatives job)

**Status: RAN ×3.** joinmidi.com → 4 ads (the Midi Health page shows 304 active). thepauselife.com → 806 ads. trynutrivance.com → 28 ads. **Winona and Alloy: no creatives returned** by page name or landing address; the public Meta Ad Library refused a plain request (HTTP 403) and was not pushed → their ad look is NOT PROVEN.

---

## Spend (lane G, whole task)

| Tool | Budget | Spent | On what |
|---|---|---|---|
| WinningHunter | about 150 credits | **about 30** | 3 duplicate searches + 1 that timed out, 3 landing-address searches, 3 store top-ads, 3 competitor briefs (plus their ad pulls), 3 similar-shop calls, 5 TikTok searches, 3 TikTok product pulls, 3 transcripts, 2 credit checks. Balance read 8,121 remaining at the end |
| Firecrawl | about 120 credits | **about 70** | 6 Etsy pages; 39 Trustpilot pages; 15 BBB / CVS / Walgreens / Influenster pages; 2 web searches at 4 credits each. All with the basic proxy; no stealth mode |

Not used: paid Reddit or social data providers, logins, captcha solving, archives or mirrors. Other lanes may have been spending WinningHunter credits at the same time, so the balance alone cannot confirm the count; the count above is from my own calls.
