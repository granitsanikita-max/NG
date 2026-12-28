# A · TAKEN map (lane A, read 28 Dec 2026)

**Tags:** VERBATIM = page or ad opened. DATA = WinningHunter record or estimate. INFERENCE = my reading. "Not found" never means proven empty.

## How the sample was built
- Source: WinningHunter Meta ad search, US, mostly ads seen since 1 Aug or 1 Oct 2026. 123 saved result pages, 2,448 rows, 2,065 different ads. A few pages came from sister lanes' searches in the same account.
- Five core words (dial knee, knee sleeve, knee brace, knee support, knee pain) were read 5 pages deep, sorted by relevance. Each buyer-group word was read 1 page (20 rows), so group results are minimums.
- `A-ad-log.csv` keeps 1,347 ads from 181 domains. 1,201 ads (144 domains) sell something worn on the knee. 634 ads (49 domains) sell a dial product. Column `worn_on_knee` splits them. All counts below use the 1,201.
- "Named" = the group appears in the headline or first 200 characters. A text rule did this, so expect some wrong rows. Words spoken in videos are not counted.

## Test of the starting buyer
| Group | Queries read (rows) | Knee sleeve or brace seller naming them | Who else targets them | Verdict |
|---|---|---|---|---|
| **Hunters** | knee hunting, hunting knee, hunters knees (x2), elk knee, hunter knee pain, treestand knee, deer season knees, hunting knee brace, landing URL "hunters", ad text "hunting" (about 220) | **None naming hunters in the opening.** One velvet leg warmer lists "hunting, fishing" as uses: heartgiftfors.com, $26.99, 11-12 Dec | Kneeling PADS: tethrd.com (254 days, 11 Mar-19 Nov) and shiftzerogear.com ($39.99, 1 day). Tart cherry pill: tryalnura.com/products/tc, 21-24 Nov: "I stood at the foot of my own stand because my knee wouldn't take the ladder" | No sleeve ad found. **Not proven empty.** Kenetrek sells a $99.95 knee support to hunters off Meta (earlier note) |
| **Hikers / going downhill** | downhill knee, knee hiking, hiking knee, trail knee, hiker knees, hiking knee sleeve, the way down knee (about 140) | **Yes, at least 5 dial or sleeve sellers. See below** | Poles: hikerhunger.com (131 days), relaxrich.com (117 days: "Love reaching the summit but hate the knee pain on the way down?") | **TAKEN** |
| **Farmers / landowners** | farmer knee (x2), farmer knee brace, ranch knee (x2) (100) | None | Shoes: offers.hike-footwear.com/l/li05, "The 86-Year-Old Rancher With Perfect Knees", 19-21 Nov. Cream: outfieldorganics.com | No sleeve ad found. Not proven empty |
| **Fishermen** | fishing knee (x2), fishing knee brace, angler knees (80) | None as the target. One Tredvik line: "Go fishing with your grandson" | - | No sleeve ad found. Not proven empty |
| **"Outdoorsmen"** | outdoorsmen knee (16, the full result) | None | - | No ad uses the word for a knee product |

### Downhill is taken: who, when, how it went
| Seller | Proof | Dates seen | State |
|---|---|---|---|
| Vorynn FlexPro (dial) | "If your knees hurt more on the way DOWN the trail than the way up, it's not just you." Ad 971751592023584. Video says "Everyone over 40 should wear one going downhill" | 15-19 Oct 2026 | **Abandoned.** Product page 404; vorynn.com now redirects to a fairy-wings toy store |
| Reecov hikers leg sleeves (no dial) | Video 2180721259322954: "Going up was always fine. It's the way down" | 17 Oct-3 Nov | **Abandoned.** Product page 404 |
| **Chipaki (dial)** | Ad 1616971149352613: "Going Downhill Is Hard Enough." Image copy "FINE ON THE CLIMB. THE WAY DOWN IS ANOTHER STORY." with a man on a mountain trail. Site headline "GO DOWN EASY" | 29 Oct-5 Nov, back 26-28 Dec | **ACTIVE now.** 5 active ads, traffic too small to estimate |
| Dialed Knee (dial) | A few hiker lines among many buyers | Dec 2026 | Active, small |
| ReabTec (no dial) | "Back on the trails after the tear", "Downhills included": runners after a tear | 3 Nov-26 Dec, 54 days | Active |

INFERENCE: this angle has been tried at least four times since mid-October. Two tests lasted under three weeks and closed. No downhill dial ad was found running longer than about 3 weeks. That is no proof of demand, and no proof of failure: we cannot see their spend, margin or reason for stopping.

**Correction to earlier notes:** danishendurance.com's 225-day "why hikers reach for our Classic Knee-High" ad sells hiking **socks**. It is not proof that a hiker knee sleeve lasted.

## Every other buyer group met
Ads / domains naming the group in the opening (1,201 ads). "Longest" is within rows read.

| Group | Ads / domains | Dial only | Longest | Main owners | State |
|---|---|---|---|---|---|
| No group named | 784 / 95 | 489 / 41 | 660 d | Everyone | Default |
| 55+ / seniors | 50 / 9 | 10 / 3 | 462 d griqos.co | griqos, homeszy, onecompress, peakflex | Taken, proven spend |
| Grandparents | 41 / 8 | 5 / 3 | 298 d onecompress | onecompress, homeszy, tredvik | Taken, proven spend |
| Hikers | 44 / 11 | 24 / 8 | 54 d reabtec | see above | Taken, short runs |
| Gym / lifters | 43 / 11 | 14 / 4 | 417 d anaconda | anaconda, gymreapers | Taken |
| Trades (concrete, job sites) | 39 / 11 | 26 / 4 | 121 d tatianaactive.com.au | reecov, dialedknee, tredvik, koprez | Taken in Nov-Dec |
| Warehouse / shift | 36 / 12 | 27 / 8 | 47 d tredvik | reecov, eversteady (whole page is trades) | Taken; some hits only say "warehouse sale" |
| Pickleball | 38 / 6 | 0 | 278 d shop-orthopedics (CTi brace) | tenvic (185 d), alinebodyworks | Taken; no dial seller |
| Skiers | 35 / 2 | 34 / 1 | 12 d theravyn | trytheravyn.com, bracelayer.com | Theravyn gone (404) |
| Bigger legs / plus size | 31 / 6 | 12 / 2 | 27 d onecompress | onecompress, affirma (gone), thebodyease | Lightly held |
| Gardeners | 28 / 7 | 1 / 1 | 222 d onecompress | tryvence "Garden-On-It Guarantee", regensil | Lightly held; no real dial seller |
| Runners | 26 / 9 | 10 / 4 | 216 d onecompress | reabtec, onecompress | Taken |
| Jiu-jitsu | 17 / 2 | 0 | 489 d anaconda | anaconda, goldbjj | Taken, proven spend |
| Teen athletes (parent buys) | 13 / 5 | 2 / 2 | 222 d onecompress | asoleo | Lightly held |
| Veterans / military | 12 / 2 | 0 | 17 d neurogena | neurogena.us, onecompress | Lightly held |
| Golfers | 11 / 6 | 8 / 3 | 154 d onecompress | tredvik (53 d), dialedknee | Taken by the biggest dial seller |
| Menopause | 11 / 3 | 0 | 3 d | pawvern, tryhumans | Tests only |
| Nurses | 10 / 7 | 1 / 1 | 57 d cellumove | loykamotion, thebodyease | Lightly held |
| Basketball / volleyball | 8 / 5 | 3 / 1 | **919 d** jumplete | jumplete | Taken, longest run in the log |
| Cyclists | 8 / 3 | 4 / 2 | 13 d | - | Tests |
| Drivers 6/1 · teachers 4/2 · hunters 3/2 (pads only) · fishing 1/1 · retail 1/1 | | | | | Barely touched |

Also searched, no knee-sleeve owner found: firefighters, caregivers, horse riders (20 rows each, about 40 for riders).
Group size, pain and proof of buying belong to lanes B, C and E. This file shows only who is targeted.

## Incumbents in one line each
| Seller | Angle it owns | Market | Status 28 Dec |
|---|---|---|---|
| Tredvik (dial) | First-person stories: torn meniscus, golf, 40 years at work; "other sleeves failed"; buy 1 get 1 | US 81% of traffic | Active, 2,080 ads |
| PeakFlex (dial) | Bone-on-bone and "nobody tells you" surgery stories | US 33%, France 27% | Active, 508 ads |
| Reecov (dial) | Buy 1 get 1 plus tradespeople | US | Active, 180 ads, tiny traffic |
| Dialed Knee (dial) | "Stops overnight" recovery; sport and work | US + 5 countries | Active, 8 ads |
| Chipaki (dial) | Going downhill | US only | Active, 5 ads |
| OneCompress (bamboo) | Arthritis, swelling, older women's stories in magazine-style pages | US 88% | Active, 854 ads |
| Koprez (knit) | "Starving cartilage", post-cortisone | US 62% | Active, 1,142 ads |
| Anaconda | Jiu-jitsu, lifting | US 76% | Active, 1,534 ads |
| Theravyn, Affirma, Vorynn (dial) | Skiers; bigger legs; downhill | US | Gone |
