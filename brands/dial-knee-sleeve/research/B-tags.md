# B-tags: tags used in B-reviews.csv
Counts = rows in the bank carrying the tag (1 row = 1 review). The bank is weighted to 1-2 star and dial rows, so **do not read these as market shares**; use B-notes.md for shares. NEW = not in TAGS.md. Tags were set by pattern rules, then every Amazon dial-sleeve review was read and its objections coded by hand. Machine tags on other rows are not individually checked; expect some errors, mostly a complaint about an older brace tagged on a happy row.

## product_type
- infrared_or_copper: 520
- dial_sleeve: 222
- medical_brand_sleeve: 116
- compression_sleeve: 77
- hinged_brace: 73
- neoprene_brace: 31
- patella_strap: 7

## buyer_group
- injury_stated: 79
- hiker_backpacker: 74
- arthritis_stated: 52
- lifter_gym: 46
- caregiver_or_gift: 27
- cyclist: 24
- racket_sport: 22
- knee_replacement: 21
- landowner_farmer: 18
- horse_rider: 16
- runner: 14
- bigger_body: 12
- hunter: 11
- skier: 10
- trades_worker: 7
- standing_job: 6
- golfer: 5
- retiree: 3
- gardener: 3
- fishing: 3
- military_leo: 2
- warehouse_driver: 2

## pain
- knee_pain_general: 65 (NEW: says knee pain with no situation)
- arthritis_pain: 42 (NEW: pain and arthritis both named)
- after_activity_swelling: 33
- night_pain: 24
- downhill_pain: 16
- walking_pain: 15 (NEW: pain or limp when walking)
- long_standing: 15
- stairs: 13
- constant_pain: 12 (NEW: chronic/constant pain)
- instability_or_giving_way: 10
- stiffness_after_sitting: 7
- kneeling: 6
- missing_out: 6
- uphill: 5
- bone_on_bone: 4
- carrying_load: 4

## desire
- comfort_all_day: 169
- pain_relief: 94 (NEW: wants or got less pain)
- stability_confidence: 81
- keep_doing_activity: 43
- easy_on_off: 21
- avoid_surgery: 17
- avoid_pills: 5
- stay_independent: 3
- pain_free_descent: 1

## need
- support: 272
- thin_under_clothes: 96 (NEW: thin, light, fits under clothes)
- adjustable_tension: 90 (NEW: wants or uses tension adjustment)
- quality_durability: 75 (NEW: quality, lasts)
- compression: 71 (NEW: names compression)
- stays_in_place: 64 (NEW: must stay put)
- right_size: 41 (NEW: fit is right)
- kneecap_support: 40 (NEW: kneecap / patella hold)
- side_stability: 29 (NEW: side support)
- breathable: 25 (NEW: cool / breathable)
- warmth: 20 (NEW: warmth wanted or liked)

## objection
- wrong_size: 128
- slides_down: 125
- no_effect: 89
- falls_apart: 55
- weak_support: 53
- uncomfortable: 53 (NEW: uncomfortable, no other cause given)
- rolls_or_bunches: 47
- price: 40
- too_tight: 37 (NEW: too tight or squeezes)
- refund_or_support: 35
- sizing_chart_bad: 31
- itchy_or_rash: 19
- dial_wont_loosen: 17 (NEW: cannot release or loosen the dial, or could not work out how)
- too_hot_sweaty: 14
- slow_shipping: 13
- dial_weak_tension: 12 (NEW: dial turns but does not add enough hold / "gimmick")
- digs_or_pinches: 11 (NEW: stay, seam or edge digs, pinches or bruises)
- cuts_circulation: 10
- fake_or_ai_ads: 10
- dial_breaks_or_slips: 9
- bulky_under_pants: 9
- dial_snags_or_digs: 6
- dial_twists_or_bunches: 5 (NEW: tightening twists, drags or wrinkles the sleeve)
- dial_over_tightens: 3 (NEW: easy to turn the dial too far, or fear of doing so)
- smell: 3
- hard_on_off: 3 (NEW: hard to put on or take off)
- noisy: 1

## failed_solution
- other_sleeves_or_braces: 25 (NEW)
- copper_sleeve: 22 (NEW)
- surgery: 16 (NEW)
- hinged_or_bulky_brace: 13 (NEW)
- physical_therapy: 13 (NEW)
- ace_bandage_or_wrap: 7 (NEW)
- neoprene_brace: 5
- injections: 3 (NEW)
- cream_or_patch: 1 (NEW)
- painkillers: 1 (NEW)
- ice_or_heat: 1 (NEW)
- taping: 1 (NEW)

## belief
- outcome_worked: 123
- outcome_no_difference: 76
- outcome_stopped: 28
- outcome_unsure: 17
- outcome_worse: 13

## emotional_state
- disappointed: 76 (NEW)
- happy: 68 (NEW)
- relieved_grateful: 48 (NEW)
- angry_or_cheated: 42 (NEW)
- frustrated: 17 (NEW)
- skeptical: 12 (NEW)

## authority
- doctor: 18 (NEW)
- orthopedic_doctor: 11 (NEW)
- physical_therapist: 9 (NEW)
- boot_or_gear_brand: 4 (NEW)
- friend_or_family: 2 (NEW)
- chiropractor: 2 (NEW)

## awareness
- product: 1003
- most: 43

## gender_signal
- unknown: 676
- name_m: 224
- name_f: 140
- woman: 5
- man: 1

## burned
- yes: 28

## source_type
- store_review: 577
- amazon_review: 433
- trustpilot: 26
- other: 10

## solidity
- VERBATIM: 1010
- SNIPPET: 36

## Notes on fields
- failed_solution = something the reviewer says they used or tried; it does not always mean it failed.
- age_signal "(review form)" = the age band the reviewer picked on the Incrediwear form, not written in the review.
- misconception: left blank on every row; no rule could set it without guessing.
- great_phrase: set only on hand-picked phrases.
- collected_by carries: brand_hosted, incentivised (loyalty points / Amazon Vine free product), verified, "star not shown", star_text_mismatch (1-2 star but the words are positive).
