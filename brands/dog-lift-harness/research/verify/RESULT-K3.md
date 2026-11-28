# RESULT-K3: adversarial check of history, quotes, counts and cross-doc duplicates (§20 B)
Agent K3 · 2026-11-28 · Tools: Firecrawl scrape/search (🔁 for agent-reach), Arctic Shift API (Reddit), Judge.me public widget API (helpemup.com + waggle.com.au), Firecrawl Alexandria `amazon-com/products/reviews`, `youtube-com/videos/video_comments`, `scrapecreators/tiktok/video-comments`, Winning Hunter `get_ad_transcript` (cached), python over data/databank.csv. Docs were NOT edited. All fixes are in verify/fix_K3.json (8 replacements, all in doc3_body.md, each `old` matches exactly once).

Format: claim · doc+section · verdict · URL · note

## 1. History / heritage facts (doc3 §13B + §18B, doc1 §1)
1. US 833,119 "Animal-Sling", George B. Buckingham, Brookville, Indiana, filed 1906-05-10, granted 1906-10-09; quote "the weight of the animal will be supported at the upper leg-joints, the points Where nature intended…" · doc3 §13B/§18B A1 · CONFIRMED · https://patents.google.com/patent/US833119A/en · Exact words match. The text never names an animal, so the doc's ⚠ "never say dogs" is correct. The 1948 patent cites it (DC.relation US:833119).
2. Hook "Inventors knew 120 years ago: hold the legs, not the belly" · doc3 §18B A1 · CONFIRMED · same URL · 1906 to 2026 is 120 yrs, and "inventors" avoids saying "dogs".
3. US 2,546,726 "Mobile sling for crippled animals", Carl C. Creamer Jr., filed 1948-09-30, granted 1951-03-27; "cripple pets, such as dogs and cats"; "obesity attending old age" · doc3 §13B/§18B A2 · CONFIRMED · https://patents.google.com/patent/US2546726A/en · "adapted to enable cripple pets, such as dogs and cats, to ambulate…"
4. "grieves itself to death" quote with ellipsis, plus the hooks "a dog who loses his back legs 'grieves itself to death'" · doc3 §13B, Spine, §18B So What · CORRECTED · same URL · The ellipsis drops the condition. Full text: "…unable to walk and romp about. If so restrained against minimum exer[l]cise, activity and motivation, a dog soon becomes hopelessly incapacitated and grieves itself to death." So it is the dog *kept from moving* that grieves, not every dog that loses its back legs. Fixes F3–F5.
5. 1948 patent "13 years before the first dog cart" / "A4 · 1961 first dog cart" · doc3 Spine runner-up, §18B A4 · CORRECTED · https://patents.google.com/patent/US2546726A/en + https://www.avma.org/javma-news/2019-07-01/one-mans-wheelchairs-have-kept-thousands-disabled-pets-moving · The claim contradicts itself: the 1948 device is "a novel rollable suspensorytype sling", which is already wheeled, so Parkes' 1961 cart is only *popularly* the first. Fixes F7–F8.
6. US 2,976,840 "Suspensory sling for animals", John W. Hugus, filed 1958-09-26 (granted 1961-03-28), "elevate the hind legs" · doc3 §13B/§18B A2 · CONFIRMED · https://patents.google.com/patent/US2976840A/en
7. 1961 Dr Lincoln Parkes cart "from metal bars and four wheels"; "I still remember that first Dachshund. That dog tore out the clinic door like he was sprung"; vets "did not want to see their patients that couldn't walk euthanized" · doc3 §13B/§18B A4 · CONFIRMED · AVMA URL above · All exact.
8. Towel method, Vetstreet: "To create a temporary sling, roll up a soft towel a few times lengthwise and fit it underneath the dog's belly" · doc3 §13B/§18B A3 · CONFIRMED (SNIPPET can be upgraded to VERBATIM) · https://www.vetstreet.com/our-pet-experts/teach-your-dog-to-wear-a-lifting-harness · Article dated 2022-10-05, by Mikkel Becker. The "undated, don't call it pre-1960" caution stays correct.
9. US 8,336,506 background: "a sling connected to a handgrip, a rolled up towel placed under the animal, or a rope… cannot be worn by an animal through the duration of a day. They also cannot be used while the animal is in motion." Described as "a 2005 patent filing" · doc3 §13B/§18B A3 · CONFIRMED · https://patents.google.com/patent/US8336506B2/en · Priority date 2005-08-26 (provisional), utility filed 2006-08-25, granted 2012-12-25, Active, expires 2029-11-01, inventor Cary D. Zimmerman, assignee Blue Dog Designs LLC.
10. Help'Em Up founders Cary and Lindsey Zimmerman, created 2005 "out of necessity when their beloved dog, Blue, underwent surgery" · doc3 §13B · CONFIRMED · https://www.prnewswire.com/news-releases/help-em-up-launches-rebrand-to-reflect-the-strength-and-stability-it-is-known-for-302201918.html (2024-07-22) + https://pawprosper.com/blogs/press-releases/help-em-up-launches-rebrands (2024-11-21) · Exact words.
11. Founder ad "cut up a climbing harness" · doc3 §13B · CONFIRMED · Winning Hunter transcript, ad 1629016085505635 (https://www.facebook.com/ads/library/?id=1629016085505635) · "We cut up a climbing harness. Duct taped it to our dog Blue's dimensions." KDVR 2019 also has "Lindsey walked over and saw a climbing harness". Note: in this ad the dog was 12 with "muscle atrophy, hind end weakness" (no surgery), which supports the doc's "two versions" caution. The ad says "almost half a million dogs" where the site says "500,000+".
12. Two-version caution, About page: "As she aged, she lost energy and strength" · doc3 §13B · CONFIRMED · https://helpemup.com/pages/about · Also "We lost her a few years back to cancer."
13. KDVR "Vet techs have a short careers because they end up with back injuries" · doc3 §13B · CONFIRMED · https://kdvr.com/news/health/metro-area-business-creates-harness-to-help-dogs-recover-from-surgery/ (2019-11-21) · Exact, including the grammar slip.
14. "Sold since 2008" / "500,000+ pets helped since 2008" · doc3 §13B, doc1 §1 · CONFIRMED · https://helpemup.com/pages/about (meta: "500,000+ pets helped since 2008") + PRWeb 2019-12-03 "Started in 2008, Blue Dog Designs created the Help 'Em Up® Harness" · The PRWeb [S58] tag can be upgraded from SNIPPET to VERBATIM.
15. "the first wearable lift harnesses were cut from climbing gear" + "2005 — the wearable two-piece harness era" · doc3 §13B · CORRECTED · https://patents.google.com/patent/US8336506B2/en (prior art cited: US 5,845,606 "Pet animal mobility aid" 1997; US 2003/0221634 "Dog assist harness" 2002; US 6,729,268 "Rear support pet leash" 2003) · "First" appears only as the maker's own PR claim ("the first full-body lifting harness system for dogs that can be worn for extended periods", PRWeb 2019). Fixes F1–F2.
16. Paw Prosper acquired Help'Em Up in 2022 ("prototype 2005, launch 2008, acquired by Paw Prosper in 2022") · doc1 §1 · CONFIRMED · PR Newswire + Paw Prosper URLs above · "In 2022, Help 'Em Up was acquired by Paw Prosper"; it was "Paw Prosper's first acquisition".
17. Walkin' Pets has the same parent (Paw Prosper); Paw Prosper "also sells Walkin' Wheels" · doc1 §1, doc4 · CONFIRMED · https://pawprosper.com/blogs/press-releases/acquisition-of-walkin-pets · Walkin' Pets was "founded in 2000", in Amherst NH, and is "now part of the Paw Prosper family of brands".
18. "The Certified Canine Rehabilitation Program was introduced in 1999 in the United States" · doc3 §18B A5 · CONFIRMED (can be upgraded to VERBATIM) · https://cpell.utk.edu/programs-courses/canine-rehabilitation-certificate-program/
19. B1, UC Davis: goldens neutered before 6 months, "'alarming' four-to-five times" joint disorders · doc3 §18B · CONFIRMED · https://www.ucdavis.edu/news/neutering-health-effects-more-severe-golden-retrievers-labradors (2014-07-14) · Labs: "a doubling of that rate to 10 percent".
20. B1, Hart et al. 2014 (PLoS One): "In Labrador Retrievers, where about 5 percent… neutering at <6 mo. doubled the incidence of one or more joint disorders in both sexes" · doc3 §18B · CONFIRMED · https://pubmed.ncbi.nlm.nih.gov/25020045/ · Still sensitive; keep it out of ads as the doc says.
21. B2, Krontveit et al. AJVR 2012: "Puppies walking on stairs from birth to 3 months of age had an increased risk of developing HD"; "soft ground in moderately rough terrain" · doc3 §18B · CONFIRMED · https://pubmed.ncbi.nlm.nih.gov/22620698/ · Norwegian cohort of 4 large breeds.
22. B3, Purina: lean-fed Labs lived 1.8 yrs longer (median; mean 13 vs 11.2) · doc3 §18B · CONFIRMED · https://www.purinainstitute.com/science-of-nutrition/extending-healthy-life/life-span-study-in-dogs · 48 Labs, 14-year study.
23. B3, Penn Today: OA treatment needed "fully three years later" · doc3 §18B · CONFIRMED · https://penntoday.upenn.edu/news/study-finds-dogs-fed-reduced-calorie-diet-live-nearly-two-years-longer-dogs-unrestricted-diet (2002-09-13)
24. B3, Purina 2026: "At 8 years of age, 10% of lean-fed dogs had osteoarthritis affecting two or three joints… compared with 77% of control-fed dogs" · doc3 §18B · CONFIRMED · https://newscenter.purina.com/2026-10-12-25-Years-Later,-Landmark-Purina-Life-Span-Study-Still-Shapes-Healthy-Weight-Conversations-for-Dogs
25. B3 hook "the 3 extra years lean Labs got" · doc3 §18B So What · CORRECTED · sources #22–23 · The hook mixes up two numbers: the 3 years is the delay before OA treatment, while the extra life was 1.8 yrs. Fix F6.
26. B3, AU: "41% of dogs overweight/obese" (McGreevy, older data) · doc3 §18B · CONFIRMED · https://www.semanticscholar.org/paper/Prevalence-of-obesity-in-dogs-examined-by-practices-McGreevy-Thomson/555936686113d90abc43641f49d13480e006f397 · Vet Record 2005, 2,661 dogs. "Older data" is the correct label.
27. B4, Crufts 2016 "accused of perpetuating cruelty" (sloped-back GSD) · doc3 §18B · CONFIRMED · https://www.the-independent.com/news/uk/home-news/crufts-accused-of-cruelty-after-german-shepherd-with-sloped-back-wins-best-in-breed-a6930546.html (2016-03-14) · Telegraph 2017 not re-opened.
28. B5, VIN: large-breed lifespan up 4.27% to 11.70 yrs · doc3 §18B · CONFIRMED · https://news.vin.com/doc/?id=11631825 (2023-09-11)
29. S80 r/goldenretrievers 2024-12-29: "My dog lost the ability to get up and walk by himself and the vet asked us to seriously consider euthanasia" · doc3 §13B · CONFIRMED · https://www.reddit.com/r/goldenretrievers/comments/1hox135/ (Arctic Shift; created_utc 1735482344 = 2024-12-29)
30. HEU Judge.me count "1,178 reviews at 4.6★" · doc1 §1 · CONFIRMED · Judge.me widget API: number_of_reviews 1178, average 4.64
31. "Desexing/obesity-era" framing (1948 patent "already blamed obesity attending old age") · doc3 §18B · CONFIRMED · patent URL above

History subtotal: 31 checked · 27 CONFIRMED · 4 CORRECTED (#4, #5, #15, #25) · 0 UNVERIFIABLE.

## 2. Quote check: 40 quotes from doc2 + doc3, each opened at its source
Result: **39 / 40 confirmed word-for-word (97.5%) · 0 mismatches · 1 unverifiable.**
- Reddit 14/14 (Arctic Shift exact body text): 1j9syjm, mfz5p1w, mjyw8if, ltv28e5, l8dyv62 (the "Towrl" typo is in the original), 1fcqgw3, sndwti (title), mdwct63, m7op9d0, m7p2ojn, p0ubv4s, m7qtwl7, 176kqic, joq0jf8. Also checked: l8cg7lo "mattress" ✔ and 1hox135 ✔.
- Help'Em Up Judge.me 6/6 (live api.judge.me widget, 990 of 1,178 reviews pulled): 024efbd3, d1e0d7f9, a50b0860, e662ec1f, e8bb3cda, 98ee0426 all exact.
- Waggle AU Judge.me 3/3: 1f11ecd2, e01d27b6, ae86f13d exact. ⚠ 1f11ecd2 (doc3 §12, "The physio recommended this… saved my back!") is about a **7 kg Pug**. The words are correct, but it is not big-dog proof, so don't present it as a big-dog testimonial.
- Amazon 6/6. The /gp/customer-reviews/ permalinks redirect to sign-in (not bypassed). Re-fetched through Alexandria amazon-com/products/reviews (amazon.ca public sample) and the amazon.co.uk /dp page: R3O9JAJMNDJF45, RNTZJXCPUZ1FD, R3LNATVCUXI1XC, R4WX4IBEAYW1J, RE5FVREFKGGWQ, R1PYMK13CYTOFU all exact. Label notes (no wording error): R4WX4IBEAYW1J and RE5FVREFKGGWQ are "Reviewed in the United States" but use amazon.ca URLs (fine; doc says Amazon.com). RNTZJXCPUZ1FD and R3LNATVCUXI1XC were reviewed in Canada (doc says "Amazon.com review"). R1PYMK13CYTOFU was "Reviewed in Canada on 17 November 2026" and shows on amazon.co.uk (doc says "Amazon UK review"). The R3O9JAJMNDJF45 dog is a 60 lb Border Collie.
- YouTube 3/4 (Alexandria youtube-com video_comments): UgyOMeys ✔, UghsxDtk ✔ ("tried cheaper harnesses but total waste of money" is from a longer comment that names the Help 'Em Up harness), UgzTU_Hh ✔. **UNVERIFIABLE:** Ugx8iIL5 ("insurance… $90 a month to $279 per month", ezYqUJTbAL0). The video has 397 comments; this one was not in the top-20 page, and I did not page through all of them.
- TikTok 3/3 (scrapecreators video-comments): "absolute best purchase ever…", "pinches the groin and armpits", "cooper had his surgery 3 weeks ago…" all exact.
- Forums 3/3: labradorforums "Scaredy Lab" (2 quotes) ✔; dogforum "muscle atrophy and arthritis that comes with old age" ✔.
- Chewy 1/1: "I can help her up & down & if she is ready to fall I can hold her up with this." (Carolyn, 5★, 2023-10-30) ✔.

## 3. Counts re-tallied from data/databank.csv (python, 1,099 rows; a row is counted once per tag)
All CONFIRMED:
- senior_dog_owner 346 · dm_ivdd_paralysis 179 · post_surgery_owner 161 (also general_buyer 216, arthritis_dysplasia 82, owner_back_injury 52, vestibular_or_stroke 35, amputee_tripod 15, vet_or_rehab_pro 13)
- cant_do_stairs 146 · cant_get_in_car 114 · back_legs_giving_out 95
- hard_to_put_on 77 · sizing_wrong 76 · too_expensive 58 · scam_doubt 12
- burned 163 (14.8%); failed solutions inside burned rows: help_em_up 83 · cheap_rear_sling 37 · towel_sling 16 · ramp 12 · front_only_harness 9 · meds_supplements 5 ✔ (doc1)
- Whole-bank failed solutions: help_em_up 116 · cheap_rear_sling 74 · towel_sling 68 · cart_wheelchair 20 ✔
- Authority tags: vet 83 · surgeon 15 · rehab_vet 12 · family 10 · physio_hydro 9 ✔
- doc3 §9 desire cores (union of rows): CONNECTION 90 (37/36/19/17) · SECURITY 78 (44/43) · CONTROL 44 (27/18) · DIGNITY 29 (16/15) · TIME 8 ✔
- Solidity VERBATIM 1049 / SNIPPET 50 ✔

## 4. Cross-doc duplicate quotes (exact shared span ≥60 chars, after normalising quote marks and whitespace; doc4 included because it exists and ends with its Sources list). The orchestrator dedupes.
- doc1 + doc2 + doc3: "This is when I took the mattress from upstairs and took it down to my living room and it became our new bedroom with one dog."
- doc1 + doc2 + doc4: "The lift harness that lets you keep doing life with your big old dog(.)" (our own line, not customer VOC)
- doc1 + doc3 + doc4: "When your beloved dog struggles with mobility, every stair, car ride, and walk becomes a challenge, for both of you." (ad text)
- doc1 + doc3 + doc4: "(Lift harness.) Gets your dog up the steps. Does nothing for what's happening inside the hip." (ad text)
- doc1 + doc3 + doc4: "I'm ashamed of what my dog Rosie had to endure, because I was trying the wrong things." (ad text)
- doc1 + doc2: "As their health deteriorated, I would have to carry them more and more often… This has resulted in multiple back injuries…" (two variants)
- doc1 + doc2: "My daughter's German Shepard collapsed in our kitchen one day and was unable to get up on her own."
- doc1 + doc2: "How do I help a large senior golden retriever get in the backseat of the car?"
- doc1 + doc3: "31 (62%) did not need to use sling support at home at any time and 10 (20%) used sling support for < 1 wk."
- doc1 + doc3: "…I was doing all of it with just my hands under her belly and my back was feeling it."
- doc1 + doc3: "A dog carries about 40% of its weight on the back legs. When the hips hurt, a dog shifts even more of it onto the front."
- doc1 + doc3: "If your Lab takes two tries to get up, stops at the bottom of the stairs or waits at the car for you to lift him, we want…"
- doc1 + doc3: "(Several had) developed back pain from carrying or supporting big dogs up and down stairs or helping them in and out of the…"
- doc1 + doc3: "The day my back gave out, my dog Murphy and I ended up stuck on the kitchen floor together."
- doc1 + doc4: "For Every Dog, Young or Old, Big or Small, Who Could Use A Helping Paw"
- doc1 + doc4: "unable to offer returns or exchanges on orders outside of the U.S. and Canada (at this time)"
- doc1 + doc4: "Engineered for comfort and support, our harness helps dogs regain their mobility."
- doc1 + doc4: "Pawwie has helped over 100,000 dog owners restore their dogs mobility."
- doc1 + doc4: "Keep doing life with your big old dog. Lift him without bending."
- doc2 + doc3: "Great fit. My dog (16 1/2 years old) took to it easily. Able to lift her in and out of the car, and help her up when her back legs give way. Very happy with this purchase."
- doc2 + doc3: "I've been sleeping on the couch next to him but with my own back problems, I can't do it for long."
- doc2 + doc3: "When my old dog had trouble going upstairs, I bought a nice futon so I could sleep with him downstairs."
- doc2 + doc3: "I actually found a hip sling on amazon for about $20 last night, but it wouldn't have been here until Wednesday so not very helpful…"
- doc2 + doc3: "With this harness could you physically pick up a 70 Pound dog and carry them up and down the steps? I don't mind spending…"
- doc2 + doc3: "(I have 16 steps to carry her up and) being 67 yrs old you want to make sure neither the dog or you get injured"
- doc2 + doc3: "We had a full flight of stairs to climb to get him in the house. There was 3 of us carrying his dead weight up."
- doc2 + doc3: "We have a harness on him now but it's nothing I would use to pick him up with."
- doc2 + doc3: "I did move her big orthopedic bed downstairs… can't use the door to the garage or access coats for now but it's temporary!"
- doc2 + doc3: "We have the tiger toe socks on her back legs but we have all floor tiles and seems not enough."
- doc2 + doc4: "material is to flexible. if not perfectly centered and lifted centered your dog will slide out forward or backwards"
- doc2 + doc4: "Don't lock in the prices yet… don't do the economics part yet" (Nikita's brief, not VOC)
- doc3 + doc4: "I hadn't slept past 3 AM in six months, and I was secretly starting to resent my own dog." (ad text)
- doc3 + doc4: "Dog Hind Leg Support Harness – Gentle Lifting Help for Senior Dogs" (ad headline)
- Also seen (shared citation lines, quote <60 chars, under the threshold): doc3+doc4 share bank rows v2-149, v2-208, v1-053, v2-233, v1-065, v2-123, v2-200, v1-045; doc2+doc4 share v2-105; doc2+doc3 share v1-453, v3-167, v2-321, v2-325, v2-328, v2-330, v1-076, v1-087, v1-246.

## Totals
- Checked: 31 history/stat claims + 40 quotes + 22 counts = **93**
- CONFIRMED: 27 + 39 + 22 = **88**
- CORRECTED: **4 claims → 8 replacements in fix_K3.json** (all doc3): (a) "first wearable lift harnesses" / "harness era" overclaim; (b) the 1948 "grieves itself to death" ellipsis plus 2 hooks that overstate it; (c) "1961 first dog cart" / "13 years before the first dog cart" contradicts the 1948 rollable sling; (d) "the 3 extra years lean Labs got" mixes up the OA delay with lifespan.
- UNVERIFIABLE: **1** (YouTube comment Ugx8iIL5, not reached in the 397-comment thread).
- Label upgrades possible (not errors): Vetstreet [S59], CPELL [S72] and PRWeb [S58] can go from SNIPPET to VERBATIM.
