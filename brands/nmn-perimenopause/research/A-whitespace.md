# A-whitespace — TAKEN map, the three gaps, sophistication counts (lane A1)

Read 27 Dec 2026. Built from **A-ad-log.csv (310 ads)**: 100 from NMN / NAD sellers (50 NMN, 50 other NAD boosters), 209 from sellers of other products to perimenopausal / menopausal women, 1 anti-NMN ad. Source: WinningHunter `search_facebook_ads`, US, last seen 2026-11-27 to 2026-12-27, plus 9 ads read in the public Meta Ad Library (United States, active). The log is a sample chosen to answer "who names perimenopause / menopause", not a census: it holds the top 10 longest-running ads of each of six competitors, each one's most-duplicated ads, and every sampled ad that pairs (peri)menopause with an NAD term or with a tired / energy word. Counts below are counts **in that log**.

How I labelled ads (INFERENCE, rule-based then hand-corrected; rules in raw/A1/build_log.py and write_log.py): `leads_with` is decided on the first line of the ad text (the second line when the first is only a discount banner). A hook that opens on who she is or what she is living through ("At 43…", "Many women in their late 30s…", "Exhausted. Brain fog.") = identity. A hook that opens on a cause or ingredient = mechanism; on a better form / "most supplements only…" = upgraded mechanism; on a number or superlative = bigger claim; anything else = plain claim. `pain_named` and `mechanism_claimed` are keyword tags on the whole ad text, not quotes.

## (c) Direct answer: "Which competitor is already running NMN/NAD for perimenopause or menopause exhaustion, and where?"

**Yes, several are, in the US on Meta — the biggest is Happy Aging.** In the log, 63 NMN/NAD ads name perimenopause or menopause: 52 say perimenopause (8 advertisers), 11 say menopause only (2 advertisers). 42 of the 52 also use a tired / exhausted / energy word (7 advertisers).

1. **Happy Aging** — NAD+ women's capsule (NAD+, NR, NMNH; not plain NMN). US, Meta, 27 ads on two purpose-built pages, first seen 16 Oct 2026; plus a Google display ad naming perimenopause (mood / stress, 15–21 Dec 2026).
   - Page "Biohack Her Energy" (14 ads): "Many women in their late 30s start noticing changes they weren't expecting yet." "• waking up exhausted" … "• Hormonal balance during early perimenopause" "• Cellular energy production" — https://www.facebook.com/ads/library/?id=1461884705803911
   - Page "My Peri Experience" (13 ads): "Perimenopause has a way of making you question everything you thought you knew about your own body." "Why are you exhausted when you used to have energy to spare?" — https://www.facebook.com/ads/library/?id=1822971315522153
2. **AgeMate** — NMN powder drink. US, Meta, page "Longevity Insider", 2 ads from 8 Dec 2026: "Why do so many women in their late 40s and 50s feel tired and foggy at once? Hormone changes around perimenopause and menopause often disrupt sleep" — https://www.facebook.com/ads/library/?id=2593637067772720
3. **Youth & Earth** (UK) — NMN stack. US + GB, Meta, 1 video from 23 Dec 2026: "Confession: perimenopause has had me forgetting the most basic words and too tired to keep up with my demanding career 😐" — https://www.facebook.com/ads/library/?id=4569658600016175
4. **CedarLabs** — NMN powder. US, Meta, 2 ads from 24 Dec 2026: "At 43, navigating perimenopause as a single mom of three, I know what it’s like to feel lost in your own body." — https://www.facebook.com/ads/library/?id=1166577389521621
5. **Wonderfeel** — NMN. US, Meta, 1 ad from 10 Nov 2026: "Comment MENOPAUSE, and we'll send you our guide to NMN and menopause." — https://www.facebook.com/ads/library/?id=1182484154101464
6. **"Christine Murphy"** page (seller not identified, AUD) — NAD+, brain fog: "I told myself it was perimenopause." — https://www.facebook.com/ads/library/?id=1658380975371339 (2 Jun 2026).
7. Naming perimenopause but **not for exhaustion**: Wellness Nest AgeAura NMN (15 ads, skin — "Once perimenopause hit, I noticed my skin losing collagen fast"), Toniiq QOVA (2 ads, whole-body ageing / 3am waking).
8. **Menopause, not perimenopause:** Thirmik NAD+ blend (10 ads, bone loss after menopause); RenewaSkin (1, skin serum).

Not running it (0 perimenopause / menopause ads in the sample): Cata-Kor (112 sampled ads), Rho Nutrition (42), Rovina (20), For Youth (14), Simply Nootropics (16), Prime Ingredients (22), Young Goose (14), Genetic Labs (9), Codeage (8), Youth Labs (8) and the rest of the NMN list in A-longlist.md.

**How ours would have to differ (INFERENCE):** Happy Aging already owns "early perimenopause + exhausted + cellular energy" with a 28-ingredient capsule at $79–99. What nobody in the log does is sell **plain NMN capsules, one ingredient, one stated dose, from a US store** to this woman with a page built for her. That is a product-form difference, not an untouched buyer.

## (a) TAKEN map — one line per long-list incumbent

Format: owned angle · buyer the ads speak to · region · active / abandoned (active = seen 27 Nov–27 Dec 2026).

**NMN / NAD sellers**
1. Happy Aging — "NAD+ for women": hormones + cellular energy in early perimenopause; exhausted, 3 AM, skin · women late 30s–40s · US · active (perimenopause pages since Oct 2026).
2. Cata-Kor — the 2 PM wall / coffee crutch, "restore your NAD+", clinical-study safety · nobody named · US · active.
3. AgeMate — "one scoop, 12 root causes of ageing"; new test: tired women late 40s / raising teenagers / perimenopause · over-40s, Gen X · AU first, US second · active.
4. Rho Nutrition — liposomal NAD+ (absorbs better), creator pages (athletes, doctors) · general / fitness · US · active.
5. Rovina — astaxanthin first, NMN as an anti-ageing bundle · general skin / ageing · US · active.
6. Youth & Earth — NMN "cellular energy stack"; new: perimenopause word-finding + too tired for career · women · UK, some US · active (perimenopause ad 4 days old).
7. CedarLabs — cheap pure NMN powder, "look more youthful & energized"; new: 43, single mom, perimenopause · women over 35 · US · active (3 days old).
8. Toniiq — QOVA "supports all 12 root causes"; perimenopause speeds ageing · women in perimenopause (creator page) · US · active.
9. Wonderfeel — NMN science brand; "guide to NMN and menopause" · menopause / perimenopause · US · active.
10. Wellness Nest AgeAura — NMN for skin / collagen loss "once perimenopause hit"; anti-skincare-industry · perimenopausal women (skin) · US · active.
11. Thirmik — NAD+ for bone builders after menopause · post-menopausal women · US · active.
12. Velrova ("Wellneth Path Shop") — NAD+ · sampled ads did not list the US · active elsewhere.
13. Arctic Bio Labs ("Amy's Health Blog") — NAD booster via blog-style page · not named · US · active (5 days old in sample).
14. For Youth — NMN / NAD+ $59 · not named · US · active.
15. Simply Nootropics — longevity stack · not named · NZ / US · active (oldest sampled ad 529 d).
16. Vitasave — retailer · not named · Canada / US · active, small.
17. AlphaCell Labs — NMN $65 · not named · US · active, tiny (page 1 active ad).
18. Youth Labs — NMN · not named · US · active.
19. Primeage — NMN · not named · US · active, tiny.
20. Micro Ingredients — bulk value NMN · not named · US · active.
21. Sunny Within — NAD+ instead of a 3-hour IV; "Brain fog, fatigue, dull skin, slower metabolism. All signs of NAD+ levels declining as we age." · busy women (creator) · US · active.
22. Renue by Science — purity / delivery forms · longevity hobbyists · US · store active (378 store ads); no ads in sample.
23. Black Forest Supplements — NMN 1000 mg among many products · not named · US · active.
24. Codeage — liposomal NMN · not named · US · active.
25. Genetic Labs Australia — NMN · not named · AU / US · active.
26. Prime Ingredients — NMN / NAD · not named · US · active.
27. Silver Fern Brand — gut-first brand; its perimenopause ad is for digestion, not NAD · women · US · active.
28. Young Goose — NAD+ skincare · skin · US · active.
29. Longevity Farms / HPN / Perpetua.Life — NAD boosters · not named · US · active, small.
30. Ion Layer — NAD+ patches and pen · biohackers · US · no ads in sample.
31. NAD Direct — NR "Optima Max" · UK / US · no ads in sample.
32. Blueprint — longevity protocol · general · US · no ads in sample.
33. Your Healthier / Dr Love / Vitruvin / LifeFuel — NMN stores found by store search · no ads in sample.
34. Tru Niagen — NR, discount-led ("NAD+ BOGO 50% off") · general · US · active on Meta (est. 116).
35. Elysium — Basis NR, code-led · general · US · active on Meta, small (est. 7).
36. ProHealth — NOT PROVEN (ads not found).
37. Live Optimum — **anti-NMN**: shilajit for bones, ranks "NAD and NMN, 1 out of 10" · menopausal women with DEXA worries · US · active (page 350 ads).

**Perimenopause / menopause sellers of other products**
38. Timeline — Mitopure urolithin A: "Going through menopause? Support muscle strength, cellular energy" (mitochondria) · menopause · US · active (page 978 ads). The only large brand using a cell-energy mechanism for this life stage — for muscle, and for menopause not perimenopause.
39. Primal Queen — beef organs refill nutrients "your body changed the rules" · perimenopause · US · active (16 ads since 15 Nov 2026).
40. WelleCo — greens for cortisol / "exhausted all the time" · perimenopause, women 45+ · AU / US · active.
41. Ferritin Fish — "it's not just hormones, it's your iron" · perimenopause fatigue · US (UK owner) · active, new.
42. The 'Pause Life — doctor-led menopause nutrition (fiber, shake, multi) · peri + menopause · US · active since 2024.
43. Black Girl Vitamins — "Waking up drenched at 3 AM?" · Black women in perimenopause · US · active.
44. Voru — liposomal glutathione, "peri was just the surface" · diagnosed perimenopause, 40s · US · active, new.
45. Loaded Rush — hydration: "drink water all day and still feel exhausted" · perimenopausal women · US · active, new.
46. Glov — blood-sugar swing behind the afternoon wall; perimenopause hair loss · women 40+ · US · active.
47. Pique — "You're exhausted by 2 PM" · women · US · active.
48. Happy Mammoth — hormone harmony, "Bloated, exhausted" · women · US / AU · active.
49. Beam — "When your hormones change, it can feel like everything changes." · perimenopause · US · active.
50. MyPause — "What worked at 35 doesn’t always work at 45." · 45 · US · active.
51. Happy Healthy You — hormone balance, "waking up with energy again" · women · AU · active.
52. Needed — "Perimenopause Multivitamin" · perimenopause · US · active.
53. Ritual — hormone-free perimenopause supplement · perimenopause · US · active.
54. Mira — test your hormones to explain fatigue / brain fog · women over 35 · US · active.
55. Avantera — pharmacist: non-prescription focus · "Ladies" · US · active.
56. Well Gummies — rage / mood ("My husband asked why I was so angry all the time.") · wives / mothers · US · active.
57. The Purest — menopause drink, "Mood swings, hot flashes, low energy" · menopause · US · active.
58. Health & Her — "UK’s No.1 Perimenopause Supplement" · UK · active.
59. O Positiv — MENO, perimenopausal sex life · US · active.

## (b) The three gaps (playbook §2), evidence for and against

**1. Creative-format gap — NOT PROVEN open; partly visible on the landing page.**
- Formats in the log (tool label only): NMN/NAD sellers — 50 video, 36 image, 5 dynamic, 9 not captured. Perimenopause sellers — 73 image, 67 video, 67 dynamic, 2 carousel. The 63 NMN/NAD × (peri)menopause ads — 31 image, 25 video, 7 not captured. Both formats are in use; I cannot say UGC vs polished vs animation because I did not watch the creatives.
- Against a gap: Happy Aging already uses "native" disguise pages (My Peri Experience, Biohack Her Energy, The Radiant Woman); Cata-Kor and Rho use creator / doctor pages; Wellness Nest uses journal-style pages.
- For a gap (landing format): of the 63 NMN/NAD × (peri)menopause ads, 31 land on a PDP, 9 on a sales page or homepage, 15 on Wellness Nest landing pages I did not open, 7 not captured, 1 other. **None lands on a listicle, advertorial or quiz that I opened.** Among perimenopause sellers, 8 ads (all Ferritin Fish) land on a listicle. A "5 reasons your perimenopause tiredness isn't just hormones → NMN" listicle is not in the log from any NMN/NAD seller.

**2. Mechanism gap — open among perimenopause sellers, closed by Happy Aging.**
- For: in the 134 perimenopause-named exhaustion ads from non-NAD sellers (43 advertisers), the cause given is hormones 76 ads (28 advertisers), nutrient depletion 32 (14), inflammation 24 (5), iron 18 (9), gut 14 (6), blood sugar 10 (5), magnesium 8 (7), cortisol 6 (6), thyroid 6 (4). **"Cellular energy" wording: 5 ads (3 advertisers); the word mitochondria: 1 ad.** So "your cells make less energy" is nearly unused by the brands this woman already sees.
- Against: every one of Happy Aging's 27 perimenopause ads lists "Cellular energy production" beside hormone balance; AgeMate, Youth & Earth and CedarLabs tie NAD+ to her tiredness; Timeline runs "cellular energy" to menopause at scale (20 sampled ads, page 978 active). And "easier / faster" is not a gap: one capsule a day is matched by "One scoop, once daily" (AgeMate) and "a daily NMN capsule you can keep up" (Youth & Earth).

**3. Avatar gap — the broad avatar is taken; narrower ones may be open.**
- Against: 52 ads / 8 advertisers already put NMN/NAD in front of "perimenopause"; Happy Aging has dedicated pages for it. Among all 100 NMN/NAD-seller ads in the log, 69 name a buyer and the commonest words are perimenopause (36 ads), "women in their late 30s" (14), "after menopause" (11).
- For: the three largest NMN/NAD advertisers sampled name nobody (Cata-Kor, Rho, Rovina: 0 of 174 sampled ads). Every perimenopause-exhaustion NMN ad I found is under 11 weeks old, and the NMN-specific ones are 1–2 ads each. Buyer words that appear in exhaustion ads from other products but in **no NMN/NAD ad** in the log: iron-drained heavy periods (Ferritin Fish), "diagnosed with perimenopause at 40" (Voru), Black women (Black Girl Vitamins), "drink water all day and still feel exhausted" (Loaded Rush). Those are angles, not markets.

**Read across the three (INFERENCE):** none of the three gaps is cleanly open. The most defensible wedge the evidence supports is a combination — plain NMN capsule + perimenopause exhaustion + a listicle/advertorial landing page — and it must be written as "different from Happy Aging", not "nobody does this".

## (d) Sophistication (playbook §8): what the logged ads lead with

| Leads with | NMN / NAD sellers (100 ads) | Perimenopause sellers, other products (209 ads) |
|---|---|---|
| Plain claim | 17 | 23 |
| Bigger claim | 6 | 3 |
| Mechanism | 5 | 22 |
| Upgraded mechanism | 12 | 8 |
| Identity | 60 | 153 |

- Discount banner as the very first line: 29 of 100 NMN/NAD-seller ads (all Happy Aging) and 9 of 209 perimenopause-seller ads; those are classified by their second line.
- **Caveat that matters:** most of the log was selected *because* the ad names perimenopause / menopause, and a hook naming her life stage counts as identity. So the identity share is inflated by how the sample was built. A cleaner read is by seller: the two general NMN brands (Cata-Kor + AgeMate, 28 ads, mostly their longest-running) lead with plain claim 14, identity 8, mechanism 3, upgraded mechanism 3; Happy Aging (35 ads) leads with identity 31, plain claim 3, bigger claim 1; Primal Queen (29) identity 16, upgraded mechanism 5, plain claim 5, mechanism 3; WelleCo (23) identity 19, mechanism 3, bigger claim 1; Ferritin Fish (8) identity 6, mechanism 2.
- Reading (INFERENCE): general NMN ads still work at "claim + NAD mechanism"; the ads aimed at perimenopausal women — from NAD sellers and everyone else — open on *her* and what she is living through, then bring the cause in second. The "burned buyer" snippet count this section also asks for comes from the review / forum lanes, not this one.

## (e) Claims and mechanisms that repeat in perimenopause-exhaustion ads

Set: 189 US ads from 59 non-NAD advertisers that pair perimenopause or menopause with a tired / energy word (134 say perimenopause, 43 advertisers; 55 say menopause only). Keyword tags; an ad can carry several.

| Cause / mechanism named | All 189 ads (advertisers) | The 134 perimenopause ads (advertisers) |
|---|---|---|
| Hormones / estrogen | 95 (37) | 76 (28) |
| Nutrient depletion (B vitamins, minerals, organs) | 32 (14) | 32 (14) |
| "Cellular energy" / cells | 27 (5) — mostly Timeline | 5 (3) |
| Inflammation | 24 (5) | 24 (5) |
| Iron / ferritin | 19 (9) | 18 (9) |
| Gut | 15 (7) | 14 (6) |
| Blood sugar / insulin | 11 (5) | 10 (5) |
| Cortisol / stress | 9 (8) | 6 (6) |
| Magnesium | 8 (7) | 8 (7) |
| Thyroid | 7 (5) | 6 (4) |
| Adaptogens | 4 (3) | 1 (1) |
| Mitochondria (the word) | 3 (2) | 1 (1) |
| Glutathione / antioxidants | 2 (2) | 1 (1) |
| No cause tagged | 38 | 27 |

Symptoms named alongside, in the 134 perimenopause ads: any energy word 90 · sleep / 3 AM 65 · exhausted 56 · mood / anxiety 45 · weight / belly 39 · skin 26 · joints / muscle 26 · hair 25 · fatigue 21 · tired 20 · brain fog 17 · hot flashes 11.

Recurring claim shapes (VERBATIM examples from the log):
- "It isn't just hormones" — Ferritin Fish: "Perimenopause fatigue gets blamed on hormones. But heavier periods drain iron faster than food can replace it"; Better Life Doctor: "Blaming menopause for the weight, the exhaustion, and the brain fog? It might not be only menopause. Your thyroid and…"; Voru: "Turns out peri was just the surface."
- "Nobody told you" — Metabiotics: "Nobody warned us what perimenopause does to our bodies."; Snoozeband: "Nobody warns you that perimenopause will completely wreck your sleep"; Cinabella: "Nobody told me they'd leave me this tired and exhau…"; Toniiq and Happy Aging use the same opener.
- "You haven't changed, your body did" — Primal Queen: "You didn’t suddenly forget how to take care of yourself. So why does it feel like your body changed the rules?"; Happy Aging: "You haven't suddenly become lazy. You haven't lost your spark."
- The afternoon wall — Cata-Kor: "Ever feel like you hit a wall by 2 PM?"; Pique: "You're exhausted by 2 PM"; Glov: "That wall you hit every afternoon isn't your age. It's a blood-sugar swing".
- Sleep doesn't fix it — Ferritin Fish: "so tired that sleep doesn't touch it"; Primal Queen page: "Fatigue that sleep doesn't fix".

## NOT PROVEN in this file
- That any of these ads is profitable; spend levels; UGC vs polished creative; TikTok presence; what the unopened landing pages are.
- That no US plain-NMN-capsule seller targets perimenopause exhaustion — only that none appeared in 1,053 sampled ads and two Meta Ad Library searches.
