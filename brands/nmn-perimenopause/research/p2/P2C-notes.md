# P2C notes — what exhausted women in perimenopause say in their own words (discussion half of the §2C data bank)

**Scope:** one problem, no product: US women in perimenopause who are exhausted. Lane C = discussion sources only (no product reviews). Read date for every row: 2026-12-27. Every count below was made by script from `P2C-social.csv`; quotes are copied exactly (cut only with "..."), each with row id and URL. SNIPPET = search-result text, page not opened.

## How the sample was built

| Source type | Rows | How found (all on 2026-12-27) | Solidity |
|---|---|---|---|
| youtube_comment | 193 | YouTube search (no login) for 20 queries ("perimenopause fatigue", "perimenopause exhaustion", "why am I so tired perimenopause", "perimenopause brain fog exhausted", "perimenopause symptoms nobody told me", "perimenopause tired all the time", "perimenopause Mary Claire Haver", "perimenopause energy crash", "perimenopause Mel Robbins", "perimenopause my story exhausted", "perimenopause symptoms at 40", "perimenopause my experience", "I thought I was dying perimenopause", "perimenopause rage exhaustion mom", "perimenopause HRT changed my life", "perimenopause at 38", "perimenopause working mom exhausted", "perimenopause normal bloodwork dismissed", "signs of perimenopause", "perimenopause insomnia 3am"); public watch pages opened in a headless browser, comments scrolled (cap about 400-760 per video); kept first-person comments matching a tiredness word list; 954 such comments from 52 videos in the pool, 265 of them mention peri; the peri-mention ones were read and tagged first. Loading stopped when YouTube began returning a "unusual traffic" bot check (not bypassed). | VERBATIM |
| facebook | 166 | Firecrawl search x4: `site:facebook.com/groups perimenopause exhausted tired all the time`; `site:facebook.com/groups/herspaceperimenopauseandmenopausesupport exhausted OR fatigue OR "so tired" OR "no energy"`; `site:facebook.com/groups/2079000062644112 exhausted OR fatigue OR "no energy" OR "brain fog" perimenopause`; `site:facebook.com/groups perimenopause "I'm so exhausted" OR "bone tired" OR "tired all the time" work kids "bloodwork" OR "labs"`. Public group post pages opened without login in a headless browser: the post plus the 2-3 comments Facebook shows to a logged-out visitor (135 posts, 493 texts in the pool). 44 rows are non-Reddit rows reused from the earlier pass (`../C-social.csv`) with original URL and date. | VERBATIM |
| reddit | 117 | Firecrawl search x6, `includeDomains reddit.com` (queries: `perimenopause exhausted all the time "I am" OR "I'm" tired no energy` · `perimenopause fatigue "bloodwork" OR "labs" normal doctor said exhausted` · `perimenopause "afternoon crash" OR "brain fog" OR "can't function" work exhausted 40s` · `perimenopause fatigue "finally" energy back what helped "I started" HRT OR iron OR testosterone OR creatine OR B12` · `perimenopause exhausted "tried everything" OR "nothing works" OR "nothing helps" tired all the time supplements` · `perimenopause "so tired" OR exhausted kids husband work "I can't" 40s "I used to"`). Search-result text only; no Reddit page opened; no paid Reddit provider; none of the earlier pass's Reddit rows used. | SNIPPET |
| forum | 68 | DC Urban Moms (US site) board "Perimenopause, Menopause, and Beyond": board index fetched with curl, 26 threads chosen by title (tired / fatigue / energy / sleep / doctors / perimenopause symptoms), every page of each thread fetched (581 posts), posts about tiredness tagged (65 rows). Plus 3 search-result snippets from Mayo Clinic Connect and Mumsnet (UK, labelled). | VERBATIM (DCUM) / SNIPPET |
| other | 18 | Reader comments under four posts of The Vajenda (Substack, Dr. Jen Gunter) on iron, fatigue and perimenopause, read through Substack's public comments endpoint (17 rows); Goodreads reader reviews of five menopause books fetched by ISBN (150 reviews read, 1 usable row). | VERBATIM |
| x | 3 | Firecrawl search `perimenopause fatigue exhausted "I'm so tired" OR "bone tired" OR "no energy"` on x.com/twitter.com returned 2 junk results; the 3 rows are X snippets reused from the earlier pass with original URLs. | SNIPPET |
| trustpilot | 2 | Trustpilot blocked direct fetch (AWS WAF); one Firecrawl search on trustpilot.com for Midi / Winona / Alloy / Evernow reviews; only search-result text used. | SNIPPET |
| **Total** | **567** | 7 source types | VERBATIM 442 · SNIPPET 125 |

**Skipped as not a real customer voice (reported, not counted):** 65 texts — seller/affiliate posts 20, coach voice 15, practitioner/clinician/author voice 6, not her own experience or advice-only 6, marketing seed posts 3, engagement bait 2, creator sponsor or telehealth promo comments 4, the same text pasted under two videos to promote a playlist 2, templated book plug 1, suspected brand plug 1, suspected app plug 1, needs-context or no tiredness visible 4. Sellers and coaches are a visible part of the Facebook groups (35 of the 65 skips).

## The four-way split (kept separate in every count)

| Group | Rows | of which tagged with a tiredness pain | of which the quote contains a tiredness word |
|---|---|---|---|
| peri stated | 166 | 105 | 109 |
| peri implied | 30 | 21 | 21 |
| suspects peri | 66 | 50 | 49 |
| peri/meno venue, stage unstated | 262 | 188 | 200 |
| menopause/post | 24 | 20 | 19 |
| general tired adult | 18 | 15 | 14 |
| other | 1 | 0 | 0 |
| **All** | **567** | **399** | **412** |

- **Target check.** Rows: 567 (target 400+) from 7 source types (target 6+; x and trustpilot hold only 5 rows between them). **Women who state or clearly imply perimenopause AND describe tiredness: 126 by tiredness tag (stated 105 + implied 21); 136 if any tiredness word in the quote is counted. Target was 250 — NOT MET.** The other stated/implied rows describe brain fog, sleep loss or dismissal without a tiredness statement in the kept text.
- "Tiredness pain tag" = any of: exhausted_all_day, wake_unrefreshed, afternoon_crash, need_naps, sleeping_all_the_time, heavy_limbs_or_body, sudden_crashing_fatigue, no_energy_for_kids_or_partner. "Tiredness word" = regex `tired|exhaust*|fatigue*|no/low/zero energy|energy|drained|worn out|wiped out|nap*|sluggish|letharg*|sleepy|zombie` on the quote text.
- 249 of the 262 "venue, stage unstated" rows sit in a venue whose name or thread title contains the word perimenopause (r/Perimenopause, a Facebook group named for perimenopause, a perimenopause video or thread); 181 of those carry a tiredness tag. They are NOT counted as perimenopausal: the woman did not say it.
- **Country:** not stated 491 · US 65 · GB 3 · ZA 2 · JM 2 · CA 2 · KE 1 · IN 1. The 65 US rows are all DC Urban Moms (US site). For Facebook, YouTube, Reddit and Substack the country is NOT PROVEN unless she states it; non-US posters are present (UK, Jamaica, South Africa, Canada, Kenya, India stated).
- **Gender signal:** women_community 241 · woman 209 · woman;women_community 98 · unknown 18 · man 1. "women_community" alone = peri/menopause venue, her own words give no gender signal.
- **Age in her own words** (170 rows give a number): under 38: 7 · 38-39: 10 · 40-44: 55 · 45-49: 61 · 50-54: 29 · 55+: 8. Other rows give no age; no age was assumed.

## (a) Pains

520 of 567 rows carry at least one pain tag. Counts by group:

| Tag | All rows | Peri stated | Peri implied | Suspects | Venue, stage unstated | Menopause/post | General |
|---|---|---|---|---|---|---|---|
| exhausted_all_day | 378 | 101 | 19 | 44 | 179 | 20 | 15 |
| brain_fog | 143 | 64 | 8 | 20 | 41 | 6 | 4 |
| insomnia_or_3am_wake | 111 | 50 | 5 | 15 | 35 | 2 | 4 |
| night_sweats_hot_flashes | 68 | 34 | 7 | 17 | 7 | 3 | 0 |
| heavy_or_irregular_periods | 66 | 28 | 8 | 22 | 3 | 1 | 4 |
| anxiety | 56 | 26 | 7 | 10 | 10 | 2 | 1 |
| joint_or_muscle_aches | 52 | 24 | 4 | 6 | 15 | 2 | 1 |
| dismissed_by_doctor | 51 | 21 | 5 | 13 | 5 | 4 | 3 |
| rage_or_mood | 49 | 31 | 2 | 6 | 8 | 2 | 0 |
| bloodwork_normal | 47 | 8 | 4 | 13 | 17 | 4 | 1 |
| cant_function_at_work | 47 | 14 | 4 | 2 | 22 | 3 | 2 |
| depression_flat | 41 | 21 | 3 | 4 | 11 | 2 | 0 |
| wake_unrefreshed | 41 | 7 | 2 | 5 | 24 | 1 | 2 |
| weight_gain | 28 | 18 | 1 | 6 | 2 | 1 | 0 |
| no_motivation | 27 | 9 | 0 | 0 | 17 | 1 | 0 |
| dizziness_or_vertigo | 22 | 11 | 5 | 4 | 1 | 0 | 1 |
| not_myself | 22 | 7 | 3 | 3 | 8 | 1 | 0 |
| memory_loss | 21 | 9 | 2 | 4 | 4 | 1 | 1 |
| headaches_or_migraines | 20 | 13 | 0 | 2 | 4 | 1 | 0 |
| heart_palpitations | 19 | 11 | 2 | 4 | 2 | 0 | 0 |
| need_naps | 19 | 5 | 0 | 2 | 11 | 1 | 0 |
| sleeping_all_the_time | 19 | 2 | 2 | 2 | 13 | 0 | 0 |
| gut_or_nausea | 17 | 8 | 4 | 3 | 1 | 1 | 0 |
| sudden_crashing_fatigue | 17 | 3 | 3 | 3 | 7 | 1 | 0 |
| afternoon_crash | 15 | 2 | 1 | 1 | 9 | 0 | 2 |
| dry_skin_or_eyes | 14 | 9 | 0 | 4 | 1 | 0 | 0 |
| hair_loss | 14 | 4 | 3 | 3 | 2 | 1 | 1 |
| low_libido | 14 | 7 | 0 | 4 | 1 | 1 | 1 |
| no_energy_for_kids_or_partner | 14 | 3 | 1 | 1 | 9 | 0 | 0 |
| cant_exercise_or_recover | 13 | 6 | 0 | 2 | 5 | 0 | 0 |
| muscle_weakness | 13 | 4 | 2 | 5 | 1 | 0 | 1 |
| worse_before_or_during_period | 13 | 5 | 4 | 2 | 2 | 0 | 0 |
| cancel_plans_or_withdraw | 12 | 6 | 0 | 0 | 6 | 0 | 0 |
| cant_keep_up_with_house_or_chores | 12 | 4 | 0 | 1 | 6 | 1 | 0 |
| felt_like_dying_or_seriously_ill | 11 | 8 | 0 | 2 | 1 | 0 | 0 |
| cant_concentrate | 10 | 3 | 1 | 1 | 5 | 0 | 0 |
| heavy_limbs_or_body | 10 | 1 | 2 | 0 | 7 | 0 | 0 |
| forget_words | 7 | 2 | 0 | 2 | 3 | 0 | 0 |
| relying_on_caffeine | 3 | 0 | 0 | 0 | 2 | 0 | 1 |

**exhausted_all_day** — 378 rows (peri stated 101 · peri implied 19 · suspects 44 · venue-unstated 179 · menopause/post 20 · general 15)
- "The irony.. I hit perimenopause at 40 but had post viral fatigue, which the Dr's all put down to perimenopause!. 14 yrs later still fatigued because those same Dr's had told me to do endurance exercise. Wish I'd seen this back then." — P2C-0170 · youtube_comment · peri stated · ~2021 · https://www.youtube.com/watch?v=8NxDQx1-uYE&lc=Ugw8rHp9OsrrRH4AVaR4AaABAg&pp=0gcJCUsANpG00pGi
- "Im new to the group.  Thanks for accepting me.  Im 43 and in late perimenopause.   Anyone else worse symptom is these awful headaches? These headaches,  insomnia,  and extreme fatigue are ruining my days." — P2C-0018 · facebook · peri stated · 2026-09-08 · https://www.facebook.com/groups/2079000062644112/posts/2271225350088248/
- "Yes. All this. And to make it even worse, I just found out because of my crazy heavy peri periods, I’m severely anemic. (Ferratin 5 Hg 89). I got an iron infusion and slowly all the energy is coming back." — P2C-0035 · facebook · peri stated · 2026-04-15 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1324144899594060/

**brain_fog** — 143 rows (peri stated 64 · peri implied 8 · suspects 20 · venue-unstated 41 · menopause/post 6 · general 4)
- "I’m crying.  You are validating my tachycardia and my belief it’s because of my perimenopause.  The cardiologist shrugged it off.  A woman.   /  / Thank you.   /  / I also am having bad brain fog.  No hot flashes." — P2C-0216 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=YdZWbSYBBMQ&lc=UgwGb9D3GfS89Uv9XF14AaABAg&pp=0gcJCUsANpG00pGi
- "I am almost 50 but entered perimenopause by my late 30s. I have managed most symptoms with diet and exercise but am struggling now with migraines, brain fog, insomnia and depression. This is getting rough." — P2C-0329 · youtube_comment · peri stated · ~2026-01 · https://www.youtube.com/watch?v=sC18OREUGPg&lc=UgxlW4KJEsHUf84UqMt4AaABAg
- "I'm almost 49 been in peri since 36. In the last 2 years I gained a ton of weight, feel like my whole body has arthritis, my brain feels like I have Dementia and I have zero energy! I need to work but worry I'm not doing good enough mostly because I..." — P2C-0013 · facebook · peri stated · 2026-08-14 · https://www.facebook.com/groups/2079000062644112/posts/2247681195775997/

**insomnia_or_3am_wake** — 111 rows (peri stated 50 · peri implied 5 · suspects 15 · venue-unstated 35 · menopause/post 2 · general 4)
- "I made it my mission to get better sleep in perimenopause. I cut out all alcohol, sugar, lost 20 pounds, started exercising, weight-lifting, took magnesium, melatonin, no water after dinner. It helped. But there are still nights where I toss and turn, sweat, and don't sleep well." — P2C-0418 · forum · peri stated · 2024-09-19 · https://www.dcurbanmom.com/jforum/posts/list/1224868.page#28378980
- "...The insomnia is the worst, I’m currently on a medication besides the one I take for anxiety and OCD for sleep  I no longer able to take naps like I used to.  Also have been experiencing panic/anxiety attacks. Not to mention cognitive decline. Sexual..." — P2C-0204 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=TTIlai-6kD8&lc=Ugxmw9zPmUGuDCNORhR4AaABAg
- "...But with the dizziness, clumsiness, weight gain, fatigue, sleep difficulty, hot flashes,and mood swings… I’m officially in perimenopause.️️️️" — P2C-0222 · youtube_comment · peri stated · ~2026-07 · https://www.youtube.com/watch?v=_GARgwujfUM&lc=UgwMFKwopCVbNaxn_Zt4AaABAg

**dismissed_by_doctor** — 51 rows (peri stated 21 · peri implied 5 · suspects 13 · venue-unstated 5 · menopause/post 4 · general 3)
- "I told my doctors I had fatigue (now I know it has a name) but my doctors never figure out that it was peri and menopause. I'm on hrt and it happens way less frequently but it happens from time to time. Maybe a couple of times in one year" — P2C-0231 · youtube_comment · peri stated · ~2023 · https://www.youtube.com/watch?v=iuGCRxJ1jgc&lc=Ugz_r9huOi8B3kLDGO54AaABAg
- "Thanks for sharing. I just turned 48 and for my birthday my body gave me the gift of perimenopause. I thought I had dementia. Nobody told me about the brain fog. I went to my gyno and I got fat shamed and never told that gaining weight was a thing. Thanks again for sharing" — P2C-0184 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=Ifd6_BzLTh8&lc=UgygZGap_h72nlCk91Z4AaABAg
- "...I really felt like I was losing my mind -- and even going to doctors was futile: "Just embrace it," and "How old are you? Oh, just tough it out, you're almost there." My PCP even sent me numerous depression quizzes and wouldn't listen to me when I..." — P2C-0567 · other · peri stated · 2024-11-16 · https://www.goodreads.com/book/show/177192239-the-menopause-brain

**bloodwork_normal** — 47 rows (peri stated 8 · peri implied 4 · suspects 13 · venue-unstated 17 · menopause/post 4 · general 1)
- "...Is that normal? All my blood works are normal" — P2C-0015 · facebook · peri stated · 2026-06-18 · https://www.facebook.com/groups/2079000062644112/posts/2194576431086474/
- "...Went to the ER n did all kinds of tests and all labs were fine. Noticing my heart rate spikes so much more often now. I really am miserable. Brain fog, urgency to urinate often, headaches, muscle and joint pain / Etc....." — P2C-0269 · youtube_comment · peri stated · ~2026-11 · https://www.youtube.com/watch?v=4BkyYiCvei4&lc=UgxfDfJVnS6vYnb6Au94AaABAg
- "...I've had my bloods checked & all came back normal. / I'm just looking for tips on how to deal with the exhaustion. Thanks" — P2C-0030 · facebook · peri stated · 2025-09-27 · https://www.facebook.com/groups/1042448020420687/posts/1483202286345256/

**cant_function_at_work** — 47 rows (peri stated 14 · peri implied 4 · suspects 2 · venue-unstated 22 · menopause/post 3 · general 2)
- "Please help. Im in early perimenopause i can’t sleep past 2am i am exhausted and cant function at work and at home. What can i do to sleep?" — P2C-0224 · youtube_comment · peri stated · ~2026-07 · https://www.youtube.com/watch?v=_GARgwujfUM&lc=UgxgO8P_BZ_gFPf7UrJ4AaABAg
- "Always napping a bit to much, but I can't keep my eyes open, 49 perimenapause, on HRT, even napping on my lunch breaks at work" — P2C-0006 · facebook · peri stated · 2025-07-27 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1112445444097341/
- "...The symptoms have been so disruptive ive missed so much work." — P2C-0217 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=YdZWbSYBBMQ&lc=Ugz1V0zP7KacCAUCAkN4AaABAg

**wake_unrefreshed** — 41 rows (peri stated 7 · peri implied 2 · suspects 5 · venue-unstated 24 · menopause/post 1 · general 2)
- "...I thought the chest pain, constipation, waking up in the morning feeling tired, not interested in dressing up/ going out was  me getting older at 47 not realising it has anything to do with peri menopause In Jamaica women don’t speak about this..." — P2C-0173 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=Ifd6_BzLTh8&lc=UgyvWhSQhk9oADsOZH14AaABAg
- "...It's a battle to get out of bed each morning. Any suggestions on how I can improve things." — P2C-0043 · facebook · peri stated · 2025-12-15 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1226200656055152/
- "...I’ve tried everything but when the weather is overcast even for a day I struggle to wake up on time and it screws me up and I have to start at square one again! This has been going on for almost ten years now. I’m 41 so I’m in perimenopause but..." — P2C-0003 · facebook · peri stated · 2026-04-28 · https://www.facebook.com/groups/2115920672594471/posts/2188452235341314/

**no_motivation** — 27 rows (peri stated 9 · peri implied 0 · suspects 0 · venue-unstated 17 · menopause/post 1 · general 0)
- "I feel like this all week. Not just weekends, no energy, no motivation,horrendous brain fog. Hypothyroidism and peri." — P2C-0031 · facebook · peri stated · 2026-07-21 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1404843254857557/
- "...so much worse: depression, anxiety, arthritis pain, blood sugar issues, fatigue, motivation, libido, etc. I’m 2 months into HRT and starting to see a dim light at the end of the what’s been a very dark tunnel for the last couple of years. Estrogen..." — P2C-0341 · youtube_comment · peri stated · ~2026-05 · https://www.youtube.com/watch?v=9_YZhDSnK7I&lc=UgxDLpB2e80cZZITb_F4AaABAg
- "...in perimenopause and I have been struggling with staying focused and even feeling motivated is an issue for me. How do one manage to keep a job if you always feel EXHAUSTED? I hate the days when I am not feeling well which is most of the days lol..." — P2C-0012 · facebook · peri stated · 2026-08-14 · https://www.facebook.com/groups/2079000062644112/posts/2247681195775997/

**not_myself** — 22 rows (peri stated 7 · peri implied 3 · suspects 3 · venue-unstated 8 · menopause/post 1 · general 0)
- "...I cannot recognize myself; i do not want to be around or  talk to anyone. I'm an introvert so my introversion has gotten worse. All the symptoms you mentioned, i have insomnia, headaches, anxiety, dry scalp, dry skin, brain fog, and depression, i..." — P2C-0183 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=Ifd6_BzLTh8&lc=UgwCAc-snYY_Y4iOaFN4AaABAg&pp=0gcJCUsANpG00pGi
- "...helps, but I’ve put on so much weight and it’s depressing and I don’t feel like myself. And my migraines have gotten worse. Only have put up with it for another 10 years or so  I’m glad you are doing better in your menopause journey - I wish..." — P2C-0348 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=nC1CUs7Hc5A&lc=UgzfckGfnToC-HjNQLl4AaABAg
- "I think I'm in perimenopause (waiting on GP appointment but the symptoms are textbook) and honestly, work has become so hard. /  / I used to be really good ..." — P2C-0536 · reddit · suspects peri · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1snkdn5/is_it_normal_to_feel_like_you_can_barely_do_your/

**sleeping_all_the_time** — 19 rows (peri stated 2 · peri implied 2 · suspects 2 · venue-unstated 13 · menopause/post 0 · general 0)
- "...My family doctor, who is a woman, didn't even think to check my hormone levels when I described my symptoms. It impacted my work, my brain fog and fatigue was overwhelming, I was in bed by noon after starting work at 9! My friend told me she was..." — P2C-0349 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=nC1CUs7Hc5A&lc=Ugz_6SNOJ1MbZiH5uqR4AaABAg
- "...I struggle to sleep at night but then sleep alot during the day. Im able to sleep during the day as i have OCD and dont work currently.  I also have IBS and find that peri can make that worse so i have more upset tummies at different times.  I think..." — P2C-0354 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=DUHRe1EnApQ&lc=Ugz1au9cbTprsKDQVMB4AaABAg

**need_naps** — 19 rows (peri stated 5 · peri implied 0 · suspects 2 · venue-unstated 11 · menopause/post 1 · general 0)
- "...Really bad fatigue was next and I was having to nap all the time. Then  my joints and muscles began aching and I was going to get a walking frame because keeping upright to walk was difficult...." — P2C-0339 · youtube_comment · peri stated · ~2026-05 · https://www.youtube.com/watch?v=9_YZhDSnK7I&lc=UgxBUoAJqr8nqaHQ_ht4AaABAg
- "...I wake up at like 4am and then need a nap to make it through the day.  My Grandma and Mom hit menopause early so I’m expecting I’m towards late perimenopause." — P2C-0328 · youtube_comment · suspects peri · ~2026-03 · https://www.youtube.com/watch?v=sC18OREUGPg&lc=UgwA9l8YZ3JavwwwhgR4AaABAg&pp=0gcJCUsANpG00pGi

**sudden_crashing_fatigue** — 17 rows (peri stated 3 · peri implied 3 · suspects 3 · venue-unstated 7 · menopause/post 1 · general 0)
- "...doctor now says it was 'likely' perimenopause all along but they left me to suffer with insomnia, crashing fatigue, night sweats, palpitations, frozen shoulder, emotional deregulation, dizziness and vertigo, flooding periods, low iron and thyroid..." — P2C-0301 · youtube_comment · peri stated · ~2023 · https://www.youtube.com/watch?v=REouxerpE2M&lc=UgzzkI0QQ1ikSIjallN4AaABAg
- "...Then all of a sudden I get a wave of awake feeling then it goes right back to sleepy. It’s really like something has taken over your body, yesterday I felt light headed all day, until night and then all of a sudden I felt normal." — P2C-0233 · youtube_comment · peri implied · ~2026-08 · https://www.youtube.com/watch?v=iuGCRxJ1jgc&lc=UgyhWo3u-Lt2qJdUNVF4AaABAg

**afternoon_crash** — 15 rows (peri stated 2 · peri implied 1 · suspects 1 · venue-unstated 9 · menopause/post 0 · general 2)
- "I’m almost 41, started peri symptoms about 2 years ago. BC and GLP-1 have been lifesavers, but I crash after work and don’t want to do anything. I ..." — P2C-0531 · reddit · peri stated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1gegtut/what_is_your_after_work_life_like_what_do_you/
- "I'm 42 years old, probably been in peri for the last 6-8 months. Every afternoon around 3-4pm I am hit with a wave of fatigue that makes it ..." — P2C-0441 · reddit · peri implied · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1swrjmr/the_fatigue_is_unreal/

**no_energy_for_kids_or_partner** — 14 rows (peri stated 3 · peri implied 1 · suspects 1 · venue-unstated 9 · menopause/post 0 · general 0)
- "My husband doesn't even search perimenopause videos. When he diagnosed diabetes,  I searched many videos,  articles,  recipes of diabetes.   / He just want me to take a medicine for depression and anxiety.  Instead show me supports or at least sharing..." — P2C-0205 · youtube_comment · peri implied · ~2026-03 · https://www.youtube.com/watch?v=TTIlai-6kD8&lc=Ugyf4v9rhohPX3JLEKV4AaABAg
- "For some reasons I'm on my son's account and im notsure how to change it, but I really wanted to say this: /  / THANK YOU!! / Thank you for making me feel like I'm not alone! I felt every words you said!  / I'm 42, 4 kids and i cry every day! / I feel like..." — P2C-0251 · youtube_comment · suspects peri · ~2024 · https://www.youtube.com/watch?v=SVLNiL9SexU&lc=UgzdG8UPHTv2l6dCqHV4AaABAg

**cant_keep_up_with_house_or_chores** — 12 rows (peri stated 4 · peri implied 0 · suspects 1 · venue-unstated 6 · menopause/post 1 · general 0)
- "...I am too tired to buy food, have no appetite, getting weaker by the day ... Popping painkiller pills like candy because of all the muscle pain ..." — P2C-0210 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=VWWHM9R66Jo&lc=UgymlgSCtanYjjWMkLx4AaABAg
- "...I try to catch sleep as much as I can, if I don’t want to cook I do not cook, it’s mostly happens a week before periods begin. And periods are painful in 1-2 days now they are painful throughout.  / I rest I rest n rest." — P2C-0192 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=KQxiYU1y2AI&lc=UgxqW8Nn_mQS8p17aIJ4AaABAg

**cancel_plans_or_withdraw** — 12 rows (peri stated 6 · peri implied 0 · suspects 0 · venue-unstated 6 · menopause/post 0 · general 0)
- "My fatigue has been crushing… can’t plan anything, do anything, it’s been awful. I recently found out my estrogen is very low and ferritin is not optimal. So… if you’re struggling if recommend looking at those 2 specific things. I’ve switched from an e..." — P2C-0078 · facebook · peri/meno venue, stage unstated · 2026-06-03 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1363748942300322/
- "I feel seen. Love the idea of not feeding the meter, and will work on that. I may have gone too far. Exhausted and dealing with my own sh*t, I simply withdrew." — P2C-0412 · forum · peri/meno venue, stage unstated · 2026-08-10 · https://www.dcurbanmom.com/jforum/posts/list/1335846.page#32523132

**felt_like_dying_or_seriously_ill** — 11 rows (peri stated 8 · peri implied 0 · suspects 2 · venue-unstated 1 · menopause/post 0 · general 0)
- "...I feel like dying. Troubles falling asleep, tired waking up for work, very heavy periods, anemia, shortness of breath, skin itching, irritability, cannot stand other people, heart palpitations, joint pains, allergies are getting worse, tiredness and..." — P2C-0346 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=DUHRe1EnApQ&lc=UgzBA-TOWKlsJ5eEjCV4AaABAg
- "...I get tired easily and I just feel like I'm dying slowly .  And no one seems to understand the severity of what we as women go through during this time" — P2C-0249 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=SVLNiL9SexU&lc=UgwewWDgIvHotj9X_Lh4AaABAg

**heavy_limbs_or_body** — 10 rows (peri stated 1 · peri implied 2 · suspects 0 · venue-unstated 7 · menopause/post 0 · general 0)
- "...Headaches, sore feet and heavy legs, exhaustion, sore boobs, worsened anxiety, irritability and depression. Then 5-7 days before my period, all of those intensify even more (particularly the headache, anxiety and the sore feet) plus I feel..." — P2C-0356 · youtube_comment · peri stated · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgznUXpIaN543rEKJuR4AaABAg
- "I had an episode this weekend where my body and muscles were so tired and weak that I felt like I would just collapse (I didn't - I could still function but it just felt that way). ..." — P2C-0430 · forum · peri implied · date not shown · SNIPPET · https://connect.mayoclinic.org/discussion/perimenopause-extreme-fatigue/

**cant_exercise_or_recover** — 13 rows (peri stated 6 · peri implied 0 · suspects 2 · venue-unstated 5 · menopause/post 0 · general 0)
- "...I strength train and the lack of sleep was hurting my recovery.  Low libido, exhaustion and hard time dropping weight too.  I started BHRT two months ago and I have started feeling like myself again." — P2C-0275 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=5BtE73erUnk&lc=UgyO6IhTxvgjTFRxS914AaABAg
- "...I was trying to keep up with exercise until I couldn't anymore.  I now spend most of my time in bed.  It's very lonely and scary to feel this exhausted all the time.  I feel ashamed and helpless and powerless.  I've been in peri for 8 years now...." — P2C-0244 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=zefi3N2Wy6Y&lc=UgyZw6B0IuvEoaR8jU94AaABAg

**muscle_weakness** — 13 rows (peri stated 4 · peri implied 2 · suspects 5 · venue-unstated 1 · menopause/post 0 · general 1)
- "...Debilitating fatigue, joint pains, weak leg syndrome, not able to swallow, shortness of breath, dizziness, digestive issues, insomina. Going four years now. I am 48 years old. I feel like I am dying some days are better than some. Wish I knew that..." — P2C-0178 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=Ifd6_BzLTh8&lc=UgyTmRIeYa2JlvjHFMZ4AaABAg
- "...My number one issue in addition to sleep is that my strength and stamina have absolutely tanked. I can't lift like I used to, I'm sore so quickly, and I don't have the cardio energy to exercise like I used to. / I'm about to start HRT and I am hoping..." — P2C-0389 · forum · peri stated · 2026-06-21 · https://www.dcurbanmom.com/jforum/posts/list/1330051.page#32299755

**Tired with, and without, broken sleep.** 73 rows carry both a tiredness tag and insomnia_or_3am_wake. Separately, 27 rows contain wording that she sleeps enough and is still tired (text match: "no matter how much sleep", "even though I sleep", "full night", "plenty of/enough sleep", "8/9/10/12 hours", "sleep fine/well/ok").
- "...I’m sleeping like 10 hours a night but I wake up feeling like I haven’t slept at all. I am on a low dose anxiety med as well. Anyone experience this? What helped? As soon as I get my period I feel fine." — P2C-0374 · forum · peri implied · 2025-06-14 · https://www.dcurbanmom.com/jforum/posts/list/1279130.page#30255320
- "...I sleep 7-8 hours a night. I exercise 6-7 times a day. I eat relatively healthy but when that tiredness kicks in, I tend to grab whatever I can to fight not falling asleep. I’ve been getting my period every 2 weeks, for about 6 months now. Before it..." — P2C-0209 · youtube_comment · peri implied · ~2024 · https://www.youtube.com/watch?v=VWWHM9R66Jo&lc=UgxRGQapeueLOlgSREl4AaABAg
- "Is it possible that fatigue all day is due to perimenopause? My fatigue isn’t crashing - it’s there all the time. I’m dizzy and weak and it doesn’t ever let go. I sleep well. My blood tests are all ok" — P2C-0240 · youtube_comment · suspects peri · ~2023 · https://www.youtube.com/watch?v=zefi3N2Wy6Y&lc=UgwxzB2PSW3OmNjzNfp4AaABAg
- "I am 46 and I feel tired all the time. I used to feel tired when I had young kids. Now my kids are older, I get plenty of sleep but I am always tired. / Is this perimenopause???" — P2C-0361 · forum · suspects peri · 2024-08-29 · https://www.dcurbanmom.com/jforum/posts/list/1224868.page#28230876

## (b) Desires

Only 40 of 567 rows state a desire outright; she mostly describes the problem or asks what helps. No desire was inferred.

| Tag | All rows | Peri stated | Peri implied | Suspects | Venue, stage unstated | Menopause/post | General |
|---|---|---|---|---|---|---|---|
| energy_back | 8 | 0 | 0 | 1 | 7 | 0 | 0 |
| feel_like_myself | 8 | 3 | 2 | 0 | 3 | 0 | 0 |
| know_it_ends | 5 | 1 | 0 | 1 | 3 | 0 | 0 |
| natural_not_hormones | 5 | 1 | 1 | 0 | 3 | 0 | 0 |
| one_simple_thing | 5 | 0 | 0 | 0 | 5 | 0 | 0 |
| exercise_again | 3 | 1 | 0 | 1 | 1 | 0 | 0 |
| answer_or_diagnosis | 2 | 1 | 0 | 1 | 0 | 0 | 0 |
| function_normally | 2 | 1 | 0 | 1 | 0 | 0 | 0 |
| get_through_workday | 2 | 1 | 0 | 0 | 1 | 0 | 0 |
| be_believed | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| be_present_for_family | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| not_be_alone | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| sleep_through | 1 | 1 | 0 | 0 | 0 | 0 | 0 |

**energy_back** — 8 rows
- "...I find no matter hope much sleep I get I’m always running on empty. Is this a perimenopause thing? I eat healthy, drink a ton of water, limit my caffeine intake to no later than 11am, and try to get enough exercise and sleep so I’m not sure why I’m..." — P2C-0034 · facebook · suspects peri · 2026-12-24 · https://www.facebook.com/groups/2079000062644112/posts/2384427852101330/
- "Why do I feel so so tired all the time? I take B12, vitiminD and iron pills. My levels are good. My iron is low but have been on supplements for a bit now. / Is this just my normal now? How can I get more energy?" — P2C-0054 · facebook · peri/meno venue, stage unstated · 2026-06-03 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1366354612039755/

**feel_like_myself** — 8 rows
- "...issue in my family and my mother passed at age 63 (from lung cancer - heavy smoker), is there a way to know if I can safely take estrogen? I would love to feel better" — P2C-0253 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=24V352fnFog&lc=UgzK2lTlIK_bZ9Oda314AaABAg&pp=0gcJCUsANpG00pGi
- "...Let me add that I would do therapies and then stop them because I got fed up with the cost and the constant blood draws. I think I’m close to the end of peri..." — P2C-0255 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=24V352fnFog&lc=Ugy4Cc1sgwDF_vCea_N4AaABAg
- "Within a month I started to feel normal again- like my pre-perimenopause self. ... (finally) where I have the energy to get my motivation ..." — P2C-0508 · reddit · peri implied · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1ej7lhc/feeling_crazy/

**know_it_ends** — 5 rows
- "As someone who was a star athlete  with tons of energy and slept great..  . I hate perimenopause.  I want this over. Nwver thought  it would hit me in my late 30s" — P2C-0344 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=DUHRe1EnApQ&lc=UgyKi9w-NXC5B_XSi_Z4AaABAg
- "...Symptoms keep kind of popping up and I’m pretty confident I’m in perimenopause but no fatigue but I can easily sleep 12 hours at night." — P2C-0024 · facebook · suspects peri · 2025-07-24 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1109910627684156/
- "For those that suffered from brain fog...when did it begin to level out for you??  I feel like I'm going crazy!!!" — P2C-0058 · facebook · peri/meno venue, stage unstated · 2026-09-05 · https://www.facebook.com/groups/2079000062644112/posts/2268535710357212/

**natural_not_hormones** — 5 rows
- "Hi there, I am experiencing neurological issues caused by perimenopause such as brain fog, memory issues, mood swings, vertigo etc. Has anyone received treatment other that HRT. I already take meds for other health reasons and would appreciate..." — P2C-0017 · facebook · peri stated · 2026-07-01 · https://www.facebook.com/groups/2079000062644112/posts/2206540079890109/
- "...That’s why I would like to navigate other options other than HRT. I don’t know how successful n helpful other options..." — P2C-0310 · youtube_comment · peri implied · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgyzMLpji19w1k8PFph4AaABAg
- "What can I do naturally if I don’t want HRT for fatigue?  It’s not every day, but typically out of nowhere some days.  Down to bone.  It feels like you’re sick kind of but not." — P2C-0164 · facebook · peri/meno venue, stage unstated · 2026-08-02 · https://www.facebook.com/groups/perimenopausesupportgroup/posts/27955754347390678/

**one_simple_thing** — 5 rows
- "Hi all I feel really wiped out and sleepy all the time any tips of what to take please?" — P2C-0121 · facebook · peri/meno venue, stage unstated · 2026-04-23 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1330577068950843/
- "Why am I always so tired? All I want to do is sleep! What can I take to help???" — P2C-0106 · facebook · peri/meno venue, stage unstated · 2026-07-04 · https://www.facebook.com/groups/2079000062644112/posts/2209747162902734/

**exercise_again** — 3 rows
- "...to go to the gym but how are you supposed to go when your sleep is terrible and barely have the energy to go to the store??? Is anyone in here feeling the same way and got out of it, please help! / Any help is so appreciated" — P2C-0163 · facebook · suspects peri · 2026-11-28 · https://www.facebook.com/groups/2079000062644112/posts/2348672399010209/
- "I really want to add strength training in. Late 40s. But I am so tired due to frequent night waking- like up 1-4 am many nights. I’m so tired! How do you get the energy to work out? Are you on HRT? Could that help me?" — P2C-0549 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Menopause/comments/1bvddhd/i_hate_progesterone_so_much/

**answer_or_diagnosis** — 2 rows
- "...everything came back fine and he is saying that I am not in perimenopause. My symptoms along with mood swings, weight gain shows symptoms of peri so wondering what else I could do to get it confirmed?" — P2C-0379 · forum · suspects peri · 2026-01-18 · https://www.dcurbanmom.com/jforum/posts/list/1310310.page#31498493
- "...I have autism and ADHD and I thought I was tired before, now I’m sooo drained. Why is it so hard to find information and help about this issue? I’m a registered nurse and I had no clue. Hormone support and trying to eat better helps, but I’ve put on..." — P2C-0348 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=nC1CUs7Hc5A&lc=UgzfckGfnToC-HjNQLl4AaABAg

**function_normally** — 2 rows
- "...I started HRT yesterday, here is to hoping I start feeling normal again." — P2C-0352 · youtube_comment · peri stated · ~2026-10 · https://www.youtube.com/watch?v=EJFFZxG2OEM&lc=UgzEJgNwMIO4J3qQVjx4AaABAg
- "...I do strching in morning  but  as I m home makers It's  difficult  for  me to do my daily tasks as I m tired very fast / Pls help is these are perimenopause  or something else" — P2C-0355 · youtube_comment · suspects peri · ~2025 · https://www.youtube.com/watch?v=DUHRe1EnApQ&lc=UgxoXlQJ9rghqRmM9ix4AaABAg

**get_through_workday** — 2 rows
- "I can't function like this! ... I want a job and simply cannot work with exhaustion and brain fog like I've had." — P2C-0451 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1m89ck8/exhaustion_how_to_deal/
- "...How do one manage to keep a job if you always feel EXHAUSTED? I hate the days when I am not feeling well which is most of the days lol but I still manage to get something done.Other days I just rest.I want the happy me back but I know it's never..." — P2C-0012 · facebook · peri stated · 2026-08-14 · https://www.facebook.com/groups/2079000062644112/posts/2247681195775997/

**be_believed** — 1 rows
- "...I feel ashamed and helpless and powerless.  I've been in peri for 8 years now...." — P2C-0244 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=zefi3N2Wy6Y&lc=UgyZw6B0IuvEoaR8jU94AaABAg

**be_present_for_family** — 1 rows
- "...I’ve lived the same way for decades, but suddenly this year I’m totally fatigued by 2pm, and the afternoons and evenings I’m just zapped of energy, I’m moody, and all the other symptoms. But this is when I’m with my family after work/school daily...." — P2C-0162 · facebook · peri/meno venue, stage unstated · 2025-10-10 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1173242298017655/

**not_be_alone** — 1 rows
- "Thank you for this, I don’t feel so alone hearing all this, I was 46 when this all started! I had no idea it was peri menopause until I was 48.. the brain fog is real amongst the thousands of other crazy symptoms! We need support groups ladies!" — P2C-0181 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=Ifd6_BzLTh8&lc=UgyPeVn3Fm3pmiHETnt4AaABAg

**sleep_through** — 1 rows
- "Please help. Im in early perimenopause i can’t sleep past 2am i am exhausted and cant function at work and at home. What can i do to sleep?" — P2C-0224 · youtube_comment · peri stated · ~2026-07 · https://www.youtube.com/watch?v=_GARgwujfUM&lc=UgxgO8P_BZ_gFPf7UrJ4AaABAg


**Asking the crowd.** 56 rows contain a direct ask (text match: "anyone else / does anyone / has anyone / what helps / what can I / any advice-tips-suggestions / please help / what should I do / is this normal"): 56 rows (peri stated 15 · peri implied 0 · suspects 6 · venue-unstated 33 · menopause/post 2 · general 0).
- "I'm in perimenopause  and I am SOOOOOO tired. Anyone else dealing with this? I am overweight and 52, but up until I was diagnosed a few ago, I was never this tired...ugh" — P2C-0038 · facebook · peri stated · 2025-02-18 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/997249168950303/
- "...What do you think about walking during perimenopause? I like to walk for..." — P2C-0208 · youtube_comment · peri stated · ~2026-11 · https://www.youtube.com/watch?v=VWWHM9R66Jo&lc=UgwwOH0ANr74s1EJb2F4AaABAg
- "...What are you all doing for your mental health with all the changes? / I’m turning 48 this year. Still trying the “magic” combination of hormones to help with my perimenopause symptoms. / But I struggle so bad with not being to do things like jump out of..." — P2C-0007 · facebook · peri stated · 2026-03-19 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1301930688482148/
- "Ok Ladies I am Looking for some suggestions....My perimenopause symptoms have really ramped up as of lately. They were tolerable before but now the Hot Flashes, Anxiety, Moodiness and Brain Fog are unbearable.  Any suggestions? What have you found that works for you?" — P2C-0016 · facebook · peri stated · 2026-10-25 · https://www.facebook.com/groups/2079000062644112/posts/2318101768733939/

## (c) Needs

The `need` column holds 1 tag in total: she almost never names a need as such, and none was inferred. What follows is (1) every sentence where she says "I need / I want / I just want / I wish / I miss" in a kept quote, counted by theme, and (2) unmet needs that the pain and trigger tags record directly.

**sleep / to lie down — 10 sentences**
- "I have no energy to do anything and all I want to do is sleep." — P2C-0001 · facebook · peri/meno venue, stage unstated · https://www.facebook.com/groups/2079000062644112/posts/2257013961509387/
- "I’m literally getting 3-4 hours of sleep a night and then having to pretend I’m fine all day at work when I just want to go back to bed." — P2C-0014 · facebook · peri stated · https://www.facebook.com/groups/2079000062644112/posts/2253984931812290/
- "I'm absolutely exhausted all the time and I'm sleeping okay at night for the most part but all I want to do is sleep." — P2C-0087 · facebook · peri/meno venue, stage unstated · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/991290109546209/
- "I feel like I just want to lay in bed all the time." — P2C-0096 · facebook · peri/meno venue, stage unstated · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1316510807024136/
- "All I want to do is sleep!" — P2C-0106 · facebook · peri/meno venue, stage unstated · https://www.facebook.com/groups/2079000062644112/posts/2209747162902734/

**energy / to function / keep doing things — 8 sentences**
- "I need to work but worry I'm not doing good enough mostly because I..." — P2C-0013 · facebook · peri stated · https://www.facebook.com/groups/2079000062644112/posts/2247681195775997/
- "I need something for energy." — P2C-0080 · facebook · peri/meno venue, stage unstated · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1240280967980454/
- "I need help with my fatigue and insomnia..What should I do?" — P2C-0091 · facebook · peri/meno venue, stage unstated · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1207965197878698/
- "I recently joined because I need advice on how to handle my constant exhaustion." — P2C-0153 · facebook · peri/meno venue, stage unstated · https://www.facebook.com/groups/2079000062644112/posts/2270364200174363/
- "I need to make dinner, spend time with my kids and husband etc.." — P2C-0162 · facebook · peri/meno venue, stage unstated · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1173242298017655/

**to feel like herself / get her life back / for it to level out — 2 sentences**
- "I just want to feel like myself again." — P2C-0140 · facebook · peri/meno venue, stage unstated · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1324144899594060/
- "I feel like I’m going crazy and I want my life back." — P2C-0255 · youtube_comment · peri stated · https://www.youtube.com/watch?v=24V352fnFog&lc=Ugy4Cc1sgwDF_vCea_N4AaABAg

**an answer, help or advice sooner — 6 sentences**
- "I wish it didn't take me years to finally get an answer to what was going on and help for it." — P2C-0064 · facebook · peri/meno venue, stage unstated · https://www.facebook.com/groups/2079000062644112/posts/2185189695358481/
- "...I'm absolutely drained / I need all the tips, tricks, anything..." — P2C-0141 · facebook · peri/meno venue, stage unstated · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1523250723016809/
- "We need support groups ladies!" — P2C-0181 · youtube_comment · peri stated · https://www.youtube.com/watch?v=Ifd6_BzLTh8&lc=UgyPeVn3Fm3pmiHETnt4AaABAg
- "I wish I started 4 years ago!" — P2C-0302 · youtube_comment · peri stated · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=Ugx5Yg5P5aTZaxyJ2rF4AaABAg
- "This is such an important topic and I wish more women knew about it." — P2C-0555 · other · peri implied · https://vajenda.substack.com/p/menopause-iron-and-cognition/comment/187576629

(33 "need/want/wish/miss" sentences found in all; 7 fit none of the four themes and are not listed.)

**Unmet needs recorded by tags (counts are rows):**
- A doctor who takes the tiredness seriously — `dismissed_by_doctor`: 51 rows (peri stated 21 · peri implied 5 · suspects 13 · venue-unstated 5 · menopause/post 4 · general 3)
- An explanation when tests are "normal" — `bloodwork_normal`: 47 rows (peri stated 8 · peri implied 4 · suspects 13 · venue-unstated 17 · menopause/post 4 · general 1)
- To keep doing her job — `cant_function_at_work`: 47 rows (peri stated 14 · peri implied 4 · suspects 2 · venue-unstated 22 · menopause/post 3 · general 2)
- Energy left for kids, partner, home — `no_energy_for_kids_or_partner`: 14 rows (peri stated 3 · peri implied 1 · suspects 1 · venue-unstated 9 · menopause/post 0 · general 0)
- To keep up with cooking, cleaning, errands — `cant_keep_up_with_house_or_chores`: 12 rows (peri stated 4 · peri implied 0 · suspects 1 · venue-unstated 6 · menopause/post 1 · general 0)
- To exercise again / recover — `cant_exercise_or_recover`: 13 rows (peri stated 6 · peri implied 0 · suspects 2 · venue-unstated 5 · menopause/post 0 · general 0)
- A name for what is happening — `answer_or_diagnosis`: 2 rows (peri stated 1 · peri implied 0 · suspects 1 · venue-unstated 0 · menopause/post 0 · general 0)
- To protect brain, heart and bones long term — `protect_brain_heart_and_bones`: 1 rows (peri stated 0 · peri implied 0 · suspects 0 · venue-unstated 1 · menopause/post 0 · general 0)

## (d) Objections to solutions in general

56 rows carry an objection tag. (Lane C collected no product reviews, so product-specific objections are thin by design.)

| Tag | All rows | Peri stated | Peri implied | Suspects | Venue, stage unstated | Menopause/post | General |
|---|---|---|---|---|---|---|---|
| side_effects | 19 | 6 | 1 | 0 | 11 | 0 | 1 |
| no_effect | 8 | 1 | 0 | 0 | 6 | 0 | 0 |
| afraid_of_hormones | 5 | 1 | 1 | 0 | 3 | 0 | 0 |
| takes_too_long | 4 | 0 | 0 | 0 | 4 | 0 | 0 |
| doctor_wont_prescribe_or_no_access | 3 | 1 | 0 | 0 | 2 | 0 | 0 |
| price | 3 | 1 | 0 | 0 | 0 | 2 | 0 |
| refuses_hrt | 3 | 0 | 1 | 0 | 2 | 0 | 0 |
| hype_or_influencer_scam | 2 | 0 | 0 | 0 | 0 | 2 | 0 |
| overwhelmed_by_options | 2 | 1 | 1 | 0 | 0 | 0 | 0 |
| blood_draws | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| cannot_afford_doctor | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| fear_of_long_term_medication | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| fear_of_sleep_aid_addiction | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| insurance_stopped_covering_it | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| insurance_wont_cover | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| interacts_with_meds_or_hrt | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| never_offered_hrt | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| not_eligible_for_hrt | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| patch_not_absorbing | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| prefers_no_medical_intervention | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| safety | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| too_many_pills | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| wears_off | 1 | 0 | 0 | 0 | 1 | 0 | 0 |

**side_effects** — 19 rows
- "HRT was helping with the perimenopause symptoms, but it was giving me extreme acne. Started with the combi patch and that was the worst acne, so they switched me off of that synthetic progesterone and onto the bioidentical progesterone pill and just..." — P2C-0315 · youtube_comment · peri stated · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=Ugy0om65Olg2e_Tf4y14AaABAg
- "...Getting hot flushes, dizzy spells, constantly feeling light headed, fatigue, brain fog, not able to fall asleep, weight gain, headaches and migraines, heart palpitations. I went to the doctor last night here in kenya and he immediately said these..." — P2C-0351 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=nC1CUs7Hc5A&lc=UgzZkjQJgI7FFDhuL1V4AaABAg
- "...I am no longer fatigued, nor do I feel completely out of it the way progesterone made me feel." — P2C-0414 · forum · peri/meno venue, stage unstated · 2026-10-04 · https://www.dcurbanmom.com/jforum/posts/list/1342072.page#32790602

**no_effect** — 8 rows
- "I’m 57, still in peri, on full HRT.  It’s like an elephant is sitting on my brain!  The tension and heaviness and lack of brain energy is beyond belief, my brain hurts to think. Problem solving, multi tasking are hit hardest.  It does come and go..." — P2C-0215 · youtube_comment · peri stated · ~2026-04 · https://www.youtube.com/watch?v=XXGlGbe4T8s&lc=UgwLeGXgLyHIW8VbVGZ4AaABAg
- "Menopause sucks.. Fatigue with it is dreadful.. I wake up tired.. So exhausted.. Even the estrogen gel doesnt work" — P2C-0046 · facebook · peri/meno venue, stage unstated · 2026-04-28 · https://www.facebook.com/groups/2115920672594471/posts/2188452235341314/
- "I am currently on prescription level vitamin D and taking a methylated B complex. Still exhausted all day every day and am having a very hard ..." — P2C-0521 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1hdixvn/fatigue_what_works_for_you/

**afraid_of_hormones** — 5 rows
- "...Lol  i was scared and nervous and i hate taking meds, plus my memory was awful (of course!) So getting my head around the 'system' of taking it was overwhelming! I ended up getting desperate and just went for it and i have to say, its definitely..." — P2C-0358 · youtube_comment · peri implied · ~2026-05 · https://www.youtube.com/watch?v=9_YZhDSnK7I&lc=UgyBiFX1mFYe3HDM2IR4AaABAg
- "I had your same pains for 2 years it was unbearable. I went and seen my doctor was put on HRT and all the pains are gone sleep like a baby no brain fog. I was also scared to be put on HRT I would recommend it ." — P2C-0131 · facebook · peri/meno venue, stage unstated · 2026-12-23 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1556638879677993/

**takes_too_long** — 4 rows
- "Yessss! HRT is finally starting to kick in and help and my energy is slowly coming back. But it’s sloooooooow!" — P2C-0154 · facebook · peri/meno venue, stage unstated · 2026-06-06 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1368457201829496/
- "...About 4.5 months ago, I switched to the mirena IUD and it is so much better for me. Way more energy. I'm also up to the .075 estradiol patch. / In restrospect, it took me about 10 months to figure out the right combo for me. Luckily, my doctor was..." — P2C-0408 · forum · peri/meno venue, stage unstated · 2026-08-13 · https://www.dcurbanmom.com/jforum/posts/list/1333683.page#32537298

**doctor_wont_prescribe_or_no_access** — 3 rows
- "...I'm going back on the pill (prescribed by my GP) while I wait for an appointment with a gyn - took 2.5 months to get one. / I'm also having a lot of trouble with diarrhea/urgent poop leading up to my period. I think that can be common as well." — P2C-0363 · forum · peri stated · 2024-09-20 · https://www.dcurbanmom.com/jforum/posts/list/1224868.page#28381128
- "PP Who takes birth control, did that help with the fatigue? I’m in the same boat. It will take a few months for me to get to see a gynecologist." — P2C-0367 · forum · peri/meno venue, stage unstated · 2024-09-29 · https://www.dcurbanmom.com/jforum/posts/list/1224868.page#28443926

**price** — 3 rows
- "It's really insane the HRT miracle cure bandwagon. It's expensive, exhausting, experimental, and marketing is really deceptive. I was in the mix of that for quiet a long time until I pulled myself out. Feeling much better at 61 and looking forward to the years ahead." — P2C-0551 · other · menopause/post · 2025-04-15 · https://vajenda.substack.com/p/is-it-perimenopause-or-is-it-aging/comment/109009004
- "...The amount of $ and time I've spent on doctors, unnecessary expensive blood panels, marketing scams, etc. to try and beat menopause has done very little for my overall health and wellness and has actually caused me much emotional angst.  /  / I just..." — P2C-0552 · other · menopause/post · 2025-04-15 · https://vajenda.substack.com/p/is-it-perimenopause-or-is-it-aging/comment/109006076

**refuses_hrt** — 3 rows
- "...I don’t want to be on HRT and suffer from severe melasma  which will definitely make me feel worse. That’s why I would like to navigate other options other than HRT. I don’t know how successful n helpful other options..." — P2C-0310 · youtube_comment · peri implied · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgyzMLpji19w1k8PFph4AaABAg
- "What can I do naturally if I don’t want HRT for fatigue?  It’s not every day, but typically out of nowhere some days.  Down to bone.  It feels like you’re sick kind of but not." — P2C-0164 · facebook · peri/meno venue, stage unstated · 2026-08-02 · https://www.facebook.com/groups/perimenopausesupportgroup/posts/27955754347390678/

**hype_or_influencer_scam** — 2 rows
- "It's really insane the HRT miracle cure bandwagon. It's expensive, exhausting, experimental, and marketing is really deceptive. I was in the mix of that for quiet a long time until I pulled myself out. Feeling much better at 61 and looking forward to the years ahead." — P2C-0551 · other · menopause/post · 2025-04-15 · https://vajenda.substack.com/p/is-it-perimenopause-or-is-it-aging/comment/109009004
- "...The amount of $ and time I've spent on doctors, unnecessary expensive blood panels, marketing scams, etc. to try and beat menopause has done very little for my overall health and wellness and has actually caused me much emotional angst.  /  / I just..." — P2C-0552 · other · menopause/post · 2025-04-15 · https://vajenda.substack.com/p/is-it-perimenopause-or-is-it-aging/comment/109006076

**overwhelmed_by_options** — 2 rows
- "...I am barely hangingon right now. / I can't take oral estrogen so I haven't been on any HRT but I think I could take transdermal. Do I try HRT or do i go for psych meds to deal with the cognition and mood or do I try to amp up exercise and nutrition as..." — P2C-0415 · forum · peri stated · 2026-11-09 · https://www.dcurbanmom.com/jforum/posts/list/1346565.page#32956147
- "...than I was getting from my cop and gyn, who are also great but just was getting a lot of yep sounds like perimenopause but little to no help or guidance on what to do with all these changes and hormonal shift I’m dealing with." — P2C-0429 · trustpilot · peri implied · date not shown · SNIPPET · https://www.trustpilot.com/review/joinmidi.com?page=3

Single-row objections: `blood_draws`, `cannot_afford_doctor`, `fear_of_long_term_medication`, `fear_of_sleep_aid_addiction`, `insurance_stopped_covering_it`, `insurance_wont_cover`, `interacts_with_meds_or_hrt`, `never_offered_hrt`, `not_eligible_for_hrt`, `patch_not_absorbing`, `prefers_no_medical_intervention`, `safety`, `too_many_pills`, `wears_off`.

**Burned (says she has tried many things and nothing worked):** 17 rows (peri stated 3 · peri implied 0 · suspects 0 · venue-unstated 10 · menopause/post 4 · general 0).
- "I'm peri and permanently exhausted have tried all sorts but nothing seems to help, I sleep but my sleep quality is absolutely rubbish and I don't get enough deep sleep x" — P2C-0039 · facebook · peri stated · 2025-02-18 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/997249168950303/
- "I am on hrt and limit caffeine and am on sleepy meds and still have insomnia and severe fatigue" — P2C-0150 · facebook · peri/meno venue, stage unstated · 2026-12-24 · https://www.facebook.com/groups/2079000062644112/posts/2385998621944253/
- "... Sometimes I feel so tired I can't even function, but then I lay down and can't sleep either. I have tried everything, gotten all my vitamins ..." — P2C-0522 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1tk1039/so_tired/
- "... tried everything else for years(except hrt that i'm unable to obtain) like, stopping coffee, stopping alcohol, eating less at dinner, doing ..." — P2C-0525 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1iniywm/chronic_fatigue_among_other_things_how_do_you_cope/
- "Have literally tried everything. I broke down in my drs appt talking about how I'd gone from being a competitive strength athlete to needing ..." — P2C-0520 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1xjfoz7/how_are_people_addressing_fatigue/

## (e) Every solution she has tried — worked / no difference / worse

Each row can name several solutions. An outcome is counted only when her own words give one. "Unsure" = just started or result not said. "No outcome stated" = she names it (on it, asked about it, was given it) without a result. These are self-reports from people who chose to post; they are not evidence that anything works.

**All 567 rows** (238 rows name at least one solution; 70 distinct solutions):

| Solution | Rows naming it | Worked | Partly | No difference | Worse | Stopped | Unsure | No outcome stated |
|---|---|---|---|---|---|---|---|---|
| hrt | 89 | 20 | 19 | 27 | 2 | 6 | 17 | 0 |
| blood_tests | 27 | 4 | 0 | 21 | 0 | 0 | 2 | 0 |
| exercise | 27 | 3 | 4 | 17 | 1 | 0 | 2 | 0 |
| diet_change | 24 | 3 | 3 | 14 | 0 | 0 | 4 | 0 |
| progesterone | 23 | 8 | 0 | 2 | 10 | 0 | 3 | 0 |
| iron | 18 | 6 | 3 | 6 | 0 | 1 | 2 | 0 |
| birth_control | 16 | 2 | 3 | 2 | 3 | 1 | 5 | 0 |
| estrogen | 14 | 9 | 1 | 2 | 0 | 0 | 2 | 0 |
| more_sleep | 12 | 0 | 0 | 11 | 0 | 0 | 1 | 0 |
| vitamin_d | 12 | 5 | 0 | 5 | 0 | 1 | 1 | 0 |
| coffee_energy_drinks | 11 | 1 | 1 | 6 | 1 | 0 | 2 | 0 |
| magnesium | 11 | 5 | 2 | 2 | 0 | 0 | 2 | 0 |
| antidepressant | 9 | 0 | 0 | 4 | 0 | 1 | 4 | 0 |
| b_vitamins | 9 | 3 | 1 | 3 | 0 | 1 | 1 | 0 |
| supplements_unspecified | 9 | 0 | 0 | 8 | 0 | 0 | 1 | 0 |
| thyroid_med | 9 | 2 | 3 | 2 | 0 | 0 | 2 | 0 |
| strength_training | 8 | 0 | 3 | 2 | 0 | 0 | 3 | 0 |
| creatine | 7 | 3 | 0 | 0 | 0 | 0 | 4 | 0 |
| testosterone | 7 | 5 | 1 | 0 | 0 | 0 | 1 | 0 |
| doctor_visit | 6 | 1 | 0 | 4 | 0 | 0 | 1 | 0 |
| hydration | 6 | 1 | 0 | 3 | 0 | 0 | 2 | 0 |
| b12 | 5 | 2 | 0 | 2 | 0 | 0 | 1 | 0 |
| functional_or_naturopath | 5 | 0 | 0 | 4 | 0 | 0 | 1 | 0 |
| glp1 | 5 | 3 | 0 | 0 | 0 | 0 | 2 | 0 |
| quit_alcohol | 5 | 0 | 1 | 4 | 0 | 0 | 0 | 0 |
| sleep_aid | 5 | 1 | 1 | 2 | 0 | 0 | 1 | 0 |
| adhd_med | 4 | 0 | 2 | 1 | 0 | 1 | 0 | 0 |
| cut_sugar_or_carbs | 4 | 1 | 2 | 1 | 0 | 0 | 0 | 0 |
| iud | 4 | 2 | 0 | 0 | 1 | 0 | 1 | 0 |
| iv_or_shots | 4 | 3 | 0 | 0 | 0 | 0 | 1 | 0 |
| multivitamin | 4 | 0 | 0 | 1 | 0 | 0 | 3 | 0 |
| sleep_study_or_cpap | 4 | 0 | 0 | 1 | 0 | 0 | 3 | 0 |
| hysterectomy_or_ablation | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| melatonin | 3 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| ashwagandha | 2 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| estroven | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| meditation_or_yoga | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| rest_or_pacing | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| telehealth_clinic | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| therapy | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |

Named once each: acupuncture, anxiety_med, b_vitamin_injection, beet_chews, beta_blocker, boron, chasteberry, collagen, dhea, fasting, hormone_test_kit, inito_hormone_monitor, iron_infusion, low_dose_naltrexone, menopause_blend, mindset, mouth_guard, nmn, norethindrone, nr_or_nad, otc_meds, placenta_injections, prevagen, primal_queen, provitalize, quit_caffeine, shower_or_cold_water, turmeric, valerian, zinc.

**Perimenopause stated + implied rows only (196 rows):**

| Solution | Rows naming it | Worked | Partly | No difference | Worse | Stopped | Unsure | No outcome stated |
|---|---|---|---|---|---|---|---|---|
| hrt | 31 | 8 | 7 | 5 | 0 | 3 | 8 | 0 |
| birth_control | 10 | 2 | 1 | 2 | 1 | 0 | 4 | 0 |
| diet_change | 10 | 2 | 3 | 3 | 0 | 0 | 2 | 0 |
| exercise | 9 | 1 | 3 | 3 | 1 | 0 | 1 | 0 |
| progesterone | 8 | 4 | 0 | 1 | 2 | 0 | 1 | 0 |
| antidepressant | 7 | 0 | 0 | 2 | 0 | 1 | 4 | 0 |
| estrogen | 6 | 4 | 0 | 1 | 0 | 0 | 1 | 0 |
| blood_tests | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| doctor_visit | 3 | 1 | 0 | 2 | 0 | 0 | 0 | 0 |
| iron | 3 | 1 | 1 | 0 | 0 | 0 | 1 | 0 |
| magnesium | 3 | 0 | 1 | 2 | 0 | 0 | 0 | 0 |
| sleep_aid | 3 | 1 | 1 | 0 | 0 | 0 | 1 | 0 |
| strength_training | 3 | 0 | 2 | 0 | 0 | 0 | 1 | 0 |
| supplements_unspecified | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |

**All outcomes added up (one per solution-with-result):** worked 80 · partly_worked 42 · no_difference 84 · worse 17 · stopped 11 · unsure 63.

**Hormone therapy as one family** (hrt, estrogen, progesterone, testosterone, DHEA; `hrt` is used when she says "HRT/hormones" without naming one): 115 rows name it. 34 rows report at least one hormone that worked, 21 one that partly worked, 43 one that made no difference, made her worse or that she stopped (a row can be in more than one). 61 of the hormone rows still carry a tiredness tag in the same quote.
33 rows report a hormone that made no difference or only partly worked AND carry a tiredness tag in the same quote:
- "...Im on anti depressants and hrt. It doesn't help. My body hurts. Men don't find me attractive anymore. I am alone. I dont want to grow old by myself. I feel like im at my breaking point." — P2C-0250 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=SVLNiL9SexU&lc=Ugzw2V0bxOVLhukXm5p4AaABAg
- "...I’m on 4 pumps of estrogel, 200mg of urogestan and vaginal oestrogen and I’m still suffering unfortunately. Mostly brain fog, depression, fatigue , waking up at 3 in the morning,and anger issues  I just want it all to level out ." — P2C-0284 · youtube_comment · peri stated · ~2026-03 · https://www.youtube.com/watch?v=DUHRe1EnApQ&lc=Ugzn0ONFZNfrkHLcGTJ4AaABAg
- "...I'm also on HRT.  I saw a pain specialist yesterday who told me that my elevated CRP (currently 10.0) is normal for someone in perimenopause.  I am planning to reduce it by getting any gut dysbiosis sorted out and continuing to lose weight (have..." — P2C-0227 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=c-VrGb3b4rI&lc=Ugx4Lvbtbq_ruoI8Kih4AaABAg&pp=0gcJCUsANpG00pGi
- "...I’m wondering if someone else is experiencing the fatigue that I feel and pelvic pain, despite HRT and no periods. I’m in my early 50s and hope my cycles are at the end (it’s only been 4 months since I’ve bled) and that with exercise, better sleep,..." — P2C-0398 · forum · peri implied · 2026-07-08 · https://www.dcurbanmom.com/jforum/posts/list/1331534.page#32373259
- "...I am currently going through something IDK if it is Perimenopause or Menopause but my doctor has me on Progesterone 200 Mg and Abigale 1 Mg-0.5 Mg Tablet and I do not fell that it is working for all my symptoms, and I am so tired all the time,..." — P2C-0028 · facebook · suspects peri · 2026-06-07 · https://www.facebook.com/groups/2079000062644112/posts/2181229469087837/

## (f) What she likes and hates about each existing solution

Likes = quotes from rows where she says it worked or partly worked. Hates = quotes where it made no difference, made her worse, or she stopped, plus objection tags on rows naming it. Solutions with fewer than 5 rows are left to the table in (e).

### hrt — 89 rows · liked 39 · disliked 34
*Likes:*
- "...I'm on HRT and some days are great, others terrible. Thanks for letting me vent!" — P2C-0025 · facebook · peri stated · 2026-11-20 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1519819073359974/
- "HRT. I could not believe the before and after difference. It made me realize how terrible my sleep was. I no longer wake up to pee, no longer wake up with soaked through with sweat, and no longer lie awake for hours at 2am. And because I’m sleeping,..." — P2C-0375 · forum · peri stated · 2025-07-17 · https://www.dcurbanmom.com/jforum/posts/list/1283620.page#30440675
- "...I started HRT recently and it completely changed my life at 40 years old. I'm taking low doses, just 100mg progesterone and .0375 estrogen patch. I'm now sleeping every night, brain fog cleared and I have my energy and vitality back. I was also..." — P2C-0336 · youtube_comment · peri stated · ~2026-05 · https://www.youtube.com/watch?v=9_YZhDSnK7I&lc=UgxHeC6xG-XpicnB6wZ4AaABAg
*Hates:*
- "...I really didn't consider HRT until I started having debilitating fatigue. I gave in & started taking the hormones but then all I wanted to do was eat & I woke up with my hands swollen , the eating is what spooked me. I know I didn't give it enough..." — P2C-0220 · youtube_comment · peri stated · ~2026-05 · https://www.youtube.com/watch?v=YdZWbSYBBMQ&lc=UgxGM8tO0oKMCm15IFR4AaABAg
- "I'm already HRT, exerciser, caffeine free. I wake up around 3 and sometimes never get back to sleep because my head is buzzing. I'm trying the read books only before bed (no screens). Hasn't helped so far. I'm also at my wit's end." — P2C-0420 · forum · peri/meno venue, stage unstated · 2025-03-19 · https://www.dcurbanmom.com/jforum/posts/list/1263269.page#29700650
- "Hello lovely, I also take HRT tablets and use the gel daily. I am also on other medication for other things but I have noticed that I feel like you do. / I always feel tired even when I have slept well, I seem to have no energy and motivation. / I have wri..." — P2C-0143 · facebook · peri/meno venue, stage unstated · 2026-04-04 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1313172767357940/
*Objection tags on these rows:* side_effects 6, takes_too_long 3, price 3, afraid_of_hormones 2, no_effect 2, hype_or_influencer_scam 2.

### blood_tests — 27 rows · liked 4 · disliked 21
*Likes:*
- "Have you had a blood panel done? I had high iron and was low on B12." — P2C-0424 · forum · peri/meno venue, stage unstated · 2024-08-29 · https://www.dcurbanmom.com/jforum/posts/list/1224868.page#28232249
- "...I got my bloodwork done and got on hormones (progesterone, testosterone, estrogen). The bloodwork also identified that I have a low thyroid, so I got on that. My doctor also recommended a high dose of vitamin D3, K2, and B12, and at night,..." — P2C-0372 · forum · peri/meno venue, stage unstated · 2025-03-25 · https://www.dcurbanmom.com/jforum/posts/list/1265175.page#29742702
*Hates:*
- "...was having a serious illness - that triggered health anxiety, going to therapies, blood tests every 4 months, ECG test, addition to blood pressure machine at home, buying tests on amazon (urine, bowel) and even thinking of doing MRI of my brain...." — P2C-0190 · youtube_comment · peri stated · ~2023 · https://www.youtube.com/watch?v=KQxiYU1y2AI&lc=UgwGpYLfxQIJDU8_yg14AaABAg
- "Sadly, it's a diagnosis of exclusion, so we tried everything! Lots of blood tests, etc. I am als perimenopausal so that really doesn't help ..." — P2C-0519 · reddit · peri stated · date not shown · SNIPPET · https://www.reddit.com/r/AskWomenOver40/comments/1pyj516/being_tired_all_the_time_is_ruining_everything/
- "...Had blood work done 2 years ago nothing alarming. / My sleep is crap I might get 4 hours a nite and then I have to nap here and there. / My doctor looks at me as if I'm nuts (male)..." — P2C-0357 · youtube_comment · suspects peri · ~2026-02 · https://www.youtube.com/watch?v=EJFFZxG2OEM&lc=Ugxc6z1MglpXKIVsrqx4AaABAg&pp=0gcJCUsANpG00pGi
*Objection tags on these rows:* price 1, hype_or_influencer_scam 1.

### exercise — 27 rows · liked 7 · disliked 18
*Likes:*
- "...I now exercise, have a good diet and tweaking my mindset and it's slowly working, I feel better every month, this is without medical intervention..we can do it ladies.." — P2C-0200 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=ReFZ__ZeSEQ&lc=UgwoyYKxkTRRaT0msw14AaABAg
- "...it helps me wake up and even splashing my face with a little sink cold water, and walking in place or going to the greenway for a short walk." — P2C-0243 · youtube_comment · peri stated · ~2026-08 · https://www.youtube.com/watch?v=zefi3N2Wy6Y&lc=UgxIgTydrWO4Nzgw0XB4AaABAg
- "I actually tried primal queen week 3. For me it is a complete game changer. I feel better. / I also do work out 4 times a week and walk my dogs on the weekend. I believe moving helps with the tiredness" — P2C-0149 · facebook · peri/meno venue, stage unstated · 2026-11-25 · https://www.facebook.com/groups/2079000062644112/posts/2353979591812823/
*Hates:*
- "...I’ve been white knuckling it trying all the lifestyle stuff (supplements, diet, exercise etc) but the brain fog, anxiety and fatigue are still huge. My NP blew me off (a fellow woman in her 40s too) but thankfully we have a community of moms in..." — P2C-0313 · youtube_comment · peri stated · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgwDiNkcImArlWq9CNd4AaABAg
- "I'm 46 and I get tired so easily even though I exercise regularly. Is this an effect of perimenopause?" — P2C-0040 · facebook · suspects peri · 2026-11-17 · https://www.facebook.com/groups/319238710027243/posts/1525935522690883/
- "Yes, even with HRT. I prioritize sleep, eat healthy, workout daily, take supplements and I’m tired all the time." — P2C-0101 · facebook · peri/meno venue, stage unstated · 2026-02-21 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1280738190601398/
*Objection tags on these rows:* wears_off 1, prefers_no_medical_intervention 1.

### diet_change — 24 rows · liked 6 · disliked 14
*Likes:*
- "...Something I've realized, diet is a key factor in how I feel every day(energy/attitude) and directly affects my sleep. / My health , mental and physical has become a major focus." — P2C-0279 · youtube_comment · peri stated · ~2023 · https://www.youtube.com/watch?v=5BtE73erUnk&lc=UgxToCAjozut038Wkh94AaABAg
- "...Things that fixed that for me were intermittent fasting and low-carb diet.  I still would wake up though.  Then I saw Dr...." — P2C-0324 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=sC18OREUGPg&lc=UgxqxIaPM9xLMxJtdu14AaABAg
- "Yes. And there is nothing wrong with me based on labs and work-ups with cardiologist, functional medicine specialist, etc.. . It's been like that for years. And its not chronic fatigue because I had that too and was able to overcome it by removing gluten from my diet." — P2C-0102 · facebook · peri/meno venue, stage unstated · 2026-02-21 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1280738190601398/
*Hates:*
- "...I already eat kale, avocados, make my own green juice, meditate every day, do yoga, get my steps etc. literally no fun at all and now I’m having vertigo, eye pressure, light sensitivity, and general discomfort on my computer at work. It..." — P2C-0191 · youtube_comment · peri stated · ~2023 · https://www.youtube.com/watch?v=KQxiYU1y2AI&lc=UgxJ5rHnJ4WJ1ZA-8lh4AaABAg
- "...I do everything right, I move, I don’t eat, gluten, I eat low carb, I take supplements, I’d see my naturopath… I was starting to think it is chronic fatigue but it seems as though it is probably perimenopause. I just started HRT two weeks ago and..." — P2C-0237 · youtube_comment · suspects peri · ~2026-04 · https://www.youtube.com/watch?v=iuGCRxJ1jgc&lc=UgwVr5V7RMxUs37DJ6R4AaABAg
- "...All my blood tests come back normal, I’m on HRT and levels are normal now, I eat healthy, take supplements, try to get at least 7 hours of sleep, strength train 5 times a week and cardio/ 10k steps every day. I never have energy, even after working..." — P2C-0142 · facebook · peri/meno venue, stage unstated · 2026-04-04 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1313172767357940/
*Objection tags on these rows:* refuses_hrt 1, prefers_no_medical_intervention 1, doctor_wont_prescribe_or_no_access 1.

### progesterone — 23 rows · liked 8 · disliked 12
*Likes:*
- "...A year ago my doctor put me on progesterone (Started at 100 but moved to 200 nightly) which has helped a lot with the symptoms of sleep, anxiety, headaches, and brain fog. He also..." — P2C-0320 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=TQy6F73gcYs&lc=UgwdiNOfTlQk9hw4_kh4AaABAg
- "...On Hrt, it’s the progesterone not estrogen that really helps. You’ll want to be taking brand name Prometrium ideally 200 mg at night, take or leave the estrogen. Is hrt the best for depression ? Probably not but PeriM untreated is worse." — P2C-0422 · forum · peri stated · 2025-08-10 · https://www.dcurbanmom.com/jforum/posts/list/1202034.page#30572640
- "I did before HRT + Reta, the progesterone makes me sleep all night, with no disturbances as I was waking about 3-4 times each night and that alone was exhausting me during the day" — P2C-0077 · facebook · peri/meno venue, stage unstated · 2026-06-04 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1363748942300322/
*Hates:*
- "Thank you for this video. I'm in peri and am on an estradiol patch. I've been bleeding like the shining and it's horrible. The progesterone makes my brain fog horrible." — P2C-0257 · youtube_comment · peri stated · ~2023 · https://www.youtube.com/watch?v=24V352fnFog&lc=UgxH4AK9gNdyqCGwG4J4AaABAg
- "...I felt like a sloth on progesterone. I don’t know what to do bc I have zero estrogen and want to protect my brain, heart, and bone density." — P2C-0405 · forum · peri/meno venue, stage unstated · 2026-08-04 · https://www.dcurbanmom.com/jforum/posts/list/1333683.page#32498731
- "Ever since I started HRT (.025mg estradiol patch and 100mg progesterone pill that I take in the late evening), I am just exhausted all the time. Has this happened to anyone else? It's been 6 weeks since I started and I have a follow up appointment..." — P2C-0402 · forum · peri/meno venue, stage unstated · 2026-07-25 · https://www.dcurbanmom.com/jforum/posts/list/1333683.page#32453385
*Objection tags on these rows:* side_effects 10, takes_too_long 1.

### iron — 18 rows · liked 9 · disliked 7
*Likes:*
- "...I’ve commented about this before but I can’t say enough how much this relates to my experience with low ferritin the past 2 yrs. I knew it was causing fatigue but my feeling of being unable to mentally function had me questioning my ability to work...." — P2C-0553 · other · peri implied · 2025-12-13 · https://vajenda.substack.com/p/menopause-iron-and-cognition/comment/187302035
- "...My iron has always been low but at 50 I started mega periods. Early this year my iron was 8 and my doctor didn’t bat an eye, but I was complaining about breathing problems and tiredness so she said to try iron. I did try Feramax (150 elemental iron)..." — P2C-0555 · other · peri implied · 2025-12-14 · https://vajenda.substack.com/p/menopause-iron-and-cognition/comment/187576629
- "I am taking an iron support supplement which helps a lot as well as a hormone support which has a few different vitamins in it. And well often have a Celsius energy drink which helps me a lot" — P2C-0145 · facebook · peri/meno venue, stage unstated · 2026-09-24 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1462946292380586/
*Hates:*
- "...I’m exhausted all the time even though I seem to sleep fine, take vitamin D and iron, and started HRT. There might be something wrong with my sleep — I have really long, involved, boring dreams and wake up just feeling disoriented and exhausted. But..." — P2C-0368 · forum · peri/meno venue, stage unstated · 2024-09-29 · https://www.dcurbanmom.com/jforum/posts/list/1224868.page#28444086
- "I started taking the iron supplement. Every other day and a ... finally in great range, but the intense fatigue and brain fog persists." — P2C-0495 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1y9k0g6/next_level_fatigue/
- "I don't know how to get better. I'm doing HRT, iron, B12, had to take a leave of absence from work. I am so frustrated. I'm trying to ..." — P2C-0433 · reddit · menopause/post · date not shown · SNIPPET · https://www.reddit.com/r/Menopause/comments/1ey7jia/im_so_so_so_so_tired_all_the_time_has_anyone_find/
*Objection tags on these rows:* no_effect 1, insurance_wont_cover 1, side_effects 1.

### birth_control — 16 rows · liked 5 · disliked 6
*Likes:*
- "...Finally went on birth control and the hormonal acne has settled a bit.  Taking creative for the brain fog and doing resistance training.  Looking forward to hearing more on this topic" — P2C-0305 · youtube_comment · peri stated · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=Ugz8NH1J46dQyluKSJ54AaABAg
- "...tumor, but doc says its too early for menopause and "peri" is a myth and that taking birth control will fix any symptoms (it helps some, but still have huge deficits), and I'm told I have anxiety lol I'm almost 43." — P2C-0202 · youtube_comment · suspects peri · ~2024 · https://www.youtube.com/watch?v=TTIlai-6kD8&lc=Ugx1LMhlnLO9iGkMOyR4AaABAg
*Hates:*
- "FWIW, I am in peri and my PCP prescribed birth control to help with my symptoms (insomnia, mood swings, night sweats, brain fog) at 45. I didn't love that and still had symptoms, so now I'm taking progesterone. From talking to others, this whole..." — P2C-0373 · forum · peri stated · 2026-08-17 · https://www.dcurbanmom.com/jforum/posts/list/1265175.page#32552247
- "My question relates to perimenopause symptoms while on oral contraceptives. I was hoping that by staying on the pill, I would be able to coast through perimenopause and just stop taking the pill in my 50’s. I am 45 now and the pill is no longer..." — P2C-0558 · other · peri stated · 2023-06-13 · https://vajenda.substack.com/p/hormone-therapy-and-perimenopause/comment/17267747
- "...I decided to stop birth control so idk what else to do besides supplements" — P2C-0258 · youtube_comment · suspects peri · ~2026-11 · https://www.youtube.com/watch?v=24V352fnFog&lc=Ugx9Wz5Vmfj3-dsTpF54AaABAg
*Objection tags on these rows:* side_effects 3, insurance_stopped_covering_it 1, afraid_of_hormones 1, doctor_wont_prescribe_or_no_access 1.

### estrogen — 14 rows · liked 10 · disliked 2
*Likes:*
- "...Estrogen has alleviated this. Also from my experience, the fatigue and brain fog from perimenopause feels..." — P2C-0556 · other · peri stated · 2025-12-13 · https://vajenda.substack.com/p/menopause-iron-and-cognition/comment/187393111
- "Brain fog was one of my main peri symptoms by far. I noticed huge improvements with estrogen patch 25 (estradot) and cycling Utrogestan 200, ..." — P2C-0485 · reddit · peri stated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1sogg81/early_perimenopause_and_ability_to_do_my_job_has/
- "DP, I take progesterone at night, and use estrogen gel in the morning. I sleep well, and have daytime energy." — P2C-0409 · forum · peri/meno venue, stage unstated · 2026-08-13 · https://www.dcurbanmom.com/jforum/posts/list/1333683.page#32539021
*Hates:*
- "...I’m on 4 pumps of estrogel, 200mg of urogestan and vaginal oestrogen and I’m still suffering unfortunately. Mostly brain fog, depression, fatigue , waking up at 3 in the morning,and anger issues  I just want it all to level out ." — P2C-0284 · youtube_comment · peri stated · ~2026-03 · https://www.youtube.com/watch?v=DUHRe1EnApQ&lc=Ugzn0ONFZNfrkHLcGTJ4AaABAg
- "Menopause sucks.. Fatigue with it is dreadful.. I wake up tired.. So exhausted.. Even the estrogen gel doesnt work" — P2C-0046 · facebook · peri/meno venue, stage unstated · 2026-04-28 · https://www.facebook.com/groups/2115920672594471/posts/2188452235341314/
*Objection tags on these rows:* side_effects 3, no_effect 1, takes_too_long 1.

### more_sleep — 12 rows · liked 0 · disliked 11
*Likes:* no row says it worked.
*Hates:*
- "Anyone else just TIRED all the time? No matter how much sleep you get or how much caffeine you consume." — P2C-0036 · facebook · peri/meno venue, stage unstated · 2026-08-18 · https://www.facebook.com/groups/2079000062644112/posts/2251554142055369/
- "...I exercise 5/7 days, I am sleeping hard, so I am not lacking sleep. What else have you tried?" — P2C-0147 · facebook · peri/meno venue, stage unstated · 2025-07-20 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1106900867985132/
- "...I also struggled with sleep, especially waking up very early, like 3-4 AM, and not being able to fall back to sleep. / Estrogen controls your circadian rhythm, and mine was off, shifted earlier. Could this be part of it? Your body thinks it’s time to..." — P2C-0385 · forum · peri/meno venue, stage unstated · 2026-03-19 · https://www.dcurbanmom.com/jforum/posts/list/1318657.page#31854831
*Objection tags on these rows:* wears_off 1.

### vitamin_d — 12 rows · liked 5 · disliked 6
*Likes:*
- "I found out I needed to up my vitamin d3 k2 and started taking 10,000 (2 full droppers) of extract & it was a game changer within days seriously. / I was snoozing my alarm for up to 2 hours, super brain fog, downward spiral over little things, feeling all kinds of crazy" — P2C-0129 · facebook · peri/meno venue, stage unstated · 2026-02-17 · https://www.facebook.com/groups/1405682240649555/posts/1635138894370554/
- "How's your vitamin D? When I treat that no more brain fog,no more feeling like I have dementia" — P2C-0059 · facebook · peri/meno venue, stage unstated · 2026-09-05 · https://www.facebook.com/groups/2079000062644112/posts/2268535710357212/
*Hates:*
- "...slowly at 29 and 30,im31 now).I feel sluggish,i take all the vitamins b complex,d ,zinc and folate. And also iron..." — P2C-0316 · youtube_comment · suspects peri · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgwHu3oGif5c6_UkzNh4AaABAg
- "I was going to post something similar. I already take vitamin d and thyroid meds." — P2C-0423 · forum · peri/meno venue, stage unstated · 2024-08-31 · https://www.dcurbanmom.com/jforum/posts/list/1224868.page#28244974
- "...I’m exhausted all the time even though I seem to sleep fine, take vitamin D and iron, and started HRT. There might be something wrong with my sleep — I have really long, involved, boring dreams and wake up just feeling disoriented and exhausted. But..." — P2C-0368 · forum · peri/meno venue, stage unstated · 2024-09-29 · https://www.dcurbanmom.com/jforum/posts/list/1224868.page#28444086
*Objection tags on these rows:* wears_off 1, no_effect 1.

### coffee_energy_drinks — 11 rows · liked 2 · disliked 7
*Likes:*
- "... finally getting up. Even coffee only works ... And slowly I'm getting back to myself after five months since I started HRT I see the light." — P2C-0498 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1p3fkcr/will_i_ever_have_energy_again/
- "I am taking an iron support supplement which helps a lot as well as a hormone support which has a few different vitamins in it. And well often have a Celsius energy drink which helps me a lot" — P2C-0145 · facebook · peri/meno venue, stage unstated · 2026-09-24 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1462946292380586/
*Hates:*
- "The fatigue I’m experiencing is insane. I can’t drink coffee because I get post migraines. Anyone have any advice? My days are wasting away with 2-3 hour naps." — P2C-0082 · facebook · peri/meno venue, stage unstated · 2025-09-26 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1160098395998712/
- "...I drink 12oz of coffee in the morning, no other caffeine. I drink alcohol probably twice a month. 1-2 drinks. It doesn’t help, but my sleep is so bad the rest of the time that I don’t notice a huge difference either. / My husband sleeps so soundly...." — P2C-0421 · forum · peri/meno venue, stage unstated · 2025-08-09 · https://www.dcurbanmom.com/jforum/posts/list/1202034.page#30570153
- "...I can sleep 8 hours and drink enough caffeine to keep a small village awake, and by 3 PM I’m ready to clock out of life. / Exercise? Tired. / Don’t exercise? Still tired. / Sleep? Tired. / Work? Tired. / Don’t work? Still tired. / Coffee? Somehow… STILL..." — P2C-0134 · facebook · general tired adult · 2026-08-12 · https://www.facebook.com/groups/439621158785237/posts/1065064322907581/
*Objection tags on these rows:* side_effects 1, takes_too_long 1, doctor_wont_prescribe_or_no_access 1.

### magnesium — 11 rows · liked 7 · disliked 2
*Likes:*
- "Check bloods first. If no anomalies, taking magnesium helped plus tumeric for inflammation which can be fatiguing. / plus weirdly changing my diet (no sugar, minimal gluten) as food seemed to fatigue me." — P2C-0094 · facebook · peri/meno venue, stage unstated · 2025-11-04 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1194283385913546/
- "I take it at least 3-4 hours after final meal. Apparently if you take it with dinner or soon after it metabolizes differently and can make you feel groggy. In the mornings with my coffee I take vitamins B6 and magnesium malate, this combo helps me with energy." — P2C-0411 · forum · peri/meno venue, stage unstated · 2026-08-21 · https://www.dcurbanmom.com/jforum/posts/list/1333683.page#32574499
- "Though it doesn’t help my sleep, Olly’s relaxing magnesium has gotten rid of the brain fog." — P2C-0069 · facebook · peri/meno venue, stage unstated · 2026-05-20 · https://www.facebook.com/groups/2079000062644112/posts/2166086087268842/
*Hates:*
- "...I am taking magnesium glycinate and melatonin gummies which are supposed to help but aren't. / Should I see a sleep medicine doctor (would love any recommendations) or my Gyn ? I heard that if your progesterone is out of whack, it can mess up your..." — P2C-0369 · forum · peri stated · 2025-03-14 · https://www.dcurbanmom.com/jforum/posts/list/1263269.page#29665176
- "...I sometimes take magnesium but it’s a bandaid when you need stitches. On Hrt, it’s the progesterone not estrogen that really helps. You’ll want to be taking brand name Prometrium ideally 200 mg at night, take or leave the estrogen. Is hrt the best..." — P2C-0422 · forum · peri stated · 2025-08-10 · https://www.dcurbanmom.com/jforum/posts/list/1202034.page#30572640
*Objection tags on these rows:* side_effects 2, afraid_of_hormones 1, fear_of_sleep_aid_addiction 1.

### antidepressant — 9 rows · liked 0 · disliked 5
*Likes:* no row says it worked.
*Hates:*
- "...Supplements didn't help, my regular antidepressants/anti-anxiety meds didn't help; talk therapy was beneficial but not enough..." — P2C-0302 · youtube_comment · peri stated · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=Ugx5Yg5P5aTZaxyJ2rF4AaABAg
- "I'm 52 and in bed all the time. Im on hrt and wellbutrin and hydrate and excercise but ..." — P2C-0515 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1v3y632/hrt_and_still_so_exhausted/
*Objection tags on these rows:* fear_of_long_term_medication 1.

### b_vitamins — 9 rows · liked 4 · disliked 4
*Likes:*
- "Activated B complex has given me energy back. My B12 was ‘normal’ ranges in my labs but not sure about B6 etc. it’s made a HUGE difference. I use the Tresos B brand" — P2C-0160 · facebook · peri/meno venue, stage unstated · 2026-06-15 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1376221487719734/
- "I take B complex I still get tired but it definitely helps." — P2C-0119 · facebook · peri/meno venue, stage unstated · 2025-07-14 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1100153231993229/
*Hates:*
- "Nothing helps for me. I'm on hormones. B vitamins do nothing. My ... tried everything. ..." — P2C-0512 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Menopause/comments/1ey7jia/im_so_so_so_so_tired_all_the_time_has_anyone_find/
- "...old,it startee slowly at 29 and 30,im31 now).I feel sluggish,i take all the vitamins b complex,d ,zinc and folate. And also iron..." — P2C-0316 · youtube_comment · suspects peri · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgwHu3oGif5c6_UkzNh4AaABAg
*Objection tags on these rows:* no_effect 2, wears_off 1, side_effects 1.

### supplements_unspecified — 9 rows · liked 0 · disliked 8
*Likes:* no row says it worked.
*Hates:*
- "Hard to know what's going on but I started progesterone and it helped ... after trying all the supplements under the sun I started HRT at 44.5." — P2C-0490 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1tdisi8/how_much_has_hrt_helped_your_exhaustionlack_of/
- "...I’ve been white knuckling it trying all the lifestyle stuff (supplements, diet, exercise etc) but the brain fog, anxiety and fatigue are still huge. My NP blew me off (a fellow woman in her 40s too) but thankfully we have a community of moms in..." — P2C-0313 · youtube_comment · peri stated · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgwDiNkcImArlWq9CNd4AaABAg
- "...Supplements didn't help, my regular antidepressants/anti-anxiety meds didn't help; talk therapy was beneficial but not enough..." — P2C-0302 · youtube_comment · peri stated · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=Ugx5Yg5P5aTZaxyJ2rF4AaABAg
*Objection tags on these rows:* refuses_hrt 1.

### thyroid_med — 9 rows · liked 5 · disliked 2
*Likes:*
- "I had a bad case of erratic energy levels (in spite of HRT) before I started adding thyroid medication. ..." — P2C-0505 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1t7b3mo/the_unpredictable_exhaustion_is_brutal/
- "... Yup tired all the time. Feel a tad better adding in some T3 ..." — P2C-0514 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1up11jr/im_exhausted_does_anyone_else_feel_like_they_cant/
*Hates:*
- "Ive been struggling with this for a few years now. I found out i have Hoshimotos and hypothyroidism- my thyroid labs are all optimal now that I ..." — P2C-0472 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1u9h8b9/insane_fatigue/
- "I was going to post something similar. I already take vitamin d and thyroid meds." — P2C-0423 · forum · peri/meno venue, stage unstated · 2024-08-31 · https://www.dcurbanmom.com/jforum/posts/list/1224868.page#28244974

### strength_training — 8 rows · liked 3 · disliked 2
*Likes:*
- "I made it my mission to get better sleep in perimenopause. I cut out all alcohol, sugar, lost 20 pounds, started exercising, weight-lifting, took magnesium, melatonin, no water after dinner. It helped. But there are still nights where I toss and turn, sweat, and don't sleep well." — P2C-0418 · forum · peri stated · 2024-09-19 · https://www.dcurbanmom.com/jforum/posts/list/1224868.page#28378980
- "...I've got to get back in the gym and lift weights again..it's the only thing that sort of helps with low labido. But the fatigue is a major battle and getting to the gym is only half the battle. Pushing through exercise is the other half of the..." — P2C-0043 · facebook · peri stated · 2025-12-15 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1226200656055152/
*Hates:*
- "...normal now, I eat healthy, take supplements, try to get at least 7 hours of sleep, strength train 5 times a week and cardio/ 10k steps every day. I never have energy, even after working out. I’m at a loss and struggling to get through each day." — P2C-0142 · facebook · peri/meno venue, stage unstated · 2026-04-04 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1313172767357940/
*Objection tags on these rows:* refuses_hrt 1.

### creatine — 7 rows · liked 3 · disliked 0
*Likes:*
- "I started exercising, it helped a little but then back to wanting to snooze i was told creatine, ive been having it daily after workouts and im not so tired during the day." — P2C-0073 · facebook · peri/meno venue, stage unstated · 2026-10-07 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1474900254518523/
- "... finally worked for me. ... HRT I believe the estrogen has helped me with energy and focus but once I started taking Creatine I feel more energized ..." — P2C-0500 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1p4r2ai/does_hrt_help_with_low_motivation/
*Hates:* no row reports no-difference, worse or stopped.

### testosterone — 7 rows · liked 6 · disliked 0
*Likes:*
- "I was extremely fatigued , my doctor started me with testosterone only a small dosage once a week , along with my birth control patch and it helped me tremendously" — P2C-0159 · facebook · peri/meno venue, stage unstated · 2026-06-08 · https://www.facebook.com/groups/2079000062644112/posts/2184668365410614/
- "Testosterone, NAD+, and Prevagen has helped me. My brain fog was so bad that I thought I had Alzheimer’s." — P2C-0061 · facebook · peri/meno venue, stage unstated · 2026-12-02 · https://www.facebook.com/groups/2079000062644112/posts/2362268570983925/
- "Increasing the T should help with that. 41 and finally starting to feel a bit more like myself again. ... I started testosterone gel in January I ..." — P2C-0509 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1t4uzgj/testosterone/
*Hates:* no row reports no-difference, worse or stopped.

### doctor_visit — 6 rows · liked 1 · disliked 4
*Likes:*
- "...I went to the doctor last night here in kenya and he immediately said these are perimenopause symptoms. Gave me my options, and I’ve started just today a herbal option (estovan) as the HRT available here is incredibly harsh with its side effects...." — P2C-0351 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=nC1CUs7Hc5A&lc=UgzZkjQJgI7FFDhuL1V4AaABAg
*Hates:*
- "...Checked out by doctors a million and one ways, updated my diet and exercise regime, etc and was finally prescribed low dose thyroid meds for slightly off labs, which helped some but not completely. Went on HRT and experimented with dosing and felt..." — P2C-0413 · forum · menopause/post · 2026-08-23 · https://www.dcurbanmom.com/jforum/posts/list/1337478.page#32584885
- "...My family doctor, who is a woman, didn't even think to check my hormone levels when I described my symptoms. It impacted my work, my brain fog and fatigue was overwhelming, I was in bed by noon after starting work at 9! My friend told me she was..." — P2C-0349 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=nC1CUs7Hc5A&lc=Ugz_6SNOJ1MbZiH5uqR4AaABAg
*Objection tags on these rows:* side_effects 1, afraid_of_hormones 1.

### hydration — 6 rows · liked 1 · disliked 3
*Likes:*
- "Yes. Drinking water helps me to have more energy." — P2C-0090 · facebook · peri/meno venue, stage unstated · 2026-01-06 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1241169474558270/
*Hates:*
- "I am so unexplainably tired all the time. I exercise, eat well, and drink lots of water. I'm 5'7” and 135 lbs, but I'm losing muscle and ..." — P2C-0438 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1nvlqii/extreme_fatigue/
- "...I eat healthy, drink a ton of water, limit my caffeine intake to no later than 11am, and try to get enough exercise and sleep so I’m not sure why I’m tired all the freaking time. Has anyone found anything to help with energy? Supplements, drinks,..." — P2C-0034 · facebook · suspects peri · 2026-12-24 · https://www.facebook.com/groups/2079000062644112/posts/2384427852101330/

### b12 — 5 rows · liked 2 · disliked 2
*Likes:*
- "I started HRT Feb 07 (0.5 patch E/200 mg P) and I am still in a ... My b-12 levels are finally normal and I have never slept so well in my life." — P2C-0501 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Menopause/comments/1rylww0/beef_b12_i_am_exhausted/
- "...My doctor also recommended a high dose of vitamin D3, K2, and B12, and at night, ashwaghanda and melatonin. The blood work also revealed that my insulin levels were suboptimal, and I got on a low dose of GLP-1 (I started with metformin but..." — P2C-0372 · forum · peri/meno venue, stage unstated · 2025-03-25 · https://www.dcurbanmom.com/jforum/posts/list/1265175.page#29742702
*Hates:*
- "Why do I feel so so tired all the time? I take B12, vitiminD and iron pills. My levels are good. My iron is low but have been on supplements for a bit now. / Is this just my normal now? How can I get more energy?" — P2C-0054 · facebook · peri/meno venue, stage unstated · 2026-06-03 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1366354612039755/
- "I don't know how to get better. I'm doing HRT, iron, B12, had to take a leave of absence from work. I am so frustrated. I'm trying to ..." — P2C-0433 · reddit · menopause/post · date not shown · SNIPPET · https://www.reddit.com/r/Menopause/comments/1ey7jia/im_so_so_so_so_tired_all_the_time_has_anyone_find/

### functional_or_naturopath — 5 rows · liked 0 · disliked 4
*Likes:* no row says it worked.
*Hates:*
- "...We have experimented with HRT so many times I could be the national spokeswoman for it...." — P2C-0044 · facebook · menopause/post · 2025-08-17 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1128895162452369/
- "I am 46 years old and used to have 150% energy. Now I’ll try and get through the day with 50 to 60% energy at the highest peak.  I do everything right, I move, I don’t eat, gluten, I eat low carb, I take supplements, I’d see my naturopath… I was..." — P2C-0237 · youtube_comment · suspects peri · ~2026-04 · https://www.youtube.com/watch?v=iuGCRxJ1jgc&lc=UgwVr5V7RMxUs37DJ6R4AaABAg
*Objection tags on these rows:* price 1, hype_or_influencer_scam 1.

### glp1 — 5 rows · liked 3 · disliked 0
*Likes:*
- "...I’ve lost a lot of weight on a glp1 and continued with an iud so I actually feel pretty good physically. / Energy wise, I’m tired. Emotionally, I don’t give an F frequently and am kind of enjoying this new freedom. / I did call in sick in the last 6..." — P2C-0399 · forum · peri/meno venue, stage unstated · 2026-07-13 · https://www.dcurbanmom.com/jforum/posts/list/1331534.page#32392968
- "I’m almost 41, started peri symptoms about 2 years ago. BC and GLP-1 have been lifesavers, but I crash after work and don’t want to do anything. I ..." — P2C-0531 · reddit · peri stated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1gegtut/what_is_your_after_work_life_like_what_do_you/
*Hates:* no row reports no-difference, worse or stopped.

### quit_alcohol — 5 rows · liked 1 · disliked 4
*Likes:*
- "I made it my mission to get better sleep in perimenopause. I cut out all alcohol, sugar, lost 20 pounds, started exercising, weight-lifting, took magnesium, melatonin, no water after dinner. It helped. But there are still nights where I toss and turn, sweat, and don't sleep well." — P2C-0418 · forum · peri stated · 2024-09-19 · https://www.dcurbanmom.com/jforum/posts/list/1224868.page#28378980
*Hates:*
- "...Tracking my macros for the first time, cut out alcohol, 30+ minutes of movement every single day, whether it be strength training, treadmill incline workouts or even just walks with the kids. I take my vitamins and get an adequate ￼amount of sleep...." — P2C-0124 · facebook · general tired adult · 2026-10-16 · https://www.facebook.com/groups/435014783220234/posts/28717975517830782/
- "...quizzes and wouldn't listen to me when I told her that I was, indeed, cutting back on alcohol and sugar, following recommended sleep hygiene improvements, and so on.  /  / It wasn't until TWO years ago (a few months after my last menstrual..." — P2C-0567 · other · peri stated · 2024-11-16 · https://www.goodreads.com/book/show/177192239-the-menopause-brain
*Objection tags on these rows:* doctor_wont_prescribe_or_no_access 1.

### sleep_aid — 5 rows · liked 2 · disliked 2
*Likes:*
- "...I have no hot flushes, no insomnia (though technically, I've actually had lifelong insomnia so take half a sleepy antihistamine every night to sleep, and that still works great even after 9 years), I already have chronic anxiety since childhood,..." — P2C-0356 · youtube_comment · peri stated · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgznUXpIaN543rEKJuR4AaABAg
*Hates:*
- "... sleep vitamins... nothing helps, i'm still awake about every hour.. going to talk to my dr about a sleep study maybe." — P2C-0516 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Menopause/comments/17vzwqk/exhausted_all_the_time/
*Objection tags on these rows:* side_effects 1, no_effect 1.

## (g) Trigger moments

108 rows carry a trigger, each a concrete moment in her words (free-form tag, so nearly all are unique). They are grouped below by what happened and ranked by count. Grouping is by keyword on the tag and is INFERENCE; the moments and quotes are hers.

| Rank | Trigger group | Rows | Peri stated+implied | Suspects | Other |
|---|---|---|---|---|---|
| 1 | A doctor visit or test result that sends her away with nothing ("everything is normal", "you are too young", "it is in your head") | 36 | 13 | 12 | 11 |
| 2 | Her job: she falls asleep, makes mistakes, cannot get up for it, or loses it | 23 | 12 | 1 | 10 |
| 3 | A test finally finds something (low iron/ferritin, B12, diabetes, very low estrogen) | 9 | 4 | 1 | 4 |
| 4 | An ordinary task she suddenly cannot do (dishes, dinner, a bookstore, the train home) | 9 | 2 | 1 | 6 |
| 5 | Her kids or husband see it, say it, or miss out because of it | 9 | 3 | 0 | 6 |
| 6 | A health scare: ER, chest pain, palpitations, collapse, brain scan | 7 | 4 | 3 | 0 |
| 7 | The moment she learns the word perimenopause (a video, a search, a doctor finally names it) | 6 | 4 | 1 | 1 |
| 8 | A cycle or sleep marker (missed periods, awake at 2am again) | 4 | 2 | 0 | 2 |
| 9 | Her mind goes blank mid-sentence | 3 | 0 | 0 | 3 |
| 10 | Other | 1 | 0 | 1 | 0 |
| 11 | A treatment decision made in desperation | 1 | 1 | 0 | 0 |

### 1. A doctor visit or test result that sends her away with nothing ("everything is normal", "you are too young", "it is in your head") — 36
Moments: physical found no underlying issues; doctor said her extreme fatigue is all in her head; blood work came back all normal; bloodwork came back normal; waiting on another blood test after multiple normal ones; ob said she is too young to be having perimenopause symptoms; gyno fat shamed her; went back to her gyno twice begging for a dose adjustment; gp said it is not perimenopause and blood work came back normal again; every test came back normal for 2 years; doc said too early for menopause and peri is a myth; male gynecologist said it may just be her getting old; cardiologist shrugged off her tachycardia; dr dismissed it because she was too young for perimenopause; pain specialist said elevated crp is normal in perimenopause; gynie did not agree she is in perimenopause; doctor said she is too young for perimenopause; constipation and brain fog were the last straw so she saw a specialist; rage fit one afternoon sent her back to the doctor; male doctor said maybe it is a one off; female pcp said there is no such thing as early perimenopause and sent her back to gyno; doctor said no way at 40 she is too young; her np blew her off; blood test results suggested she was not in perimenopause yet; begged her gyno for relief but everything was normal; male doctor looks at her as if she is nuts; waited 2 5 months for a gyn appointment; endocrinologist and cardiologist acted like she was imagining it; pcp ran hormone tests and said she is not in perimenopause; went to her doctor with fatigue at 39 and was told it was perimenopause; pcp and gyn said yep sounds like perimenopause but gave no guidance; all bloodwork came back normal so they blamed hormone changes; broke down in her doctors appointment; full metabolic panels came back healthy; iron was 8 and her doctor did not bat an eye; ferritin was about 20 so the doctor said all normal.
- "I'm 44 and I've been going through perimenopause for a few years all thanks for a hysterectomy at 39. I've been having the worst hot flashes and brain fog for a while now and when I told my Dr she dismissed it because I was "too young for perimenopause." It's very frustrating." — P2C-0218 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=YdZWbSYBBMQ&lc=UgyTJFJI49F9M_to7Ex4AaABAg&pp=0gcJCUsANpG00pGi
- "I went to my gynecologist not too long ago who is a man and complained of peri-menopause brain fog asking if there is anything I can do. He told me it may just be me getting old yet I am in my 40s. Thankfully, I knew he was full of nonsense  this is a good topic to cover as the only help I have..." — P2C-0206 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=TTIlai-6kD8&lc=UgzaYEGTkFI9linSA4V4AaABAg
- "...Then I started having night sweats and hot flashes and the rage fit that I had one afternoon sent me back to the doctor to talk to her about perimenopause. She 100% agreed that I was likely in perimenopause, but she..." — P2C-0283 · youtube_comment · peri stated · ~2026-05 · https://www.youtube.com/watch?v=9_YZhDSnK7I&lc=Ugx2Gz5xp2R9f9i6jzx4AaABAg
- "I have had a ton of bloodwork done recently with full metabolic panels. I am healthy according to doctors. I am always so TIRED. I am turning 40 in 2 months. ..." — P2C-0530 · reddit · suspects peri · date not shown · SNIPPET · https://www.reddit.com/r/AskWomenOver40/comments/1hfral0/so_tired_all_the_time_is_this_perimenopause_or/

### 2. Her job: she falls asleep, makes mistakes, cannot get up for it, or loses it — 23
Moments: napping on lunch breaks at work; woke too early again before a work day; knocks out on the couch as soon as she gets home from work; lost two jobs to burnout and brain fog; stops mid sentence at work and jokes about brain fog; fatigue now starting to affect her job; collapsed one day and stopped working; resigned from her banking and finance career; doctor said her antidepressants must have stopped working; cannot get up for work each day anymore; shift change to 5am starts in a busy medical office; in bed by noon after starting work at 9; had to quit her job and later was in bed for 6 weeks; late to work after sleeping an hour post school dropoff; nearly called in sick afraid she could not make the long drive; had to take a leave of absence from work; let it go on until it affected her work; wants to lie down right after her shower for work; making small stupid mistakes at work; changed her job and lifestyle to try to cope; done after five hours of computer work and one board game with 6 year olds; needs a rest on her lunch break at work most days; fell asleep at her desk then took 5 weeks sick leave and was put on a performance improvement plan.
- "...evening shifts to suddenly having to be up at 5 AM and stay sharp all day in a busy medical office until 6 PM, my hormones went wild  exhausted yet can’t sleep more than 3 hrs. Dry skin, watery eyes and running..." — P2C-0294 · youtube_comment · peri stated · ~2026-02 · https://www.youtube.com/watch?v=EJFFZxG2OEM&lc=UgzzpQvco_yfLnRyD8R4AaABAg
- "Um way too early again and can’t get back to sleep. I’m so sick of this perimenopause insomnia. At around 10am I’m gonna wanna go back to sleep but I won’t be able to because I’ll be at work. I’m literally getting 3-4 hours of sleep a night and then having to pretend I’m fine all day at work when I..." — P2C-0014 · facebook · peri stated · 2026-08-21 · https://www.facebook.com/groups/2079000062644112/posts/2253984931812290/
- "...Doctor told me -sorry, sounds like your antidepressants stopped working. OMG.  / So for me I would place that on the early peri stage. I still have regular periods although I am noticing over the last few, they do seem to be coming earlier and strangling along longer. We so desperately need more..." — P2C-0260 · youtube_comment · peri stated · ~2026-04 · https://www.youtube.com/watch?v=4BkyYiCvei4&lc=UgxDICLFSe0YR3l2SZp4AaABAg
- "...I collapsed one day. Probably due to post viral illness.  It was horrible and a real wake up call.! / So I was lucky enough  to be able to stop working.  / And all the things you talk about really do help. / But it can be a lonely existence trying to muster up enough courage to go out far sometimes.  / I..." — P2C-0187 · youtube_comment · peri stated · ~2023 · https://www.youtube.com/watch?v=KHFp-CwfV2s&lc=UgxgGdjRGIPzvb0L93x4AaABAg

### 3. A test finally finds something (low iron/ferritin, B12, diabetes, very low estrogen) — 9
Moments: found out she was severely anemic; doctor found type 2 diabetes; fibroid surgery then fatigue took over; found out estrogen very low and ferritin not optimal; ob ran blood work and said her estrogen was almost non existent; collapsed due to her b12 deficiency; pushed for an iron test and it came back slightly low; blood check showed very low iron; turned away from blood donation for low hemoglobin.
- "I get the irritation, brain fog, formincation, restless legs, and have a B12 deficiency. I collapsed due to my deficiency. It's insane how much is related to perimenopause" — P2C-0296 · youtube_comment · peri stated · ~2026-05 · https://www.youtube.com/watch?v=IjH4ab3GOyE&lc=Ugx8vZzIBtXuFOdvAPx4AaABAg
- "...I pushed for an Iron test too and that's slightly low. Also noticed ovulation pain that goes on for over a week now..." — P2C-0308 · youtube_comment · peri stated · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgxBxjD3ntp6cZZ1QPN4AaABAg
- "I attributed my being tired and sluggish all the time to perimenopause. Until I saw the Dr and learned I had type 2 diabetes" — P2C-0037 · facebook · suspects peri · 2026-08-23 · https://www.facebook.com/groups/2079000062644112/posts/2251554142055369/

### 4. An ordinary task she suddenly cannot do (dishes, dinner, a bookstore, the train home) — 9
Moments: last nights dishes still in the sink; browsing a bookstore wore her out; cannot keep her eyes open at dinner time; did some yard work and paid for it big time; was thankful for the covid shutdown because of her exhaustion; unable to get out of bed right now because she feels so weak; ordering takeout because of exhaustion; would cry if she cannot sit down on the train home; putting off her first embryo transfer because she is so tired.
- "I had this type of exhaustion during the very beginning of Covid! I was never so thankful for a complete shut down. I wondered how women who work made it through this perimenopause phase!" — P2C-0228 · youtube_comment · peri stated · ~2022 · https://www.youtube.com/watch?v=iuGCRxJ1jgc&lc=UgwGSVHFWnbH-5LqVB14AaABAg
- "...Today I did some yard work and now i am paying for it big time. I am still in the learning period of this and it is driving me crazy. Everyday a new symptom to go through. I have days of crying. This video was reassuring to watch because i thought that something is severely wrong with me. Thank you..." — P2C-0167 · youtube_comment · peri stated · ~2019 · https://www.youtube.com/watch?v=8NxDQx1-uYE&lc=UgyMgBGBKQGi0flKbvZ4AaABAg
- "Missi Thomas I'm so glad it's not just me! I thought I had become super lazy. I'm kinda a neat freak and my home is in need of picking up and the dishes are still on the sink from last night. I'm so freaking exhausted it's not even funny." — P2C-0089 · facebook · peri/meno venue, stage unstated · 2025-02-11 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/991290109546209/

### 5. Her kids or husband see it, say it, or miss out because of it — 9
Moments: husband says she is lazy and wasting the days away; got the kids off to school at 7am and by 845 wanted to go back to bed; missing most of her 11 year olds games because she cannot move after work; fatigued by 2pm just when family time starts; kids made a mess and all she can do is lie there; her teenagers thought she had dementia; husband asked why she was being so mean; middle schooler asks why she is so tired at dinner time; the holidays showed her how far she has fallen.
- "Perimenopause fatigue is hitting right when I have very active 7 and 9 year olds!! They've made a mess and all I can do is lie here and barely move!" — P2C-0234 · youtube_comment · peri stated · ~2026-07 · https://www.youtube.com/watch?v=iuGCRxJ1jgc&lc=Ugye1bhFINEsyo2mxR94AaABAg&pp=0gcJCUsANpG00pGi
- "...It got so bad my husband asked why I was being so mean. My first doctor confirmed full-blown peri and put me on Nextstellis—an absolute game-changer. /  / But then our insurance changed, and it wasn't covered. A male doctor dismissed me, saying I was "too young." I had to advocate hard, telling him my..." — P2C-0311 · youtube_comment · peri stated · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=Ugyi8xaVnJ1z7K7W9SJ4AaABAg
- "Anyone else just crazy tired? I woke at 7am to get the kids off to school and by 845am was ready to go back to bed and sleep. This is a regulsr occurrence. I generally get around 8 hours sleep through the night too!! Im so sick of having 0 energy. Im only 42 and feel so old." — P2C-0120 · facebook · peri/meno venue, stage unstated · 2026-10-14 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1482322790442936/

### 6. A health scare: ER, chest pain, palpitations, collapse, brain scan — 7
Moments: thought her first hot flash was a heart attack; referred to a neurologist for a brain mri; ended up in the er with palpitations and nothing was wrong; ended up at the clinic with chest pain; went to the er with heart rate 177 and all labs were fine; went to the er thinking heart attack and was told it was anxiety; felt she would collapse this weekend.
- "This was me today. In peri. Ended up at the clinic with chest pain, light headed, fatigue and period now a week late…..sucks" — P2C-0226 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=c-VrGb3b4rI&lc=UgxJdJ8eZBRyd8e0ymp4AaABAg
- "...The first time i experienced hot flashes, i thought i was having a heart attack. I was in and out of hospitals and diagnostic labs so many times without resolution. Its been a tough few weeks. I pray for God's mercy to cut short these symptoms and I hope more women speak up about their experience..." — P2C-0179 · youtube_comment · peri implied · ~2025 · https://www.youtube.com/watch?v=Ifd6_BzLTh8&lc=UgxKowoAo1OjRS_4kjZ4AaABAg
- "I had an episode this weekend where my body and muscles were so tired and weak that I felt like I would just collapse (I didn't - I could still function but it just felt that way). ..." — P2C-0430 · forum · peri implied · date not shown · SNIPPET · https://connect.mayoclinic.org/discussion/perimenopause-extreme-fatigue/

### 7. The moment she learns the word perimenopause (a video, a search, a doctor finally names it) — 6
Moments: realised through online research that it was perimenopause; gp visit yesterday was the first time she heard the word; video made her realise she is in perimenopause; a registered nurse who had no clue it was perimenopause; doctor immediately said these are perimenopause symptoms; searched crashing fatigue and got pages on perimenopause.
- "I been dealing with a lot of this. Got worse after my mother's death.  I was 42 at the time. My taste buds have changed, brain fog is off the charts,  I lost a tooth in 2024. This video made me realise that I am in perimenopause even though I am still having cycles. Maybe it's why they are erratic" — P2C-0334 · youtube_comment · peri stated · ~2026-04 · https://www.youtube.com/watch?v=y0JbbC8Rb7I&lc=UgzK1gT8BQHIlQS-RVp4AaABAg
- "I’ve never even heard of perimenopause until I went to my GP yesterday. I’ve been feeling like I have depression from the anxiety the over powering emotions extremely sensitive feeling un loved. As I was speaking to my GP was telling her how tired I feel as I’m only 34 I’ve been feeling like this..." — P2C-0327 · youtube_comment · suspects peri · ~2025 · https://www.youtube.com/watch?v=sC18OREUGPg&lc=UgxGfxcuNkmJJwb045d4AaABAg
- "This is what lead me to search “crashing fatigue” as would just come up on me and I would have no strength/alertness and extreme need to sleep. The search results were pages on pages that said “menopause and perimenopause.” Didn’t fix it, but seeing results at least let me know where to start...." — P2C-0364 · forum · peri/meno venue, stage unstated · 2024-09-20 · https://www.dcurbanmom.com/jforum/posts/list/1224868.page#28382009

### 8. A cycle or sleep marker (missed periods, awake at 2am again) — 4
Moments: no period for 3 months; planning vacations around her cycle; hit a brick wall at 1pm on day 3 of her period; awake since 2am again.
- "I am perimenopausal.  Haven’t had a period in 3 months.  During this time, is it normal to feel such fatigue? I’m exhausted all the time. I’m 47 years old" — P2C-0002 · facebook · peri stated · 2026-09-07 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1448968250445057/
- "...I’ve been up since 2. I might get some sleep since it’s Saturday so I can sleep in. / I ordered some magnesium glycinate based on recs above, and I’ll talk to my doctor about other options, but I’m scared to do HRT. Hormonal birth control made me so depressed every time I tried it (used the copper..." — P2C-0360 · forum · peri/meno venue, stage unstated · 2025-08-09 · https://www.dcurbanmom.com/jforum/posts/list/1202034.page#30567345

### 9. Her mind goes blank mid-sentence — 3
Moments: mind went blank in front of husband; could not get a simple sentence out; could not think of the word volcano and had to describe it.
- "Pretty sure my brain glitched yesterday.  I was trying to get a simple sentence out yesterday and all it sounded like was just sounds.. kinda like when you are on the phone with someone and they keep breaking up and you only gets pieces of words. Please tell me this isn't going to be a recurring problem" — P2C-0019 · facebook · peri/meno venue, stage unstated · 2026-10-22 · https://www.facebook.com/groups/2079000062644112/posts/2316249898919126/
- "I experienced the brain fog thing... My mind went blank and my husband was looking at me like ummm, you good babe? I was confused for a few seconds... / Also all of a sudden my wrist is so sore and I can barely hold anything or twist it... is this common? I have other super achy joints too, what do yall recommend for bone health?" — P2C-0010 · facebook · peri/meno venue, stage unstated · 2026-08-13 · https://www.facebook.com/groups/2079000062644112/posts/2246638562546927/

### 10. Other — 1
Moments: two rounds of blood work said she is not premenopausal.
- "Very well explained. I did twice a blood work, last year and this year but my levels show I am not in my premenopausal. I have all signs you mentioned. It’s so exhausting." — P2C-0274 · youtube_comment · suspects peri · ~2023 · https://www.youtube.com/watch?v=5BtE73erUnk&lc=UgycOY8QyGvivYK9yD54AaABAg

### 11. A treatment decision made in desperation — 1
Moments: got desperate and finally took the hrt she had been scared to start.
- "...I ended up getting desperate and just went for it and i have to say, its definitely made me feel more like myself and helped with sleeping, moods, fatigue. My skin and hair is still lacking moisture and i still feel very low before im due on my period, so im not there yet! I also get awful..." — P2C-0358 · youtube_comment · peri implied · ~2026-05 · https://www.youtube.com/watch?v=9_YZhDSnK7I&lc=UgyBiFX1mFYe3HDM2IR4AaABAg

## (h) Misconceptions

43 rows carry a misconception tag. Grouped by keyword (grouping = INFERENCE):

**She thought it was something frightening: dementia, losing her mind, a serious or chronic illness — 9 rows (peri stated 6 · peri implied 0 · suspects 2 · venue-unstated 1 · menopause/post 0 · general 0)**
- "I'm 45 and only 3 months in to peri and I honestly thought I was losing my mind. The anxiety and paranoia, night sweats, hair loss, the extreme tiredness and don't mention the mood swings!!" — P2C-0350 · youtube_comment · peri stated · ~2026-06 · https://www.youtube.com/watch?v=nC1CUs7Hc5A&lc=Ugz8gwKJZX2mssb8hwZ4AaABAg
- "...The insomnia,  brain fog, memory issues (hard to recall nouns when having a conversation) made me think I was getting early dementia. I experience hot flashes, irregular periods, joint pain, heart palpations, depression and anxiety. Getting educated on perimenopause helped take..." — P2C-0174 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=Ifd6_BzLTh8&lc=UgySEn_-j5RdSRtg4aF4AaABAg
- "I too was searching for answers and have been pretty convinced I have early onset dementia. One doctor who I told about the brain fog tested my ..." — P2C-0486 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1vjnaw7/brain_fog/

**It was blamed on perimenopause and turned out to be something else (low iron, B12, diabetes, a virus) — or overlaps with a condition she has — 11 rows (peri stated 2 · peri implied 1 · suspects 4 · venue-unstated 1 · menopause/post 0 · general 3)**
- "...I recently had my MRI’s done and there is no new MS activity so I’m thinking it has to be perimenopause symptoms.  Time to see the doctor and figure some stuff out.  The fatigue and memory loss is really affecting my life." — P2C-0295 · youtube_comment · peri stated · ~2026-04 · https://www.youtube.com/watch?v=IjH4ab3GOyE&lc=UgxiaUjwbqzndi6gG7Z4AaABAg
- "...Fast forward a year later I had major constipation, fatigue and my blood work showed anemic and iron deficient. I felt a lump on my side and turns out..." — P2C-0303 · youtube_comment · suspects peri · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgxrMqBB5P5YZwy6CvZ4AaABAg
- "This topic has been my life the past several years - I thought I just had perimenopause but it turned out my fatigue and brain fog were mostly low iron. I was diagnosed with fibroids and an enlarged uterus and boy... between iron supplementation,  the meds I was on first to halt..." — P2C-0557 · other · suspects peri · 2026-01-18 · https://vajenda.substack.com/p/menopause-iron-and-cognition/comment/201551000

**She had never heard of perimenopause / nobody told her / she expected only hot flashes — 11 rows (peri stated 4 · peri implied 4 · suspects 2 · venue-unstated 0 · menopause/post 1 · general 0)**
- "...Nothing has been what I expected. My mom says she never had any symptoms besides hot flashes. It's been a real roller coaster ride" — P2C-0213 · youtube_comment · peri stated · ~2026-03 · https://www.youtube.com/watch?v=X7uueOGWoOg&lc=UgwvPcu2f5HkYojUBOt4AaABAg&pp=0gcJCUsANpG00pGi
- "...I’m turning 49 next month and have only learned in the past YEAR that my last 10 years of unexplainable symptoms has been perimenopause. I had on-and-off heart..." — P2C-0246 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=M9_c2aBJmlI&lc=UgzJf50yxfwwNuyoYFh4AaABAg
- "I was unaware brain fog due to perimenopause was a thing. I've been making small stupid mistakes at work lately, I thought my brain was ..." — P2C-0478 · reddit · peri implied · date not shown · SNIPPET · https://www.reddit.com/r/Menopause/comments/1gsqwjg/for_those_that_their_work_performance_has_sunk/

**A doctor told her it is a myth, does not exist early, or was just anxiety — 3 rows (peri stated 0 · peri implied 0 · suspects 2 · venue-unstated 0 · menopause/post 0 · general 1)**
- "JUST came back from my female PCP and she told me there’s no such thing as early peri menopause. Go ask your gyno. Like, this is the fourth time I’ve been kicked to gyno who tells me to talk it over with my PCP I am so tired of being the medical hot potato." — P2C-0293 · youtube_comment · suspects peri · ~2026-09 · https://www.youtube.com/watch?v=EJFFZxG2OEM&lc=UgxEgXIH_6WVEDeBULx4AaABAg
- "I had years of prolonged periods, low iron and fatigue only to be dismissed as anxiety and mental health issues. I am still bitter" — P2C-0561 · other · general tired adult · 2025-03-16 · https://vajenda.substack.com/p/new-research-on-fatigue-and-heavy/comment/100907708

**She first blamed stress, the pandemic, age, her thyroid or her medication — 9 rows (peri stated 6 · peri implied 1 · suspects 1 · venue-unstated 0 · menopause/post 0 · general 1)**
- "...It felt like my brain fell out. This led to an ADHD/ASD diagnosis. Age 39 my cycle dropped to 21 days consistently for half a year before going to 28 days (in..." — P2C-0297 · youtube_comment · peri stated · ~2026-04 · https://www.youtube.com/watch?v=IjH4ab3GOyE&lc=Ugw2lqhEzGYEykVO1Qh4AaABAg
- "...It has been awful.  Brain fog. Anxiety out of this world. In fact I've been trying to regulate anxiety medicine thinking that was the problem. The indigestion has been out of this world. My ears itch. My joints hurt. The Hot Flashes are insane. Mood swings are terrible. But most..." — P2C-0259 · youtube_comment · peri stated · ~2026-05 · https://www.youtube.com/watch?v=4BkyYiCvei4&lc=UgzhmOS96_Aerks6-Od4AaABAg
- "This is so validating and an interesting read. I have not been one to complain about my heavy periods but my ferritin is below 10 for the second time in a year. I have been so exhausted for so long I just assumed this was my new normal.  /  / Do you have an opinion about iron infusions vs oral iron?" — P2C-0560 · other · general tired adult · 2025-03-16 · https://vajenda.substack.com/p/new-research-on-fatigue-and-heavy/comment/100861734

**Related text counts (any row):** "dementia" or "Alzheimer" appears in 9 quotes · the pain tag `felt_like_dying_or_seriously_ill` is on 11 rows · "too young" appears in 7 quotes · "lazy" appears in 3 quotes.
- "...My teenagers thought I had dementia and..." — P2C-0271 · youtube_comment · peri stated · ~2023 · https://www.youtube.com/watch?v=5BtE73erUnk&lc=UgwU28uqMIeS0cDkNs94AaABAg
- "Absolutely, and it gets worse / . I had brain fog so bad that I thought I had early onset dementia, hrt changed everything. I wish it didn't take me years to finally get an answer to what was going on and help for it." — P2C-0064 · facebook · peri/meno venue, stage unstated · 2026-06-10 · https://www.facebook.com/groups/2079000062644112/posts/2185189695358481/
- "...When I told my doctor if that could be the case, they told me there is no way, that at 40 I am too young.  / Rage is there!  / Sleep deprivation! / Brain Fog for sure!  / Anxiety (+ panic attacks for the first time in my life a year ago)  /  / But these are all..." — P2C-0306 · youtube_comment · suspects peri · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=Ugyqnzcj20nBWDFG_Pd4AaABAg
- "...My ob said, "you are too young to be having perimenopause symptoms." Then went on to suggest birth control to help with moods. I will be 44 in a month. (BTW, this ob I found on the Menopause Society)" — P2C-0172 · youtube_comment · suspects peri · ~2026-04 · https://www.youtube.com/watch?v=CGfPXGU4jT0&lc=UgxdYmD5lDtDsmY2dgF4AaABAg
- "Is anyone else too lethargic to get off the couch to take a walk, or am I just lazy and blaming perimenopause? I'm hating my body and how I feel ..." — P2C-0461 · reddit · suspects peri · date not shown · SNIPPET · https://www.reddit.com/r/Menopause/comments/17gkbk6/too_lethargic_to_exercise_is_that_a_thing/
- "...My husband says I’m lazy or he’ll say I’m wasting the days away. Anyone else? / And I’m cold too, to the point that I feel like my bones are frozen and could break. In 90 degree weather. Anyone else?" — P2C-0105 · facebook · peri/meno venue, stage unstated · 2025-07-04 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1095195189155700/

## (i) What she believes causes it

119 rows state a belief about the cause or about who understands it. Only stated beliefs were tagged.

| Tag | All rows | Peri stated | Peri implied | Suspects | Venue, stage unstated | Menopause/post | General |
|---|---|---|---|---|---|---|---|
| doctors_dont_get_it | 25 | 10 | 2 | 4 | 4 | 3 | 2 |
| its_iron | 18 | 5 | 2 | 3 | 5 | 0 | 3 |
| hormones_cause_it | 11 | 6 | 0 | 0 | 4 | 1 | 0 |
| hrt_fixes_it | 10 | 3 | 0 | 0 | 6 | 1 | 0 |
| its_kids_work_life_load | 10 | 0 | 0 | 0 | 6 | 1 | 3 |
| its_vitamin_deficiency | 9 | 1 | 0 | 0 | 8 | 0 | 0 |
| its_thyroid | 8 | 2 | 1 | 0 | 4 | 0 | 1 |
| its_stress_or_burnout | 7 | 4 | 0 | 2 | 1 | 0 | 0 |
| perimenopause_is_the_cause | 6 | 3 | 1 | 0 | 2 | 0 | 0 |
| does_not_know_cause | 5 | 0 | 0 | 0 | 4 | 1 | 0 |
| its_blood_sugar_or_diet | 5 | 1 | 0 | 1 | 3 | 0 | 0 |
| its_poor_sleep | 5 | 1 | 0 | 0 | 4 | 0 | 0 |
| its_low_estrogen | 4 | 1 | 0 | 0 | 2 | 1 | 0 |
| its_sleep_apnea | 4 | 0 | 0 | 0 | 4 | 0 | 0 |
| its_adhd | 2 | 0 | 2 | 0 | 0 | 0 | 0 |
| its_alcohol | 2 | 0 | 0 | 0 | 0 | 1 | 1 |
| its_just_age | 2 | 1 | 0 | 1 | 0 | 0 | 0 |
| its_low_testosterone | 2 | 0 | 0 | 0 | 2 | 0 | 0 |
| maybe_im_just_lazy | 2 | 0 | 0 | 1 | 1 | 0 | 0 |
| supplements_are_scams | 2 | 0 | 0 | 0 | 0 | 1 | 0 |
| told_its_normal | 2 | 1 | 0 | 0 | 1 | 0 | 0 |
| fears_serious_illness | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| hormone_labs_dont_show_peri | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| its_adrenal_or_cortisol | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| its_inflammation | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| its_medication_side_effect | 1 | 0 | 0 | 0 | 1 | 0 | 0 |

**doctors_dont_get_it** — 25 rows (peri stated 10 · peri implied 2 · suspects 4 · venue-unstated 4 · menopause/post 3 · general 2)
- "...Never been on the pill in my life, but my doctors knows nothing about perimenapause would rather I continue on over the counter pain killers and put me in anti depressants  ( which hes says will have a knock on effect on sleeplessness, brain fog as..." — P2C-0256 · youtube_comment · peri stated · ~2023 · https://www.youtube.com/watch?v=24V352fnFog&lc=UgzBlUaJuVq1UU54zsp4AaABAg&pp=0gcJCUsANpG00pGi
- "...So far no doctor has given me an answer that I think is pretty obvious. Even when I am the one who says that it is perimenopause, they answer that..." — P2C-0193 · youtube_comment · peri stated · ~2023 · https://www.youtube.com/watch?v=KQxiYU1y2AI&lc=Ugy8-8uHIFWUXyeQZPl4AaABAg
- "Your doctor is an idiot. Blood draws are only a one day snapshot in time, and do not show the progression of your hormone cycles compared to years prior. / I'm a 45 year old research scientist, and out of curiosity, I've been using the Inito monitor..." — P2C-0380 · forum · peri/meno venue, stage unstated · 2026-01-18 · https://www.dcurbanmom.com/jforum/posts/list/1310310.page#31499690

**its_iron** — 18 rows (peri stated 5 · peri implied 2 · suspects 3 · venue-unstated 5 · menopause/post 0 · general 3)
- "Yes. / I'm in peri, I have thyroid disease, as well as a few other diseases and I'm anemic and have low vitamin D I can't get off the couch much however notice this much more now in peri." — P2C-0416 · forum · peri stated · 2024-08-31 · https://www.dcurbanmom.com/jforum/posts/list/1224868.page#28244462
- "I honestly tired from high iron & low ferritin (Hemochromatosis)plus peri its a real load 99% of the time." — P2C-0171 · youtube_comment · peri stated · ~2026-08 · https://www.youtube.com/watch?v=8xsFITrnsFE&lc=UgxxpYQui32aV1aYmuh4AaABAg
- "...For years I am anemic, the condition worsened after the pregnancy, and the period was blamed for it until this year they finally..." — P2C-0314 · youtube_comment · peri stated · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgxksTPjBp07Ui_0EqJ4AaABAg

**hormones_cause_it** — 11 rows (peri stated 6 · peri implied 0 · suspects 0 · venue-unstated 4 · menopause/post 1 · general 0)
- "I've suffered from hormonal- shift fatigue since puberty. It is brutal. I call it unnaturally tired, almost like I'm about to go under anesthesia. Now that I'm in perimenapause, it's crippling. So glad to know I'm not alone in these symptoms." — P2C-0232 · youtube_comment · peri stated · ~2023 · https://www.youtube.com/watch?v=iuGCRxJ1jgc&lc=Ugx5lG-OLsNNkjhwuGR4AaABAg
- "I started HRT through Winona and I had so much energy and felt amazing. I recently switched to let me Dr prescribe and something is off because I am so exhausted again. So I'm attributing it to either too much or too little Estrogen or Progesterone. I..." — P2C-0056 · facebook · peri/meno venue, stage unstated · 2026-06-13 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/anyone-else-here-get-tired-all-time-no-matter-if/1374083394600210/
- "Dealing with serious fatigue. My eyes are so heavy all the time. Bloodwork came back normal, so I'm thinking hormone related. Any suggestions??" — P2C-0117 · facebook · peri/meno venue, stage unstated · 2025-07-10 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1100153231993229/

**hrt_fixes_it** — 10 rows (peri stated 3 · peri implied 0 · suspects 0 · venue-unstated 6 · menopause/post 1 · general 0)
- "Me too, plus the brain fog. I’ll never know if the brain fog was its own thing, or just a symptom I’ve never sleeping. HRT gave me back my brain. I did not truly understand how far gone I was until I started HRT and felt better." — P2C-0392 · forum · peri/meno venue, stage unstated · 2026-07-06 · https://www.dcurbanmom.com/jforum/posts/list/1331534.page#32365103
- "Hormone therapy - estradiol patch along with progesterone taken a hour before bed. / Started HT last November, been sleeping like a baby ever since. Wish I hadn’t suffered for a year and a half with insomnia, which resulted in headaches and brain fog." — P2C-0370 · forum · peri/meno venue, stage unstated · 2025-03-14 · https://www.dcurbanmom.com/jforum/posts/list/1263269.page#29669281
- "...HRT was my saviour" — P2C-0287 · youtube_comment · menopause/post · ~2026-07 · https://www.youtube.com/watch?v=EJFFZxG2OEM&lc=UgzklOoNP8VZCL1eLRl4AaABAg

**its_kids_work_life_load** — 10 rows (peri stated 0 · peri implied 0 · suspects 0 · venue-unstated 6 · menopause/post 1 · general 3)
- "...My kids are in college but I have no clue how people with younger kids in peri do it. Or maybe they are not exhausted yet because they have not raised their kids yet and what I feel is cumulative fatigue?" — P2C-0387 · forum · peri/meno venue, stage unstated · 2026-05-11 · https://www.dcurbanmom.com/jforum/posts/list/1325041.page#32112769
- "...working f time, being a taxi to the kids taking them to footy practice and matches at weekends. Deciding what to cook/eat day in day out is taking its toll / I feel stuck…. I feel tired…. I feel lonely and emotional / hubby away for weeks at a time (in..." — P2C-0051 · facebook · peri/meno venue, stage unstated · 2025-11-19 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1206246754717209/
- "Five hours of computer work and one Pokemon monopoly game with 6 year olds later I’m ready to lay down with a heating pad on my shoulder blades and ..." — P2C-0527 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1n9g5i1/is_everyone_in_their_40s_exhausted_from_work_and/

**its_vitamin_deficiency** — 9 rows (peri stated 1 · peri implied 0 · suspects 0 · venue-unstated 8 · menopause/post 0 · general 0)
- "My bloodwork was all normal except low Vitamin D. My thyroid has always read low the last 5 years I have had a well check, but they always ..." — P2C-0471 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1r4rvim/exhausted/
- "I started HRT about 2 months ago. 100 mg progesterone pill and ... My years of exhaustion were relieved when I started taking vitamin D." — P2C-0497 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1v3y632/hrt_and_still_so_exhausted/

**its_thyroid** — 8 rows (peri stated 2 · peri implied 1 · suspects 0 · venue-unstated 4 · menopause/post 0 · general 1)
- "Google perimenopause symptoms, if you dare....lol. I'm always tired due to hypothyroidism. But perimenopause has drained me daily." — P2C-0033 · facebook · peri stated · 2026-07-14 · https://www.facebook.com/groups/2079000062644112/posts/2218926925318091/
- "I’d also ask for thyroid levels to be checked. I’m sluggish if my TSH is below 3 although the carts say that’s within range." — P2C-0384 · forum · peri/meno venue, stage unstated · 2026-03-19 · https://www.dcurbanmom.com/jforum/posts/list/1318657.page#31851300

**its_stress_or_burnout** — 7 rows (peri stated 4 · peri implied 0 · suspects 2 · venue-unstated 1 · menopause/post 0 · general 0)
- "...Just wondering if high stress can make perimenopause come early? I’m 37 and since 36 I haven’t been able to sleep through the night. Progesterone still looks high on my charts but my estrodiol is crashing so hard. Don’t know what to do and I still..." — P2C-0254 · youtube_comment · suspects peri · ~2026-01 · https://www.youtube.com/watch?v=24V352fnFog&lc=UgwdNSOMXogcqvLCCqB4AaABAg
- "...I thought it was mostly the stress and bad sleep habits, and I'm sure it's that to a large degree,..." — P2C-0343 · youtube_comment · suspects peri · ~2026-05 · https://www.youtube.com/watch?v=9_YZhDSnK7I&lc=UgxtKyV97PGdWui621B4AaABAg

**perimenopause_is_the_cause** — 6 rows (peri stated 3 · peri implied 1 · suspects 0 · venue-unstated 2 · menopause/post 0 · general 0)
- "...Nobody thought to connect it to perimenopause. It's got progressively worse and the hot flashes started being really bad in my mid 40s. My executive function went to shit and during the pandemic I experienced the worst burn out ever. I was in bed..." — P2C-0359 · youtube_comment · peri implied · ~2026-08 · https://www.youtube.com/watch?v=9_YZhDSnK7I&lc=UgyrqUuWqm9bvKQAlYt4AaABAg
- "Are we having some sort of group hallucination because most women I've spoken to going through perimenopause have mentioned extreme fatigue - its not in our heads!" — P2C-0022 · facebook · peri/meno venue, stage unstated · 2025-04-15 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1036990881642798/

**does_not_know_cause** — 5 rows (peri stated 0 · peri implied 0 · suspects 0 · venue-unstated 4 · menopause/post 1 · general 0)
- "Anybody else sleeping a lot of hours? I'm tired all the time. I go to bed about 11 wid awake and wake up around 8 tired like I never slept even when I slept good. I'm back in bed a few hours at 10:30 and up at 1 to get ready for work. Not sure why I'm so tired." — P2C-0103 · facebook · peri/meno venue, stage unstated · 2026-04-07 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1317860260222524/
- "...Don't really know what to do and have no insurance. What is wrong with me?" — P2C-0062 · facebook · peri/meno venue, stage unstated · 2026-06-15 · https://www.facebook.com/groups/2079000062644112/posts/2191901388020645/

**its_blood_sugar_or_diet** — 5 rows (peri stated 1 · peri implied 0 · suspects 1 · venue-unstated 3 · menopause/post 0 · general 0)
- "I love bread and cheese, but they drain my energy these days, so I'm leaning on acai bowls, green smoothies, and foods high in protein." — P2C-0452 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1m89ck8/exhaustion_how_to_deal/
- "...Something I've realized, diet is a key factor in how I feel every day(energy/attitude) and directly affects my sleep. / My health , mental and physical has become a major focus." — P2C-0279 · youtube_comment · peri stated · ~2023 · https://www.youtube.com/watch?v=5BtE73erUnk&lc=UgxToCAjozut038Wkh94AaABAg

**its_poor_sleep** — 5 rows (peri stated 1 · peri implied 0 · suspects 0 · venue-unstated 4 · menopause/post 0 · general 0)
- "HRT helped tremendously with sleep (no more night sweats, getting up to pee 2-3x, insomnia) and that, I believe has resolved the intense brain fog. The brain fog had gotten VERY bad. / HRT does not seem to have had a positive impact on my moods and..." — P2C-0400 · forum · peri/meno venue, stage unstated · 2026-07-14 · https://www.dcurbanmom.com/jforum/posts/list/1331534.page#32398575
- "I started thyroid medication and today after about two weeks ... finally helped me sleep through the night so I have energy the next day." — P2C-0496 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1xjfoz7/how_are_people_addressing_fatigue/

**its_low_estrogen** — 4 rows (peri stated 1 · peri implied 0 · suspects 0 · venue-unstated 2 · menopause/post 1 · general 0)
- "...losing my mind....he did blood work to check my hormone levels and told me that my estrogen was almost non-existent. Gee?! Really?! I'm thrilled that we're discussing menopause now. No more being left in the dark. We deserve..." — P2C-0221 · youtube_comment · menopause/post · ~2026-04 · https://www.youtube.com/watch?v=_GARgwujfUM&lc=Ugy4qguKEeJl6yd7RgN4AaABAg
- "...Estrogen has alleviated this. Also from my experience, the fatigue and brain fog from perimenopause feels..." — P2C-0556 · other · peri stated · 2025-12-13 · https://vajenda.substack.com/p/menopause-iron-and-cognition/comment/187393111

**its_sleep_apnea** — 4 rows (peri stated 0 · peri implied 0 · suspects 0 · venue-unstated 4 · menopause/post 0 · general 0)
- "OP, it is entirely possible to have sleep apnea even if you don't snore. If you suspect you have sleep apnea, it is important to have a sleep study done so that you can receive an accurate diagnosis and the appropriate type of treatment for your..." — P2C-0378 · forum · peri/meno venue, stage unstated · 2025-10-22 · https://www.dcurbanmom.com/jforum/posts/list/1297878.page#31007184
- "Personally I have hypothyroidism and sleep apnea which both cause fatigue. Make sure you talk to your doctor to rule these out." — P2C-0083 · facebook · peri/meno venue, stage unstated · 2026-07-02 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1390736372934912/

## (j) Emotional states, and the arc from first noticing to now

210 rows carry an emotion tag (only where the quote shows it).

| Tag | All rows | Peri stated | Peri implied | Suspects | Venue, stage unstated | Menopause/post | General |
|---|---|---|---|---|---|---|---|
| fear | 31 | 13 | 3 | 2 | 13 | 0 | 0 |
| relief | 28 | 14 | 4 | 3 | 3 | 4 | 0 |
| desperation | 26 | 7 | 0 | 4 | 12 | 3 | 0 |
| frustration | 24 | 9 | 1 | 4 | 9 | 1 | 0 |
| confusion | 21 | 4 | 0 | 10 | 6 | 0 | 1 |
| despair | 21 | 9 | 2 | 2 | 4 | 4 | 0 |
| anger | 15 | 4 | 2 | 4 | 2 | 1 | 2 |
| grief | 14 | 5 | 3 | 0 | 5 | 1 | 0 |
| hope | 10 | 3 | 1 | 1 | 5 | 0 | 0 |
| shame | 9 | 2 | 1 | 1 | 5 | 0 | 0 |
| validation | 8 | 4 | 0 | 1 | 3 | 0 | 0 |
| guilt | 7 | 0 | 0 | 1 | 6 | 0 | 0 |
| loneliness | 5 | 3 | 0 | 0 | 1 | 0 | 1 |
| regret | 5 | 2 | 0 | 0 | 1 | 1 | 1 |
| resignation | 5 | 0 | 0 | 0 | 5 | 0 | 0 |
| acceptance | 4 | 3 | 0 | 0 | 1 | 0 | 0 |
| overwhelm | 4 | 0 | 0 | 1 | 2 | 0 | 1 |
| apathy | 3 | 0 | 0 | 0 | 3 | 0 | 0 |
| defeated | 3 | 1 | 0 | 0 | 1 | 1 | 0 |
| hopelessness | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| resentment | 3 | 0 | 0 | 0 | 3 | 0 | 0 |
| self_doubt | 3 | 0 | 0 | 2 | 1 | 0 | 0 |
| hurt_by_partner | 2 | 0 | 1 | 0 | 1 | 0 | 0 |
| humor | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| misery | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| sadness | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| skepticism | 1 | 0 | 1 | 0 | 0 | 0 | 0 |

**The arc (sec/14: Awareness → Frustration → Desperation / seeking a fix → Relief / commitment).** Stage order is INFERENCE — no single woman was followed over time; each stage is a set of rows whose emotion tags fit it.

**1 · First noticing — fear and confusion ("what is wrong with me?") — 61 rows (peri stated 18 · peri implied 4 · suspects 13 · venue-unstated 25 · menopause/post 0 · general 1)** · tags: fear 31, confusion 21, self_doubt 3, shame 9
- "...However, it is more a tiredness in my head/eyes than it is in my body. It’s hard to explain.. I wonder if that is normal." — P2C-0241 · youtube_comment · peri stated · ~2023 · https://www.youtube.com/watch?v=zefi3N2Wy6Y&lc=UgwYDdV-aKi-QHjMmLJ4AaABAg
- "...It’s like a body aching fatigue.  Haven’t had a period in over 2 months.  I am taking every other day iron supplement because my ferritin was at 40 a few weeks ago but don’t think what I’m experiencing is from that.  Any similar experiences you can share..." — P2C-0027 · facebook · peri stated · 2026-08-30 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1441150341226848/
- "...I practically lived in my doctor's office. I had all kinds of scans performed. It was awful! Hot flashes (thankfully not night sweats) tingling in the hands and feet and it felt like someone was popping my skin with rubber bands, crawly skin, itchy skin and..." — P2C-0299 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=LxdC5Bv15cU&lc=Ugzy-9y6GJL8xipjcjp4AaABAg
- "2 years going back & forth to my doctor feeling like I was dying. Every test would come back normal it wasn't till i got viginal atrophy that I was diagnosed with perimenopause that was nearly 4 years ago im now 47 years old . I'm having the most awful time..." — P2C-0195 · youtube_comment · peri stated · ~2022 · https://www.youtube.com/watch?v=KQxiYU1y2AI&lc=Ugz2G1WW34G4qhPibIJ4AaABAg

**2 · Frustration and anger — at doctors, at not being believed — 47 rows (peri stated 16 · peri implied 4 · suspects 7 · venue-unstated 15 · menopause/post 2 · general 3)** · tags: frustration 24, anger 15, resentment 3, hurt_by_partner 2, loneliness 5
- "I'm 49 I'm premenopausal. And my concern is brain fog. I'm very forgetful. I can't think of words I want to say when I speak. It's frustrating please help me" — P2C-0270 · youtube_comment · peri stated · ~2023 · https://www.youtube.com/watch?v=5BtE73erUnk&lc=UgxL_5zT8alCpjKcJC14AaABAg
- "...I've been continuously dismissed for years." — P2C-0248 · youtube_comment · peri stated · ~2026-08 · https://www.youtube.com/watch?v=NNZmsT6WJkA&lc=UgzTd4Sr3L5FTg0iUjN4AaABAg
- "...I'm over peri already!..." — P2C-0335 · youtube_comment · peri stated · ~2026-04 · https://www.youtube.com/watch?v=y0JbbC8Rb7I&lc=Ugz0FyvE5rJZfS79tm14AaABAg
- "I’m 4 years into this rollercoaster, and honestly I feel robbed. /  / * The brain fog that made me think I was losing my mind. /  / * The hot flashes that hit ..." — P2C-0535 · reddit · peri implied · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1nmpg76/did_anyone_else_feel_like_they_lost_years_of/

**3 · Desperation — trying things, nothing holds — 58 rows (peri stated 22 · peri implied 2 · suspects 7 · venue-unstated 19 · menopause/post 7 · general 1)** · tags: desperation 26, despair 21, hopelessness 3, defeated 3, overwhelm 4, misery 1, sadness 1
- "I have not slept more than 4 hours since peri started... 20 years ago. I am literally so exhausted I look forward to sleeping for eternity" — P2C-0029 · facebook · peri stated · 2026-10-14 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1482322790442936/
- "...Waking up 2–3 times a night and sometimes lying awake for hours is absolutely demoralizing when everyone around you is functioning and you’re barely surviving. /  / My OB-GYN initially put me on the birth control pill, which..." — P2C-0304 · youtube_comment · peri stated · ~2026-09 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgwQlZIWFnUxc54Xwcl4AaABAg
- "...For me the worst was that between UTTER exhaustion, and crippling brain fog, I could hardly research to find a solution to an unknown..." — P2C-0338 · youtube_comment · peri stated · ~2026-05 · https://www.youtube.com/watch?v=9_YZhDSnK7I&lc=UgyvBohC4p9g_rPBQnF4AaABAg
- "Anyone else going through perimenopause and having the worst time of their lives? I'll be 41 in June. The brain fog started about 2 years ..." — P2C-0484 · reddit · peri stated · date not shown · SNIPPET · https://www.reddit.com/r/adhdwomen/comments/1shrsxt/anyone_else_going_through_perimenopause_and/

**4a · Relief or hope — something finally worked, or someone finally named it — 44 rows (peri stated 19 · peri implied 5 · suspects 5 · venue-unstated 11 · menopause/post 4 · general 0)** · tags: relief 28, hope 10, validation 8
- "I have been genuinely concerned about my brain fog and memory lately. This made me feel a lot better. I've been in perimenopause for about 5 years, and now I know I'm in late stage. The one thing that drives me crazy is people saying, "but you're so young!" I'm 40...lol" — P2C-0292 · youtube_comment · peri stated · ~2026-07 · https://www.youtube.com/watch?v=EJFFZxG2OEM&lc=UgyndAux9EdsqEHW-kV4AaABAg
- "Oh my gosh thank you my fatigue is just as you described im well into the perimenopase and I am utterly worn out" — P2C-0242 · youtube_comment · peri stated · ~2022 · https://www.youtube.com/watch?v=zefi3N2Wy6Y&lc=UgyAsFccGJs6Qug-n-J4AaABAg
- "I feel better now about not feeling good. I had a doctor say that I was in perimenopause years ago but never explained what that entailed. I just had to change doctors for other reasons and she asked me if I was in perimenopause and what my cycle was like..." — P2C-0290 · youtube_comment · peri stated · ~2026-03 · https://www.youtube.com/watch?v=EJFFZxG2OEM&lc=Ugy_bHMp4Teu3QlHr0p4AaABAg
- "My fatigue got insanely bad in the fall. Turns out Peri periods on blood thinners makes you lose all your iron. I'm finally starting to feel ..." — P2C-0444 · reddit · peri implied · date not shown · SNIPPET · https://www.reddit.com/r/Menopause/comments/1auutoh/i_think_one_of_the_worst_things_to_come_out_of/

**4b · No relief — grief for the old self, guilt, resignation — 36 rows (peri stated 10 · peri implied 3 · suspects 1 · venue-unstated 19 · menopause/post 2 · general 1)** · tags: grief 14, guilt 7, resignation 5, acceptance 4, regret 5, apathy 3
- "I'm 54 and nearing the end of perimenopause, I get very irritated and tired very easy,  I do get a good night's sleep but going to the bathroom more than usual. Never miss my breakfast, dinner or tea, it's part of life we have to deal with it." — P2C-0276 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=5BtE73erUnk&lc=UgzZNR70w-qpZxC8Ggd4AaABAg
- "I am only 43 and I am so tired of this perimenapouse. I am not longer the self I once knew and I am so tired all the time." — P2C-0020 · facebook · peri stated · 2026-06-26 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1385654423443107/
- "...I is an exhaustion where breathing is just work." — P2C-0168 · youtube_comment · peri stated · ~2025 · https://www.youtube.com/watch?v=8NxDQx1-uYE&lc=UgxMVhS1gvOP_Ii6c8F4AaABAg
- "...So debilitating I thought I was dying. A few good things that is coming out of this is my relationship with God is stronger than it's ever been. Although I do have family, I don’t need others to be in my life. I prefer solitude. Next , oddly enough my..." — P2C-0177 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=Ifd6_BzLTh8&lc=UgwQhkgYZV5JjrX0quh4AaABAg

**How long it has gone on.** 0 quotes give a length in years ("for / past / last / over / took / after / been N years"). Examples:

## (k) Who she trusts and who she distrusts

55 rows name an authority. **Distrust: 35 rows. Trust or reliance: 27 rows.**

| Distrusts | Rows | | Trusts / relies on | Rows |
|---|---|---|---|---|
| distrusts_doctors | 19 | | her_doctor | 8 |
| distrusts_gyno | 4 | | pcp | 2 |
| distrusts_male_gyno | 2 | | pharmacist | 2 |
| husband_dismisses | 2 | | considering_midi_health | 1 |
| distrusts_pcp | 2 | | nurse | 1 |
| distrusts_male_doctor | 2 | | winona | 1 |
| husband_misreads | 1 | | physician | 1 |
| distrusts_gp | 1 | | creator_videos | 1 |
| distrusts_np | 1 | | youtube_women_doctors | 1 |
| distrusts_family_doctor | 1 | | functional_or_naturopath | 1 |
| distrusts_specialists | 1 | | moms_community | 1 |
|  |  | | angie_hot_and_flashy | 1 |
|  |  | | womens_health_service | 1 |
|  |  | | friend | 1 |
|  |  | | menopause_doctor | 1 |
|  |  | | her_provider | 1 |
|  |  | | midi_health | 1 |
|  |  | | reddit_peers | 1 |
|  |  | | menopause_specialist | 1 |
|  |  | | endocrinologist | 1 |

Supporting tags: pain `dismissed_by_doctor` 51 rows · pain `bloodwork_normal` 47 rows · belief `doctors_dont_get_it` 25 rows.

*Distrust, in her words:*
- "...My doctor NEVER mentioned perimenopause. Ive been tested for it all and even had an IUD put back in which didn't work and then taken back out which did help. I am currently losing my hair by the fistfulls....i am now experiecing..." — P2C-0323 · youtube_comment · peri implied · ~2026-08 · https://www.youtube.com/watch?v=ordvR1cQwnU&lc=UgyFEq6_ZMcdBmZeI5B4AaABAg
- "...The guy dr said maybe its a "one off" I'm doing everything alternative at the moment. I track my symptoms, eat clean, take valerian before bed if my mind is racing, cut caffeine, walk twice a day, take chasteberry, boisted b-vitamins. I was extremely tired exhausted waking up at..." — P2C-0286 · youtube_comment · peri implied · ~2026-03 · https://www.youtube.com/watch?v=EJFFZxG2OEM&lc=UgwYkRqLg6C9OQD2yl54AaABAg
- "...I'm tired of seeing doctors having unnecessary labs done and expecting a co-pay for their lack of knowledge in the field of perimenopause. I used to be energetic, bubbly and just normal. I could remember things well, work 2 jobs, psy bills on time. While doing a multitude of..." — P2C-0176 · youtube_comment · peri implied · ~2024 · https://www.youtube.com/watch?v=Ifd6_BzLTh8&lc=UgxI7hLP2fhNNY2r7v14AaABAg
- "...I mentioned to my gynie that I suspected that I am in perimenopause; needless to say, he did not agree.  He prescribed a Marena for my heavy periods. What else can I take that is available in South Africa?" — P2C-0247 · youtube_comment · suspects peri · ~2025 · https://www.youtube.com/watch?v=M9_c2aBJmlI&lc=UgxyBw-1w7ku2VnYJD14AaABAg
- "Hello ladies! 48 years old, dealing with all the things / so, so tired! No matter how much I sleep it never feels like enough. I feel like I forget everything. My hair is different. My skin is different. I have no sex drive. My husband thinks I’m “not into him” .. what can I do to bring that back? Help!!" — P2C-0125 · facebook · peri/meno venue, stage unstated · 2026-06-19 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1379122704096279/
- "My doc said my extreme fatigue is all in my head and I could control it, not let it control me. / Is it really just psychological ??" — P2C-0079 · facebook · peri/meno venue, stage unstated · 2025-04-15 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1036990881642798/

*Trust, in her words:*
- "...I'm seeing a menopause/midlife specialist Monday to inquire about HRT and get blood work done." — P2C-0534 · reddit · peri stated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/15obhub/what_to_do_about_this_fatigue/
- "...Each time I went to see a doctor, they found nothing wrong with me and I finally just decided to suffer in silence. The relief I got when I came across Kari Anne's videos, I can't explain. I had never even heard of perimenopause! The things ladies have to go through.... its..." — P2C-0196 · youtube_comment · suspects peri · ~2024 · https://www.youtube.com/watch?v=KQxiYU1y2AI&lc=Ugwv1fPCVcXJzxFw89l4AaABAg
- "I only feel extremely exhausted, when I have prolonged periods. My physician recommended me these Iron Tablets . It helps me get my energy back." — P2C-0135 · facebook · peri/meno venue, stage unstated · 2026-12-24 · https://www.facebook.com/groups/2079000062644112/posts/2384427852101330/
- "...That said, I met with a menopause doctor and they recommended trying a low dose BC. I'm about 2 weeks in. The first week, I felt pregnant in part, but that has mostly abated and I have noticed an improvement in my mood and energy. It's still very new, but I'm hoping it continues." — P2C-0381 · forum · peri/meno venue, stage unstated · 2026-01-19 · https://www.dcurbanmom.com/jforum/posts/list/1310310.page#31500824
- "...While I'm still a little tired throughout the day, it's not nearly as bad as it was a month ago, so I guess my body is adjusting. My provider did say that I could switch from progesterone to birth control pills if I want, but I think I'm going to wait it out one more month since..." — P2C-0410 · forum · peri/meno venue, stage unstated · 2026-08-20 · https://www.dcurbanmom.com/jforum/posts/list/1333683.page#32569738
- "...The nurse was very helpful. Told me this peri-meno and menopause is not for the faint hearted. Got me a Vit B cocktail injection, so hopefully I will feel allot better soon. / Is there any women in SA that have a tried and tested med/remedy that actually works for this constant..." — P2C-0041 · facebook · peri/meno venue, stage unstated · 2026-11-09 · https://www.facebook.com/groups/2079000062644112/posts/2330588530818596/

**Names and channels that appear in her quotes (text match, any row):** Dr. Mary Claire Haver 0 · Dr. Jen Gunter 0 · Dr. Louise Newson 0 · Dr. Lisa Mosconi 0 · Midi 1 · Winona 1 · Alloy 0 · Evernow 0 · functional / naturopath / integrative doctor 4 · menopause specialist / certified / NAMS / Menopause Society 2 · endocrinologist 1 · YouTube / podcast / TikTok / Instagram as where she learned 1 · this group / Reddit / other women online 5. A match means she wrote the word; it does not by itself mean trust.

## (l) Awareness-level counts (sec/5)

Level is tagged from what the quote shows: **problem** = describes the tiredness, names no fix · **solution** = names a kind of fix she tried, is on, or asks about · **product** = names a specific brand, clinic or product · **most** = none found. **Unaware** cannot be observed in posts about the problem (0 rows; sec/5 says INFERENCE only).

| Group | problem | solution | product | most | rows |
|---|---|---|---|---|---|
| peri stated | 91 | 71 | 4 | 0 | 166 |
| peri implied | 19 | 9 | 2 | 0 | 30 |
| suspects peri | 53 | 12 | 1 | 0 | 66 |
| peri/meno venue, stage unstated | 104 | 144 | 14 | 0 | 262 |
| menopause/post | 12 | 10 | 2 | 0 | 24 |
| general tired adult | 11 | 6 | 1 | 0 | 18 |
| other | 0 | 1 | 0 | 0 | 1 |
| **All** | **290** | **253** | **24** | **0** | **567** |

Peri stated+implied: problem 110 (56%) · solution 80 (41%) · product 6 (3%). Bias: Reddit searches 4 and 5 asked for "what helped / tried everything", which pulls rows toward solution-aware.

Product-aware rows name: hrt 5, telehealth_hrt 4, iron_b12 3, magnesium 2, menopause_supplement 1, caffeine_energy 1, organ_supplement 1, nad_other 1, nmn 1, test_kit 1 (product_type tag).
- "I am 42 (btw got the patch today with ease and paid $10!) and if you don’t have more complaints about your body than not, then you’re probably not in perimenopause yet. But me, I wholeheartedly am and I have nearly every symptom. You can still have..." — P2C-0309 · youtube_comment · peri stated · ~2026-09 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgxU5uXHsV9bYAgEFv54AaABAg
- "Make sure you are taking a good woman’s multivitamin. I myself also take Provitalize. It’s helped me a lot. Exercise and push yourself to be more active. Stay hydrated. That’s a must. I was like you awhile back. Tired all the time, hurting in my legs/..." — P2C-0107 · facebook · peri/meno venue, stage unstated · 2026-07-04 · https://www.facebook.com/groups/2079000062644112/posts/2209747162902734/
- "I take NMN and I wouldn't be without it now tbh. It gives me more energy, improved my skin and helped those aches and pains" — P2C-0166 · facebook · peri/meno venue, stage unstated · 2026-02-15 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1274977267844157/
- "Has anyone tried nad peptides for energy?  I am extremely fatigue trying hrt. First pills nothing. Now I started Patches ." — P2C-0165 · facebook · peri/meno venue, stage unstated · 2026-05-28 · https://www.facebook.com/groups/2079000062644112/posts/2173157003228417/

## (m) Other buyer groups the data shows (sec/3A)

Counts are rows where her own words state the trait. A row can be in several groups. Second column = how many of those are also perimenopause stated or implied.

| Group | Rows | Also peri stated+implied | Tags |
|---|---|---|---|
| Has a job (says so) | 70 | 23 | works_kids_not_stated, working_mom, shift_worker, physician |
| Low iron / ferritin / anemia | 31 | 13 | anemia_low_ferritin, b12_deficiency |
| Mother (says so) | 28 | 7 | mom_work_not_stated, working_mom |
| ADHD / AuDHD | 20 | 13 | adhd |
| Athlete or regular gym-goer | 19 | 5 | athlete_or_gym |
| Thyroid condition | 15 | 6 | thyroid_condition |
| Under 38, or 38-40 | 18 | 4 | under_38, u38_or_near |
| Surgical or medical menopause (hysterectomy, ablation) | 8 | 3 | surgical_or_medical_menopause |
| Long COVID / CFS / fibromyalgia / MS | 10 | 5 | long_covid_or_cfs, lc_suspected, fibro, ms |
| GLP-1 user | 4 | 1 | glp1_user |
| Cannot take HRT | 3 | 2 | cannot_take_hrt |
| Over 60 | 3 | 0 | over_60 |
| suspects peri (main group) | 66 | - | suspects_peri |
| menopause/post (main group) | 24 | - | menopause_or_post |
| general tired adult (main group) | 18 | - | general_tired_adult |

**Has a job (says so)**
- "Hi all I'm 46, perimenopausal, and for the past 10 months or so I've struggled with fatigue. I have changed my job and lifestyle to try and ..." — P2C-0513 · reddit · peri stated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1f6ce9s/fatigue_supplements/
- "The biggest struggle for me on a professional level is the brain fog. I work in data / system admin, heavy on the spreadsheets and analytics." — P2C-0475 · reddit · peri implied · date not shown · SNIPPET · https://www.reddit.com/r/womenintech/comments/1c2akw6/perimenopause_brain_fog/
- "...I can’t get up for work each day anymore.  Not depressed. Just nothing left in me ️. Sometimes words come out that I don’t..." — P2C-0265 · youtube_comment · suspects peri · ~2026-10 · https://www.youtube.com/watch?v=4BkyYiCvei4&lc=UgwGe6FakWnVMpxLZft4AaABAg

**Low iron / ferritin / anemia**
- "Story of my life, I have chronic fatigue syndrome, fibromyalgia, thyroid disease, anemia and in perimenopause.... I feel absolutely disgusting / truly awfull x" — P2C-0021 · facebook · peri stated · 2026-01-04 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1241217547886796/
- "...And low iron reserves (worsened/caused? by the histamine intolerance). Also, I might..." — P2C-0340 · youtube_comment · suspects peri · ~2026-05 · https://www.youtube.com/watch?v=9_YZhDSnK7I&lc=Ugwr_nZc-t5UAuiG5PZ4AaABAg
- "...I have struggled for 5 years with fatigue and brain fog and only in the past year have I felt relief from iron supplements and MHT. It is life changing. It has affected my ability to work and my relationship with my child…really all my..." — P2C-0554 · other · peri/meno venue, stage unstated · 2025-12-13 · https://vajenda.substack.com/p/menopause-iron-and-cognition/comment/187336388

**Mother (says so)**
- "Im about to be 46 next month but I had a baby (naturally and a surprise) who is 1.5 years and still breastfeeding. So Im in the weeds in general as far as mom brain, being tired ect. My periods are late sometimes but its so hard to know if Im in peri or not? Halp me :(" — P2C-0317 · youtube_comment · suspects peri · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgwmaSrVEU1OZxpNUhd4AaABAg&pp=0gcJCUsANpG00pGi
- "...In my thirties, I was super mom and worked a lot and was exhausted, but okay, but the same schedule is eating me alive now." — P2C-0396 · forum · peri/meno venue, stage unstated · 2026-07-08 · https://www.dcurbanmom.com/jforum/posts/list/1331534.page#32372107
- "Hi, I'm Alice, I am 48 with a 5 year old / and have no energy and don’t sleep well" — P2C-0148 · facebook · peri/meno venue, stage unstated · 2026-09-11 · https://www.facebook.com/groups/2079000062644112/posts/2273654343178682/

**ADHD / AuDHD**
- "I have depression/anxiety and was diagnosed with ADHD at age 45.   The last 3 years have been absolute hell for me as I entered and endure perimenopause.   Brain fog, anxiety, weight gain, insomnia, incontinence, migraines, apathy and constant..." — P2C-0203 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=TTIlai-6kD8&lc=UgzzoqkBoiznWmM1_cZ4AaABAg
- "I feel like insomnia was already there round 33-34 because I have ADHD so it made it worse, mood swings, anxiety and my depression is at all time low so yeah I'm early Peri menopause heavier and longer and then it goes shorter cycles and longer periods, brain fog" — P2C-0261 · youtube_comment · peri stated · ~2026-04 · https://www.youtube.com/watch?v=4BkyYiCvei4&lc=UgwpuBYP6pDTyvA8B594AaABAg
- "Im 45, almost 46 and the catastrophic brain fog of perimenopause and adhd has only just started." — P2C-0480 · reddit · peri stated · date not shown · SNIPPET · https://www.reddit.com/r/AuDHDWomen/comments/1yryvef/ticking_time_bomb_of_perimenopause/

**Athlete or regular gym-goer**
- "I am a decent weight (145 at 5'7") and have resumed weight lifting after a year hiatus. I started taking creatine, collagen and multi-vitamins (calcium, fish oil, general multi vitamin). What else can I do to get ready for perimenopause? I am..." — P2C-0371 · forum · suspects peri · 2025-03-24 · https://www.dcurbanmom.com/jforum/posts/list/1265175.page#29733965
- "I also take creatine because I am into strength training. I have noticed i have more energy during the day when im taking it. I cant say it for sure because also take ashwagandha and magnesium and i eat whole food and train. So whats helping i dont know but its good" — P2C-0065 · facebook · peri/meno venue, stage unstated · 2026-08-03 · https://www.facebook.com/groups/2079000062644112/posts/2237374050140045/
- "I have enough energy for a small workout and I am done. However, I try to push through the tiredness everyday." — P2C-0108 · facebook · peri/meno venue, stage unstated · 2026-08-14 · https://www.facebook.com/groups/2079000062644112/posts/2246747972535986/

**Thyroid condition**
- "I am still pretty fatigued sometimes but getting on thyroid hormones makes ... sleep better and I'm not so tired and foggy during the day." — P2C-0447 · reddit · general tired adult · date not shown · SNIPPET · https://www.reddit.com/r/AskWomenOver30/comments/1ebeolw/how_do_you_feel_less_tired_all_the_time_is_this/
- "Yes. / I'm in peri, I have thyroid disease, as well as a few other diseases and I'm anemic and have low vitamin D I can't get off the couch much however notice this much more now in peri." — P2C-0416 · forum · peri stated · 2024-08-31 · https://www.dcurbanmom.com/jforum/posts/list/1224868.page#28244462
- "Story of my life, I have chronic fatigue syndrome, fibromyalgia, thyroid disease, anemia and in perimenopause.... I feel absolutely disgusting / truly awfull x" — P2C-0021 · facebook · peri stated · 2026-01-04 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1241217547886796/

**Under 38, or 38-40**
- "...I was 36  my..." — P2C-0342 · youtube_comment · peri implied · ~2026-05 · https://www.youtube.com/watch?v=9_YZhDSnK7I&lc=Ugz-MBtAT6IpE4o2hVt4AaABAg
- "All my blood tests are normal however I’m having hot flashes at night and brain fog. I wonder if an ablation would cause perimenopause at 38?" — P2C-0239 · youtube_comment · suspects peri · ~2023 · https://www.youtube.com/watch?v=qItbqVq5SAc&lc=UgwSh87sGfVW_hKCN6B4AaABAg
- "We have done basic bloodwork including iron panels, thyroid ... I just got my labs done and it came back that I may be peri at 39. I ..." — P2C-0440 · reddit · suspects peri · date not shown · SNIPPET · https://www.reddit.com/r/Menopause/comments/10jpf9u/fatigue_what_is_and_isnt_perimenopause/

**Suspects perimenopause (not confirmed, often told "too young" or "labs normal")** — 66 rows, 50 with a tiredness tag; pains: exhausted_all_day 44, heavy_or_irregular_periods 22, brain_fog 20, night_sweats_hot_flashes 17, insomnia_or_3am_wake 15, dismissed_by_doctor 13.
- "Is having very sore swollen breasts up to two weeks before period perimenopause? Shorter and longer cycles. Insomnia. Aching legs. Fatigue.?  But with hx of M.E/cfs. Seems to be all mixed in for me." — P2C-0321 · youtube_comment · suspects peri · ~2022 · https://www.youtube.com/watch?v=epQV9HhLvOo&lc=Ugz6l8K59M7oVaC4SEZ4AaABAg
- "I had an endometrial ablation and have not had a period since then (about 14 years ago). I am 48 and have no hotflashes, but significant brain fog, fatigue,  increased weakness and dryness. How do i know when i am in later perimenopause without a cycle?" — P2C-0289 · youtube_comment · suspects peri · ~2025 · https://www.youtube.com/watch?v=EJFFZxG2OEM&lc=UgzoRFhxIvZ_CcVvlG54AaABAg
- "Is anyone else feel completely exhausted lately? I can barely wake up in the morning. Is it the Perimenopause thing or just me?" — P2C-0005 · facebook · suspects peri · 2026-07-27 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1412368164105066/

## (n) Worldview signals — only where she states them

**Work** — the words appear in 108 rows (peri stated 32 · peri implied 8 · suspects 7 · venue-unstated 53 · menopause/post 5 · general 3)
- "...I'm facing are UTI, Dizziness, Leg pain while standing, walking & working for long hours & brain fogging, hot flashes, weakness, fatigue, weight loss, irregular periods, less body mass, loosening skin & aging, Gastric problem and Body imbalance. / Also very bad..." — P2C-0207 · youtube_comment · peri implied · ~2026-02 · https://www.youtube.com/watch?v=TTIlai-6kD8&lc=UgyfHagrNRfI5WCF9154AaABAg
- "...symptom is not normal something is happening to me nobody is listening to me blood work come normal every time I go the er" — P2C-0194 · youtube_comment · suspects peri · ~2023 · https://www.youtube.com/watch?v=KQxiYU1y2AI&lc=UgxRgAcVsQ67oIe0odV4AaABAg
- "Does anyone else feel like they barely make it through the work week, then do absolutely nothing on the weekends?  I feel like I just want to lay in bed all the time.  No energy,  no ambition,  no will power, no nothing." — P2C-0096 · facebook · peri/meno venue, stage unstated · 2026-04-06 · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1316510807024136/
- "I stay tired all the time…I wake up tired…zero energy…it’s frustrating because past work, I can’t do much ….I’m too tired and I’ve never had anxiety in my life, but I have it now …some times are worse than others.. I’m 49" — P2C-0112 · facebook · peri/meno venue, stage unstated · 2026-06-02 · https://www.facebook.com/groups/2079000062644112/posts/2178038299406954/

**Family (kids, husband, partner)** — the words appear in 39 rows (peri stated 7 · peri implied 2 · suspects 6 · venue-unstated 19 · menopause/post 2 · general 3)
- "I told my husband the other day that I want him to get healthy cause I feel like I'm dying of something but I don't know what. This video proves to me I'm not dying but man the list of things I've had for the last 2 years going on with me is endless. I'm 48..." — P2C-0197 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=KQxiYU1y2AI&lc=UgywHwECgUFlEIl4r3d4AaABAg
- "I think I’m in late perimenopause I haven’t had a period since September I’m 49 years old sore breasts and I’m often very tired all of the time and the majority of women in my family have stopped by the time they turn 50. Started my period by the time I was 10 years old" — P2C-0331 · youtube_comment · suspects peri · ~2025 · https://www.youtube.com/watch?v=sC18OREUGPg&lc=UgzKo1oRvEbNGhE_A294AaABAg
- "...My period is always like clockwork but all of a sudden i started a week after ending my period and it happened after my husband and I had sex. I just started again which is on time with my original period. I’ve noticed more blood clots with the last period...." — P2C-0273 · youtube_comment · suspects peri · ~2023 · https://www.youtube.com/watch?v=5BtE73erUnk&lc=Ugw546-hqkijdUfZUbV4AaABAg
- "...I used to be able to wake up early for work and and still be up for socializing with friends and hours of driving kid around. Have a child in middle school who is wondering why I am so tired starting at around dinner time on and it's not ordinary tired but..." — P2C-0382 · forum · peri/meno venue, stage unstated · 2026-03-19 · https://www.dcurbanmom.com/jforum/posts/list/1318657.page#31850726

**Money, cost, insurance** — the words appear in 12 rows (peri stated 4 · peri implied 2 · suspects 1 · venue-unstated 2 · menopause/post 2 · general 1)
- "... work the prices keep going up so I can't afford anything. ... I didnt have the money or time for my kids because I was utterly exhausted." — P2C-0540 · reddit · peri/meno venue, stage unstated · date not shown · SNIPPET · https://www.reddit.com/r/Perimenopause/comments/1wx3tpf/it_all_just_feels_sopointless/
- "...I started on an expensive, heavy-dose iron (150mg) every second day, which went right through me and dropped my iron lower. A pharmacist suggested old-school, generic ferrous gluconate (30 mg) a couple times every second day..." — P2C-0562 · other · general tired adult · 2025-05-13 · https://vajenda.substack.com/p/running-on-empty-the-hidden-impact/comment/116850075
- "...I can't afford to get officially diagnosed at the moment. I have a 7 year old who's autistic & possibly adhd. / Over the last 5 years or so I find myself exhausted daily. I've had my bloods checked & all came back normal. / I'm just looking for tips on how to..." — P2C-0030 · facebook · peri stated · 2025-09-27 · https://www.facebook.com/groups/1042448020420687/posts/1483202286345256/

**Faith** — the words appear in 7 rows (peri stated 5 · peri implied 1 · suspects 0 · venue-unstated 1 · menopause/post 0 · general 0)
- "God bless you for talking about this!! I'm getting to the end of ny perimenopause journey...they aren't lying when they say 10 yrs...good lord. I have EDS, getting prescribed LDN has been a help in this department,  my peri symptoms have decreased drastically..." — P2C-0312 · youtube_comment · peri stated · ~2026-08 · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgzpwNkPvHhPvuqqYXt4AaABAg
- "...God bless you!! I am so glad I found your channel! Of course I subscribed!!! Thank you! Thank..." — P2C-0278 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=5BtE73erUnk&lc=UgwAaf7TBS1pQzFvQFJ4AaABAg
- "Hello! I am Patricia.  I am 58 years old & in periomenopause.  I am married to a Pastor & pray with him Monday - Friday @ 7 am.  My symptoms include not being able to take a daily nap, brain fog & intolerance of direct sunlight & high heat & humidity." — P2C-0009 · facebook · peri stated · 2026-07-03 · https://www.facebook.com/groups/2079000062644112/posts/2208558643021586/

**Politics / how women are treated by medicine** — the words appear in 1 rows (peri stated 1 · peri implied 0 · suspects 0 · venue-unstated 0 · menopause/post 0 · general 0)
- "...If this was a mans issue there would be much more attention and options.  I have just started HRT at my behest and have started to feel better finally.   I am so glad there are people and professionals advocating for the treatment of peri/menopause.  Thank..." — P2C-0203 · youtube_comment · peri stated · ~2024 · https://www.youtube.com/watch?v=TTIlai-6kD8&lc=UgzzoqkBoiznWmM1_cZ4AaABAg

Tags: `cant_function_at_work` 47 · `works_kids_not_stated` 59 · `working_mom` 10 · `mom_work_not_stated` 18 · `no_energy_for_kids_or_partner` 14 · `money_stated` 11 · `money_tight` 2 · `no_insurance` 1 · `faith_stated` 3.
Party politics: NOT PROVEN — no row names a party, politician or election (regex above, 0 such matches beyond the "if this was a man's issue" kind of statement shown). Religion: only the rows shown. Income, education, race: not stated in any counted way; one Facebook group is named "Black Women-Menopause and Treatments" (1 row).

## (o) Her 60 strongest phrases (sec/14 swipe)

Picked by hand from the 549 tagged phrases for being short, vivid and hers. The count is how many of the 567 quotes contain the same image (regex given); ★ = 3 or more.

1. "I am literally so exhausted I look forward to sleeping for eternity" — P2C-0029 · facebook · peri stated · same image in 1 quotes (`eternity|sleep forever`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1482322790442936/
2. "I’m always running on empty" — P2C-0034 · facebook · suspects peri · same image in 1 quotes (`running on empty|on empty`) · https://www.facebook.com/groups/2079000062644112/posts/2384427852101330/
3. ★ "around 1pm it was like I hit a brick wall" — P2C-0050 · facebook · peri/meno venue, stage unstated · same image in 3 quotes (`brick wall|hit a wall|hit (the|a) wall`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1364413178900565/
4. ★ "I’m still a zombie in the morning and thru out the day" — P2C-0072 · facebook · peri/meno venue, stage unstated · same image in 4 quotes (`zombie`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1474900254518523/
5. ★ "I feel like I’ve aged 40 years" — P2C-0074 · facebook · peri/meno venue, stage unstated · same image in 4 quotes (`aged \d+ years|feel like I.?m (80|90|100)|feel so old|feel(ing)? old`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1399515688723647/
6. ★ "I thought I had become super lazy" — P2C-0089 · facebook · peri/meno venue, stage unstated · same image in 3 quotes (`\blazy\b`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/991290109546209/
7. ★ "barely make it through the work week" — P2C-0096 · facebook · peri/meno venue, stage unstated · same image in 4 quotes (`(make|made|get|getting) (it )?through the (work ?)?(week|day)`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1316510807024136/
8. "So tired that it hurts" — P2C-0105 · facebook · peri/meno venue, stage unstated · same image in 2 quotes (`so tired (that )?it hurts|aching fatigue|fatigue.{0,15}hurts`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1095195189155700/
9. ★ "I feel like I’m 80 years old" — P2C-0110 · facebook · peri/meno venue, stage unstated · same image in 8 quotes (`feel like I.?m (80|90|100)|years old\b.*feel|feel so old`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1339539151387968/
10. ★ "by 3 PM I’m ready to clock out of life" — P2C-0134 · facebook · general tired adult · same image in 12 quotes (`by \d ?pm|around \d ?pm|\d ?pm`) · https://www.facebook.com/groups/439621158785237/posts/1065064322907581/
11. "what else can I do to feel alive again?!" — P2C-0136 · facebook · peri/meno venue, stage unstated · same image in 1 quotes (`feel alive|alive again`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1246918280650056/
12. "deep, no-energy-for-life tired" — P2C-0140 · facebook · peri/meno venue, stage unstated · same image in 2 quotes (`no.energy.for.life|bone.deep|deep.{0,12}(tired|exhaust|fatigue)`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1324144899594060/
13. "I’m 48 but feel like I’m 90" — P2C-0144 · facebook · peri/meno venue, stage unstated · same image in 2 quotes (`feel like I.?m (80|90|100)`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1462946292380586/
14. ★ "I'm too tired to lift my feet to walk" — P2C-0155 · facebook · peri/meno venue, stage unstated · same image in 3 quotes (`too tired to`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1368457201829496/
15. ★ "Down to bone.  It feels like you’re sick kind of but not" — P2C-0164 · facebook · peri/meno venue, stage unstated · same image in 9 quotes (`bone`) · https://www.facebook.com/groups/perimenopausesupportgroup/posts/27955754347390678/
16. "an exhaustion where breathing is just work" — P2C-0168 · youtube_comment · peri stated · same image in 1 quotes (`breathing is (just )?work|effort to breathe`) · https://www.youtube.com/watch?v=8NxDQx1-uYE&lc=UgxMVhS1gvOP_Ii6c8F4AaABAg
17. ★ "So debilitating I thought I was dying" — P2C-0177 · youtube_comment · peri stated · same image in 10 quotes (`dying`) · https://www.youtube.com/watch?v=Ifd6_BzLTh8&lc=UgwQhkgYZV5JjrX0quh4AaABAg
18. ★ "I feel like I got hit by a train" — P2C-0201 · youtube_comment · menopause/post · same image in 5 quotes (`hit (me )?(by|like) a (train|truck|bus|brick|ton)|heavy duty truck|pile of bricks`) · https://www.youtube.com/watch?v=ReFZ__ZeSEQ&lc=UgwxEHYAtTK9itMARZR4AaABAg
19. ★ "I am too tired to buy food" — P2C-0210 · youtube_comment · peri stated · same image in 3 quotes (`too tired to`) · https://www.youtube.com/watch?v=VWWHM9R66Jo&lc=UgymlgSCtanYjjWMkLx4AaABAg
20. "It’s like an elephant is sitting on my brain!" — P2C-0215 · youtube_comment · peri stated · same image in 1 quotes (`elephant`) · https://www.youtube.com/watch?v=XXGlGbe4T8s&lc=UgwLeGXgLyHIW8VbVGZ4AaABAg
21. "almost like I'm about to go under anesthesia" — P2C-0232 · youtube_comment · peri stated · same image in 1 quotes (`anesthesia|sedat|drugged`) · https://www.youtube.com/watch?v=iuGCRxJ1jgc&lc=Ugx5lG-OLsNNkjhwuGR4AaABAg
22. "I am so tired I feel like I'm in my first trimester" — P2C-0235 · youtube_comment · suspects peri · same image in 2 quotes (`first trimester|like (I.?m|being|I was) pregnant|felt pregnant`) · https://www.youtube.com/watch?v=iuGCRxJ1jgc&lc=UgzqU5nvs4FFp9WIAJh4AaABAg
23. ★ "My teenagers thought I had dementia" — P2C-0271 · youtube_comment · peri stated · same image in 9 quotes (`dementia|alzheimer`) · https://www.youtube.com/watch?v=5BtE73erUnk&lc=UgwU28uqMIeS0cDkNs94AaABAg
24. ★ "peri hit me like a brick wall with no warning" — P2C-0275 · youtube_comment · peri stated · same image in 5 quotes (`brick wall|hit me like`) · https://www.youtube.com/watch?v=5BtE73erUnk&lc=UgyO6IhTxvgjTFRxS914AaABAg
25. "It felt like my brain fell out" — P2C-0297 · youtube_comment · peri stated · same image in 2 quotes (`brain (fell out|glitch|is gone|has gone)|lost my (mind|brain)`) · https://www.youtube.com/watch?v=IjH4ab3GOyE&lc=Ugw2lqhEzGYEykVO1Qh4AaABAg
26. ★ "everyone around you is functioning and you’re barely surviving" — P2C-0304 · youtube_comment · peri stated · same image in 3 quotes (`barely (surviving|hanging|functioning|making it)|surviving`) · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgwQlZIWFnUxc54Xwcl4AaABAg
27. "I’ve been white knuckling it trying all the lifestyle stuff" — P2C-0313 · youtube_comment · peri stated · same image in 1 quotes (`white.?knuckl`) · https://www.youtube.com/watch?v=ReH0Ep21HQU&lc=UgwDiNkcImArlWq9CNd4AaABAg
28. ★ "I was in bed by noon after starting work at 9!" — P2C-0349 · youtube_comment · peri stated · same image in 4 quotes (`in bed by|back to bed|go back to bed`) · https://www.youtube.com/watch?v=nC1CUs7Hc5A&lc=Ugz_6SNOJ1MbZiH5uqR4AaABAg
29. ★ "Horrible PMS and just bone-deep exhaustion" — P2C-0353 · youtube_comment · suspects peri · same image in 9 quotes (`bone`) · https://www.youtube.com/watch?v=5BtE73erUnk&lc=Ugw8LSPUhBtHE2emMAZ4AaABAg
30. "it's not ordinary tired but sheer exhaustion" — P2C-0382 · forum · peri/meno venue, stage unstated · same image in 1 quotes (`not (ordinary|normal|regular|just) tired|sheer exhaustion|different kind of tired`) · https://www.dcurbanmom.com/jforum/posts/list/1318657.page#31850726
31. "the same schedule is eating me alive now" — P2C-0396 · forum · peri/meno venue, stage unstated · same image in 1 quotes (`eating me alive`) · https://www.dcurbanmom.com/jforum/posts/list/1331534.page#32372107
32. "By 3pm, I was dragging a$$" — P2C-0408 · forum · peri/meno venue, stage unstated · same image in 2 quotes (`dragging`) · https://www.dcurbanmom.com/jforum/posts/list/1333683.page#32537298
33. "it’s a bandaid when you need stitches" — P2C-0422 · forum · peri stated · same image in 1 quotes (`band.?aid`) · https://www.dcurbanmom.com/jforum/posts/list/1202034.page#30572640
34. "carrying shopping bags suddenly feels like an Olympic sport" — P2C-0425 · x · peri implied · same image in 1 quotes (`olympic|marathon`) · https://x.com/horangitsd/status/2060300868826608071
35. "It feels like I'm underwater. All damn day long." — P2C-0436 · reddit · peri/meno venue, stage unstated · same image in 1 quotes (`underwater|under water|through (mud|molasses|quicksand)|wading`) · https://www.reddit.com/r/Perimenopause/comments/1lo9vfq/what_does_your_fatigue_feel_like/
36. ★ "In tears today because I'm SCARED over how exhausted I am" — P2C-0448 · reddit · peri/meno venue, stage unstated · same image in 6 quotes (`scared|SCARED`) · https://www.reddit.com/r/Perimenopause/comments/1frqdwb/the_tiredness_is_killing_me/
37. "I'm just existentially tired" — P2C-0450 · reddit · peri/meno venue, stage unstated · same image in 1 quotes (`existential`) · https://www.reddit.com/r/Perimenopause/comments/1smhlck/working_fulltime_when_exhaustedfeeling_bad/
38. ★ "I am so tired - to my bones - all day, every day" — P2C-0453 · reddit · peri/meno venue, stage unstated · same image in 9 quotes (`bone`) · https://www.reddit.com/r/Perimenopause/comments/1sylul6/tired_of_being_tired/
39. "I have the energy to do nothing" — P2C-0454 · reddit · peri/meno venue, stage unstated · same image in 1 quotes (`energy to do nothing`) · https://www.reddit.com/r/Perimenopause/comments/1ti7e63/tired_of_no_energy/
40. "Like fall asleep at work tired" — P2C-0455 · reddit · peri/meno venue, stage unstated · same image in 2 quotes (`(fall|fell|falling) asleep at (work|my desk)`) · https://www.reddit.com/r/Perimenopause/comments/1nb3fx1/tired/
41. ★ "I am a zombie at work every day even with a full night sleep" — P2C-0456 · reddit · peri/meno venue, stage unstated · same image in 4 quotes (`zombie`) · https://www.reddit.com/r/Perimenopause/comments/1xcie7f/has_perimenopause_seriously_affected_your_ability/
42. "I'm just completely used up well before the end of the day" — P2C-0458 · reddit · peri/meno venue, stage unstated · same image in 1 quotes (`used up`) · https://www.reddit.com/r/Perimenopause/comments/1oeitzs/low_motivationexhaustion/
43. "I'm just so tired of being tired all the time" — P2C-0460 · reddit · peri/meno venue, stage unstated · same image in 1 quotes (`tired of being tired`) · https://www.reddit.com/r/Perimenopause/comments/1meqcym/tired/
44. ★ "am I just lazy and blaming perimenopause?" — P2C-0461 · reddit · suspects peri · same image in 3 quotes (`\blazy\b`) · https://www.reddit.com/r/Menopause/comments/17gkbk6/too_lethargic_to_exercise_is_that_a_thing/
45. "Feel like I was in a coma for 10 years" — P2C-0476 · reddit · menopause/post · same image in 1 quotes (`coma`) · https://www.reddit.com/r/Menopause/comments/18hkyhg/do_you_find_that_brain_fog_and_fatigue_vary_from/
46. ★ "too tired to check the mail" — P2C-0528 · reddit · peri/meno venue, stage unstated · same image in 3 quotes (`too tired to`) · https://www.reddit.com/r/Perimenopause/comments/1vmzvhh/exhausted_all_of_the_time_not_sure_if_i_should_be/
47. "honestly I feel robbed" — P2C-0535 · reddit · peri implied · same image in 1 quotes (`robbed`) · https://www.reddit.com/r/Perimenopause/comments/1nmpg76/did_anyone_else_feel_like_they_lost_years_of/
48. "come home exhausted and ready to die" — P2C-0538 · reddit · peri/meno venue, stage unstated · same image in 1 quotes (`ready to die|want to die`) · https://www.reddit.com/r/Perimenopause/comments/1xcie7f/has_perimenopause_seriously_affected_your_ability/
49. "it’s really terrible from 5pm onwards. Like, I can’t move." — P2C-0542 · reddit · peri/meno venue, stage unstated · same image in 1 quotes (`can.?t move`) · https://www.reddit.com/r/Perimenopause/comments/1w7oi88/what_did_yall_do_to_help_the_exhaustion/
50. "I have described it as sleep walking through my life" — P2C-0554 · other · peri/meno venue, stage unstated · same image in 2 quotes (`sleep ?walking|in a daze|a daze`) · https://vajenda.substack.com/p/menopause-iron-and-cognition/comment/187336388
51. "I was falling asleep at my desk at work" — P2C-0567 · other · peri stated · same image in 2 quotes (`(fall|fell|falling) asleep at (work|my desk)`) · https://www.goodreads.com/book/show/177192239-the-menopause-brain
52. "I feel like I’m completely failing as a mom, Friend, and definitely failing at my job" — P2C-0122 · facebook · peri/meno venue, stage unstated · same image in 1 quotes (`failing|failure`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1523954142946467/
53. "having to pretend I’m fine all day at work" — P2C-0014 · facebook · peri stated · same image in 1 quotes (`pretend`) · https://www.facebook.com/groups/2079000062644112/posts/2253984931812290/
54. ★ "its not in our heads!" — P2C-0022 · facebook · peri/meno venue, stage unstated · same image in 4 quotes (`in (our|my|your) heads?`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1036990881642798/
55. ★ "My doc said my extreme fatigue is all in my head" — P2C-0079 · facebook · peri/meno venue, stage unstated · same image in 4 quotes (`in (our|my|your) heads?`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1036990881642798/
56. ★ "this fatigue is crushing" — P2C-0070 · facebook · peri/meno venue, stage unstated · same image in 3 quotes (`crushing`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1395256132482936/
57. "My days are wasting away with 2-3 hour naps" — P2C-0082 · facebook · peri/meno venue, stage unstated · same image in 2 quotes (`wasting away|wasting`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1160098395998712/
58. ★ "Im sleeping 15+ hours and still cant keep my eyes open" — P2C-0093 · facebook · peri/meno venue, stage unstated · same image in 4 quotes (`keep my eyes open`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1194283385913546/
59. ★ "fatigue has taken over my life" — P2C-0043 · facebook · peri stated · same image in 3 quotes (`taken over my life|ruining|ruined`) · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1226200656055152/
60. "I am so tired of being the medical hot potato" — P2C-0293 · youtube_comment · suspects peri · same image in 2 quotes (`hot potato|fobbed|passed around`) · https://www.youtube.com/watch?v=EJFFZxG2OEM&lc=UgxEgXIH_6WVEDeBULx4AaABAg

**Words she uses for it (count of quotes containing the word, all 567 rows):** tired 122 · exhausted/exhaustion 111 · fatigue/fatigued 145 · no/zero energy 25 · energy 92 · brain fog 135 · drained 8 · nap 18 · zombie 4 · crash 9 · debilitating 11 · wiped out / worn out 3 · sluggish 4 · lethargic 4 · burnout / burnt out 3 · mitochondria 0 · cellular / NAD 2 · adrenal 1 · cortisol 0 · hormone(s) 33 · HRT 85 · estrogen 29 · progesterone 31 · testosterone 10 · iron / ferritin 40 · peri (short form) 82.

## (p) Most-engaged thread and video titles (forum tactic: rank by replies/comments)

Counts as shown on the page on 2026-12-27. Only threads/videos this lane opened; not a census of each platform.

**Facebook public group posts (comments shown on the post), top 15 of 135 posts opened:**

| Comments | Reactions | Post (first words / AI title shown by Facebook) | Group | URL |
|---|---|---|---|---|
| 475 | 149 | Any tips for falling asleep at night? It takes me forever | Wonder Women Worldwide Only PUBLIC Group (inspired by WDNC Movement) | https://www.facebook.com/groups/1405682240649555/permalink/1935797814304659/ |
| 441 | 703 | This fatigue on perimenopause is so hard. Does anyone else struggle | Perimenopause & Menopause Support for Women 40+ | https://www.facebook.com/groups/2079000062644112/posts/2385998621944253/ |
| 319 | 131 | What is the worst symptom for us peri menopause women for me it is bei | Perimenopause & Menopause Support for Women 40+ | https://www.facebook.com/groups/2079000062644112/posts/2273593803184736/ |
| 302 | 81 | Does anyone have a supplement they take for energy? I am so fatigued. | HerSpace Perimenopause & Menopause Support Group | https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1417911393550743/ |
| 285 | 275 | Why am I always so tired? All I want to do is sleep! What can I take t | Perimenopause & Menopause Support for Women 40+ | https://www.facebook.com/groups/2079000062644112/posts/2209747162902734/ |
| 276 | 122 | What people use for energy feel tired all the time | Perimenopause & Menopause Support for Women 40+ | https://www.facebook.com/groups/2079000062644112/posts/2353979591812823/ |
| 214 | 706 | Does anyone else feel like they barely make it through the work week,  | HerSpace Perimenopause & Menopause Support Group | https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1316510807024136/ |
| 206 | 44 | What does everyone use to increase energy? | Perimenopause & Menopause Support for Women 40+ | https://www.facebook.com/groups/2079000062644112/posts/2279705742573542/ |
| 178 | 149 | What can I do or take for fatigue despite getting enough sleep? Titles | Perimenopause & Menopause Support for Women 40+ | https://www.facebook.com/groups/2079000062644112/posts/2255183581692425/ |
| 173 | 312 | Is anyone else feel completely exhausted lately? I can barely wake up  | HerSpace Perimenopause & Menopause Support Group | https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1412368164105066/ |
| 173 | 65 | I’m SO tired! What are you doing to address fatigue?? | Perimenopause & Menopause Support for Women 40+ | https://www.facebook.com/groups/2079000062644112/posts/2184668365410614/ |
| 156 | 85 | How do we defeat this brain fog? | Perimenopause & Menopause Support for Women 40+ | https://www.facebook.com/groups/2079000062644112/posts/2343526392858143/ |
| 144 | 291 | Why do I feel tired all the time after waking up? Titles are generated | HerSpace Perimenopause & Menopause Support Group | https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1280738190601398/ |
| 143 | 148 | Does anyone else feel tired all the time lately, even after getting en | Perimenopause & Menopause Support for Women 40+ | https://www.facebook.com/groups/2079000062644112/posts/2294931287717654/ |
| 139 | 29 | What are women using for perimenopause fatigue? | Perimenopause & Menopause Support for Women 40+ | https://www.facebook.com/groups/2079000062644112/posts/2168378460372938/ |

**DC Urban Moms, board "Perimenopause, Menopause, and Beyond" (replies / views), top 12 of 26 threads opened:**

| Replies | Views | Thread title | URL |
|---|---|---|---|
| 82 | 8,638 | I wake up every two hours. What do you take to sleep? | https://www.dcurbanmom.com/jforum/posts/list/1283620.page |
| 59 | 8,296 | A number of my friends and acquaintances seem to be developing semi severe mental health issues as we age. Is it peri | https://www.dcurbanmom.com/jforum/posts/list/1325041.page |
| 57 | 4,982 | What lifestyle changes can I make to halt this peri weight gain before it spirals? | https://www.dcurbanmom.com/jforum/posts/list/1269736.page |
| 54 | 4,752 | Has peri/menopause been debilitating in any way for you ? | https://www.dcurbanmom.com/jforum/posts/list/1331534.page |
| 46 | 2,946 | 41 and want to get myself ready for peri | https://www.dcurbanmom.com/jforum/posts/list/1265175.page |
| 43 | 2,405 | Insomnia: what has helped? | https://www.dcurbanmom.com/jforum/posts/list/1263269.page |
| 41 | 2,280 | Why are doctors so useless? Went to my Endo and also to my PCP complaining of long term symptoms like fatigue, getting | https://www.dcurbanmom.com/jforum/posts/list/1297878.page |
| 31 | 4,187 | I feel tired all the time | https://www.dcurbanmom.com/jforum/posts/list/1224868.page |
| 31 | 3,664 | Tests are good, am I in perimenopause? | https://www.dcurbanmom.com/jforum/posts/list/1310310.page |
| 26 | 2,624 | Has progesterone caused extreme fatigue? | https://www.dcurbanmom.com/jforum/posts/list/1333683.page |
| 25 | 1,289 | In peri and my immune system is so weak. Anyone else experience this? I catch everything | https://www.dcurbanmom.com/jforum/posts/list/1295776.page |
| 22 | 1,868 | Brain fog, ADHD or just being alive in 2026 | https://www.dcurbanmom.com/jforum/posts/list/1331704.page |

**YouTube videos (total comments in the page header), top 15 of 52 videos with at least one tiredness comment loaded:**

| Comments | Tiredness comments in what loaded | Video title | Channel | URL |
|---|---|---|---|---|
| 5,355 | 30 | The #1 Menopause Doctor: How to Lose Belly Fat, Sleep Better, & Stop Suffering Now | Mel Robbins | https://www.youtube.com/watch?v=ReFZ__ZeSEQ |
| 3,088 | 18 | 10 Signs of PERIMENOPAUSE In Women Over 40 – Doctor Explains | Barron MD | https://www.youtube.com/watch?v=_GARgwujfUM |
| 3,005 | 43 | Nobody Warns Women About THIS. My Story: 45 Menopause Symptoms #mentalhealth #LifeAfter45 | Sister's Keeper | https://www.youtube.com/watch?v=Ifd6_BzLTh8 |
| 2,753 | 84 | 11 Signs of Perimenopause In Women Over 40 | Jenn Pike, Functional Diagnostic Nutritionist | https://www.youtube.com/watch?v=5BtE73erUnk |
| 2,396 | 40 | 7 Perimenopause Symptoms No One Warns You About | Jennifer Roelands, MD Perimenopause, Longevity | https://www.youtube.com/watch?v=YdZWbSYBBMQ |
| 1,159 | 40 | Perimenopausal and feel like you're dying? You're not alone! The true impact of menopause. | Kari Anne Wright | https://www.youtube.com/watch?v=KQxiYU1y2AI |
| 1,144 | 59 | 11 Signs of Early & Late Perimenopause You Need To Know! | Dr. Carrie Jones | https://www.youtube.com/watch?v=4BkyYiCvei4 |
| 1,010 | 49 | 99% of Women Don’t Know What Stage of Perimenopause They’re In | Jennifer Roelands, MD Perimenopause, Longevity | https://www.youtube.com/watch?v=EJFFZxG2OEM |
| 948 | 46 | HRT & Perimenopause in Your 40s: When to Start, What to Take & What Matters / Dr. Idriss | Dr. Shereene Idriss | https://www.youtube.com/watch?v=ReH0Ep21HQU |
| 928 | 27 | How Perimenopause Impacts Anxiety, Depression, and Panic Attacks - Menopause | Therapy in a Nutshell | https://www.youtube.com/watch?v=TTIlai-6kD8 |
| 768 | 12 | Doctor explains signs of perimenopause | WOOD TV8 | https://www.youtube.com/watch?v=LxdC5Bv15cU |
| 715 | 31 | I wasn't dying- It was perimenopause (WATCH THIS) | Marlena Stell | https://www.youtube.com/watch?v=nC1CUs7Hc5A |
| 707 | 9 | #1 Women’s Hormone Doctor: Take Control of Your Body, Balance Hormones, & Feel Amazing | Mel Robbins | https://www.youtube.com/watch?v=9tKZ3w-Gku8 |
| 625 | 12 | 8 Lesser-Known PERIMENOPAUSE Signs You Need to Know – Doctor Explains | Barron MD | https://www.youtube.com/watch?v=IjH4ab3GOyE |
| 568 | 19 | What are the signs that perimenopause is ending? | We Talk Menopause | https://www.youtube.com/watch?v=DUHRe1EnApQ |

**YouTube videos whose title is about tiredness itself** (15 of 52): "Crashing fatigue in menopause. Perimenopause/menopause fatigue." (Kari Anne Wright) 285 comments · "Body & brain drain in menopause & crashing fatigue." (Kari Anne Wright) 210 comments · "How do you stop fatigue during perimenopause?" (We Talk Menopause) 127 comments · "Overwhelming fatigue in midlife. Perimenopause fatigue. Perimenopause symptoms." (Kari Anne Wright) 109 comments · "Types of fatigue in perimenopause and menopause & tips to boost your energy" (We Talk Menopause) 105 comments · "Menopause fatigue: It's not just sleep! Why you’re exhausted & how to fix it | Felice Gersh, MD" (Felice Gersh) 84 comments · "Top 5 Ways to Beat Menopause Fatigue | Dr. Felice Gersh" (Felice Gersh) 83 comments · "Brain Fog and Fatigue in Perimenopause and Menopause #menopause #perimenopause" (We Talk Menopause) 80 comments · "Menopause and Chronic Fatigue" (Amanda Thebe) 79 comments · "Perimenopause Brain Fog & Fatigue? What Doctors Aren’t Telling You" (Marie Forleo) 67 comments.

**Substack, The Vajenda (comments per post):** "Running on Empty: The Hidden Impact of Iron Deficiency in Perimenopausal Women" 54 (https://vajenda.substack.com/p/running-on-empty-the-hidden-impact) · "Hormone Therapy and Perimenopause: Do I need Progesterone if I'm Still Having a Period?" 46 (https://vajenda.substack.com/p/hormone-therapy-and-perimenopause) · "Is it Perimenopause or Is It Aging?" 36 (https://vajenda.substack.com/p/is-it-perimenopause-or-is-it-aging) · "Menopause, Iron, and Cognition" 33 (https://vajenda.substack.com/p/menopause-iron-and-cognition) · "New Research on Fatigue and Heavy Bleeding in Perimenopause" 33 (https://vajenda.substack.com/p/new-research-on-fatigue-and-heavy).

**Reddit:** reply and vote counts are NOT PROVEN (search snippets do not show them reliably). Thread titles that returned the most usable snippets: "I'm so so so so tired. All. The. Time. Has anyone find ..." (4 rows) · "Anyone pushed through fatigue successfully to retain ..." (3 rows) · "So tired : r/Perimenopause" (3 rows) · "Has perimenopause seriously affected your ability to ..." (3 rows) · "So tired all the time. Is this perimenopause or just life?" (2 rows) · "Fatigue, what is and isn't perimenopause : r/Menopause" (2 rows) · "What did y'all do to help the exhaustion? : r/Perimenopause" (2 rows) · "Exhaustion... how to deal? : r/Perimenopause" (2 rows).

## (q) Limits and NOT PROVEN

- **Stated/implied perimenopause + tiredness = 126 rows (target 250). NOT MET.** Searched: 4 Facebook searches (135 public posts opened), 20 YouTube searches (954 tiredness comments pooled, all 265 peri-mentioning ones read), 26 DCUM threads (581 posts), 6 Reddit snippet searches (about 250 results), Substack comments on 4 posts, 150 Goodreads reviews, 1 forum-snippet search, 1 Trustpilot-snippet search. Most women in these venues describe the tiredness without writing "I am in perimenopause": 262 rows are venue-only.
- **US share NOT PROVEN.** Only the 65 DC Urban Moms rows are US by site. Facebook groups, YouTube comments, Reddit and Substack are international; UK, Canada, Jamaica, South Africa, Kenya and India are stated in rows. No row was assumed American.
- **Gender NOT PROVEN for 259 rows** tagged `women_community` only or `unknown` (venue signal, no own-word signal). DCUM posters are anonymous.
- **The sample cannot give prevalence.** Every search used tiredness words, so "most perimenopausal women are exhausted" is NOT PROVEN by this file; it shows how those who are tired talk.
- **Outcome counts are self-reports, not efficacy.** People post when something failed or when it changed their life; the middle is missing. Reddit searches 4-5 were worded to find "what helped" and "nothing works".
- **Facebook:** a logged-out visitor sees the post and 2-3 comments only, so comment threads of 100-400 are sampled by their first few comments. Two groups supply 156 of 166 rows (HerSpace Perimenopause & Menopause Support Group; Perimenopause & Menopause Support for Women 40+). Sellers, coaches and affiliates post in them often (35 skipped texts).
- **YouTube:** comment dates are relative ("2 years ago"), so the date column is an estimate marked "~". Only the first 400-760 comments per large video loaded; loading stopped at a Google "unusual traffic" check, which was not bypassed. yt-dlp comment extraction was refused ("Sign in to confirm you're not a bot").
- **Reddit:** 117 rows are search-result snippets (SNIPPET): partial sentences, no date, no author, no vote or reply count. Direct pages blocked; no paid Reddit provider used; the earlier pass's Reddit rows were not used.
- **Not obtained (with what was tried):** TikTok and Instagram comments (login wall; not attempted past it) · Amazon reader reviews of perimenopause books (Amazon review pages not fetched; Goodreads used instead: 150 reviews of The New Menopause, Hormone Repair Manual, The Menopause Manifesto, The Menopause Brain, What Fresh Hell Is This? gave 1 usable first-person exhaustion row) · App Store reviews of Midi / Alloy / Winona / Evernow / Balance / Flo (Apple review feed returned HTTP 403 on the first clinic app; 112 reviews of three unrelated women's-health apps fetched earlier contained no tiredness description) · Trustpilot pages (AWS WAF block; 2 search snippets only) · Quora, Menopause Matters, Mumsnet, Mayo Clinic Connect, What to Expect, The Bump (403 / bot check on direct fetch; one snippet search gave 3 usable rows, 2 of them UK) · HealthUnlocked, Inspire, BabyCenter (pages render empty without scripts/login) · X (search returned 2 junk results; 3 older snippets reused) · news-article comment sections (none reachable without login).
- **Tags are sparse on purpose.** Desire (40 rows), need (1), emotion (210), belief about cause (119), trigger (108), authority (55) are tagged only where the quote says it. Absence of a tag is not absence of the feeling.
- **Substack rows are biased toward iron** (three of the four posts are about iron deficiency), which inflates `its_iron` and `anemia_low_ferritin`.
- **Trigger, misconception and arc groupings are INFERENCE** (keyword grouping of her concrete moments); the moments themselves are quoted.
- **Fake/templated content:** 65 texts skipped and listed by reason at the top; no verified-identity check is possible on any platform here, so undetected marketing voices may remain.
- **Spend:** Firecrawl 96 credits (search endpoint only, lane "instant"; the scrape endpoint and its proxy modes were never used) · WinningHunter 0 · no logins, no captcha attempts, no sign-ups, nothing posted or messaged.
