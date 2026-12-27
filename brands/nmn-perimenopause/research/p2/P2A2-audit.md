# P2A2 — "Audit first": the highest-traffic competitor page for this buyer and problem

**Buyer and problem:** US women in perimenopause who are exhausted. No product of ours.
**Read 27 Dec 2026.** V = VERBATIM from the captured page · D = tool estimate · I = INFERENCE · NOT PROVEN.

## 1. Which page, and how it was chosen

**Tool:** SimilarWeb public website pages, read through Firecrawl (`similarweb.com/website/<domain>/`), month shown = November 2026 (includes Black Friday). Cross-checked for one store with WinningHunter `get_store_details`. Both are estimates.

**What the tools can and cannot say:** they give visits per **domain**. Neither gave visits per **page**. Page-level traffic for every page below is NOT PROVEN.

| Rank | Domain | Visits Nov 2026 (D) | Built for this buyer? |
|---|---|---|---|
| 1 | forhers.com | 3.7M | No — general women's telehealth (hair, weight, mental health); menopause is one line |
| 2 | blackgirlvitamins.co | 3.6M | No — general vitamin store; one perimenopause product |
| 3 | **joinmidi.com** | **3.1M** | **Yes — perimenopause/menopause clinic. #3 in Health > Womens Health (US)** |
| 4 | opositiv.com | 2.1M | Partly — women's hormone store; MENO is one product |
| 5 | glovbeauty.com | 1.4M | No — beauty devices and NAD |
| 6 | **primalqueen.com** | **849.8K** | **Partly — has a page written for perimenopause that names fatigue** |
| 7 | ritual.com | 771.3K | Partly — one perimenopause product |
| 8 | myalloy.com | 533.8K | Yes — menopause clinic |

**Choice:**
- **Audit A — Midi home page** (https://www.joinmidi.com/). Highest-traffic site built for this buyer (D). Top search keywords in the tool are brand terms ("midi health", "midi", "midihealth"), so the home page is the likely main entry (I). Lane A1's log has 15 ad rows landing on joinmidi.com; some Midi ads land on https://www.joinmidi.com/lp/menopause-care instead (read by curl, noted under Audit A).
- **Audit B — Primal Queen perimenopause lander** (https://primalqueen.com/pages/beef-organs-for-perimenopause). Highest-traffic store (D) that runs a page written for perimenopause and naming tiredness; lane A1's log has 14 ad rows landing on it (`P2A-ad-log.csv`, 650 rows). The same store's general lander https://primalqueen.com/pages/tiktok has more ad rows (23) and its headline is V "For Low Energy, Hormonal Chaos, and Feeling Like a Stranger in Your Own Body"; it names perimenopause once, so the perimenopause page was audited and this one is noted.
- **Not audited, flagged:** the most-advertised landing URL in lane A1's log is https://myhaima.com/products/haima-bracelet (35 rows). Its store is far smaller by the traffic tool (D, WinningHunter: 102,848 monthly visits vs Midi 3.1M and Primal Queen 849.8K), so it is not the highest-traffic page. It opens its problem block with V "Fatigue. Brain fog. Mood swings. Constant cravings. Your labs say "normal", but you don't feel normal." See P2A2-offers.md block 33.
- **Audit C (short) — Ferritin Fish advertorial** (https://www.ferritinfish.com/pages/perifati5rsns). The only page found whose headline is the exact problem. Its traffic is NOT PROVEN (SimilarWeb returned an empty page twice), so it cannot be called highest-traffic; it is included because it is the closest message match.

---

## 2. Audit A — Midi home page

URL: https://www.joinmidi.com/ · title V "Meet Midi: Insurance-Covered Care from Women's Health Specialists | Midi Health"
Word counts on the page text: perimenopause 1 · menopause 10 · energy 1 · tired/fatigue/exhaust 0 · brain fog 2 · sleep 6 · hot flash 4.

| # | Section | What it says (V) | Does well | Weak for an exhausted perimenopausal woman |
|---|---|---|---|---|
| 1 | Nav | "Needs & symptoms · How Midi works · Shop products · Insurance & pricing · About Midi · My Midi · Book a visit" | Price and insurance are one click from the top | — |
| 2 | Hero | "THE CARE YOU DESERVE" then rotating first-person lines: "My brain won't shut up and my jeans won't zip up." · "I'm bloated, cranky, and can't tell if I need a nap or a snack." · "I'm awake and sweaty at 3 a.m. but not in a good way." · "Why am I so sweaty and upset at the dishwasher?" | Opens in her voice, not the clinic's. Each line pairs with a visible plan ("YOUR CARE PLAN MAY INCLUDE: … Thyroid & B12 labs", "HRT patch", "Progesterone") so she sees what she would get | None of the six lines is about being exhausted. The nearest is "can't tell if I need a nap or a snack". Tiredness is not the hook |
| 3 | Positioning | "Midi is the nation’s leading virtual healthcare clinic for women. Our clinicians build a Care Plan with Treatments Products Guidance designed around you and your hormones." | Says what it is in one sentence | "Women" not "perimenopause"; the word perimenopause appears once on the whole page |
| 4 | Authority | "Nationally recognized leaders in women’s health" · named clinicians with titles · "I’ve been there. I know how this feels—and as a doctor, I know what can help." | Real names, credentials, six clinician quotes | — |
| 5 | Scope | "a Care Plan that includes options for over 30 menopause-related symptoms, including hormone solutions, non-hormonal alternatives, and lifestyle interventions." | Covers hormone and non-hormone routes | "Over 30 symptoms" means no single one is owned |
| 6 | Insurance | "Expert care, in-network with most major insurance providers" · "Coverage depends on your specific plan — deductibles, coinsurance, and copays vary and may still apply… Self-pay options are also available." · CTA "Check your coverage" | Removes the price fear before she asks. This is the page's main lever; it repeats 3 times | No dollar figure on the home page. Self-pay $250 / $150 is only on https://www.joinmidi.com/pricing-insurance |
| 7 | Proof number | "95% of patients report peri/menopause symptom improvement after at least 2 months of Midi care.¹" · "81% report less severe hot flashes & night sweats after 2+ months of Midi care.2" | Large sample and the method is footnoted: "Retrospective analysis of electronic health records for 58,709 patients who completed at least 3 Midi visits over a minimum of 60 days of care, January 1–December 31, 2025. Symptom severity was self-reported…" | Self-reported, no comparison group, and only patients who stayed for 3 visits. No figure for tiredness or energy on this page |
| 8 | Reframe | "It’s not you. It’s your hormones." · "Hormone changes affect every woman differently, and yours might look nothing like your friend’s, your sister’s, or your mother’s." | Lifts blame from her in six words | One cause offered (hormones) for everything |
| 9 | How it works | "Expert-led care" · "Personalized treatments" · "Covered by insurance — Book a virtual visit in minutes — no referrals required." | Three steps, short | — |
| 10 | Products | "Products designed to support you — Clinically informed. Research-backed. Built specifically for women." links to shop.joinmidi.com | Clinic also sells supplements, so the visit is not the only sale | Shop has no product named for tiredness or energy (14 items in feed; nearest "Daily Brain Boost" $34.99, "Daily Cortisol Support" $49.99) |
| 11 | Testimonials | "500k+ women trust Midi with their care." · "I’d been to a PCP, 2 gynecologists, a neurologist, and the ER — and nobody listened. Midi listened immediately." · "I felt so alone. Then my Midi clinician listened to my experience. When she said, ‘I believe you,’ it meant everything." · "My brain fog got so bad I put my phone in the dryer. Now my body feels like it’s working with me, not against me." · "I white-knuckled it for 8 years. With Midi, I’ve lost 70 pounds, sleep like a baby, and look in the mirror — she’s back." | Speaks to the "nobody listened" experience directly, in customers' words | 12 quotes read; 0 are about exhaustion or energy. Disclosure in small print: "*These real patients became Midi Ambassadors and may receive free products and/or swag." — the quotes are incentivised |
| 12 | Close | "Meet with a Midi clinician to start feeling like yourself again" · "Book now" | One action | No risk reversal, no price |
| 13 | Footer symptom list | "Weight gain · Hot flashes & night sweats · Low sex drive & vaginal dryness · Headaches & migraines · Irregular periods · Sleep & insomnia · Hair loss & excess growth · Skin changes · Mood swings · Brain fog & forgetfulness · Low energy · Bone, muscle, & joint pain" | "Low energy" has its own entry | It is 11th of 12, in the footer |

**What Midi does well (summary):** her voice in the hero; insurance as the offer; a big, footnoted proof number; "nobody listened / I believe you" as the emotional promise; one CTA.
**What is weak (summary):** exhaustion is absent from the hero and the testimonials and is 11th of 12 in the symptom list; no price on the page; no guarantee; outcome proof is self-reported and limited to patients who stayed; testimonials come from gifted "Ambassadors"; what she gets is an appointment, not relief she can hold.
**Funnel:** home → "Book a visit" → account registration (https://app.prod.joinmidi.com/registration/welcome/). Not entered.
**Midi's ad lander** (https://www.joinmidi.com/lp/menopause-care, read by curl; perimenopause 1, tired 0, energy 0): headline V "Menopause relief, covered by insurance.*"; V "If you've been dismissed or told what you're going through is normal, you're not alone. Join more than 500,000 women who love and trust Midi with their care."; shows the price table V "First Visit… Covered · $250" and V "Returning Visit… Covered · $150". Same pattern as the home page: insurance and being believed, no exhaustion.

---

## 3. Audit B — Primal Queen perimenopause lander

URL: https://primalqueen.com/pages/beef-organs-for-perimenopause · title V "Beef Organs for Perimenopause – Primal Queen"
Word counts: perimenopause 20 · menopause 6 · energy 24 · tired/fatigue/exhaust 7 · brain fog/focus 10 · sleep 10 · hot flash 7.

| # | Section | What it says (V) | Does well | Weak |
|---|---|---|---|---|
| 1 | Top bar | "New Years Sale: Get $93 FREE · 1st month free + $54 in gifts · Claim $93 Free" | Offer before anything else | The offer leads, the problem waits |
| 2 | Hero | "STOP SETTLING" · "Perimenopause Doesn't Have to Feel Like Losing Yourself" · "Discover the ancient secret that helped our ancestors thrive - now formulated specifically for the modern woman" · button "UNLOCK YOUR TRUE POWER" | Names the buyer in the headline. Identity loss is the frame | Headline is "losing yourself", not exhaustion. "Ancient secret" is a mechanism tease with no content |
| 3 | Trust strip | "1M+ Women Served • 4.63/5 · 365-Day Money Back Guarantee · Free Shipping+" | Four reassurances in one line | The review widget lower down reads "4.6 Based on 182 Reviews" while its star rows add up to about 21,000 — two different counts on one page |
| 4 | Review ticker | "Never believed in this stuff till my… desperate w/ perimenopause symptoms so gave it a shot and WOW….. hot flashes GONE after just a month!!" · "Since using Primal Queen, I feel more balanced, focused, and energized." | Peer voice straight under the hero | Page footer says "*Testimonials found at primalqueen.com are unverified results" |
| 5 | Problem | "When Your Body Starts Changing, And Nobody Talks About How Hard It Actually Is" · bullets "Irregular cycles · Weight gain that came out of nowhere · Mood swings you can't explain · Fatigue that sleep doesn't fix · A libido that quietly disappeared · Brain fog that makes you feel like a different person" | "Fatigue that sleep doesn't fix" is the exact complaint. Six symptoms, each in plain words | Fatigue is 4th of 6. The page spreads across all six |
| 6 | Turn | "Perimenopause is natural. But feeling depleted, foggy, and exhausted every single day is not something you have to accept" | The strongest line on the page for this problem; gives permission to want better | — |
| 7 | Mechanism | "B vitamins, iron, copper, zinc, and CoQ10 are consumed more quickly during this time. When those stores are already low, every symptom gets louder and harder to manage." | Simple cause: nutrients run down | No source given for the claim |
| 8 | Founder story | "Every day seemed like a battle. I was tired all the time." · "my closest friend Alisha was hitting her mid-40s and going through perimenopause. I watched it take over her life. The exhaustion that no amount of sleep could fix." · "She tried hormone therapy, supplements, everything the internet told her to try. Nothing really worked." · "\"I feel like myself again.\"" | Speaks to the burned buyer: names hormone therapy and supplements as already tried. Ends on the identity line | The founder says her own change came "at the age of 28" — she is not the buyer; the perimenopause proof is a friend's story |
| 9 | Product | "No raw organs · No handfuls of pills · No complicated routines · Just two capsules a day" · six organs listed | Removes effort objections | — |
| 10 | Comparison stats | "14,000X MORE CoQ10 than cauliflower*" · "100X MORE Vitamin B12 than spinach*" · "3.4X MORE Iron than kale*" | Memorable numbers | Compared against foods chosen to be low in each nutrient |
| 11 | Timeline | "1 Week — Likely lift in energy, mood, and cognition…" · "1 Month — Supported Iron level can promote better vitality…" · "12 Months — …help support healthy menstrual cycles and promote healthy hormone levels.*" | Sets expectations and justifies staying subscribed | Energy is promised in week 1; the hormone claim is pushed to month 12 |
| 12 | Enemy | "Why Organ Superfoods CRUSH Green Juice" · "How Our Ancestors THRIVED Before We Trusted Big Corporations More Than Our Own Bodies" · "they’ll sell you isolated vitamins, multivitamins, and greens powders that sound impressive on the label" | Positions against what she already bought | Aimed at greens powders and multivitamins, not at perimenopause products or hormone therapy |
| 13 | Who it is for | "Busy women · Female athletes · Mothers · Health-conscious queens" · "Who is Primal Queen NOT for? DUDES · VEGANS" | Voice | This block is copied from the general page — perimenopause is not in it |
| 14 | Urgency | countdown clock · "🚨 New Year sale has a high risk of selling out 4,168 purchases made today." · "December has a very high risk of selling out ⚠️" | Pressure at the buy box | "December" sell-out warning under a "New Year" sale; the purchase count cannot be checked |
| 15 | Buy box | "3 Month AutoShip & Save" · "$117 $78" · "Free 3rd Bag On First Order $39 · Free bamboo lid glass jar $24 · Free on-the-go pill case $9 · Free mystery gift · Free USA Shipping on 1st Order $12" · "Delivered every 3 months · 365 Day Guarantee · Online portal for easy cancel, skip, or pause." | Every gift has a dollar value; the stack is easy to read | Subscription only. Checkout shows "First payment $78.00, then $117.00 every 90 days" — the renewal is 50% higher and the page's big number is the first payment |
| 16 | Reviews | filters "Libido · Weight Loss · Hormones · Hysterectomy · Iron Deficiency · Low Energy · Perimenopause · Menopause" · "After 2 weeks I started to notice a lift in my energy and mood and my brain fog was getting better." (Christene C., 09/04/2026) · "At 45, postpartum, navigating perimenopause, and breastfeeding…" (Julie M., 10/13/2026) · "When I brought it up to my doctor, I was told I was too young for perimenopause or menopause" (Stacey L., 08/08/2026) | Reviews can be filtered to "Perimenopause" and "Low Energy"; dated; several state their stage and age | Brand-hosted and marked unverified by the brand |
| 17 | Guarantee FAQ | "we have a 365-day 100% money-back guarantee" · "your product must be shipped back (We don’t cover return shipping). Only your most recent order qualifies for a refund (not all orders over time)." | The longest number in the market | Conditions cut it down to the last order, at her postage |

**What it does well:** names perimenopause in the headline; "Fatigue that sleep doesn't fix" and "exhausted every single day" are on the page; tells a tried-everything story that includes hormone therapy; values every gift; one click to checkout; reviews filterable by "Low Energy" and "Perimenopause".
**What is weak:** exhaustion is one of six symptoms, not the lead; subscription only with a 3-month first charge and a higher renewal; proof is a friend's story plus unverified reviews; whole sections are lifted from the general page; urgency lines contradict each other; the product page's own study note (https://primalqueen.com/products/primal-queen-superfood-organs) reads V "the placebo group also improved, and differences between groups were not statistically significant."
**Funnel:** ad → this lander → checkout (2 steps; no cart). Checkout has a timer V "Don’t wait! Products in your cart are selling fast. 14:51 minutes".

---

## 4. Audit C (short) — Ferritin Fish advertorial

URL: https://www.ferritinfish.com/pages/perifati5rsns · title V "5 Reasons Ferritin Fish Is a Game-Changer for Perimenopausal Energy"
- Headline: V "5 Reasons Ferritin Fish Is a Game-Changer for Perimenopausal Women Running on Empty". Only page found where exhaustion in perimenopause is the headline.
- Opens by refusing the usual advice: V "Nobody here is going to tell you to sleep more. You've tried that. You've tried the extra coffee, the early nights and the “it's just a busy season.”"
- Speaks to "your bloodwork is normal": V "And if you were told your bloods were “normal”, the line they were judged against just moved. Being told “it's your age” isn't an answer. It's a shrug."
- Gives a second cause beside hormones: V "tiredness that sleep doesn't touch has a second suspect. It isn't only your hormones. Very often, it's your iron."
- Positions against pills: V "Pills Hit Your Stomach All at Once (That's Why You Quit)".
- Identity line: V "You remember everything for everyone else. This is the one thing in the house that remembers itself, and it's just for you."
- Weak: no reviews shown under V "What Women Say Once Their Iron Is Back Up" in the captured text; cited sources are named but not linked (V "JAMA Network Open, 2024", V "Cook & Monsen, American Journal of Clinical Nutrition, 1977"); V "Very often, it's your iron" is a claim about her body made without a test; the advertorial says V "send it back for a full refund" while the product page says no return is needed; no price on the advertorial.
- Funnel: advertorial → product page → cart (shipping protection $4.95 offered) → checkout (4 steps).
- I have not checked any medical claim on this page. That is lane D's job.

## 5. What the three audits show together
- The biggest site for this buyer (Midi) does not sell exhaustion. It sells being listened to and insurance cover.
- The biggest supplement page that names perimenopause (Primal Queen) lists fatigue 4th of 6 and sells "feel like yourself".
- The pages that lead with tiredness for this buyer are a one-time iron fish with unproven traffic (Ferritin Fish), a $39.90 bracelet (Haima, most ad rows in lane A1's log) and Primal Queen's general lander ("For Low Energy…"). None of the three is a perimenopause-named monthly product.
- All three use the same emotional end point in their own words: Midi V "start feeling like yourself again"; Primal Queen V "I feel like myself again."; Ferritin Fish V "Time to Refuel Yours."
- Whether leading with exhaustion converts better than leading with identity or "hormones" is NOT PROVEN by these pages; none shows results by message.

## Tool log
- SimilarWeb via Firecrawl: ✅ (domain visits). Page-level traffic: ❌ no tool available to this lane returned it.
- WinningHunter get_store_details: ✅ primalqueen.com (849,823 visits Nov 2026 — matches SimilarWeb).
- WinningHunter search_landers keyword "perimenopause": ✅ ran twice; returned only Haima bracelet landers, so it did not help rank these pages.
- Playwright: ✅ captured all three pages (text + full-page screenshots in the raw folder).
