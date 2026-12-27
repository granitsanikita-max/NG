# B-notes.md — lane B (product reviews)

All counts below are script tallies (raw/B/notes.py) run 2026-12-27 on raw/B/pool3.json (every review read) and B-reviews.csv (the tagged rows). Quotes are VERBATIM from pages/widgets opened 2026-12-27 unless marked; Amazon rows are SNIPPET (the "Customers say" excerpts on the product page: no star, no date). Counts are keyword reads of what people wrote: "at least this many said it".

## Reviews read

| product type | reviews read | of them 1–2★ | flagged templated/duplicate (not used) |
|---|---|---|---|
| nmn | 1784 | 380 | 47 |
| none | 1711 | 638 | 142 |
| menopause_supplement | 1140 | 200 | 221 |
| nad_other | 803 | 210 | 87 |
| iron_b12 | 403 | 2 | 4 |
| greens_or_multi | 28 | 1 | 0 |
| magnesium | 26 | 2 | 0 |


Total unique reviews read: **5895**. By source: judgeme 2445, loox 860, trustpilot 561, amazon 552, yotpo 544, okendo 500, iherb 320, walmart 113. "none" = reviews of other products from the same stores (skincare, shipping-only complaints, unrelated supplements) that were read while searching and are not in the CSV.


## (a) Do NMN/NAD reviews mention perimenopause / menopause / hormones?

NMN + other-NAD reviews read: 2587; minus 134 flagged as template text or duplicate excerpts = **2453** counted here (NMN 1737, other NAD 716).

- Mention perimenopause/"peri"/pre-menopause: **88** · menopause/post-menopause: **256** · hormone words (hormone, hot flash, night sweat, HRT, estrogen, period/cycle): **74** · any of these: **299** of 2453.
- BUT 436 of the 2453 were pulled by searching the stores for those very words, so that share is inflated on purpose. In the **2017** NMN/NAD reviews NOT found through a menopause/hormone/age/"woman" search (plain lists, lowest-rated lists, energy-word searches, Amazon, iHerb, Walmart): peri **2**, menopause **8**, hormone words **5**, any **12** (0.6%).

| source | NMN/NAD reviews read | say peri | say menopause | hormone words | read without a menopause-type search | of those, any such word |
|---|---|---|---|---|---|---|
| amazon | 309 | 0 | 1 | 0 | 309 | 1 |
| iherb | 313 | 0 | 1 | 0 | 313 | 1 |
| walmart | 15 | 0 | 0 | 0 | 15 | 0 |
| trustpilot | 220 | 6 | 21 | 4 | 197 | 2 |
| judgeme | 1130 | 78 | 228 | 66 | 720 | 3 |
| loox | 223 | 2 | 3 | 3 | 223 | 5 |
| okendo | 167 | 0 | 0 | 0 | 167 | 0 |
| yotpo | 76 | 2 | 2 | 1 | 73 | 0 |


**Store review-search totals** (DATA: the number the store's own Judge.me review widget returns for each search word across ALL its product reviews; read 2026-12-27; a match can be anywhere in the review):

| store | all product reviews | "menopause" | "perimenopause" | "hot flash" | "hormone" | "HRT" | "tired" | "exhausted" | "afternoon" | "brain fog" | 1★ | 2★ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AgeMate (agemate.com, Australian brand; NMN blend) | 25215 | 149 | 40 | 6 | 25 | 11 | 650 | 89 | 607 | 526 | 1383 | 1045 |
| Cata-Kor (cata-kor.com) | 978 | 2 | 3 | 0 | 1 | 2 | 7 | 1 | 5 | 12 | 0 | 0 |
| ProHealth (prohealth.com) | 7881 | 2 | 1 | 1 | 3 | 0 | 78 | 5 | 42 | 31 | 76 | 55 |
| Rho Nutrition (rhonutrition.com; liposomal NAD+ plus other products) | 28710 | 68 | 54 | 13 | 129 | 12 | 174 | 30 | 218 | 412 | 487 | 196 |
| Rovina (tryrovina.com; mostly astaxanthin reviews) | 2451 | 1 | 0 | 0 | 0 | 1 | 7 | 1 | 1 | 2 | 728 | 128 |
| The Purest (thepurest.co; many products, incl. a menopause blend) | 80175 | 199 | 78 | 139 | 122 | 0 | 106 | 0 | 158 | 9 | 51 | 37 |


Yotpo review-search totals (DATA, same idea): hellobonafide.com “energy” 35; hellobonafide.com “fatigue” 14; hellobonafide.com “tired” 33; hellobonafide.com “exhausted” 11; hellobonafide.com “perimenopause” 72; hellobonafide.com “1–2★ reviews (count)” 1156; bioptimizers.com “menopause” 4; bioptimizers.com “hot flash (loose word match)” 6; organifishop.com “menopause” 62; organifishop.com “perimenopause” 44; organifishop.com “hot flash (loose word match)” 683; truniagen.com “hormone” 1; truniagen.com “exhausted” 2; truniagen.com “1–2★ reviews (count)” 66; partiqlar.com “menopause” 2; partiqlar.com “perimenopause” 2; partiqlar.com “exhausted” 7.


Trustpilot company pages searched for these words (reviews found that really contain the word; 0 = searched, none found): activeiron.com — menopause 1; agemate.com — hormone 0, hot flashes 2, menopause 18, perimenopause 1; bioptimizers.com — menopause 1; donotage.org — menopause 0; drinkag1.com — hormones 0, menopause 3, perimenopause 1; goli.com — menopause 1, perimenopause 0; jinfiniti.com — menopause 0; maryruthorganics.com — menopause 0; moonjuice.com — menopause 0; novoslabs.com — menopause 1; partiqlar.com — menopause 0; prohealth.com — menopause 0; renuebyscience.com — menopause 0; rhonutrition.com — menopause 4, perimenopause 2; ritual.com — menopause 0, perimenopause 3; simplynootropics.com — menopause 10, perimenopause 8; thorne.com — menopause 0, perimenopause 0; truniagen.com — hormone 0, menopause 0; tryrovina.com — menopause 0; vinatura.store — menopause 0, perimenopause 1; welleco.com — menopause 1; wellnessnest.co — menopause 1.


**What they say worked / did not** — CSV rows that are NMN/NAD AND where she states perimenopause or menopause herself: **113** (perimenopause_stated 59, menopause_or_post 55; NMN 82, other NAD 31).

- Where they are: agemate.com 65, rhonutrition.com 24, simplynootropics.com 10, cata-kor.com 5, prohealth.com 3, happyaging.com 3, partiqlar.com 2, B08PMJFLP8 1.
- Country stated or site-specific: not stated 53, AU 42, US 8, GB 6, NZ 3, AR 1.
- Stars: 1★ 1, 2★ 1, 3★ 2, 4★ 8, 5★ 100, none★ 1.
- Outcome tags: outcome_worked 105, outcome_unsure 6, outcome_stopped 4, outcome_no_difference 2.
- What they say got better: energy 63, focus 19, skin_hair_nails 17, mood 15, sleep 14, weight_or_bloat 7, hot_flash_relief 4, joint_relief 4.
- Pains they name: exhausted_all_day 32, brain_fog 29, joint_or_muscle_aches 9, insomnia_or_3am_wake 8, night_sweats_hot_flashes 6, afternoon_crash 6, rage_or_mood 5, need_naps 4, memory_issues 3, anxiety 1.
- Time frames named: weeks 40, months 38, days 24.


The 5 that are 3★ or lower, or say no difference / worse (all shown):

- "I haven't found any benefit as yet. My sleep is still terrible and I am constantly tired. Menopause is obviously a factor." — 1★, 2023-08-11, country NZ, https://agemate.com/ (B-0064)
- "Not sure I’ve noticed any change in my energy levels. I’m a 50 year old woman and in menopause so maybe that is impacting its effectiveness. I have reordered and added the NMN tablets too. Fingers crossed this will improve my results." — 3★, 2024-12-19, country AU, https://agemate.com/products/welcome-kit (B-0074)
- "I’m on my third shipment and feel no different after starting. I’m 42, struggling with energy levels and brain fog with peri-menopause and was really hopeful that this would help me. I’m continuing on to the end of what I have but unless something dramatic happens soon I won’t be reordering." — 2★, 2025-01-06, country AU, https://agemate.com/products/daily-longevity-blend (B-0075)
- "I have been taking for a few months and haven’t noticed any significant changes as the product claims except maybe a little more energy. I take a full scoop in the morning before my walk. I enjoy the taste and sticking with it for a while in the hope it will help manage symptoms through peri/menopausal stage." — 4★, 2026-01-11, country AU, https://agemate.com/products/daily-longevity-blend (B-0100)
- "The first week I took the powder I didn't get the midweek slump that I always get but since that week I haven't seen much improvement. I will continue with it as it's my first month and it can take up to 8 weeks to see a difference I am 58 and struggling with menopause." — 3★, 2025-11-13, country GB, https://www.trustpilot.com/reviews/6915d44e99f97b3cbb95e2f0 (B-0222)


Positive examples that name energy (62 rows; US-stated first, 5 of them):

- "I have been taking Agemate each morning for over a month now. I look forward to starting my day with it, tastes great and also gets that important first 8oz of water in that is vital early in the day. I had been fatigued and stressed from a high work demand combo with being overweight. My joints [cut]" — 5★, 2026-06-27, country US, https://agemate.com/products/daily-longevity-blend-nr (B-0116)
- "This stuff is AMAZING! I am a 57 year old menopausal female. My skin aged by 10 years when I started menopause and so did my overall well-being. I was skeptical at first thinking this product would just be another gimmick trying to steal my money! Boy was I wrong. I have only been drinking Age Mate [cut]" — 5★, 2026-11-21, country US, https://agemate.com/products/daily-longevity-blend (B-0130)
- "AgeMate is now a supplement I don't want to live without! It took a couple weeks, but I definitely have more energy and stamina now. It has also helped with menopausal brain fog and immunity against cold/flu viruses that have been going around. Try it, you won't regret it!" — 5★, 2026-12-08, country US, https://agemate.com/products/daily-longevity-blend-nr (B-0133)
- "Fast delivery and this stuff is good! Love the taste and gives my a little get up and go. I have been exhausted since starting menopause and this helps with energy." — 5★, 2025-01-09, country US, https://www.trustpilot.com/reviews/67802a3ddd5d77a5f3cecb12 (B-0218)
- "Agemate has giving me energy from day one. I feel so energized all day. My mood swings are better. Going through menopause and this has been helping me. Love it!!" — 5★, 2026-02-16, country US, https://www.trustpilot.com/reviews/6993264314c5a3d194f8cce5 (B-0228)
- "I was desperate trying to find something to increase my energy level. I’m in perimenopause Maine symptom is fatigue despite being on HRT with estrogen and progesterone nothing seemed to help. I walk 4xa week on treadmill 30 min 12% incline do 4 x of weight training lift heavier than some guys do 2 [cut]" — 5★, 2025-12-09, https://rhonutrition.com/products/liposomal-nad-3-pack (B-0323)
- "I absolutely love AgeMate. I’m in my 50s and went through menopause with terrible brain fog and low energy. Since starting AgeMate, about 2 years ago, the energy and focus it gives me is absolutely wonderful which allows me to concentrate better and it’s improved my memory. Brilliant product, [cut]" — 5★, 2026-02-06, country AU, https://www.trustpilot.com/reviews/69867822b93e122fcec630cd (B-0226)
- "I noticed a difference within an hour of taking Rho’s Liposomal NAD+. My energy shifted immediately, even my posture and how my body felt. Unlike other powders or drink mixes I’ve tried, this actually works. As a die-hard coffee drinker, I was shocked to say it could replace my morning espresso. I [cut]" — 5★, 2025-12-26, https://rhonutrition.com/products/liposomal-nad (B-0327)
- "Delivery and communications are fast and straight-forward. Packaging is good quality. I'm a 50 YO female, starting my 3rd week of NMN & TMG from Simply Nootropics. I'm definitely noticing a difference in my energy levels. Peri- menopause and ageing had left me feeling very lethargic and drained all [cut]" — 5★, 2025-11-12, https://www.trustpilot.com/reviews/6914e9ccae4390ef045e0ad5 (B-0256)
- "Before using Agemate I struggling with menopause late nights, waking up at 3am, no energy and moody. After reading all the reviews and watching the videos i decided to give it a try because I was usinh magnesium glycinate with Ltheamine for sleep. Natural Menopausal tablets OTC to help with the hot [cut]" — 5★, 2026-10-27, country AU, https://agemate.com/products/daily-longevity-blend (B-0127)
- "Have been taking the NMN capsules + TMG-B capsules for over 6 months now, and I feel much lighter and with more stable energy throughout the day. My brother also tried them and really felt a difference as well. With Genius Sleep, my sleep quality is waaayy different now that I use it. Due to [cut]" — 5★, 2026-07-16, https://www.trustpilot.com/reviews/6a594ebe5c510bacd421b74f (B-0261)
- "I am 51 and mid menopause. I was experiencing joint and muscle pain, restless sleep and low energy. I noticed an almost immediate lift in energy. Within 3 weeks the joint and muscle pain had all but disappeared. My energy levels are consistent and even. My sleep is still disturbed by hot flushes, [cut]" — 4★, 2026-02-06, country AU, https://agemate.com/products/daily-longevity-blend (B-0103)


**Warning on Happy Aging on-site reviews** (happyaging.com, Loox widget, "Women's Advanced Protocol" / NAD+ shot): 57 of 280 reviews read share whole sentences with at least two other reviews, with only the age and week number changed, e.g. "At 67, perimenopause was hitting hard. 8 weeks on NAD+ Advanced and the fog has lifted." / "At 37, perimenopause was hitting hard. 13 weeks on NAD+ Advanced and the fog has lifted." / "At 48, perimenopause was hitting hard. 5 weeks on..." (reviews dated 2026-04-05 to 2026-04-08, https://happyaging.com/products/womens-advanced-protocol). I treat these as template text, left them out of the CSV, and they are NOT evidence of real perimenopausal buyers. INFERENCE: this pattern is what written-to-order reviews look like; NOT PROVEN who wrote them.


## (b) Top reasons for 1–2★ NMN / NAD reviews

1–2★ NMN/NAD reviews read: 588; tagged in the CSV: **136** (NMN 78, other NAD 58). A review can give several reasons.

| reason (objection tag) | 1–2★ rows | NMN | other NAD | share of the 1–2★ rows |
|---|---|---|---|---|
| no_effect | 58 | 34 | 24 | 43% |
| subscription_trap | 27 | 12 | 15 | 20% |
| price | 24 | 13 | 11 | 18% |
| side_effects | 23 | 17 | 6 | 17% |
| takes_too_long | 22 | 11 | 11 | 16% |
| delivery_problem | 21 | 8 | 13 | 15% |
| bad_customer_service | 20 | 6 | 14 | 15% |
| refund_or_return_problem | 16 | 9 | 7 | 12% |
| hype_or_influencer_scam | 9 | 8 | 1 | 7% |
| taste_smell_texture | 8 | 5 | 3 | 6% |
| damaged_or_quality_issue | 8 | 3 | 5 | 6% |
| needs_tmg_or_stack | 6 | 6 | 0 | 4% |
| insomnia_from_it | 2 | 2 | 0 | 1% |
| made_in_china | 2 | 2 | 0 | 1% |
| placebo | 1 | 1 | 0 | 1% |
| fake_or_underdosed | 1 | 1 | 0 | 1% |
| wears_off | 1 | 0 | 1 | 1% |


By source of those rows: agemate.com 22, renuebyscience.com 17, happyaging.com 17, truniagen.com 15, simplynootropics.com 14, prohealth.com 11, elysiumhealth.com 10, iherb:112136 9, rhonutrition.com 8, tryrovina.com 5, iherb:114175 4, partiqlar.com 2, iherb:114167 1, iherb:145577 1.

- Rows whose ONLY reasons are service ones (delivery, subscription, support, refund): 13. Rows naming no_effect: 58. Rows naming a side effect: 23.
- Trustpilot low-star reviews lean to service complaints (it is a company review site); on-site and iHerb low-star reviews lean to "felt nothing".


no_effect examples:
- "Haven’t felt any difference whatsoever from using either the NAD nor the Glutathione. It is a very expensive product and to feel zero effect is very disappointing." — 2★, 2026-12-11, https://www.trustpilot.com/reviews/6b1c892c2b3d90a1435cabfa (B-0414)
- "I found this product to be very ordinary, sorry. After being bombarded with advertising I really expected more. What I found dissapointing and made no difference to the way I felt." — 2★, 2026-12-21, country AU, https://agemate.com/products/daily-longevity-blend (B-0139)
- "Total waste of money I felt no benefit whatsoever from taking these pills, so disappointed, don't waste your money it's useless. I persevered for over 6 months and it actually made me feel tired." — 1★, 2026-01-31, https://www.trustpilot.com/reviews/697d89fdb40ecf8d24a6bd08 (B-0225)


side_effects examples:
- "I didn’t like this product, it burned my nose as I inhaled it. Plus I felt very jittery after taking it. I wanted to love it but I didn’t." — 1★, 2025-08-21, https://renuebyscience.com/products/pure-nad-nasal-spray-10-grams-pure-nicotinamide-adenine-dinucleotide-nad-new (B-0403)
- "The product caused severe nausea and dizziness. This increased daily until I realized it was the agemate. Symptoms gradually subsided over a week once usage stopped." — 1★, 2026-10-28, https://www.trustpilot.com/reviews/6ae1edce9675b1619b7b27af (B-0237)
- "This product made me feel awful I had heart palpitations , trouble breathing and dizziness . I contacted them and no offer of refund only after 4 doses . Soon as I stopped use symptoms stopped ." — 1★, 2026-11-29, https://www.trustpilot.com/reviews/6b0cc72c50a53e72812d5fe3 (B-0241)


subscription_trap examples:
- "Apparently, they’re 30 day money back guarantee is only on your first order. I tried to cancel my next sub subscription shipment and it wouldn’t work and now they won’t let me return it." — 1★, 2026-11-18, https://happyaging.com/products/nad-women-longevity-formula (B-0382)
- "I've been taking this product as directed and at significant expense for a couple of years. Given that I am still taking it after all this time and with no discernable effect is actually embarassing. This review is a wake up call to cancel this waste of money." — 1★, 2018-08-28, https://www.elysiumhealth.com/products/basis (B-0396)
- "I've been taking Elysium/Basis for six months now, and I haven't noticed even the slightest change in my vision or memory. Also, I'm supposed to get one month of Basis free, because my friend referred me to Elysium. I'm not sure that I will be receiving the seventh jar, since I was just charged [cut]" — 1★, 2018-03-25, https://www.elysiumhealth.com/products/basis (B-0392)


price examples:
- "Haven’t felt any difference whatsoever from using either the NAD nor the Glutathione. It is a very expensive product and to feel zero effect is very disappointing." — 2★, 2026-12-11, https://www.trustpilot.com/reviews/6b1c892c2b3d90a1435cabfa (B-0414)
- "Tru Niagen has an excellent marketing website; unfortunately, the product is extremely expensive - which I wouldn't mind - - if it produced results. It doesn't - can't tell any difference whatsoever after over a year of use." — 2★, 2022-11-19, https://yotpo.com/go/f2yRhysd (B-0425)
- "I've been taking Elysium/Basis for six months now, and I haven't noticed even the slightest change in my vision or memory. Also, I'm supposed to get one month of Basis free, because my friend referred me to Elysium. I'm not sure that I will be receiving the seventh jar, since I was just charged [cut]" — 1★, 2018-03-25, https://www.elysiumhealth.com/products/basis (B-0392)


taste_smell_texture examples:
- "DO NOT PURCHASE!! You are UNABLE TO CANCEL SUBSCRIPTION AGEMATE TAKES MONEY OUT EVERY MONTH AND SENDS PRODUCT YOU DO NOT WANT. It doesn’t taste nice, and no results" — 1★, 2026-12-23, country AU, https://agemate.com/products/daily-longevity-blend (B-0144)
- "I think this item has not been stored properly in a dry and temperature controlled environment, same as the pro health trans resveratrol powder i bought at the same time. I don't have confidence that the product is effective. it's difficult to get the right amount in the scoop because the powder is [cut]" — 1★, 2025-02-28, country US, https://www.iherb.com/r/prohealth-longevity-nmn-pro-powder-1-05-oz-30-g/114175?sort=5&p=2 (B-0055)
- "Worst experience ever with Agemate product all-in-one Daily Longevity Blend. The product has no effect on my health at all. The color of the powder, once mixed into water, is not blue or purple, but brown. After a few days, the gray powder turned into a dark, compact paste that was unusable. I wish [cut]" — 1★, 2026-12-09, country FR, https://agemate.com/products/daily-longevity-blend (B-0134)


## (c) Why women gave up on each menopause / perimenopause supplement

Menopause-supplement rows in the CSV: **291**; 1–2★: **160**. "Gave up" below = 1–2★ rows (plus Amazon negative snippets, which have no star). Reasons are objection tags; named side effects in brackets. Small numbers per product: read them as a list of what was said, not as rates.


### Amberen
Rows 64; gave-up rows **57** (9 of them state perimenopause/menopause themselves). Sources: store_review 33, trustpilot 20, amazon_review 4.

- Reasons: no_effect 20; side_effects 20; takes_too_long 4; ingredient_concern 4; delivery_problem 3; taste_smell_texture 2; hype_or_influencer_scam 2; refund_or_return_problem 2; placebo 1.
- Side effects named: headache 9; nausea_stomach 8; diarrhea 3; bloating_gas 3; more_tired 1; weight_gain 1; constipation 1; swelling 1; jitters_anxiety 1; hot_flashes_worse 1.

Worst stories:
- "I was INCENTIVIZED with a free sample from @Influenster and Amberen Menopause Relief capsules for my ￼honest review. I was super disappointed! I mainly started taking these because it expresses that it deals with fatigue, irritability, anxiety, and stress related to menopause. I started taking AMBEREN and at the end of week 2 woke up three nights in a row, covered in sweat!￼ Unfortunately, I cannot recommend this product. The only positive insight I have is they are easy to [cut]" — 1★, 2023-06-25, country US, https://www.walmart.com/reviews/product/49527314?sort=rating-asc (B-0639)
- "Been on this for 3 weeks. It did stop hot flashes pretty much at night. Other than that I have felt extremely bloated (look 9 weeks pregnant) with horrible gas and constipated since taking it. I've also been getting headaches every day that nothing relieves. I have been extremely tired to the point of falling asleep at my desk or at a red light starting about 2 in the afternoon...it only started since taking this." — 2★, 2021-10-11, https://www.trustpilot.com/reviews/61648d6cd12ab8ef5164125e (B-0536)
- "...The last two days I've experienced excruciating headaches, diarrhea, nausea and vomiting soon after taking this product...." — no★, no date, https://www.amazon.com/dp/B0GHHJ4CNN#R308DF7B2TYQCY (B-0474)


### Happy Mammoth Hormone Harmony
Rows 61; gave-up rows **35** (16 of them state perimenopause/menopause themselves). Sources: trustpilot 34, store_review 1.

- Reasons: no_effect 25; side_effects 14; refund_or_return_problem 10; bad_customer_service 7; price 6; takes_too_long 4; delivery_problem 3; too_many_pills 2; hype_or_influencer_scam 2.
- Side effects named: nausea_stomach 5; bloating_gas 5; weight_gain 4; headache 2; dizziness 2; more_tired 1; jitters_anxiety 1; constipation 1; mood_worse 1; palpitations 1.

Worst stories:
- "I tried the hormone harmony tablets after seeing lots of advertisements online about them. It was easy to navigate to the Web page and buy the product, shipping was quick and communication was good. Unfortunately the tablets themselves did not do as promised. After my first dose I sufferered from headaches, feelings of dizziness, visual disturbances and nausea. I stopped taking the pills as I felt so ill. I was unsure if fatigue had played a part in some of this reaction, so [cut]" — 2★, 2025-07-07, https://www.trustpilot.com/reviews/686c030993d77d410579f5e5 (B-0582)
- "I bought the hormone harmony and the meno daily…… what a waste of money. They made all my symptoms 10x worse my anxiety went through the roof and I was just constantly feeling on edge and jittery, the bloating and indigestion I experienced was very unpleasant I stopped feeling hungry all together and had no appetite. Since stopping taking these a couple of days later I’m feeling much better, much more in control of my symptoms off the tablets. So no I wouldn’t recommend [cut]" — 1★, 2024-09-23, https://www.trustpilot.com/reviews/66f12927c7af25c4da694bdc (B-0566)
- "I used Hormone Harmony for about four weeks, hoping it would help with hot flashes, energy levels and weight management. Unfortunately, I didn’t notice any of the positive effects I was hoping for. Instead, during the time I was taking the supplement, I started experiencing some unusual symptoms, including episodes of heart palpitations, dizziness and what felt like sudden drops in blood pressure, as well as bleeding gums despite not having changed my dental care routine. I [cut]" — 1★, 2026-09-09, https://www.trustpilot.com/reviews/6aa1c08694a49082da0484d5 (B-0592)


### Estroven
Rows 39; gave-up rows **25** (4 of them state perimenopause/menopause themselves). Sources: store_review 21, amazon_review 4.

- Reasons: no_effect 18; side_effects 9; takes_too_long 3; refund_or_return_problem 2; wears_off 1; price 1; ingredient_concern 1.
- Side effects named: headache 4; nausea_stomach 3; bloating_gas 2; more_tired 1; hot_flashes_worse 1; diarrhea 1; rash_itch_hives 1; weight_gain 1.

Worst stories:
- "I have the WORST side effects from this and I'm so bummed. Migraine headache, bloating, gas, diarrhea and nausea." — 1★, 2025-07-23, country US, https://www.walmart.com/reviews/product/939634552?sort=rating-asc (B-0669)
- "I started taking Estroven Complete about 3 months ago, first time using didn't notice any changes, by 2nd moth started to have continued diarrhea and stomach cramps and bad bloating. I though I was coming down with a stomach flu it was that bad however I stopped all supplements to give my body a chance to recoup some. By 3rd month I realties this product was the culprit. Severe stomach cramp and diarrhea was back. It never did help with my menopause systems." — 1★, 2022-04-05, country US, https://www.walmart.com/reviews/product/465903933?sort=rating-asc (B-0633)
- "Did not work for me gave me horrible headaches as well as making me drowsy during the day ended up returning it and getting a full refund will stick..." — no★, no date, https://www.amazon.com/dp/B0BHC66LZP#RFS43GHV1911P (B-0457)


### Bonafide (Relizen / Serenol / Thermella / Noctera)
Rows 33; gave-up rows **19** (2 of them state perimenopause/menopause themselves). Sources: store_review 16, trustpilot 3.

- Reasons: no_effect 7; side_effects 7; refund_or_return_problem 3; bad_customer_service 3; delivery_problem 2; wears_off 2; safety_cancer_fear 2; damaged_or_quality_issue 1; subscription_trap 1.
- Side effects named: hot_flashes_worse 3; more_tired 2; jitters_anxiety 1; mood_worse 1; nausea_stomach 1; allergic_reaction 1; blood_pressure 1; insomnia 1.

Worst stories:
- "After two weeks of use I started having hot flashes at night, which I didn’t have before. I became anxious and had heart palpitations, as well as becoming depressed which became worse every day. By three weeks I was miserable. At first I didn’t think it was this product, but after doing research I found that it affects serotonin. I found this information on other websites. I can’t find it anywhere on the product website. I’m already on antidepressants, so I’m wondering if [cut]" — 1★, 2023-07-17, https://yotpo.com/go/hVqyfVi2 (B-0696)
- "This product almost killed me I was having an allergic reaction. I was in three different emergency rooms chest pain blood pressure dropping hurt to breath. I’ve never been so sick! I had such bad stomach pains. It caused gastritis Gerd & stomach erosion. Also my heart developed a block due to the allergic reaction. I can not stress how dangerous this product is." — 1★, 2023-08-28, https://yotpo.com/go/hVqyfVi2 (B-0697)
- "First I am a breast cancer survivor & have menopause. Due to the breast cancer, I can not do any hormones. Started using over a month ago, the first week started to see an improvement in sleep, falling a sleep easily, not waking up multiple times a night, not sleepy in mornings. But now all of that has returned in the second month of taking. So disappointed because I finally was sleeping all night and felt so much better in the morning. Now I am back to not able to fall [cut]" — 2★, 2026-04-30, https://yotpo.com/go/m96zHd43 (B-0705)


### O Positiv MENO
Rows 20; gave-up rows **19** (0 of them state perimenopause/menopause themselves). Sources: store_review 16, amazon_review 2, trustpilot 1.

- Reasons: side_effects 7; no_effect 7; subscription_trap 4; refund_or_return_problem 2; taste_smell_texture 1; price 1; bad_customer_service 1; damaged_or_quality_issue 1; pill_size_or_hard_to_swallow 1.
- Side effects named: weight_gain 2; bloating_gas 2; bleeding_spotting 2; hot_flashes_worse 1; rash_itch_hives 1; headache 1; brain_fog 1; jitters_anxiety 1; mood_worse 1.

Worst stories:
- "I was so excited to receive thus product as I'm going through the changes and I'm not liking it. Between the hot flashes and night sweats, I needed something to help me. This wasn't it and I'm deeply disappointed. After one dose I started spotting and that was a bit shocking. Plus it made me feel funny and bloated. I took it for 2 days and said "nope" we're done. I can't deal with the spotting coming out of nowhere and not being prepared for it. Guess I'll just deal with the [cut]" — 1★, 2024-06-06, country US, https://www.walmart.com/reviews/product/14743005193?sort=rating-asc (B-0619)
- "Will not be taking these so now I feel like I wasted my money and wish I could get it back. Severe spotting out of nowhere, and that doesn't fly with me. Gaining weight wasn't supposed to happen but did... put my body out of whack and now I'm trying to get it back to the way it was BEFORE I started taking them. I guess I'll just stick to the night sweats and hot flashes vs out of nowhere bleeding and staining of clothes!" — 1★, 2024-06-10, country US, https://www.walmart.com/reviews/product/14743005193?sort=rating-asc (B-0620)
- "Honestly I didn't like it at all. The only reason I purchased was bc the ad talked about libido. I wasn't having any of the other symptoms… so, one week in and I had 3 days of the worst anxiety/irritability I've ever had. Even had my own mother ask me what was wrong with me bc I wasn't acting myself. I felt “crazy”… stopped the meds and now 2 days later…. Back to normal. So, it's a no for me. :woman-shrugging:" — 1★, 2024-06-25, country US, https://www.walmart.com/reviews/product/14743005193?sort=rating-asc (B-0621)


### Black Girl Vitamins (Peri) Meno-Chill
Rows 20; gave-up rows **4** (0 of them state perimenopause/menopause themselves). Sources: store_review 3, trustpilot 1.

- Reasons: subscription_trap 2; no_effect 1; bad_customer_service 1.
- Side effects named: none named.

Worst stories:
- "I ordered Meno-Chill looking for relief from hot flashes. Now, I need relief from dealing with this company! Somehow, I didn't just order one bottle, I ordered a monthly subscription. After the second shipmemt, I cancelled. Black Girl Vitamins sent an email confirmation of the cancellation THEN CHARGED MY CREDIT CARD THE NEXT MONTH FOR ONGOING SHIPMENTS. Do not trust this company with your time, money, health and peace of mind. It's not worth it to now have to contact my [cut]" — 1★, 2026-11-04, https://www.trustpilot.com/reviews/6aeb87c3ffebc5efc9243ba3 (B-0555)
- "The product is ok but the website navigation, such as trying to update address information and cancel subscription is very non user friendly. They make it difficult for you to change or cancel . I recently moved and the subscription renewed and I couldn’t even cancel the order or make changes to the address. This is why I’m giving 2 stars is because of the website is very non user friendly." — 2★, 2026-10-01, https://blackgirlvitamins.co/products/peri-meno-chill (B-0493)


### Organifi Harmony
Rows 18; no 1–2★ rows collected.


### Rho Nutrition DIM+ / Hormone Balance
Rows 12; no 1–2★ rows collected.


### Better Body (Provitalize)
Rows 7; gave-up rows **7** (4 of them state perimenopause/menopause themselves). Sources: trustpilot 7.

- Reasons: no_effect 6; takes_too_long 2; refund_or_return_problem 1; taste_smell_texture 1.
- Side effects named: none named.

Worst stories:
- "I ordered both PreVitalize and ProVitalize on 23/09/22 from the UK. I have taken the tablets daily and they do not work for menopause or weight loss. I requested a refund within the 90 day period and I have heard nothing back from them. Today, I have completed their online form again on 30/12/22 to make a complaint about my request. Please can someone carry out my request and follow your promise of the 90 day money back guarantee?!" — 1★, 2022-12-30, https://www.trustpilot.com/reviews/63aecdf54d0773066a292fdc (B-0550)


### Health & Her Perimenopause
Rows 6; no 1–2★ rows collected.


### OLLY Balanced Perimenopause
Rows 4; gave-up rows **1** (0 of them state perimenopause/menopause themselves). Sources: amazon_review 1.

- Reasons: no_effect 1; taste_smell_texture 1.
- Side effects named: none named.


### The Purest Herbal Harmony
Rows 3; gave-up rows **2** (0 of them state perimenopause/menopause themselves). Sources: store_review 2.

- Reasons: taste_smell_texture 1.
- Side effects named: none named.


### Thorne Perimenopause Complete
Rows 2; gave-up rows **1** (0 of them state perimenopause/menopause themselves). Sources: amazon_review 1.

- Reasons: side_effects 1.
- Side effects named: hot_flashes_worse 1.

Worst stories:
- "I love Thorne products, but this was a miss for me. I actually slept worse and felt like my hot flashes increased for the three weeks I took this...." — no★, no date, https://www.amazon.com/dp/B0GMYXQJTN#R2EXBZ30ZTIAO (B-0477)


### vH Essentials Menopause Energy & Focus
Rows 2; gave-up rows **2** (0 of them state perimenopause/menopause themselves). Sources: store_review 2.

- Reasons: no_effect 1; takes_too_long 1.
- Side effects named: none named.


### All menopause supplements together (172 gave-up rows)

| reason | rows | share |
|---|---|---|
| no_effect | 86 | 50% |
| side_effects | 58 | 34% |
| refund_or_return_problem | 20 | 12% |
| takes_too_long | 14 | 8% |
| bad_customer_service | 13 | 8% |
| price | 10 | 6% |
| subscription_trap | 8 | 5% |
| delivery_problem | 8 | 5% |
| wears_off | 6 | 3% |
| taste_smell_texture | 6 | 3% |
| ingredient_concern | 5 | 3% |
| hype_or_influencer_scam | 4 | 2% |


Note on filtered store reviews: Happy Mammoth's own site (Okendo widget), sorted lowest rating first, gave 3 one-star and 2 two-star reviews in the first 200 before reaching 3★; its Trustpilot low-star pages gave 81 one/two-star reviews in 113 read. Brand-hosted star mixes are not a fair sample.


## (d) What happy NMN / NAD buyers say they felt, and how fast

4–5★ NMN/NAD rows in the CSV: **247** (NMN 154, other NAD 93; 193 are brand-hosted, 15 incentivised; 108 state peri/menopause). These rows were chosen for women/age/menopause words and for energy talk, so this is what such buyers say, not a rate for all buyers.

| what she says she felt | 4–5★ rows | NMN only | peri/meno stated |
|---|---|---|---|
| energy | 151 | 93 | 62 |
| focus | 48 | 29 | 19 |
| skin_hair_nails | 36 | 21 | 16 |
| sleep | 28 | 19 | 14 |
| mood | 25 | 16 | 15 |
| weight_or_bloat | 14 | 10 | 7 |
| hot_flash_relief | 6 | 4 | 4 |
| joint_relief | 6 | 5 | 4 |


How fast — time frame named in the 151 4–5★ rows that report more energy (a row can name more than one; the tag is the time frame in her words, which is sometimes how long she has taken it rather than when she first felt it):

| time frame named | rows |
|---|---|
| months | 45 |
| no time named | 35 |
| weeks | 33 |
| days | 13 |
| days + months | 10 |
| days + weeks + months | 6 |
| days + weeks | 5 |
| weeks + months | 4 |


Finer read of the same 151 rows (literal time words anywhere in the quote; a row can hit several):

| time words | rows |
|---|---|
| same day / first dose / next day | 14 |
| 2–6 days / "a few days" | 3 |
| about a week | 7 |
| 2–3 weeks | 26 |
| about a month (4–6 weeks) | 17 |
| 2–3 months or more | 58 |


Fast examples (5 rows put energy next to first-dose / same-day / next-day / immediately words):
- "My 'Age Mate' has become the most important part of my daily routine. Life is hectic, and menopause is just around the corner, but the moment I take this in my water first thing, I am immediately energised and ready to take on the day. Truly, I haven't caught [cut]" — 5★, 2025-09-15, country AU, https://agemate.com/products/daily-longevity-blend (B-0096)
- "Agemate has giving me energy from day one. I feel so energized all day. My mood swings are better. Going through menopause and this has been helping me. Love it!!" — 5★, 2026-02-16, country US, https://www.trustpilot.com/reviews/6993264314c5a3d194f8cce5 (B-0228)
- "This NAD product delivers MORE than the sellers tell you in the BEST way. I only put half of a capsule’s contents into my morning smoothie and immediately feel more refreshed, more energized and also calm. I highly recommend Cata-Kor Liposomal NAD+ to you. [cut]" — 5★, 2026-07-12, https://cata-kor.com/products/nad-advanced-500mg (B-0294)
- "I started taking the founders bundle (NAD, Magnesium and Resveratrol + Curcumin) during my 75 hard challenge (75 days of 2 45 minute workouts a day) I was doing weight training and cycling for my exercise. I’m 40 years old and these supplements gave me [cut]" — 5★, 2025-04-11, https://rhonutrition.com/products/liposomal-nad (B-0301)

Slow / gradual examples (6 rows say it took weeks-months or was gradual):
- "I am a 55-year-old woman and have been taking this NMN supplement at 1,000 mg per day. The capsules are easy to swallow, and the quality feels reliable. After using it consistently, I notice better daily energy and less fatigue. The results are gradual but [cut]" — 4★, 2026-01-22, country TH, https://www.iherb.com/r/nutricost-nmn-60-capsules-250-mg-per-capsule/145577?sort=5&p=2 (B-0061)
- "Since going into menopause and diagnosed with hypothyroidism, I thought I’d give Agemate a whirl as I was searching for an all in one supplement to help support hypothyroidism (amino acids) and some of the symptoms I’m suffering with the menopause, my main [cut]" — 5★, 2024-09-28, country GB, https://agemate.com/products/daily-longevity-blend (B-0070)
- "I’ve been taking AgeMate for six months, at the time I started taking my husband had been in hospital and I became his caregiver. It was a slow process for me and that was fine because I know it takes time for your body to adjust and recover as I have taken [cut]" — 5★, 2026-09-17, country US, https://agemate.com/products/daily-longevity-blend-nr (B-0124)
- "I've been exhausted for over 10 years and thought why not give it a try. I'm so glad I did. It's only been 2 weeks but I already feel the difference in my energy levels. I've not had a good night's sleep for most of those years and the first night I tried [cut]" — 5★, 2026-10-04, https://www.trustpilot.com/reviews/6ac2ebe277d1e5e90364b0f1 (B-0236)


## (e) Side effects named

A side effect is counted only where the reviewer ties it to the product (gave me / caused / since taking / had to stop). CSV rows only.

| side effect | NMN (276 rows) | other NAD (159 rows) | menopause supplements (291 rows) | all rows |
|---|---|---|---|---|
| headache | 6 | 3 | 16 | 25 |
| nausea_stomach | 7 | 0 | 17 | 24 |
| bloating_gas | 1 | 0 | 13 | 14 |
| weight_gain | 0 | 1 | 9 | 10 |
| dizziness | 4 | 1 | 2 | 7 |
| more_tired | 1 | 1 | 5 | 7 |
| jitters_anxiety | 0 | 3 | 4 | 7 |
| hot_flashes_worse | 0 | 0 | 7 | 7 |
| mood_worse | 1 | 0 | 4 | 5 |
| diarrhea | 1 | 0 | 4 | 5 |
| swelling | 2 | 1 | 1 | 4 |
| insomnia | 3 | 0 | 1 | 4 |
| rash_itch_hives | 2 | 0 | 2 | 4 |
| palpitations | 3 | 0 | 1 | 4 |
| bleeding_spotting | 1 | 0 | 2 | 3 |
| constipation | 1 | 0 | 2 | 3 |
| brain_fog | 1 | 0 | 1 | 2 |
| joint_muscle_pain | 1 | 0 | 0 | 1 |
| flushing | 0 | 1 | 0 | 1 |
| heartburn_reflux | 0 | 0 | 1 | 1 |
| allergic_reaction | 0 | 0 | 1 | 1 |
| blood_pressure | 0 | 0 | 1 | 1 |
| acne_breakouts | 0 | 0 | 0 | 1 |


Rows naming at least one side effect: NMN 20, other NAD 9, menopause supplements 59.


NMN/NAD side-effect quotes:
- "I was taking this product for two weeks, and it gave me heart palpitations, insomnia, dizziness, and blurred vision." — 1★, 2025-11-13, country US, https://www.iherb.com/r/prohealth-longevity-nmn-pro-powder-1-05-oz-30-g/114175?sort=5&p=1 (B-0057)
- "Cost to much for what it does . Sneaky subscription base product, did not feel or notice any change only side effects giving me gut cramps and headaches with fuzzy vertigo." — 1★, 2026-12-17, https://agemate.com/products/welcome-kit (B-0136)
- "I Had one spoon as per directions on the box. Had a very serious reaction, started throwing up and ended up with severe body ache and headache. Had to get emergency medical help. Would like to know if this has happened with other folks. Thanks" — 1★, 2022-08-29, https://www.prohealth.com/products/prohealth-nmn-pro-complete-1000-mg-75-grams-ph578 (B-0155)
- "I started taking half a dozen first thing in the mornings. Gave me bad indigestion and diarrhoea so I reduced to 1/4 of a scoop. I ended up getting really tired and had to lay down to rest. After 5 days I felt no better and the Lymph node bottom of left ear swell up and very sore. I discontinued [cut]" — 1★, 2025-10-01, https://simplynootropics.com/products/nmn-powder (B-0210)
- "The customer service was excellent, however the products did not agree with me. I tried 3 different products and none of them agreed with my body. The collagen vital beauty gave me a stomach ache and bloating evrytime I took it. The ageless nmn gave me flu like symptoms, I had body aches and [cut]" — 2★, 2026-10-28, https://www.trustpilot.com/reviews/6ae16dee6a715f37cb809c87 (B-0265)
- "When I first tried this I started with a full scoop which turned out to be too much. I got a headache and I was waking up between 2:30-4 a.m. with my mind racing. I reduced the dose to 1/4-1/3 scoop which stopped the headaches but I was still waking up early. I stopped taking it for a couple of [cut]" — 4★, 2024-02-11, https://www.iherb.com/r/california-gold-nutrition-nmn-powder-1-06-oz-30-g/112136?sort=6&p=3 (B-0040)
- "Increased my energy levels but also gave me heart palpitations and itchy skin. I stopped taking it." — 3★, 2026-05-25, country US, https://www.iherb.com/r/prohealth-longevity-nmn-pro-1000-60-capsules-500-mg-per-capsule/114167?sort=5&p=3 (B-0049)
- "I had a bad reaction the capsule form of NMN (stomach pain/nausea) I will be contacting customer support and switching back to the powder." — 1★, 2025-09-02, https://renuebyscience.com/ (B-0203)


## (f) Sources that blocked me, and what was used instead

Nothing was logged into, no captcha or bot check was worked around, no archive or mirror was used.

- **Amazon review pages** (/product-reviews/ and review permalinks): sign-in wall. Not passed. Only the "Customers say" review excerpts printed on the public product (/dp/) pages were read (Firecrawl scrape) -> Amazon rows have NO star and NO date and are marked SNIPPET. The Firecrawl "Alexandria" Amazon-reviews provider returned the same highlights only (5 credits, no extra reviews). So the "Amazon trick" gave excerpts, not full 1-star reviews.
- **iHerb review API**: captcha (PerimeterX). Not passed. The public review pages (/r/...) were read instead; iHerb pays reviewers credit ("Rewarded review") -> marked incentivised.
- **Trustpilot and Walmart with a plain fetch**: bot check. Read through Firecrawl scrape instead (the brief's named tool).
- **Target**: search/review pages unavailable.
- **No Trustpilot page / zero reviews**: cata-kor.com, wonderfeel.com, getwonderfeel.com (0 reviews), thepurest.co, velrova.com, wilewomen.com, jinfiniti.com (0).
- **Sites that refused or did not load**: youthlabs.com (403), drinkag1.com (429), wilewomen.com and hellowile.com (unreachable).
- **No review widget found in the page**: wonderfeel.com, velrova.com, us.wellnessnest.co, heyperry.com, amberen.com. O Positiv's own-site review key was not found (its reviews were read as copied onto Walmart, plus Amazon excerpts).
- **WelleCo**: review widget seen but not harvested; its Trustpilot "menopause" search gave 1 review.
- **Cata-Kor on-site**: the 1-star and 2-star filters returned nothing (978 reviews, all shown ones 3-5 star).

On-site reviews for Cata-Kor, AgeMate, The Purest, Rho Nutrition, ProHealth, Rovina (Judge.me), Happy Aging and Black Girl Vitamins (Loox), Happy Mammoth, Simply Nootropics, Elysium, Renue by Science (Okendo), Bonafide, Tru Niagen, Partiqlar, Organifi, BiOptimizers (Yotpo) were read from the public review-widget feeds those pages load (plain fetch, no login). All are brand-hosted: the seller chooses what shows.

## Limits and NOT PROVEN

- **NOT PROVEN: that US perimenopausal women already buy NMN capsules in numbers.** Searched: review excerpts on 16 Amazon NMN/NAD/NR product pages, 4 iHerb NMN products (320 reviews), 2 Walmart NMN listings, Trustpilot pages of 17 NMN/NAD/longevity sellers (keyword searches for menopause/perimenopause/hormone where the page exists), on-site review search on 6 stores. Amazon, iHerb and Walmart NMN reviews: 1 mention of menopause each on Amazon and iHerb, 0 of perimenopause. NMN/NAD rows where she states peri/menopause AND the US is stated: **8**. Rows that are NMN (not other NAD) with peri/menopause stated: 82, of which AgeMate 65.
- **AgeMate is an Australian brand and its main product is a flavoured powder blend with NMN** ("Daily Longevity Blend"), not a plain NMN capsule; most of its reviewers who give a place are in AU/NZ/GB. Its peri/menopause reviews show the idea resonates with women in midlife, not that US women buy NMN capsules. Rho Nutrition's product is liposomal NAD+ liquid; Happy Aging's is an NAD+ capsule/shot (both tagged nad_other).
- **Country**: 121 of 766 rows are US-stated or US-site (Walmart, iHerb US profiles, stated locations); 66 are another stated country; 579 give no country (blank, not assumed US).
- **Trustpilot reviews are about the company**, so product_type there = the company's main product, or what the text names. A Trustpilot row can be a delivery complaint with no product experience.
- **Selection**: rows were picked on purpose (women/age/menopause words; low stars; energy talk). Star mixes in the CSV are not market rates. Base rates are the store-search totals in (a).
- **Brand-hosted and incentivised**: 413 rows are brand-hosted, 64 incentivised, 63 copied onto Walmart from a brand site. Treat their praise as weaker evidence than their complaints.
- **Thin cells**: iron/B12 8 rows, magnesium 12, greens/multi 20, adaptogen (ashwagandha) 0. NOT PROVEN what peri women say about iron, B12, magnesium or ashwagandha for tiredness: Black Girl Vitamins Iron Gummies (240 reviews read) had 0 mentions of menopause/perimenopause/hormones; Trustpilot "menopause" searches on Goli, Active Iron, MaryRuth, Thorne, Ritual, BiOptimizers, Moon Juice gave 0-3 reviews each. Wile, Perry, Velrova, Youth Labs, Wonderfeel, Wellness Nest: no reviews collected.
- **Tags are keyword reads** with hand checks on identity (gender, age, peri/menopause), outcomes in 4-5 star rows and side effects. Other tags were spot-checked, not all read one by one.
