# Data bank counts
Script tally of DATABANK.csv: 1628 rows (0 duplicates removed). Counts describe the bank, not the market. Reviews over-sample 1-2 star and dial products.

Source types: [('store_review', 577), ('forum', 435), ('amazon_review', 433), ('reddit', 115), ('trustpilot', 26), ('youtube_comment', 24), ('other', 14), ('facebook', 4)]
Solidity: [('VERBATIM', 1435), ('SNIPPET', 193)]
Gender: [('unknown', 1255), ('name_m', 224), ('name_f', 140), ('woman', 5), ('man', 4)]

## buyer_group (distinct 25)
| tag | all | discussion | reviews |
|---|---|---|---|
| hunter | 214 | 203 | 11 |
| hiker_backpacker | 200 | 126 | 74 |
| injury_stated | 162 | 83 | 79 |
| landowner_farmer | 129 | 111 | 18 |
| arthritis_stated | 106 | 54 | 52 |
| knee_replacement | 90 | 69 | 21 |
| lifter_gym | 67 | 21 | 46 |
| caregiver_or_gift | 42 | 15 | 27 |
| racket_sport | 30 | 8 | 22 |
| skier | 30 | 20 | 10 |
| cyclist | 25 | 1 | 24 |
| runner | 24 | 10 | 14 |
| horse_rider | 20 | 4 | 16 |
| other | 20 | 20 | 0 |
| standing_job | 19 | 13 | 6 |
| trades_worker | 18 | 11 | 7 |
| bigger_body | 16 | 4 | 12 |
| fishing | 16 | 13 | 3 |
| climber | 13 | 13 | 0 |
| golfer | 12 | 7 | 5 |
| gardener | 10 | 7 | 3 |
| military_leo | 4 | 2 | 2 |
| retiree | 4 | 1 | 3 |
| warehouse_driver | 4 | 2 | 2 |
| motorsport | 3 | 3 | 0 |

## product_type (distinct 19)
| tag | all | discussion | reviews |
|---|---|---|---|
| infrared_or_copper | 534 | 14 | 520 |
| dial_sleeve | 223 | 1 | 222 |
| hinged_brace | 206 | 133 | 73 |
| compression_sleeve | 142 | 65 | 77 |
| medical_brand_sleeve | 133 | 17 | 116 |
| none | 109 | 109 | 0 |
| surgery_or_replacement | 64 | 64 | 0 |
| physio_or_strength | 60 | 60 | 0 |
| neoprene_brace | 57 | 26 | 31 |
| trekking_poles | 44 | 44 | 0 |
| injection | 40 | 40 | 0 |
| device | 20 | 20 | 0 |
| patella_strap | 18 | 11 | 7 |
| supplement | 13 | 13 | 0 |
| painkiller | 12 | 12 | 0 |
| cream | 8 | 8 | 0 |
| insoles_or_boots | 6 | 6 | 0 |
| machine_upgrade | 5 | 5 | 0 |
| tape | 4 | 4 | 0 |

## pain (distinct 20)
| tag | all | discussion | reviews |
|---|---|---|---|
| downhill_pain | 78 | 62 | 16 |
| knee_pain_general | 65 | 0 | 65 |
| after_activity_swelling | 44 | 11 | 33 |
| arthritis_pain | 42 | 0 | 42 |
| kneeling | 32 | 26 | 6 |
| instability_or_giving_way | 27 | 17 | 10 |
| night_pain | 26 | 2 | 24 |
| bone_on_bone | 25 | 21 | 4 |
| carrying_load | 24 | 20 | 4 |
| stairs | 19 | 6 | 13 |
| long_standing | 19 | 4 | 15 |
| missing_out | 17 | 11 | 6 |
| walking_pain | 15 | 0 | 15 |
| giving_up_activity | 15 | 15 | 0 |
| constant_pain | 12 | 0 | 12 |
| stiffness_after_sitting | 12 | 5 | 7 |
| uphill | 6 | 1 | 5 |
| clutch_leg_pain | 6 | 6 | 0 |
| slowing_group_down | 3 | 3 | 0 |
| fear_of_getting_stuck | 2 | 2 | 0 |

## desire (distinct 10)
| tag | all | discussion | reviews |
|---|---|---|---|
| comfort_all_day | 172 | 3 | 169 |
| pain_relief | 94 | 0 | 94 |
| stability_confidence | 91 | 10 | 81 |
| keep_doing_activity | 62 | 19 | 43 |
| avoid_surgery | 25 | 8 | 17 |
| easy_on_off | 23 | 2 | 21 |
| avoid_pills | 7 | 2 | 5 |
| pain_free_descent | 5 | 4 | 1 |
| stay_independent | 3 | 0 | 3 |
| not_need_a_sleeve | 1 | 1 | 0 |

## need (distinct 39)
| tag | all | discussion | reviews |
|---|---|---|---|
| support | 272 | 0 | 272 |
| thin_under_clothes | 96 | 0 | 96 |
| adjustable_tension | 90 | 0 | 90 |
| quality_durability | 75 | 0 | 75 |
| compression | 71 | 0 | 71 |
| stays_in_place | 64 | 0 | 64 |
| right_size | 41 | 0 | 41 |
| kneecap_support | 40 | 0 | 40 |
| side_stability | 29 | 0 | 29 |
| breathable | 25 | 0 | 25 |
| warmth | 20 | 0 | 20 |
| proper_fit_brace | 4 | 4 | 0 |
| good_brace_to_use | 2 | 2 | 0 |
| proof_from_people_like_me | 2 | 2 | 0 |
| inexpensive_support | 1 | 1 | 0 |
| get_through_the_season | 1 | 1 | 0 |
| what_to_wear_under_load | 1 | 1 | 0 |
| shorter_sleeve_that_stays_put | 1 | 1 | 0 |
| confidence_knee_will_hold | 1 | 1 | 0 |
| traction_on_descent | 1 | 1 | 0 |
| stability_on_rocky_trail | 1 | 1 | 0 |
| why_does_this_happen | 1 | 1 | 0 |
| proof_it_works | 1 | 1 | 0 |
| brace_that_fixes_my_problem | 1 | 1 | 0 |
| support_only_on_descents | 1 | 1 | 0 |
| which_brace_to_buy | 1 | 1 | 0 |
| fit_that_can_be_tailored | 1 | 1 | 0 |
| support_for_12_miles_a_day | 1 | 1 | 0 |
| front_to_back_stability | 1 | 1 | 0 |
| stays_put_without_cutting_circulation | 1 | 1 | 0 |
| tractor_steps | 1 | 1 | 0 |
| know_it_works_before_buying | 1 | 1 | 0 |
| told_to_get_a_sleeve_no_idea_which | 1 | 1 | 0 |
| comfortable_for_six_hours | 1 | 1 | 0 |
| which_model_to_buy | 1 | 1 | 0 |
| when_to_put_it_on | 1 | 1 | 0 |
| adjust_tightness_through_season | 1 | 1 | 0 |
| proof_it_is_not_a_gimmick | 1 | 1 | 0 |
| not_sweaty_and_stays_up | 1 | 1 | 0 |

## objection (distinct 39)
| tag | all | discussion | reviews |
|---|---|---|---|
| slides_down | 140 | 15 | 125 |
| wrong_size | 132 | 4 | 128 |
| no_effect | 104 | 15 | 89 |
| weak_support | 59 | 6 | 53 |
| falls_apart | 56 | 1 | 55 |
| uncomfortable | 53 | 0 | 53 |
| rolls_or_bunches | 52 | 5 | 47 |
| price | 50 | 10 | 40 |
| too_tight | 37 | 0 | 37 |
| refund_or_support | 35 | 0 | 35 |
| sizing_chart_bad | 32 | 1 | 31 |
| itchy_or_rash | 23 | 4 | 19 |
| too_hot_sweaty | 18 | 4 | 14 |
| dial_wont_loosen | 17 | 0 | 17 |
| bulky_under_pants | 16 | 7 | 9 |
| cuts_circulation | 16 | 6 | 10 |
| slow_shipping | 13 | 0 | 13 |
| dial_weak_tension | 12 | 0 | 12 |
| fake_or_ai_ads | 12 | 2 | 10 |
| dial_breaks_or_slips | 11 | 2 | 9 |
| digs_or_pinches | 11 | 0 | 11 |
| weakens_muscle | 11 | 11 | 0 |
| annoying_to_wear | 8 | 8 | 0 |
| dial_snags_or_digs | 6 | 0 | 6 |
| dial_twists_or_bunches | 5 | 0 | 5 |
| see_a_doctor_first | 5 | 5 | 0 |
| dial_over_tightens | 3 | 0 | 3 |
| smell | 3 | 0 | 3 |
| hard_on_off | 3 | 0 | 3 |
| noisy | 3 | 2 | 1 |
| overkill | 2 | 2 | 0 |
| pain_from_compression | 2 | 2 | 0 |
| hard_to_get_on_off | 2 | 2 | 0 |
| looks_ridiculous | 2 | 2 | 0 |
| heavy | 2 | 2 | 0 |
| bulky_look | 1 | 1 | 0 |
| crutch_stigma | 1 | 1 | 0 |
| damages_clothes | 1 | 1 | 0 |
| hands_full | 1 | 1 | 0 |

## failed_solution (distinct 36)
| tag | all | discussion | reviews |
|---|---|---|---|
| other_sleeves_or_braces | 25 | 0 | 25 |
| copper_sleeve | 24 | 2 | 22 |
| surgery | 16 | 0 | 16 |
| hinged_or_bulky_brace | 13 | 0 | 13 |
| physical_therapy | 13 | 0 | 13 |
| hyaluronic_injection | 12 | 12 | 0 |
| cortisone_injection | 8 | 8 | 0 |
| knee_pads | 8 | 8 | 0 |
| ace_bandage_or_wrap | 7 | 0 | 7 |
| brace | 6 | 6 | 0 |
| neoprene_brace | 5 | 0 | 5 |
| knee_sleeve | 5 | 5 | 0 |
| injections | 4 | 1 | 3 |
| neoprene_sleeve | 4 | 4 | 0 |
| knee_scope | 3 | 3 | 0 |
| physiotherapy | 3 | 3 | 0 |
| hinged_brace | 2 | 2 | 0 |
| several_braces | 2 | 2 | 0 |
| cream_or_patch | 1 | 0 | 1 |
| painkillers | 1 | 0 | 1 |
| ice_or_heat | 1 | 0 | 1 |
| taping | 1 | 0 | 1 |
| glucosamine | 1 | 1 | 0 |
| chiropractor | 1 | 1 | 0 |
| buddy_remedies | 1 | 1 | 0 |
| bauerfeind | 1 | 1 | 0 |
| shock_doctor | 1 | 1 | 0 |
| p_tex | 1 | 1 | 0 |
| knit_sleeve | 1 | 1 | 0 |
| all_usual_treatments | 1 | 1 | 0 |
| knee_repair_surgery | 1 | 1 | 0 |
| unloader_brace | 1 | 1 | 0 |
| drugstore_brace | 1 | 1 | 0 |
| ace_bandage | 1 | 1 | 0 |
| wraparound_brace | 1 | 1 | 0 |
| several_sleeves | 1 | 1 | 0 |

## trigger (distinct 93)
| tag | all | discussion | reviews |
|---|---|---|---|
| packing_out_meat | 9 | 9 | 0 |
| tractor_clutch | 5 | 5 | 0 |
| injury_before_season | 2 | 2 | 0 |
| knee_flared_on_hunt | 2 | 2 | 0 |
| turned_down_for_surgery | 2 | 2 | 0 |
| I have had Bi Patella Tendon repair on both knees, over the last 20 years I have developed | 1 | 0 | 1 |
| After my second knee replacement I drew a Nevada Bull Elk tag | 1 | 0 | 1 |
| This brace gave the needed support after surgery on my torn miniscus | 1 | 0 | 1 |
| I used the Knee brace everyday and did not have but a small amount of pain when I stepped  | 1 | 0 | 1 |
| I tore my ACL and meniscus twice so my knee goes off track when I'm squatting or attemptin | 1 | 0 | 1 |
| I asked Orthopedics for another suggestion, and my doctor recommended DonJoy reaction | 1 | 0 | 1 |
| Called customer service and they told me to throw it in the dryer and put it on a high hea | 1 | 0 | 1 |
| I fell into the large if you go exclusively by measurements and the size chart | 1 | 0 | 1 |
| I measured and I fell between needing a large and an XL | 1 | 0 | 1 |
| A friend told me about Incrediwear | 1 | 0 | 1 |
| My Ortho Surgeon suggested your brand and It is relieving the swelling where my support br | 1 | 0 | 1 |
| My knee developed bursitis after a fall on uneven sidewalk | 1 | 0 | 1 |
| Will probably get another one so I can have them on rotation before and after surgery | 1 | 0 | 1 |
| I injured my MCL in a surprise accident (I guess all accidents are surprises) and was wear | 1 | 0 | 1 |
| I contacted copper fit , told me to send back sleeve on my own dime | 1 | 0 | 1 |
| ) I have been trying different support braces, and the doctor recommended one, which I pur | 1 | 0 | 1 |
| After a fall tripping over an uneven sidewalk, my doctor suggested Incrediwear for support | 1 | 0 | 1 |
| My Physical Therapist recommended I use a knee sleeve, and I tried a couple of different o | 1 | 0 | 1 |
| I twisted my knee which made me walk "funny", and that began to also cause pain in my ankl | 1 | 0 | 1 |
| The brace I was issued by orthopedist when I tore my MCL on the other leg was much larger, | 1 | 0 | 1 |
| Helped me when I injured my knee | 1 | 0 | 1 |
| I recently injured my knee while playing basketball | 1 | 0 | 1 |
| Great support for my son after his ACL surgery | 1 | 0 | 1 |
| sprained_knee_skiing | 1 | 1 | 0 |
| hinge_squeak_spooked_game | 1 | 1 | 0 |
| foot_in_a_dip | 1 | 1 | 0 |
| missed_hunt | 1 | 1 | 0 |
| knee_locked_on_hunt | 1 | 1 | 0 |
| preseason_scouting | 1 | 1 | 0 |
| doctor_said_take_up_golf | 1 | 1 | 0 |
| long_stalk_in_snow | 1 | 1 | 0 |
| preseason_training | 1 | 1 | 0 |
| planting_trees_on_property | 1 | 1 | 0 |
| limped_through_hunt | 1 | 1 | 0 |
| every_season | 1 | 1 | 0 |
| injury_mid_season | 1 | 1 | 0 |
| game_cart_out_of_backcountry | 1 | 1 | 0 |
| told_needs_new_knee | 1 | 1 | 0 |
| logging_accident | 1 | 1 | 0 |
| steep_hunt | 1 | 1 | 0 |
| tore_meniscus_hunting | 1 | 1 | 0 |
| steep_muddy_descent_day_four | 1 | 1 | 0 |
| squatting_to_read_a_putt | 1 | 1 | 0 |
| three_miles_from_truck | 1 | 1 | 0 |
| insurance_refused | 1 | 1 | 0 |
| season_countdown | 1 | 1 | 0 |
| bolting_to_a_turkey | 1 | 1 | 0 |
| dropped_to_knees_for_shot | 1 | 1 | 0 |
| slipped_going_downhill | 1 | 1 | 0 |
| doctor_said_nothing_can_be_done | 1 | 1 | 0 |
| muddy_mountain_descent | 1 | 1 | 0 |
| descending_whitney | 1 | 1 | 0 |
| trip_ended_day_two | 1 | 1 | 0 |
| first_day_downhill | 1 | 1 | 0 |
| mile_long_descent | 1 | 1 | 0 |

## misconception (distinct 1)
| tag | all | discussion | reviews |
|---|---|---|---|
| braces_grind_the_knee | 1 | 1 | 0 |

## belief (distinct 50)
| tag | all | discussion | reviews |
|---|---|---|---|
| outcome_worked | 297 | 174 | 123 |
| owns_support | 178 | 178 | 0 |
| outcome_no_difference | 99 | 23 | 76 |
| outcome_stopped | 35 | 7 | 28 |
| toughs_it_out | 25 | 25 | 0 |
| outcome_worse | 23 | 10 | 13 |
| outcome_unsure | 22 | 5 | 17 |
| on_off_use | 22 | 22 | 0 |
| strength_beats_brace | 22 | 22 | 0 |
| dark_humour | 14 | 14 | 0 |
| use_only_when_active | 13 | 13 | 0 |
| caused_by_old_sports_injury | 9 | 9 | 0 |
| distrusts_doctors | 9 | 9 | 0 |
| short_term_only | 8 | 8 | 0 |
| adjustable_support | 7 | 7 | 0 |
| caused_by_work_wear | 7 | 7 | 0 |
| regret_waiting | 7 | 7 | 0 |
| caused_by_weight | 6 | 6 | 0 |
| poles_instead | 6 | 6 | 0 |
| season_before_surgery | 5 | 5 | 0 |
| caused_by_old_injury | 5 | 5 | 0 |
| self_reliant | 5 | 5 | 0 |
| told_too_young | 5 | 5 | 0 |
| warmth_only | 5 | 5 | 0 |
| wears_all_day | 4 | 4 | 0 |
| caused_by_weak_muscles | 4 | 4 | 0 |
| caused_by_arthritis | 3 | 3 | 0 |
| caused_by_overuse | 3 | 3 | 0 |
| wears_in_with_use | 3 | 3 | 0 |
| caused_by_bad_technique | 3 | 3 | 0 |
| dial_mention | 3 | 3 | 0 |
| diet_fixed_it | 2 | 2 | 0 |
| caused_by_weak_hips | 2 | 2 | 0 |
| sceptic_of_snake_oil | 2 | 2 | 0 |
| ad_aware | 2 | 2 | 0 |
| walks_backwards_downhill | 2 | 2 | 0 |
| wears_knee_pads | 2 | 2 | 0 |
| faith_or_prayer | 2 | 2 | 0 |
| caused_by_it_band | 1 | 1 | 0 |
| caused_by_wear | 1 | 1 | 0 |
| distrusts_information | 1 | 1 | 0 |
| distrusts_insurance | 1 | 1 | 0 |
| wants_good_years_now | 1 | 1 | 0 |
| sleeves_only_reduce_swelling | 1 | 1 | 0 |
| tightens_for_descent | 1 | 1 | 0 |
| caused_by_shoes | 1 | 1 | 0 |
| caused_by_machine | 1 | 1 | 0 |
| seller_claim | 1 | 1 | 0 |
| boa_trust | 1 | 1 | 0 |
| dial_unconfirmed | 1 | 1 | 0 |

## emotional_state (distinct 18)
| tag | all | discussion | reviews |
|---|---|---|---|
| disappointed | 76 | 0 | 76 |
| happy | 68 | 0 | 68 |
| relieved_grateful | 48 | 0 | 48 |
| angry_or_cheated | 42 | 0 | 42 |
| fear | 30 | 30 | 0 |
| acceptance | 19 | 19 | 0 |
| frustrated | 17 | 0 | 17 |
| pride | 15 | 15 | 0 |
| anger | 13 | 13 | 0 |
| courage | 13 | 13 | 0 |
| skeptical | 12 | 0 | 12 |
| grief | 12 | 12 | 0 |
| desire | 11 | 11 | 0 |
| guilt | 4 | 4 | 0 |
| neutrality | 4 | 4 | 0 |
| shame | 3 | 3 | 0 |
| willingness | 2 | 2 | 0 |
| apathy | 2 | 2 | 0 |

## awareness (distinct 4)
| tag | all | discussion | reviews |
|---|---|---|---|
| product | 1057 | 54 | 1003 |
| solution | 417 | 417 | 0 |
| problem | 53 | 53 | 0 |
| most | 43 | 0 | 43 |

## burned (distinct 1)
| tag | all | discussion | reviews |
|---|---|---|---|
| yes | 33 | 5 | 28 |

## authority (distinct 17)
| tag | all | discussion | reviews |
|---|---|---|---|
| doctor | 27 | 9 | 18 |
| orthopedic_doctor | 14 | 3 | 11 |
| physical_therapist | 12 | 3 | 9 |
| boot_or_gear_brand | 4 | 0 | 4 |
| chiropractor | 3 | 1 | 2 |
| friend_or_hunting_buddy | 3 | 3 | 0 |
| knees_over_toes_guy | 3 | 3 | 0 |
| friend_or_family | 2 | 0 | 2 |
| surgeon | 2 | 2 | 0 |
| self_as_physical_therapist | 2 | 2 | 0 |
| celebrity_athletes(Brett_Favre,Jerry_Rice) | 1 | 1 | 0 |
| personal_trainer | 1 | 1 | 0 |
| va_doctor | 1 | 1 | 0 |
| posture_book_author | 1 | 1 | 0 |
| orthopedic_surgeon | 1 | 1 | 0 |
| pain_doctor | 1 | 1 | 0 |
| orthopedist | 1 | 1 | 0 |

## great_phrase (distinct 361)
| tag | all | discussion | reviews |
|---|---|---|---|
| I miss it when I am not | 1 | 0 | 1 |
| helping to propel you forward | 1 | 0 | 1 |
| It feels like you're wearing a tourniquet on your leg | 1 | 0 | 1 |
| It's like wearing a sock | 1 | 0 | 1 |
| string came out of knob | 1 | 0 | 1 |
| pinching the ham strings | 1 | 0 | 1 |
| my knee is the worst | 1 | 0 | 1 |
| Tightening it causes the plastic reinforcement to dig into the side of my knee | 1 | 0 | 1 |
| the knob is in the way of sleeping | 1 | 0 | 1 |
| quick twist of the micro-adjustment dial | 1 | 0 | 1 |
| they are running the clock out | 1 | 0 | 1 |
| bunching up behind my knee just like all the other sleeves I've tried | 1 | 0 | 1 |
| My knee didn't give out once | 1 | 0 | 1 |
| Miraculously, it does work | 1 | 0 | 1 |
| I’m pushing off the knee replacement as long as I can | 1 | 0 | 1 |
| I hunted for five days and I did not have any pain while hunting | 1 | 0 | 1 |
| Im unstoppable now on long hikes | 1 | 0 | 1 |
| keeping me going till I can get this dang thing fixed | 1 | 0 | 1 |
| hunt with vigor for seventeen days | 1 | 0 | 1 |
| the knee quickly makes me conscious of that | 1 | 0 | 1 |
| still want to be vital in the outdoors | 1 | 0 | 1 |
| Helps me make through hunting season then new knee | 1 | 0 | 1 |
| my knee was solid | 1 | 0 | 1 |
| brought the fun back into my downhills | 1 | 0 | 1 |
| the real test | 1 | 0 | 1 |