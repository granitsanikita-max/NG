# A-competitors — ads, competitors (lane A1)

Market: NMN capsules for US women in perimenopause who are exhausted. All facts read **27 Dec 2026**. Tags: VERBATIM = text copied from an ad or page I opened; DATA = tool estimate; INFERENCE = my reading. Revenue and visits are WinningHunter estimates (November includes Black Friday). A long-running ad shows continued spend, not profit. Ad URLs are `https://www.facebook.com/ads/library/?id=<id>` built from the ad id the tool returned (pattern, not individually opened, unless marked "Meta").

## 0. Short answer to the main question

**The belief "almost nobody sells NMN/NAD to perimenopausal women" is not true any more.** In my sample, **52 ads from 8 advertisers** put an NMN or NAD product in front of the word *perimenopause*, plus 11 more (2 advertisers) that say *menopause* only. All but two of the 52 started between 16 Oct and 25 Dec 2026, so this is new, and it is small next to the general NMN field.

| Who | Product | Where it runs | Perimenopause ads in sample | First seen | Size (DATA) |
|---|---|---|---|---|---|
| **Happy Aging** (happyaging.com, Miami) | "Women's Advanced Protocol / NAD+ for Women" — liposomal NAD+, NR and NMNH inside a 28-ingredient formula, 3 caps/day. **Not plain NMN.** | US. Meta pages "Biohack Her Energy" (14 ads), "My Peri Experience" (13 ads); also a Google display ad | 27 | 16 Oct 2026 | est. US$130K–190K / 30 d; 22,451 visits (Nov); 460 active store ads |
| **Wellness Nest AgeAura** (wellnessnest.co) | AgeAura NMN caps $79.99 | US. Pages "Her Health Journal", "Wellness Nest Daily", "AgeAura" | 15 — but the pain is **skin**, 7 mention energy in passing | 27 Oct 2026 | store size not retrieved; page 41 active ads |
| **AgeMate** (agemate.com, Australia) | Daily Longevity Blend, NMN powder drink, US$49/mo | US. Page "Longevity Insider" | 2 | 8 Dec 2026 | est. AUD 650K–1.2M / 30 d; 121,055 visits (19.44% US); 1,604 active store ads |
| **CedarLabs** (cedarlabs.store, US) | Pure NMN Powder 1000 mg, $39 list | US (Meta) | 2 | 24 Dec 2026 | est. US$30K–57K / 30 d; 15,157 visits; store opened 20 Aug 2026 |
| **Toniiq** (toniiq.com, US) | QOVA longevity scoop $79 (also sells NMN) | US (Meta), creator page "Lea Lucas Lifestyle with Toniiq" | 2 | 1 Nov 2026 | est. US$120K–210K / 30 d; 27,028 visits |
| **Youth & Earth** (youthandearth.com, UK) | Cellular Energy Stack, NMN 250 mg | US + GB | 1 | 23 Dec 2026 | est. £190K–345K / 30 d; 37,594 visits (22.77% US) |
| **Wonderfeel** (US) | Youngr NMN | US (Meta) | 1 (offers a "guide to NMN and menopause") | 10 Nov 2026 | not in tool |
| "Christine Murphy" page (seller not identified; currency AUD) | NAD+ for brain fog | shown under US filter | 2 | 2 Jun 2026 | NOT PROVEN |
| Menopause only: **Thirmik** (thirmik.com) | "Thryve NAD+ blend for her" — bone loss after menopause | US | 10 (menopause, not perimenopause) | 9 Jan 2026 | page 63 active ads; store not retrieved |

What is still true: **none of the big US NMN spenders names perimenopause or menopause** in the ads I sampled — Cata-Kor 0 of 112, Rho Nutrition 0 of 42, Rovina 0 of 20 — and I found **no US-based seller of a plain NMN capsule whose ads lead with perimenopause exhaustion**. The four that pair NMN itself with perimenopause tiredness are a powder (CedarLabs, 2 ads, 3 days old), a UK stack (Youth & Earth, 1 ad, 4 days old), an Australian powder drink (AgeMate, 2 ads) and one Wonderfeel comment-bait ad. "None found in my sample" is not proof of none.

## 1. Ad demand (playbook §0B) — queries, dates, counts

WinningHunter `search_facebook_ads`, country US, last seen 2026-11-27 to 2026-12-27. "Total" is the tool's match count (DATA). `adtext` is a phrase match; `All` is loose relevance.

| Keyword | Field | Total ads | Note |
|---|---|---|---|
| NMN | adtext | 11,633 | |
| NMN | productname | 1,487 | |
| NAD+ | adtext | 35,488 | |
| NAD | productname | 8,137 | |
| perimenopause | adtext | 18,162 | 397 in the health niche filter |
| perimenopause | productname | 229 | |
| "perimenopause fatigue" | adtext | 15 | Ferritin Fish 8, Voru (page "Dr. Sarah J. Whitfield, MD") 6, Loaded Rush 1 |
| "menopause fatigue" | adtext | 8 | Good Monk (India), Zions Organics, Metabolae ×6 |
| "tired after 40" | adtext | 2 | Glov, Besque — neither sells energy |
| "NMN menopause", "NAD perimenopause", "cellular energy women", "perimenopause exhausted", "perimenopause energy" | adtext | 0 each | exact phrase never appears |
| NMN perimenopause | All | 454 | loose |
| NMN menopause | All | 3,528 | loose |
| NAD+ perimenopause exhausted | All | 5,327 | loose |
| NAD+ menopause energy | All | 13,229 | loose |

Paging: 10 chains, 3–4 pages each (max 5 allowed; one page-4 call timed out). New advertisers per page, de-duplicated by page id: NMN adtext [10,2,3,3]; NAD productname [12,9,4,4]; NAD+ adtext [11,7,9,8]; NMN productname [5,2,2]; NMN productname by page size [3,0,0,1]; perimenopause adtext [8,8,5,13]; perimenopause productname [5,0,2,3]; "NMN perimenopause" All [9,10,10,3]; "NAD+ menopause energy" All [7,6,8,6]; "NAD+ perimenopause exhausted" All [6,3,14,3]. New advertisers were still appearing on page 4 of the broad chains, so the long-list is a floor. Whole sample after de-duplication: **1,053 unique ads, 220 Facebook pages, 183 landing domains.** productname runs for the multi-word phrases were NOT done.

Meta Ad Library (connector `ads_library_search`, countries US, ACTIVE; `estimated_total_count`, loose word match = ceiling): NMN 6,048 · NAD+ 25,161 · NMN perimenopause 27 · NAD perimenopause 79 · NMN menopause 354 · NAD menopause 651 · perimenopause fatigue 3,777 · perimenopause exhausted 4,216 · perimenopause energy 7,929 · menopause fatigue 4,898 · cellular energy women 7,178 · tired after 40 459,962 (junk match — romance-comic ads; not usable). Public library page via Playwright, no login, United States / All ads: "NMN perimenopause" ~27 results (25 read), "NAD+ menopause" ~670 results (24 read); five other queries returned nothing (Facebook rate limit) — I stopped rather than work round it.

TikTok (WinningHunter `search_tiktok_ads`, US, same dates): NMN **0**, perimenopause **0**. The tool returning nothing is not proof there are no TikTok ads.

Google (WinningHunter `search_google_ads`, US, same dates): NMN total 4,358 (loose match — first hit was a grill-parts store; file saved, not hand-checked). perimenopause total **19 ads / 13 advertisers**: Flo Health (app), Nnabi ("Made For Perimenopause - Made By Two Women In Peri"), Ritual, O Positiv (MENO, running since 2022-05-05), Thorne via The Feed, WelleCo ("The Perimenopause Pack"), Blume, Wellbel, Her Vitality, Herbal Roots, a med spa, a protein-powder comparison site, and **Happy Aging** — display ad "Support Mood, Stress, and Metabolism" / "Perimenopause support for mood, everyday stress and healthy estrogen metabolism", 2026-12-15 to 2026-12-21 (https://adstransparency.google.com/advertiser/AR10211010632837234689/creative/CR02660734206967021569?region=anywhere). **0 of the 19 mention fatigue, exhaustion, tired or energy; 0 mention NMN or NAD.** The phrase "perimenopause fatigue" was not searched on Google separately.

## 2. Three direct competitors (NMN / NAD sellers with the most proven spend that reach women 38–55)

Picked: **Happy Aging** (the only one built around this buyer), **Cata-Kor** (largest NMN-first US advertiser sampled), **AgeMate** (largest NMN advertiser sampled; now testing perimenopause in the US). Rho Nutrition (est. US$2.5M–4.6M / 30 d, page 1,251 active ads) and Rovina (est. US$23M–39M, mostly astaxanthin) are bigger but sell liposomal NAD+ / astaxanthin to a general audience and never name this buyer in the sample.

### 2.1 Happy Aging — happyaging.com
- **Shop signals (DATA):** Shopify store since 2024-04-04, 36 products. Est. 30-day revenue US$130K–190K; AOV $66.91. Visits Nov 22,451 (Dec 2025: 38,384; Sep 2026: 10,050; Oct: 13,682). 63.25% US, 22.94% Brazil. Store active Meta ads: 460 on 2026-11-13 (140 on 2026-10-31). Ads pointing at the domain, US, last 30 days: 1,735; with 2+ duplicates: 59.
- **Longest-running ad:** started 2025-11-09 (408 d), "Glowing skin in just 2 doses a week?" → /pages/7-reasons-longevity-2 (a liquid "longevity shot", not the women's capsule) — https://www.facebook.com/ads/library/?id=1387105632983256. **Longest-running perimenopause ad:** started 2026-10-16 (70 d), page "Biohack Her Energy" — https://www.facebook.com/ads/library/?id=1461884705803911.
- **Most-duplicated ad:** no creative has more than 2 duplicates under the playbook query (`landingurl`, `min_duplicates 2`, longest-running). Sorting the same pull by duplicate count gave id 1454667760036420 (5 copies, started 2026-12-17): "Nobody tells you how much can change after 40." → /pages/founder. INFERENCE: they test many single creatives rather than scale one.
- **Other pages running ads to the domain:** "Biohack Her Energy" (8 active), "My Peri Experience" (22), "The Radiant Woman" (34), "Martha Graeff" (20), "drculver", main page "Happy Aging" (97).
- **Ads (35 logged):** pain = waking exhausted, energy crashes, 3 AM waking, anxiety, skin. VERBATIM (Biohack Her Energy): "Many women in their late 30s start noticing changes they weren't expecting yet." "• waking up exhausted" … "This formula was designed to support:" "• Hormonal balance during early perimenopause" "• Cellular energy production". VERBATIM (My Peri Experience, https://www.facebook.com/ads/library/?id=1822971315522153, started 2026-10-30): "Perimenopause has a way of making you question everything you thought you knew about your own body." "Why are you exhausted when you used to have energy to spare? Why are you waking up at 3 AM". Mechanism = NAD+ / cellular energy plus hormone support. Avatar = women late 30s–40s in early perimenopause. Format: 17 image, 14 video, 4 dynamic. 29 of 35 open with an offer banner ("✨ Special Offer: 1st Month FREE + 2 Free Gifts ✨"); the 27 perimenopause ads use essentially **two hooks**.
- **Funnel:** 20 of 35 logged ads → PDP /products/nad-women-longevity-formula; 7 → long sales page /pages/amazon-advanced; 2 → /apps/lp/advanced-protocol (not opened). The PDP's job: sell a subscription.
- **Offer (VERBATIM, PDP):** "1-Month Supply" "$79.00/month"; "3-Month Supply" "$52.67/month"; "Or try once for $99.00"; "Free Gifts Included"; "30-day money-back guarantee. Free US shipping."; "4.7 · 3519 reviews · 150,000+ women"; "Take 3 capsules daily". In-cart "Exclusive Offer" / "Complete your routine" (upsell).
- **Weak / missing:** (1) Guarantee small print — "Your first subscription order is covered for 30 days … send back every item, including free gifts. Return shipping is on you. … One-time purchases and repeat orders aren't covered." (2) Tool shows Trustpilot 1 review, complaining about auto-deliveries, against the page's "3519 reviews" (not reconciled). (3) Three capsules a day, 28 ingredients in blends ("NAD+ Super Booster 600 mg blend") — the amount of each NAD ingredient is not stated; it contains NMNH and NR, not NMN. (4) Their own evidence note: "These studies evaluated nicotinamide riboside or trans-resveratrol as individual ingredients." (5) Small traffic for 460 active ads.

### 2.2 Cata-Kor — catakor.com
- **Shop signals (DATA):** US store created 2025-02-24, 19 products. Est. 30-day revenue US$440K–740K; AOV $77.58. Visits Nov 85,188 (Sep 107,997); 90.81% US. Store active ads 587 (2026-12-19); page "Cata-Kor" 445 active. Ads to the domain, US, last 30 days: 1,382; with 2+ duplicates: 93.
- **Longest-running ad:** started 2026-07-15 (164 d), video, "A number of clinical studies now show NMN is safe and well tolerated. @trycatakor  is the brand I'd encourage you to check out on Amazon." → catakor.com/products/nmn — https://www.facebook.com/ads/library/?id=1002146916039935.
- **Most-duplicated:** 6 copies each, "Glutathione is called the “master antioxidant” for a reason…" (ids 2205000280359307, started 2026-10-08; 1852859522423897) → /pages/glutathione-30day-v2. Top NAD creative: 5 copies, started 2026-09-23, "It's 2pm. Your coffee wore off an hour ago, you've read the same email three times" → /pages/nad-advanced-30-day (id 877907075288895).
- **Other pages:** "The Modern Wellness MD" (47 active), "The Celebrity Glow Club" (6), Meta partnership page "Vanessa Found It with Cata-Kor".
- **Ads (13 logged, all video):** pain = the 2 PM wall and coffee dependence ("Ever feel like you hit a wall by 2 PM? 🥱 I used to rely on endless cups of coffee just to get through the day"). Mechanism = restore NAD+. Avatar = **not named**: 0 of 112 sampled ads say perimenopause or menopause. Leads: 5 plain claim, 5 identity (the tired-afternoon scene), 3 mechanism.
- **Funnel:** PDP (/products/nmn, NMN powder PDP) and 30-day offer pages (/pages/nmn-30day-v2, /pages/nad-advanced-30-day).
- **Offer (VERBATIM, /pages/nmn-30day-v2):** "NMN 4-in-1 NAD+ Support"; "UP TO 32% OFF YOUR FIRST ORDER + FREE SHIPPING"; "60 Days Supply (Save 29%)" "$49.99 /per bottle" "Billed $70.54 every 60 days"; one-time "$55.95 + $6.99 Shipping"; "Free Welcome Kit (USD$79 in value)"; "90-Day Money-Back Guarantee"; "4.9/5 (399+ reviews)"; formula "500mg Beta-Nicotinamide Mononucleotide (NMN)" + TMG, quercetin, resveratrol, 2 capsules. Powder PDP: $54.95, "FEEL A MASSIVE DIFFERENCE IN 90 DAYS OR YOUR MONEY BACK".
- **Weak / missing:** no buyer named at all; the same page shows 90-, 60- and 30-day guarantees on different tiers; one-time buyers pay shipping. One review heading on the powder PDP reads "Para mamás agotadas — this is the one" — the tired-mother buyer shows up in their reviews but not in their ads (INFERENCE from one heading).

### 2.3 AgeMate — agemate.com (Australia; US storefront /en-us)
- **Shop signals (DATA):** est. 30-day revenue AUD 650K–1.2M; visits Nov 121,055 (June 306,136 — falling); 53.75% Australia, 19.44% US. Trustpilot 4.5 / 3,035. Store active ads 1,604; pages "AgeMate" 1,466 active, "Longevity Insider" 216, "Gen X Well-Being" 168, "Dr Blane Schilling, MD" 16. Ads to the domain, US, last 30 days: 1,415; with 2+ duplicates: 320.
- **Longest-running ad:** started 2025-12-04 (386 d), image, "One scoop, once daily. That's all it takes to target all 12 root causes of ageing for more energy, clarity, better sle…" → agemate.com/ — https://www.facebook.com/ads/library/?id=1802747437106888.
- **Most-duplicated:** id 759265137242304, 12 copies, started 2026-08-13, "One scoop, once daily. A seamless addition to your routine to support the foundations of healthy ageing."
- **Perimenopause ads:** 2, page "Longevity Insider", started 2026-12-08 / 09 → agemate.com/en-us. VERBATIM: "Why is raising teenagers in your late 40s so tiring?" … "career pressure and the start of perimenopause" (https://www.facebook.com/ads/library/?id=2067067930666795); "Why do so many women in their late 40s and 50s feel tired and foggy at once? Hormone changes around perimenopause and menopause often disrupt sleep" (https://www.facebook.com/ads/library/?id=2593637067772720).
- **Ads (15 logged):** 9 plain claim, 3 upgraded mechanism ("all 12 root causes"), 3 identity. 9 video, 5 image.
- **Funnel:** homepage used as the sales page (even the perimenopause ads land on /en-us).
- **Offer (VERBATIM):** "Get started from just $1.63 a day with your AgeMate Welcome Kit"; "$118 US $49/mo"; "Save $69 + Free shipping"; "30 day money-back guarantee"; "Update or cancel anytime"; "25063 reviews".
- **Weak / missing:** the landing page does not mention perimenopause except a blog link ("Why Do You Wake at 3 am During Perimenopause and How Can You Rest Better?"); powder drink, not a capsule; Australian brand; perimenopause is 2 ads out of 1,415.

### 2.4 Other NMN / NAD sellers that name this buyer (smaller)
- **Youth & Earth** — VERBATIM: "Confession: perimenopause has had me forgetting the most basic words and too tired to keep up with my demanding career 😐" → /products/cellular-energy-stack-nmn-250mg (https://www.facebook.com/ads/library/?id=4569658600016175, video, started 2026-12-23, US + GB). Also "Everyone is talking about NAD+. This is what women are taking every morning: a daily NMN capsule you can keep up. Subscribe and save 20%." (id 2222506408682968, started 2026-11-30). Landing page is priced in pounds ("Free UK delivery over £50") and does not mention perimenopause.
- **CedarLabs** — Meta, started 2026-12-24: "At 43, navigating perimenopause as a single mom of three, I know what it’s like to feel lost in your own body." (https://www.facebook.com/ads/library/?id=1166577389521621) and "If 2026 was the year that broke you, let’s make 2027 the year you pour back into yourself." (id 1547579583978590). PDP H1: "Look More Youthful & Energized with Pure NMN Powder (1,000mg)". A general store (also sells a "Sofyre Self-Heating Lunch Box").
- **Wonderfeel** — Meta, started 2026-11-10: "Comment MENOPAUSE, and we'll send you our guide to NMN and menopause." "#Menopause #Perimenopause" (https://www.facebook.com/ads/library/?id=1182484154101464).
- **Toniiq** — Meta, started 2026-11-01: "Nobody tells you perimenopause can speed up aging across your whole body at once." and "Waking at 3am and never quite feeling like yourself? Perimenopause changes things across the whole body at once." (ids 1160329919680965, 1045970745170006) — for QOVA, a multi-ingredient scoop.
- **Wellness Nest AgeAura** — 15 ads, started 2026-10-27 onward, landing /pages/ageaura-skin and /pages/ageaura-renewal-protocol-k (not opened). VERBATIM: "Once perimenopause hit, I noticed my skin losing collagen fast — and I knew exactly what that meant long-term." (https://www.facebook.com/ads/library/?id=3495722630608204). The pain is skin; one ad adds "by 3 PM my energy was dragging".
- **Thirmik** — 10 ads from 2026-01-09: "Thryve is the first formula designed to target post-menopausal bone loss at the source. Restores NAD+ levels while also activating bone-building genes." Bone, after menopause.
- **Against NMN:** Live Optimum (pages "The Bone Health Letter", "Sarah's Blog"; page 350 active ads) sells shilajit to menopausal women by ranking rivals — VERBATIM: "A menopause specialist ranks what women take to raise their DEXA score. Vitamin D and calcium, 1 out of 10." (the same series rates "NAD and NMN, 1 out of 10").

## 3. Three indirect competitors (searched the pain — perimenopause exhaustion — not the product)

### 3.1 Primal Queen — primalqueen.com (beef-organ capsules for women)
- **Shop signals (DATA):** US (DuBois, PA). Est. 30-day revenue US$3.2M–5.2M; AOV $55.95; visits Nov 849,823 (falling); 48.79% US; Trustpilot 4 / 1,567. Store active ads 1,593; page 5,186. Ads to the domain, US, last 30 days: 6,866; with 2+ duplicates: 461.
- **Longest-running:** started 2025-11-13 (388 d by the tool), image, Black Friday banner + "The female-focused beef organ superfoods in Primal Queen made a huge difference in my life!" → /pages/tiktok (https://www.facebook.com/ads/library/?id=614923844979732). **Most-duplicated:** id 3546388268857563, 11 copies, started 2026-09-23, "Not all nutrients are absorbed the same."
- **Perimenopause push:** 16 ads from 2026-11-15, one hook — "You didn’t suddenly forget how to take care of yourself. So why does it feel like your body changed the rules?" — all → /pages/beef-organs-for-perimenopause (https://www.facebook.com/ads/library/?id=2096746317680299).
- **Ads (29 logged):** 24 image, 5 video; 16 identity, 5 upgraded mechanism, 5 plain claim, 3 mechanism. Mechanism = nutrient depletion + hormones.
- **Funnel:** long sales page with a founder-and-friend story. VERBATIM: "Fatigue that sleep doesn't fix"; "B vitamins, iron, copper, zinc, and CoQ10 are consumed more quickly during this time."; "The exhaustion that no amount of sleep could fix."; "She tried hormone therapy, supplements, everything the internet told her to try. Nothing really worked."
- **Offer:** "1st month free + $54 in gifts"; "Claim $93 Free"; "365-Day Money Back Guarantee"; 1-month / 3-month autoship.
- **Worth stealing:** a dedicated perimenopause landing page; a 365-day guarantee; "your body changed the rules" framing. **Weak:** organ capsules are a hard sell to many; subscription-first.

### 3.2 WelleCo — welleco.com / welleco.com.au (greens powder, Elle Macpherson)
- **Shop signals (DATA, US store):** est. 30-day revenue US$125K–220K; visits Nov 31,786; Trustpilot 2 / 43. Store active ads 1,060; pages "WelleCo" 190, "Elle Macpherson" 40, "Tracy Campoli" 6. Ads, US, last 30 days: 247; with 2+ duplicates: 36.
- **Longest-running:** started 2026-02-21 (295 d), "Imagine trying to fit 45+ premium whole foods into a single meal." (id 26107201025579338). **Most-duplicated:** 3 copies — "For the woman over 45, "feeling your age" is often just a symptom of an acidic, nutrient-starved system." and "Tired all day? Meno belly that won't budge? That's not just stress, it's high cortisol." (id 4342440449312784, started 2026-07-30).
- **Perimenopause ads:** 10 from 2026-06-04. VERBATIM (creator Tracy Campoli): "When perimenopause hit, I was exhausted all the time and just felt so blah. I wanted to try something natural" (https://www.facebook.com/ads/library/?id=1483620970177281); "Belly fat, poor sleep, brain fog? High cortisol in perimenopause causes this." (id 861093896742360). Many of these ads list the US but land on welleco.com.au (AUD).
- **Funnel / offer:** PDP. "The Perimenopause Pack" = Super Elixir + Goddess Elixir, AUD 119 once, "SUBSCRIBE AND SAVE 32%", "30-day Money Back Guarantee". Also a Google display ad for the pack (2026-05-18 to 2026-12-17).
- **Worth stealing:** the cortisol explanation; a creator who says "exhausted all the time". **Weak:** price; US Trustpilot 2 / 43.

### 3.3 Ferritin Fish — ferritinfish.com (cast-iron fish that adds iron to water)
- **Shop signals (DATA):** UK owner, store created 2026-09-03; revenue and visits **not in tool**. Store active ads 18; page 90. No ad with 2+ duplicates.
- **All 8 sampled ads** started 2026-11-13 onward, dynamic format, all → the same listicle. VERBATIM: "Exhausted. Brain fog. Racing heart. Out of breath on your own stairs." (https://www.facebook.com/ads/library/?id=2365433960662598); "Perimenopause fatigue gets blamed on hormones. But heavier periods drain iron faster than food can replace it"; "If you're in perimenopause and so tired that sleep doesn't touch it, you've probably been told it's your hormones".
- **Funnel:** listicle "5 Reasons Ferritin Fish Is a Game-Changer for Perimenopausal Women Running on Empty" → starter-kit PDP. VERBATIM: "tiredness that sleep doesn't touch has a second suspect. It isn't only your hormones. Very often, it's your iron."
- **Offer:** "Free US shipping + a free iron lifestyle guide with every kit"; "60-day money-back guarantee. No questions asked."; "Shop Now for up to 45% off". Prices printed on the starter-kit PDP include "$70.00" and "$30.00" (which one is the kit price was not confirmed).
- **Worth stealing:** the exact wedge shape we want — one pain (perimenopause fatigue), one overlooked cause, one listicle. It is the closest thing to our planned angle, with a different cause (iron). **Weak:** brand-new, unproven (oldest ad 6 weeks).

Other perimenopause-exhaustion advertisers seen: The 'Pause Life (est. US$1.4M–2.45M / 30 d; 851 active ads; oldest sampled ad 2024-06-18), Needed (Perimenopause Multi; est. US$1.5M–3.0M), Ritual (est. US$5.1M–8.8M), Mira (hormone monitor), Black Girl Vitamins (page 1,419 active), Glov (page 6,442 active; blood-sugar and hair angles), Voru (liposomal glutathione; "I was diagnosed with perimenopause at 40. I'm 47 now. Turns out peri was just the surface."), Loaded Rush ("To all the perimenopausal women who drink water all day and still feel exhausted and dehydrated…").

## 4. NOT PROVEN / gaps in this lane
- Ad **spend**: no tool gave US spend; "proven spend" here = active-ad counts, duplicates and days running.
- Whether videos are UGC, polished or animated — the tool gives only video / image / dynamic / carousel; I did not watch them.
- Store size for Wellness Nest, Thirmik, Wonderfeel, Velrova, For Youth, Simply Nootropics, Tru Niagen, Elysium, ProHealth and others marked "not retrieved" in A-longlist.md. ProHealth's ads were not found.
- TikTok: tool returned 0; TikTok's own ad library was not checked. Amazon and Etsy were not checked in this lane.
- Checkout upsells after purchase: not seen (no orders placed, by rule).
- Landing pages for Wellness Nest (/pages/ageaura-skin) and Happy Aging /apps/lp/advanced-protocol were not opened.

## 5. Tools
- **Ran:** WinningHunter `search_facebook_ads` (keyword chains, landing-URL pulls, `min_duplicates 2`), `search_tiktok_ads`, `search_google_ads`, `search_shops`, `find_similar_shops`, `brief_competitor`, `get_store_details`; Meta connector `ads_library_search`; Playwright on the public Ad Library; `firecrawl_scrape`.
- **Substituted:** `get_store_top_ads` (meta / tiktok / google per store) was not run — top ads come from `search_facebook_ads` by landing URL sorted longest-running and by duplicate count, plus `brief_competitor`; TikTok / Google come from keyword searches. `get_store_details` was run once (Happy Aging); other store sizes come from `brief_competitor`, `search_shops` and `find_similar_shops` (same fields). 12 landing pages were read with a plain public `curl` fetch saved to raw/A1/landers/ and 7 with `firecrawl_scrape` (summary format).
- **Failed / weak:** `find_similar_shops` for thepauselife.com returned 7 unrelated shops; for Cata-Kor and Happy Aging it returned 49 each by "name/domain + category heuristic" (useful mainly for sizing NMN stores). Playwright Ad Library: 5 of 7 queries rate-limited. One WinningHunter page call timed out. `search_shops` did not find Wonderfeel.
- **Credits:** WinningHunter ≈ 95 of 400 (my own tally of calls; `check_credits` not re-run at the end). Firecrawl 8 of 250.
