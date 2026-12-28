# B-notes: product reviews (lane B; sections 2C, 10, 10B, 11, 17)
All pages read 2026-12-28. B-xxxx = row in B-reviews.csv (each row holds its URL). DATA = counted by script. INFERENCE is marked.

## 1. Short answers
1. **Hunters are almost absent from ordinary knee-sleeve reviews.** 1 of 8,664 pooled reviews names hunting as something the reviewer does. In the one store that sells to hunters (Kenetrek), 10 of 48 do, all 5 star.
2. **The biggest outdoor group is hikers**: 232 of 8,664, 4.85 average. But gym (402) and tennis/pickleball (293, 4.87) are bigger.
3. **Being an "injured" or "arthritic" knee is stated far more often than any sport**: injury 776, arthritis 552, knee replacement 362.
4. **Dial sleeves fail in their own way**: 36 of 176 Amazon dial reviews (20%) complain about the dial itself. Most common: it will not release (13).
5. **The dial does not stop sliding.** 20 of 176 (11%) still say it slides or rolls.
6. **What dial buyers praise that others do not is changing the tension while wearing it**, mainly loosening it to sit.
7. **No dial reviewer mentions going downhill, hunting, or wearing it in brush.** Those uses are NOT PROVEN for a dial sleeve.

## 2. What was collected
B-reviews.csv: **1,046 rows**, no duplicates. 128 at 1 star, 174 at 2 star (302 low). 222 dial-sleeve rows + 7 strap rows (some dial-type). 1,010 VERBATIM, 36 SNIPPET. 251 rows have no star because the page did not show one; stars were never guessed.

| Source | Read for counting | In the bank | Note |
|---|---|---|---|
| Incrediwear knee sleeve, all store reviews | 5,554 (avg 4.76) | 324 | [page](https://incrediwear.com/products/incrediwear-knee-sleeve). 2,605 got loyalty points |
| Copper Fit, 7 knee products, all store reviews | 1,246 (avg 4.32) | 156 | copperfitusa.com |
| Old Bones Therapy | 549 not imported (avg 4.89), of 1,609 on the page | 28 | first 900 pulled |
| Kenetrek GenuTrain, all | 48 (avg 4.88) | 43 | [page](https://kenetrek.com/products/genutrain-knee-support-1). Many got loyalty points |
| Amazon, 50 listings | 1,496 | 433 | see below |
| Trustpilot, Walmart, REI | search excerpts only | 26 / 5 / 5 | sites refused a direct visit |
| AliExpress dial sleeve (our supplier type) | 36 listed | 9 | most say only "good" |
| PeakFlex, Tredvik, Reecov stores | genuine-looking only | 11 / 4 / 2 | see section 3 |

**Amazon method.** Amazon.com shows signed-out visitors only short excerpts, with no star or date (1,092). The same products on amazon.ca show about 8-13 full reviews each, with star, date and country (404). Of those 404, 224 are from Canada and 64 from the US, so this is **not a clean US sample**. Excerpts are chosen by Amazon.

**How the shares were made.** The bank is loaded with bad and dial reviews on purpose, so shares come from the full sets, not the bank. Pooled set = Incrediwear + Copper Fit + Old Bones + Amazon non-dial = 8,664. Kenetrek and dial are kept apart. Groups were found by word patterns, then spot-checked. Treat small counts as about right, not exact. A person can be in several groups. Every Amazon dial review (176) was read and coded by hand.

**Limits.** Brand-store reviews run high and brands control them. Incrediwear is 64% of the pool. People who mention a sport are not all buyers who do it. One review with personal contact details was left out. 4 rows have 1-2 stars but happy words; they are marked `star_text_mismatch`.

## 3. Reviews that look templated (not banked)
- **Tredvik store**: 487 reviews, average 4.80, none at 1-2 star. 482 are marked as imported from elsewhere and 482 are stamped exactly on the hour. Reviews are dated from January 2026; the store was created in September 2026. Openings repeat ("I use it when" 27 times). Only 4 are verified. [Page](https://tredvik.com/products/tredvik-knee-sleeve-instant-relief-all-day-stability-adjustable-support). Its Trustpilot score was about 3.5-3.6.
- **PeakFlex store**: 167, average 4.93, none at 1-2 star, 154 imported with the same on-the-hour pattern. 6 verified. The genuine ones include "Slips down to my calf" (B-0182, 3 star).
- **Kinlevo store**: 90, all imported. A 5-star one carries a copied complaint about softness.
- **AliExpress main listing** says its reviews are "from various sellers for similar items", so they do not prove our unit.
- **19 of 81 full Amazon dial reviews came from Amazon Vine (free product)**. Vine average 4.47, everyone else 3.77 (62 reviews). Most long dial praise is Vine, so weigh it lightly.

## 4. Who mentions an activity (pooled 8,664)
1,525 reviews (17.6%) name a sport, hobby or job. Percent below is of those 1,525.

| Activity | Reviews | Share | Avg star (n with star) |
|---|---|---|---|
| Gym / workouts | 402 | 26.4% | 4.81 (370) |
| Tennis, pickleball, other racket | 293 | 19.2% | 4.87 (282) |
| **Hiking / backpacking** | **232** | **15.2%** | **4.85 (217)** |
| Team and contact sports, bowling | 173 | 11.3% | 4.87 (151) |
| Running | 162 | 10.6% | 4.83 (155) |
| Cycling | 144 | 9.4% | 4.80 (140) |
| Skiing / snowboarding | 111 | 7.3% | 4.87 (104) |
| Golf | 89 | 5.8% | 4.90 (81) |
| On feet at work | 73 | 4.8% | 4.82 (68) |
| Dance, yoga, pilates | 63 | 4.1% | 4.64 (61) |
| Trades | 35 | 2.3% | 4.94 (31) |
| Gardening | 30 | 2.0% | 4.87 (30) |
| **Farm, land, yard work** | **21** | **1.4%** | 4.76 (17) |
| Horses | 17 | 1.1% | 4.94 (16) |
| Truck / warehouse | 11 | 0.7% | 4.64 (11) |
| **Fishing** | **4** | **0.3%** | 5.00 (3) |
| **Hunting** | **1** | **0.1%** | 5.00 (1) |

Not counted as an activity: walking, 780 reviews (4.73).

Conditions and situations, same pool: injury 776 (4.84); arthritis 552 (4.81); knee replacement had, due or avoided 362 (4.83); bought for or worn by family 228 (4.81); bigger legs or body 77 (**4.40, the lowest**).

- **Shows up most:** gym by activity; injured knee overall. **Rates highest with 80+ rated reviews:** golf 4.90, then racket, team sports and skiing 4.87, hiking 4.85. These gaps are too small to choose a buyer on.
- **Kenetrek only (48):** 10 hunting, 7 hiking, all 5 star. 6 of the 10 hunters got loyalty points. This is a hunting-boot store, so it shows hunters *will* buy a knee support near $100, not how many exist.
- **Dial sleeves only (196 Amazon + genuine store reviews):** 19 mention walking and 13 name an activity or job. Gym 7, trades 2, hiking 1 (Vine), yard 1 (Vine), hunting 0, fishing 0.
- **Gender, own words only:** 27 women and 17 men out of 8,938. Too few to say who buys.
- **Age, own words only:** 148 people. 101 of 148 are 60 or older (36 in their 60s, 47 in their 70s, 16 in their 80s, 2 in their 90s). Older people may be likelier to state age.
- **Incrediwear's form:** of 4,051 who picked a band, 3,700 (91%) chose "41 or over"; hikers 138 of 147.

**Switch rule.** Nothing here beats "active older adult with a hurt or arthritic knee" for size. **Pickleball/tennis appears more often than hiking and far more than hunting**, at the same rating. Whether it is untargeted is not answered here. INFERENCE: hunters may be a good *angle*, but these reviews do not show them as a large *review-writing* group.

## 5. Downhill, under clothes, heat
**Downhill on foot: yes, 14 reviewers, 0 of them on a dial sleeve.** Nearly all 4-5 star.
- "My orthopedic doc recommended these for knee pain when hiking downhill. So far they are definitely working." B-0507, 4 star
- "Even with trekking poles I had to be careful going downhill especially." B-0780, 5 star
- "The sleeve has brought the fun back into my downhills!" B-0613, 5 star
- A 42-mile Grand Canyon crossing, praising relief "ON ALL THE DOWN HILL STEPS". B-0654, 5 star

Against, on a dial sleeve: "Great for Walking, Bad for Climbing"; it "wants to pull the knee cushion against my knee cap" on stairs. B-0063, 3 star, Vine

**Under pants: yes, about 70 reviewers.** About 60 say it works or that they do it; about 10 complain (slides under jeans, visible line, too bulky).
- Dial sleeves have only 4 mentions. Fine: B-0160, B-0051 (Vine). Not good under fitted pants: B-0064 and an Italian reviewer, B-0041 (both Vine), because the dial sticks out.

**Under boots or waders: none found.** NOT PROVEN.

**Heat: yes, about 33 clear mentions.** About 20 say fine in heat, about 13 say too warm.
- "Fabric is only good for winter hiking. Not suitable for summer hikes or workouts" B-0510, 4 star
- "It wasn't hot, or uncomfortable" is typical of the other side (95 degree day, B-0594).
- Dial sleeves: one says it "Can feel warm in hot conditions" (B-0065, Vine); one Japanese reviewer says it traps sweat and itches (1 star).

## 6. How dial sleeves fail (176 Amazon reviews, hand-coded)
| Complaint | Count | Example |
|---|---|---|
| Wrong size | 14 | "I order a XL and it was too tight" |
| **Will not loosen, or cannot work out how** | **13** | "able to tighten it up but no way to release it" B-0117 |
| Top rolls or bunches | 13 | "The top keeps rolling down, and it bunches up behind the knee" 1 star |
| Weak support | 12 | "It's like wearing a sock" |
| Dial turns but adds little hold | 11 | "The laces apply to little pressure" 2 star |
| **Dial or cord breaks, or feels about to** | **9** | "The dial came off after only 4 hours of wear" B-0045, 1 star |
| Slides down | 9 | "They slide down. Company took good idea and made it too cheap." |
| Did not help | 8 | "Did nothing for my osteoarthritis pain" 1 star |
| **Dial digs, or is in the way** | **6** | "developed a blister right behind where the tightening dial is" B-0029, 2 star |
| Tightening twists or wrinkles the sleeve | 4 | "it makes the whole side of the brace twist" |
| Easy to over-tighten | 3 | B-0050, B-0063, B-0064 |

- **Any dial-mechanism complaint: 36 of 176 (20%).** Sliding or rolling: 20 (11%). Any complaint at all: 80 (45%).
- Among the 25 rated 1-3 star, 12 blame the dial and 7 blame fit.
- **Snagging: the closest evidence is one Vine reviewer.** "the knob sticks out on the side and is hard as a rock. You can't use this for anything on the ground or with contact, like judo or BJJ, because it'll dig in and catch on things." B-0059, 4 star. Snagging on brush: NOT PROVEN, but a clear risk to test.
- **Some "won't loosen" cases may be teaching, not breakage.** Two reviewers explain that you pull the knob outward to release (B-0050, B-0073). Four reviewers outside Amazon hit the same problem (PeakFlex store: B-0180, B-0181, B-0183; Tredvik on Trustpilot: B-0216). INFERENCE: show the release on the box, page and first ad.
- **The same faults show at sellers running ads.** Tredvik on Trustpilot: "The right one slips when tightening, and will come loose and slip down."; "bruising would occur around my knee" (B-0215).
- **Listing scores (Amazon.com)**: [Kuangmi knob brace](https://www.amazon.com/dp/B0F482PFSG) 4.0 from 1,715 ratings, with 19% at 1-2 star; other dial listings mostly 3.1-3.7, one at [4.7 from 74](https://www.amazon.com/dp/B0H36GXK4P). Ordinary: Modvel 4.4 (83,692), Cambivo 4.4 (46,845), Incrediwear 4.4 (16,182), GenuTrain 4.4 (3,724).

## 7. What dial buyers praise that ordinary buyers do not
Share of 4-5 star full Amazon reviews using each theme. The last two dial columns matter most: without Vine the sample is only 34.

| Theme | Dial (50) | Dial, no Vine (34) | Ordinary sleeves (160) |
|---|---|---|---|
| **Adjusting / dial** | 50% | **35%** | **10%** |
| Support, stability | 54% | 35% | 34% |
| Comfort | 34% | 15% | 21% |
| Less pain | 14% | 9% | **24%** |
| Stays in place | 10% | 6% | 12% |

- Amazon.com excerpts agree: adjusting appears in 37% of 95 dial excerpts and 4% of 677 ordinary ones.
- **The specific win is changing tension without taking it off.** "when you sit down for a period of time, it feels too tight you can loosen it, which is nice." B-0055, 4 star, verified. "I can crank it down when I'm on my feet and loosen it off when I sit" B-0059, Vine.
- Second: no Velcro to catch or wear out (B-0060 Vine, B-0139).
- Third: hard work. "Holds up to a full day of manual labor with out pinching the ham strings" B-0108. A contractor on ladders: "the first knee brace that has ever stayed on all day" B-0173, Tredvik store, verified.
- **Dial buyers do not praise pain relief or staying up more than ordinary buyers do.** Leading with either is not backed by this data.

## 8. Section 10 inputs
**Pains named (8,938 reviews, counts):** knee pain with no situation 704; swelling 537; arthritis pain 374; night or sleep 317; walking 144; long standing 131; bone on bone 92; stiff after sitting 85; stairs 83; giving way 71; kneeling 24; downhill 16; uphill 6. Night is partly people who sleep in Incrediwear, not only pain.

**Desires:** comfort 1,906; less pain 1,415; stability or confidence 757; keep doing the activity 424; easy on and off 157; avoid surgery 119; avoid pills 46.
- **Near goal:** a normal walk, shift or round without paying for it later.
- **Far goal:** put off a knee replacement. "I'm pushing off the knee replacement as long as I can." B-0241, 5 star. "keeping me going till I can get this dang thing fixed after the season" B-0250, grouse hunter.

**Past wins:** "I hunted for five days and I did not have any pain while hunting." B-0242, had a second knee replacement. "gave me confidence to hunt with vigor for seventeen days" B-0254. Both got loyalty points.
**Past failures:** sleeves that slid, rolled or lost stretch; Velcro that stopped sticking; hot neoprene.

**Four forces**
- Push: pain that threatens a trip or season; sleeves that slid.
- Pull: tension set to the leg and changed on the go.
- Habit: "I would just buy a regular knee brace" B-0029.
- Worry: size, dial breaking, not getting money back.

**Hunter details worth keeping:** 84-year-old bear hunter, still tight on him (B-0251). Archery hunter with a new knee: used it daily for three weeks, only "a small amount of pain when I stepped on very uneven ground or loose rocks" (B-0271, no incentive flag).

## 9. Section 10B: what they already use (ranked by mentions in 8,938 reviews)
A mention is not always a failure.

| Solution | Mentions | Like | Dislike / horror story | Believe it works? |
|---|---|---|---|---|
| Surgery (had one) | 295 | Last resort | Still need support after | Mixed; many use the sleeve after |
| Other sleeves / braces | 292 | Cheap, easy | Slide, roll, wear out. "The absolute worst brace ever made. It rolls down as soon as you move. I had to use sports tape to keep it up." 1 star | Partly; they keep buying |
| Physical therapy | 160 | Trusted | "PT at the VA has helped a little but the brace has done the most good" B-0259 | A little |
| Copper sleeves | 139 | Soft, warm | "welts and sore spots will develop. Never stays in place" B-0731 | Split |
| Hinged / bulky / Velcro | 60 | Strongest hold | "heavy, bulky and has 6 velcro straps which are a pain in the neck" B-0303; a hinge "broke rendering the brace useless" B-0932 | Yes, but not all day |
| Injections | 42 | Quick | Described as short lived | Short term |
| Neoprene | 29 | Warm | "sweat would just rollldown my leg" B-0768 | Somewhat |
| Painkillers | 25 | Easy | Want to avoid | Yes, unwanted |
| Elastic bandage | 20 | Cheap | Less comfortable | Somewhat |
| Patella strap | 3 | REI: good "especially hiking downhill" | Too few | NOT PROVEN |

The "believe" column is my reading of the quotes (INFERENCE), not a count.

**Low-star reasons by product (1-3 star, all store reviews, machine-tagged)**
- Incrediwear (320): slides down 29%, did not help 19%, wrong size 17%, uncomfortable 10%.
- Copper Fit (243): wrong size 19%, slides down 18%, did not help 8%, falls apart 7%.
- GenuTrain at Kenetrek: only one low review, about sizing (B-0235).
- DonJoy / Bauerfeind on Amazon (120 excerpts): falls apart 9, price 8, slides 6.
- Hinged (320 excerpts): wrong size 34, falls apart 22, uncomfortable 15, slides 12.

**The most-named fault in ordinary sleeves is sliding and size.** That is the gap a dial promises to fill, and today's dial sleeves do not clearly fill it.

## 10. Section 11: objections checklist
Counts = rows at 1-2 star in the bank (302).
- **Ease / fit:** slides 61, wrong size 55, rolls 19, size chart 14, too tight 10. **The largest group.**
- **Will it work:** did not help 49, weak support 24.
- **Comfort:** uncomfortable 23, itch or rash 13.
- **Returns:** 23. Tredvik and PeakFlex buyers report partial-refund offers in place of the promised guarantee. "I had to pay to ship it back to someplace like Romania, or accept a 40% refund up front" B-0202, 1 star.
- **Lasts:** falls apart 17. **Price:** 16.
- **Someone like me:** bigger legs rate lowest (4.40). "Sizes fat people have problems too", 2 star, dial.
- **Trust:** "gimmick" is the word used against the dial.
- **Upkeep:** can the dial get wet? "How do we wash this?" (B-0063). A PeakFlex customer asks the same.
- **Time to results:** no usable count. Reports range from the first day to months.
- **Looks:** a few mind a visible line under pants.
- **Old or weak hands:** "Good quality but not for older people with arthritis"; hard to turn for an 80-year-old (review title and text, 4 star, dial).

## 11. Section 17: features and what they are worth
| Feature | Benefit in buyers' words | Strength |
|---|---|---|
| Dial tension | Tight to walk, loose to sit, no taking it off | **Strong** as a reason to like it |
| Pull-out release | Off fast | **Weak until shown**: 13 could not loosen theirs |
| No Velcro | Nothing to catch or wear out | Fair, few mentions |
| Side stabilisers | Feels steadier | Fair, mostly Vine |
| Gel ring | Kneecap comfort, kneeling | Fair; one says it pushes on the kneecap on stairs |
| Silicone grip | Stays up | **Weak**: 11% still slide or roll |
| Thin knit | Under pants | Weak for dial: 4 mentions, 2 against fitted pants |
| "Pain relief" | Less pain | **Weak** for dial; medical claim, see lane D |
| "Good downhill" | Safe descents | **NOT PROVEN** for dial |
| "Brush-proof", "hunt-proof" | | **NOT PROVEN**, some evidence against |

**Test on the sample before ads (INFERENCE from the failures):** 200 tighten-release cycles; 5 miles with descent; crawl and brush contact; sitting two hours; wash with the dial; thighs at both ends of each size; release with cold or gloved hands.

## 12. Refused, not done, NOT PROVEN
- **Refused, so not opened:** Trustpilot, Walmart, REI, Cabela's, Bass Pro, Dick's, MidwayUSA and DonJoy's store, AliExpress item page (its public review feed did answer). Amazon's full review lists need sign-in.
- **Scheels:** loaded but showed no reviews. **McDavid and Shock Doctor stores:** not pulled.
- **NOT PROVEN:** how many buyers of dial sleeves are men; how many hunt; that a dial sleeve stays up better; use under boots or waders; use in brush; that our supplier's unit differs from the ones that fail.
- **Tools:** Amazon product pages, used. Firecrawl, about 100 credits. agent-reach command line, not run; replaced by Firecrawl and direct page reads. product-pulse, not run in this lane. Browser tool, not used. WinningHunter, 0 credits.
