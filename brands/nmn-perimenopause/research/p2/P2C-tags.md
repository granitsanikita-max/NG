# P2C tags — discussion half of the customer data bank (problem: US women in perimenopause who are exhausted; no product)

Source file: `P2C-social.csv`, 567 rows. Counts made by script from the CSV on 2026-12-27. One row can carry several tags in one column, so column totals exceed row counts.

Three counts per tag: **All** = all 567 rows · **Peri stated** = the 166 rows tagged `perimenopause_stated` (her own words say she is in perimenopause) · **Stated+implied** = 196 rows (`perimenopause_stated` or `perimenopause_implied`). "NEW" = tag is not in TAGS.md; defined at the end.


## Buyer group (`buyer_group`) — 32 distinct tags, 567 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| peri_meno_community_unstated | 262 | 0 | 0 | NEW |
| perimenopause_stated | 166 | 166 | 166 |  |
| suspects_peri | 66 | 0 | 0 |  |
| works_kids_not_stated | 59 | 17 | 22 | NEW |
| anemia_low_ferritin | 30 | 9 | 12 |  |
| perimenopause_implied | 30 | 0 | 30 | NEW |
| menopause_or_post | 24 | 0 | 0 |  |
| adhd | 20 | 11 | 13 |  |
| athlete_or_gym | 19 | 5 | 5 |  |
| general_tired_adult | 18 | 0 | 0 | NEW |
| mom_work_not_stated | 18 | 5 | 6 | NEW |
| thyroid_condition | 15 | 5 | 6 |  |
| money_stated | 11 | 3 | 5 | NEW |
| working_mom | 10 | 1 | 1 |  |
| u38_or_near | 9 | 2 | 2 | NEW |
| under_38 | 9 | 1 | 2 |  |
| surgical_or_medical_menopause | 8 | 2 | 3 | NEW |
| long_covid_or_cfs | 6 | 3 | 3 |  |
| glp1_user | 4 | 1 | 1 |  |
| cannot_take_hrt | 3 | 1 | 2 | NEW |
| faith_stated | 3 | 2 | 3 | NEW |
| over_60 | 3 | 0 | 0 |  |
| fibro | 2 | 1 | 1 | NEW |
| money_tight | 2 | 1 | 1 | NEW |
| b12_deficiency | 1 | 1 | 1 | NEW |
| lc_suspected | 1 | 0 | 0 | NEW |
| man | 1 | 0 | 0 |  |
| ms | 1 | 1 | 1 | NEW |
| no_doctor_access | 1 | 0 | 0 | NEW |
| no_insurance | 1 | 0 | 0 | NEW |
| physician | 1 | 0 | 0 | NEW |
| shift_worker | 1 | 1 | 1 |  |

## Awareness level (sec/5) (`awareness`) — 3 distinct tags, 567 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| problem | 290 | 91 | 110 |  |
| solution | 253 | 71 | 80 |  |
| product | 24 | 4 | 6 |  |

## Pain (`pain`) — 39 distinct tags, 520 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| exhausted_all_day | 378 | 101 | 120 |  |
| brain_fog | 143 | 64 | 72 |  |
| insomnia_or_3am_wake | 111 | 50 | 55 |  |
| night_sweats_hot_flashes | 68 | 34 | 41 |  |
| heavy_or_irregular_periods | 66 | 28 | 36 |  |
| anxiety | 56 | 26 | 33 |  |
| joint_or_muscle_aches | 52 | 24 | 28 |  |
| dismissed_by_doctor | 51 | 21 | 26 |  |
| rage_or_mood | 49 | 31 | 33 |  |
| bloodwork_normal | 47 | 8 | 12 |  |
| cant_function_at_work | 47 | 14 | 18 |  |
| depression_flat | 41 | 21 | 24 |  |
| wake_unrefreshed | 41 | 7 | 9 |  |
| weight_gain | 28 | 18 | 19 |  |
| no_motivation | 27 | 9 | 9 | NEW |
| dizziness_or_vertigo | 22 | 11 | 16 | NEW |
| not_myself | 22 | 7 | 10 |  |
| memory_loss | 21 | 9 | 11 | NEW |
| headaches_or_migraines | 20 | 13 | 13 | NEW |
| heart_palpitations | 19 | 11 | 13 |  |
| need_naps | 19 | 5 | 5 |  |
| sleeping_all_the_time | 19 | 2 | 4 | NEW |
| gut_or_nausea | 17 | 8 | 12 | NEW |
| sudden_crashing_fatigue | 17 | 3 | 6 | NEW |
| afternoon_crash | 15 | 2 | 3 |  |
| dry_skin_or_eyes | 14 | 9 | 9 | NEW |
| hair_loss | 14 | 4 | 7 |  |
| low_libido | 14 | 7 | 7 |  |
| no_energy_for_kids_or_partner | 14 | 3 | 4 |  |
| cant_exercise_or_recover | 13 | 6 | 6 |  |
| muscle_weakness | 13 | 4 | 6 | NEW |
| worse_before_or_during_period | 13 | 5 | 9 | NEW |
| cancel_plans_or_withdraw | 12 | 6 | 6 | NEW |
| cant_keep_up_with_house_or_chores | 12 | 4 | 4 | NEW |
| felt_like_dying_or_seriously_ill | 11 | 8 | 8 | NEW |
| cant_concentrate | 10 | 3 | 4 | NEW |
| heavy_limbs_or_body | 10 | 1 | 3 | NEW |
| forget_words | 7 | 2 | 2 |  |
| relying_on_caffeine | 3 | 0 | 0 |  |

## Desire (`desire`) — 13 distinct tags, 40 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| energy_back | 8 | 0 | 0 |  |
| feel_like_myself | 8 | 3 | 5 |  |
| know_it_ends | 5 | 1 | 1 | NEW |
| natural_not_hormones | 5 | 1 | 2 |  |
| one_simple_thing | 5 | 0 | 0 |  |
| exercise_again | 3 | 1 | 1 |  |
| answer_or_diagnosis | 2 | 1 | 1 | NEW |
| function_normally | 2 | 1 | 1 | NEW |
| get_through_workday | 2 | 1 | 1 |  |
| be_believed | 1 | 1 | 1 |  |
| be_present_for_family | 1 | 0 | 0 |  |
| not_be_alone | 1 | 1 | 1 | NEW |
| sleep_through | 1 | 1 | 1 |  |

## Need (`need`) — 1 distinct tags, 1 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| protect_brain_heart_and_bones | 1 | 0 | 0 | NEW |

## Objection (`objection`) — 23 distinct tags, 56 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| side_effects | 19 | 6 | 7 |  |
| no_effect | 8 | 1 | 1 |  |
| afraid_of_hormones | 5 | 1 | 2 | NEW |
| takes_too_long | 4 | 0 | 0 |  |
| doctor_wont_prescribe_or_no_access | 3 | 1 | 1 | NEW |
| price | 3 | 1 | 1 |  |
| refuses_hrt | 3 | 0 | 1 | NEW |
| hype_or_influencer_scam | 2 | 0 | 0 |  |
| overwhelmed_by_options | 2 | 1 | 2 | NEW |
| blood_draws | 1 | 1 | 1 | NEW |
| cannot_afford_doctor | 1 | 0 | 0 | NEW |
| fear_of_long_term_medication | 1 | 1 | 1 | NEW |
| fear_of_sleep_aid_addiction | 1 | 1 | 1 | NEW |
| insurance_stopped_covering_it | 1 | 1 | 1 | NEW |
| insurance_wont_cover | 1 | 0 | 0 | NEW |
| interacts_with_meds_or_hrt | 1 | 1 | 1 |  |
| never_offered_hrt | 1 | 1 | 1 | NEW |
| not_eligible_for_hrt | 1 | 0 | 0 | NEW |
| patch_not_absorbing | 1 | 0 | 0 | NEW |
| prefers_no_medical_intervention | 1 | 1 | 1 | NEW |
| safety | 1 | 1 | 1 | NEW |
| too_many_pills | 1 | 0 | 0 |  |
| wears_off | 1 | 0 | 0 |  |

## Solution she has tried or is on (`failed_solution`) — 70 distinct tags, 238 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| hrt | 89 | 27 | 31 |  |
| blood_tests | 27 | 3 | 3 | NEW |
| exercise | 27 | 6 | 9 |  |
| diet_change | 24 | 7 | 10 |  |
| progesterone | 23 | 8 | 8 | NEW |
| iron | 18 | 1 | 3 |  |
| birth_control | 16 | 9 | 10 | NEW |
| estrogen | 14 | 6 | 6 | NEW |
| more_sleep | 12 | 1 | 2 |  |
| vitamin_d | 12 | 0 | 0 |  |
| coffee_energy_drinks | 11 | 0 | 1 |  |
| magnesium | 11 | 3 | 3 |  |
| antidepressant | 9 | 5 | 7 |  |
| b_vitamins | 9 | 0 | 1 | NEW |
| supplements_unspecified | 9 | 3 | 3 | NEW |
| thyroid_med | 9 | 0 | 0 |  |
| strength_training | 8 | 3 | 3 | NEW |
| creatine | 7 | 1 | 1 |  |
| testosterone | 7 | 0 | 0 | NEW |
| doctor_visit | 6 | 3 | 3 |  |
| hydration | 6 | 0 | 0 | NEW |
| b12 | 5 | 0 | 0 | NEW |
| functional_or_naturopath | 5 | 0 | 0 | NEW |
| glp1 | 5 | 1 | 1 | NEW |
| quit_alcohol | 5 | 2 | 2 | NEW |
| sleep_aid | 5 | 3 | 3 |  |
| adhd_med | 4 | 2 | 2 |  |
| cut_sugar_or_carbs | 4 | 2 | 2 | NEW |
| iud | 4 | 0 | 1 | NEW |
| iv_or_shots | 4 | 1 | 2 |  |
| multivitamin | 4 | 0 | 0 |  |
| sleep_study_or_cpap | 4 | 0 | 0 | NEW |
| hysterectomy_or_ablation | 3 | 1 | 1 | NEW |
| melatonin | 3 | 2 | 2 | NEW |
| ashwagandha | 2 | 0 | 0 |  |
| estroven | 2 | 1 | 1 | NEW |
| meditation_or_yoga | 2 | 1 | 1 | NEW |
| rest_or_pacing | 2 | 1 | 1 | NEW |
| telehealth_clinic | 2 | 0 | 0 | NEW |
| therapy | 2 | 1 | 2 |  |
| acupuncture | 1 | 0 | 0 | NEW |
| anxiety_med | 1 | 1 | 1 | NEW |
| b_vitamin_injection | 1 | 0 | 0 | NEW |
| beet_chews | 1 | 0 | 0 | NEW |
| beta_blocker | 1 | 0 | 1 | NEW |
| boron | 1 | 0 | 0 | NEW |
| chasteberry | 1 | 0 | 1 | NEW |
| collagen | 1 | 0 | 0 | NEW |
| dhea | 1 | 0 | 0 | NEW |
| fasting | 1 | 1 | 1 | NEW |
| hormone_test_kit | 1 | 1 | 1 | NEW |
| inito_hormone_monitor | 1 | 0 | 0 | NEW |
| iron_infusion | 1 | 1 | 1 | NEW |
| low_dose_naltrexone | 1 | 1 | 1 | NEW |
| menopause_blend | 1 | 0 | 0 |  |
| mindset | 1 | 1 | 1 | NEW |
| mouth_guard | 1 | 0 | 0 | NEW |
| nmn | 1 | 0 | 0 |  |
| norethindrone | 1 | 0 | 0 | NEW |
| nr_or_nad | 1 | 0 | 0 |  |
| otc_meds | 1 | 0 | 0 | NEW |
| placenta_injections | 1 | 0 | 0 | NEW |
| prevagen | 1 | 0 | 0 | NEW |
| primal_queen | 1 | 0 | 0 | NEW |
| provitalize | 1 | 0 | 0 | NEW |
| quit_caffeine | 1 | 1 | 1 | NEW |
| shower_or_cold_water | 1 | 1 | 1 | NEW |
| turmeric | 1 | 0 | 0 | NEW |
| valerian | 1 | 0 | 1 | NEW |
| zinc | 1 | 0 | 0 | NEW |

## Outcome of a tried solution (overall) (`belief`) — 6 distinct tags, 238 rows carry at least one

One tag per tried solution whose result she states.

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| outcome_no_difference | 84 | 19 | 21 |  |
| outcome_worked | 80 | 20 | 22 |  |
| outcome_unsure | 63 | 18 | 24 |  |
| outcome_partly_worked | 42 | 13 | 16 | NEW |
| outcome_worse | 17 | 4 | 5 |  |
| outcome_stopped | 11 | 5 | 5 |  |

## Outcome per solution (`belief`) — 150 distinct tags, 238 rows carry at least one

Format `tried_<solution>_<outcome>`. Outcomes: worked · partly_worked · no_difference · worse · stopped · unsure (just started / result not stated).

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| tried_hrt_no_difference | 27 | 4 | 5 | NEW |
| tried_blood_tests_no_difference | 21 | 3 | 3 | NEW |
| tried_hrt_worked | 20 | 8 | 8 | NEW |
| tried_hrt_partly_worked | 19 | 5 | 7 | NEW |
| tried_exercise_no_difference | 17 | 1 | 3 | NEW |
| tried_hrt_unsure | 17 | 7 | 8 | NEW |
| tried_diet_change_no_difference | 14 | 2 | 3 | NEW |
| tried_more_sleep_no_difference | 11 | 1 | 2 | NEW |
| tried_progesterone_worse | 10 | 2 | 2 | NEW |
| tried_estrogen_worked | 9 | 4 | 4 | NEW |
| tried_progesterone_worked | 8 | 4 | 4 | NEW |
| tried_supplements_unspecified_no_difference | 8 | 3 | 3 | NEW |
| tried_coffee_energy_drinks_no_difference | 6 | 0 | 0 | NEW |
| tried_hrt_stopped | 6 | 3 | 3 | NEW |
| tried_iron_no_difference | 6 | 0 | 0 | NEW |
| tried_iron_worked | 6 | 0 | 1 | NEW |
| tried_birth_control_unsure | 5 | 3 | 4 | NEW |
| tried_magnesium_worked | 5 | 0 | 0 | NEW |
| tried_testosterone_worked | 5 | 0 | 0 | NEW |
| tried_vitamin_d_no_difference | 5 | 0 | 0 | NEW |
| tried_vitamin_d_worked | 5 | 0 | 0 | NEW |
| tried_antidepressant_no_difference | 4 | 2 | 2 | NEW |
| tried_antidepressant_unsure | 4 | 2 | 4 | NEW |
| tried_blood_tests_worked | 4 | 0 | 0 | NEW |
| tried_creatine_unsure | 4 | 1 | 1 | NEW |
| tried_diet_change_unsure | 4 | 0 | 2 | NEW |
| tried_doctor_visit_no_difference | 4 | 2 | 2 | NEW |
| tried_exercise_partly_worked | 4 | 3 | 3 | NEW |
| tried_functional_or_naturopath_no_difference | 4 | 0 | 0 | NEW |
| tried_quit_alcohol_no_difference | 4 | 1 | 1 | NEW |
| tried_b_vitamins_no_difference | 3 | 0 | 0 | NEW |
| tried_b_vitamins_worked | 3 | 0 | 0 | NEW |
| tried_birth_control_partly_worked | 3 | 1 | 1 | NEW |
| tried_birth_control_worse | 3 | 1 | 1 | NEW |
| tried_creatine_worked | 3 | 0 | 0 | NEW |
| tried_diet_change_partly_worked | 3 | 3 | 3 | NEW |
| tried_diet_change_worked | 3 | 2 | 2 | NEW |
| tried_exercise_worked | 3 | 1 | 1 | NEW |
| tried_glp1_worked | 3 | 1 | 1 | NEW |
| tried_hydration_no_difference | 3 | 0 | 0 | NEW |
| tried_hysterectomy_or_ablation_worked | 3 | 1 | 1 | NEW |
| tried_iron_partly_worked | 3 | 0 | 1 | NEW |
| tried_iv_or_shots_worked | 3 | 1 | 2 | NEW |
| tried_multivitamin_unsure | 3 | 0 | 0 | NEW |
| tried_progesterone_unsure | 3 | 1 | 1 | NEW |
| tried_sleep_study_or_cpap_unsure | 3 | 0 | 0 | NEW |
| tried_strength_training_partly_worked | 3 | 2 | 2 | NEW |
| tried_strength_training_unsure | 3 | 1 | 1 | NEW |
| tried_thyroid_med_partly_worked | 3 | 0 | 0 | NEW |
| tried_adhd_med_partly_worked | 2 | 0 | 0 | NEW |
| tried_b12_no_difference | 2 | 0 | 0 | NEW |
| tried_b12_worked | 2 | 0 | 0 | NEW |
| tried_birth_control_no_difference | 2 | 2 | 2 | NEW |
| tried_birth_control_worked | 2 | 2 | 2 | NEW |
| tried_blood_tests_unsure | 2 | 0 | 0 | NEW |
| tried_coffee_energy_drinks_unsure | 2 | 0 | 1 | NEW |
| tried_cut_sugar_or_carbs_partly_worked | 2 | 1 | 1 | NEW |
| tried_estrogen_no_difference | 2 | 1 | 1 | NEW |
| tried_estrogen_unsure | 2 | 1 | 1 | NEW |
| tried_estroven_unsure | 2 | 1 | 1 | NEW |
| tried_exercise_unsure | 2 | 0 | 1 | NEW |
| tried_glp1_unsure | 2 | 0 | 0 | NEW |
| tried_hrt_worse | 2 | 0 | 0 | NEW |
| tried_hydration_unsure | 2 | 0 | 0 | NEW |
| tried_iron_unsure | 2 | 1 | 1 | NEW |
| tried_iud_worked | 2 | 0 | 0 | NEW |
| tried_magnesium_no_difference | 2 | 2 | 2 | NEW |
| tried_magnesium_partly_worked | 2 | 1 | 1 | NEW |
| tried_magnesium_unsure | 2 | 0 | 0 | NEW |
| tried_meditation_or_yoga_no_difference | 2 | 1 | 1 | NEW |
| tried_progesterone_no_difference | 2 | 1 | 1 | NEW |
| tried_rest_or_pacing_unsure | 2 | 1 | 1 | NEW |
| tried_sleep_aid_no_difference | 2 | 0 | 0 | NEW |
| tried_strength_training_no_difference | 2 | 0 | 0 | NEW |
| tried_telehealth_clinic_worked | 2 | 0 | 0 | NEW |
| tried_thyroid_med_no_difference | 2 | 0 | 0 | NEW |
| tried_thyroid_med_unsure | 2 | 0 | 0 | NEW |
| tried_thyroid_med_worked | 2 | 0 | 0 | NEW |
| tried_acupuncture_no_difference | 1 | 0 | 0 | NEW |
| tried_adhd_med_no_difference | 1 | 1 | 1 | NEW |
| tried_adhd_med_stopped | 1 | 1 | 1 | NEW |
| tried_antidepressant_stopped | 1 | 1 | 1 | NEW |
| tried_anxiety_med_no_difference | 1 | 1 | 1 | NEW |
| tried_ashwagandha_unsure | 1 | 0 | 0 | NEW |
| tried_ashwagandha_worked | 1 | 0 | 0 | NEW |
| tried_b12_unsure | 1 | 0 | 0 | NEW |
| tried_b_vitamin_injection_unsure | 1 | 0 | 0 | NEW |
| tried_b_vitamins_partly_worked | 1 | 0 | 0 | NEW |
| tried_b_vitamins_stopped | 1 | 0 | 0 | NEW |
| tried_b_vitamins_unsure | 1 | 0 | 1 | NEW |
| tried_beet_chews_worked | 1 | 0 | 0 | NEW |
| tried_beta_blocker_unsure | 1 | 0 | 1 | NEW |
| tried_birth_control_stopped | 1 | 0 | 0 | NEW |
| tried_boron_no_difference | 1 | 0 | 0 | NEW |
| tried_chasteberry_unsure | 1 | 0 | 1 | NEW |
| tried_coffee_energy_drinks_partly_worked | 1 | 0 | 0 | NEW |
| tried_coffee_energy_drinks_worked | 1 | 0 | 0 | NEW |
| tried_coffee_energy_drinks_worse | 1 | 0 | 0 | NEW |
| tried_collagen_unsure | 1 | 0 | 0 | NEW |
| tried_cut_sugar_or_carbs_no_difference | 1 | 1 | 1 | NEW |
| tried_cut_sugar_or_carbs_worked | 1 | 0 | 0 | NEW |
| tried_dhea_unsure | 1 | 0 | 0 | NEW |
| tried_doctor_visit_unsure | 1 | 0 | 0 | NEW |
| tried_doctor_visit_worked | 1 | 1 | 1 | NEW |
| tried_estrogen_partly_worked | 1 | 0 | 0 | NEW |
| tried_exercise_worse | 1 | 1 | 1 | NEW |
| tried_fasting_partly_worked | 1 | 1 | 1 | NEW |
| tried_functional_or_naturopath_unsure | 1 | 0 | 0 | NEW |
| tried_hormone_test_kit_no_difference | 1 | 1 | 1 | NEW |
| tried_hydration_worked | 1 | 0 | 0 | NEW |
| tried_inito_hormone_monitor_worked | 1 | 0 | 0 | NEW |
| tried_iron_infusion_worked | 1 | 1 | 1 | NEW |
| tried_iron_stopped | 1 | 0 | 0 | NEW |
| tried_iud_unsure | 1 | 0 | 0 | NEW |
| tried_iud_worse | 1 | 0 | 1 | NEW |
| tried_iv_or_shots_unsure | 1 | 0 | 0 | NEW |
| tried_low_dose_naltrexone_worked | 1 | 1 | 1 | NEW |
| tried_melatonin_no_difference | 1 | 1 | 1 | NEW |
| tried_melatonin_partly_worked | 1 | 1 | 1 | NEW |
| tried_melatonin_worked | 1 | 0 | 0 | NEW |
| tried_menopause_blend_worked | 1 | 0 | 0 | NEW |
| tried_mindset_worked | 1 | 1 | 1 | NEW |
| tried_more_sleep_unsure | 1 | 0 | 0 | NEW |
| tried_mouth_guard_worked | 1 | 0 | 0 | NEW |
| tried_multivitamin_no_difference | 1 | 0 | 0 | NEW |
| tried_nmn_worked | 1 | 0 | 0 | NEW |
| tried_norethindrone_worked | 1 | 0 | 0 | NEW |
| tried_nr_or_nad_worked | 1 | 0 | 0 | NEW |
| tried_otc_meds_worked | 1 | 0 | 0 | NEW |
| tried_placenta_injections_worked | 1 | 0 | 0 | NEW |
| tried_prevagen_worked | 1 | 0 | 0 | NEW |
| tried_primal_queen_worked | 1 | 0 | 0 | NEW |
| tried_provitalize_worked | 1 | 0 | 0 | NEW |
| tried_quit_alcohol_partly_worked | 1 | 1 | 1 | NEW |
| tried_quit_caffeine_worked | 1 | 1 | 1 | NEW |
| tried_shower_or_cold_water_partly_worked | 1 | 1 | 1 | NEW |
| tried_sleep_aid_partly_worked | 1 | 1 | 1 | NEW |
| tried_sleep_aid_unsure | 1 | 1 | 1 | NEW |
| tried_sleep_aid_worked | 1 | 1 | 1 | NEW |
| tried_sleep_study_or_cpap_no_difference | 1 | 0 | 0 | NEW |
| tried_supplements_unspecified_unsure | 1 | 0 | 0 | NEW |
| tried_testosterone_partly_worked | 1 | 0 | 0 | NEW |
| tried_testosterone_unsure | 1 | 0 | 0 | NEW |
| tried_therapy_partly_worked | 1 | 1 | 1 | NEW |
| tried_therapy_worked | 1 | 0 | 1 | NEW |
| tried_turmeric_worked | 1 | 0 | 0 | NEW |
| tried_valerian_unsure | 1 | 0 | 1 | NEW |
| tried_vitamin_d_stopped | 1 | 0 | 0 | NEW |
| tried_vitamin_d_unsure | 1 | 0 | 0 | NEW |
| tried_zinc_no_difference | 1 | 0 | 0 | NEW |

## Belief about the cause (`belief`) — 26 distinct tags, 119 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| doctors_dont_get_it | 25 | 10 | 12 |  |
| its_iron | 18 | 5 | 7 |  |
| hormones_cause_it | 11 | 6 | 6 |  |
| hrt_fixes_it | 10 | 3 | 3 |  |
| its_kids_work_life_load | 10 | 0 | 0 | NEW |
| its_vitamin_deficiency | 9 | 1 | 1 | NEW |
| its_thyroid | 8 | 2 | 3 |  |
| its_stress_or_burnout | 7 | 4 | 4 |  |
| perimenopause_is_the_cause | 6 | 3 | 4 | NEW |
| does_not_know_cause | 5 | 0 | 0 | NEW |
| its_blood_sugar_or_diet | 5 | 1 | 1 | NEW |
| its_poor_sleep | 5 | 1 | 1 | NEW |
| its_low_estrogen | 4 | 1 | 1 | NEW |
| its_sleep_apnea | 4 | 0 | 0 | NEW |
| its_adhd | 2 | 0 | 2 | NEW |
| its_alcohol | 2 | 0 | 0 | NEW |
| its_just_age | 2 | 1 | 1 |  |
| its_low_testosterone | 2 | 0 | 0 | NEW |
| maybe_im_just_lazy | 2 | 0 | 0 | NEW |
| supplements_are_scams | 2 | 0 | 0 |  |
| told_its_normal | 2 | 1 | 1 | NEW |
| fears_serious_illness | 1 | 0 | 0 | NEW |
| hormone_labs_dont_show_peri | 1 | 0 | 0 | NEW |
| its_adrenal_or_cortisol | 1 | 1 | 1 | NEW |
| its_inflammation | 1 | 0 | 0 | NEW |
| its_medication_side_effect | 1 | 0 | 0 | NEW |

## Emotional state (`emotional_state`) — 27 distinct tags, 210 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| fear | 31 | 13 | 16 | NEW |
| relief | 28 | 14 | 18 | NEW |
| desperation | 26 | 7 | 7 | NEW |
| frustration | 24 | 9 | 10 | NEW |
| confusion | 21 | 4 | 4 | NEW |
| despair | 21 | 9 | 11 | NEW |
| anger | 15 | 4 | 6 | NEW |
| grief | 14 | 5 | 8 | NEW |
| hope | 10 | 3 | 4 | NEW |
| shame | 9 | 2 | 3 | NEW |
| validation | 8 | 4 | 4 | NEW |
| guilt | 7 | 0 | 0 | NEW |
| loneliness | 5 | 3 | 3 | NEW |
| regret | 5 | 2 | 2 | NEW |
| resignation | 5 | 0 | 0 | NEW |
| acceptance | 4 | 3 | 3 | NEW |
| overwhelm | 4 | 0 | 0 | NEW |
| apathy | 3 | 0 | 0 | NEW |
| defeated | 3 | 1 | 1 | NEW |
| hopelessness | 3 | 3 | 3 | NEW |
| resentment | 3 | 0 | 0 | NEW |
| self_doubt | 3 | 0 | 0 | NEW |
| hurt_by_partner | 2 | 0 | 1 | NEW |
| humor | 1 | 0 | 0 | NEW |
| misery | 1 | 1 | 1 | NEW |
| sadness | 1 | 1 | 1 | NEW |
| skepticism | 1 | 0 | 1 | NEW |

## Authority she names (trusts or distrusts) (`authority`) — 31 distinct tags, 55 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| distrusts_doctors | 19 | 6 | 10 | NEW |
| her_doctor | 8 | 2 | 3 | NEW |
| distrusts_gyno | 4 | 1 | 1 | NEW |
| distrusts_male_doctor | 2 | 1 | 1 | NEW |
| distrusts_male_gyno | 2 | 1 | 1 | NEW |
| distrusts_pcp | 2 | 1 | 1 | NEW |
| husband_dismisses | 2 | 0 | 1 | NEW |
| pcp | 2 | 1 | 1 | NEW |
| pharmacist | 2 | 0 | 1 | NEW |
| angie_hot_and_flashy | 1 | 1 | 1 | NEW |
| considering_midi_health | 1 | 0 | 0 | NEW |
| creator_videos | 1 | 0 | 0 | NEW |
| distrusts_family_doctor | 1 | 1 | 1 | NEW |
| distrusts_gp | 1 | 0 | 0 | NEW |
| distrusts_np | 1 | 1 | 1 | NEW |
| distrusts_specialists | 1 | 0 | 0 | NEW |
| endocrinologist | 1 | 1 | 1 | NEW |
| friend | 1 | 1 | 1 |  |
| functional_or_naturopath | 1 | 0 | 0 | NEW |
| her_provider | 1 | 0 | 0 | NEW |
| husband_misreads | 1 | 0 | 0 | NEW |
| menopause_doctor | 1 | 0 | 0 | NEW |
| menopause_specialist | 1 | 1 | 1 |  |
| midi_health | 1 | 0 | 1 | NEW |
| moms_community | 1 | 1 | 1 | NEW |
| nurse | 1 | 0 | 0 | NEW |
| physician | 1 | 0 | 0 | NEW |
| reddit_peers | 1 | 0 | 0 |  |
| winona | 1 | 0 | 0 | NEW |
| womens_health_service | 1 | 1 | 1 | NEW |
| youtube_women_doctors | 1 | 1 | 1 | NEW |

## Misconception (`misconception`) — 37 distinct tags, 43 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| misattributed_to_peri | 6 | 0 | 1 | NEW |
| thought_it_was_chronic_fatigue | 2 | 0 | 0 | NEW |
| assumed_exhaustion_was_her_new_normal | 1 | 0 | 0 | NEW |
| attributed_it_to_the_pandemic_and_being_at_home | 1 | 1 | 1 | NEW |
| believed_she_had_every_disease_in_the_book | 1 | 1 | 1 | NEW |
| chronic_illness_gives_the_same_symptoms | 1 | 0 | 0 | NEW |
| convinced_she_has_early_onset_dementia | 1 | 0 | 0 | NEW |
| dismissed_as_anxiety | 1 | 0 | 0 | NEW |
| doctor_told_her_peri_is_a_myth | 1 | 0 | 0 | NEW |
| doctors_put_post_viral_fatigue_down_to_perimenopause | 1 | 1 | 1 | NEW |
| expected_only_hot_flashes_and_dryness | 1 | 1 | 1 | NEW |
| had_never_even_heard_of_perimenopause | 1 | 0 | 0 | NEW |
| had_never_heard_of_perimenopause_until_her_gp_visit | 1 | 0 | 0 | NEW |
| had_no_clue_what_was_happening | 1 | 0 | 1 | NEW |
| had_no_idea_it_was_perimenopause_for_two_years | 1 | 1 | 1 | NEW |
| nobody_connected_it_to_perimenopause | 1 | 0 | 1 | NEW |
| nobody_told_her_about_menopause_or_perimenopause | 1 | 0 | 0 | NEW |
| pcp_told_her_early_peri_does_not_exist | 1 | 0 | 0 | NEW |
| put_it_down_to_her_underactive_thyroid | 1 | 0 | 1 | NEW |
| symptoms_overlap_with_her_fibromyalgia | 1 | 0 | 0 | NEW |
| symptoms_overlap_with_her_ms | 1 | 1 | 1 | NEW |
| thought_her_adhd_medication_had_stopped_working | 1 | 1 | 1 | NEW |
| thought_her_anxiety_medicine_was_the_problem | 1 | 1 | 1 | NEW |
| thought_it_was_a_chronic_virus | 1 | 1 | 1 | NEW |
| thought_it_was_dementia | 1 | 1 | 1 | NEW |
| thought_it_was_early_dementia | 1 | 1 | 1 | NEW |
| thought_it_was_just_getting_older | 1 | 1 | 1 | NEW |
| thought_it_was_mostly_stress_and_bad_sleep_habits | 1 | 0 | 0 | NEW |
| thought_it_was_stress_and_grief | 1 | 1 | 1 | NEW |
| thought_she_was_losing_her_mind | 1 | 1 | 1 | NEW |
| thought_something_else_was_wrong_on_top_of_perimenopause | 1 | 1 | 1 | NEW |
| thought_the_pandemic_caused_her_anxiety | 1 | 1 | 1 | NEW |
| took_ten_years_to_learn_her_symptoms_were_perimenopause | 1 | 1 | 1 | NEW |
| was_never_educated_about_perimenopause | 1 | 0 | 1 | NEW |
| was_not_prepared | 1 | 1 | 1 | NEW |
| was_sure_she_was_perimenopausal | 1 | 0 | 0 | NEW |
| was_unaware_perimenopause_brain_fog_was_a_thing | 1 | 0 | 1 | NEW |

## Trigger (concrete moment) (`trigger`) — 108 distinct tags, 108 rows carry at least one

Free-form by design: each tag is one concrete moment in her words, so almost every tag has a count of 1. They are grouped and ranked in P2C-notes.md section (g).

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| a_registered_nurse_who_had_no_clue_it_was_perimenopause | 1 | 1 | 1 | NEW |
| all_bloodwork_came_back_normal_so_they_blamed_hormone_changes | 1 | 0 | 0 | NEW |
| awake_since_2am_again | 1 | 0 | 0 | NEW |
| begged_her_gyno_for_relief_but_everything_was_normal | 1 | 0 | 0 | NEW |
| blood_check_showed_very_low_iron | 1 | 0 | 0 | NEW |
| blood_test_results_suggested_she_was_not_in_perimenopause_yet | 1 | 0 | 0 | NEW |
| blood_work_came_back_all_normal | 1 | 0 | 0 | NEW |
| bloodwork_came_back_normal | 1 | 0 | 0 | NEW |
| broke_down_in_her_doctors_appointment | 1 | 0 | 0 | NEW |
| browsing_a_bookstore_wore_her_out | 1 | 0 | 0 | NEW |
| cannot_get_up_for_work_each_day_anymore | 1 | 0 | 0 | NEW |
| cannot_keep_her_eyes_open_at_dinner_time | 1 | 0 | 0 | NEW |
| cardiologist_shrugged_off_her_tachycardia | 1 | 1 | 1 | NEW |
| changed_her_job_and_lifestyle_to_try_to_cope | 1 | 1 | 1 | NEW |
| collapsed_due_to_her_b12_deficiency | 1 | 1 | 1 | NEW |
| collapsed_one_day_and_stopped_working | 1 | 1 | 1 | NEW |
| constipation_and_brain_fog_were_the_last_straw_so_she_saw_a_specialist | 1 | 1 | 1 | NEW |
| could_not_get_a_simple_sentence_out | 1 | 0 | 0 | NEW |
| could_not_think_of_the_word_volcano_and_had_to_describe_it | 1 | 0 | 0 | NEW |
| did_some_yard_work_and_paid_for_it_big_time | 1 | 1 | 1 | NEW |
| doc_said_too_early_for_menopause_and_peri_is_a_myth | 1 | 0 | 0 | NEW |
| doctor_found_type_2_diabetes | 1 | 0 | 0 | NEW |
| doctor_immediately_said_these_are_perimenopause_symptoms | 1 | 1 | 1 | NEW |
| doctor_said_her_antidepressants_must_have_stopped_working | 1 | 1 | 1 | NEW |
| doctor_said_her_extreme_fatigue_is_all_in_her_head | 1 | 0 | 0 | NEW |
| doctor_said_no_way_at_40_she_is_too_young | 1 | 0 | 0 | NEW |
| doctor_said_she_is_too_young_for_perimenopause | 1 | 0 | 0 | NEW |
| done_after_five_hours_of_computer_work_and_one_board_game_with_6_year_olds | 1 | 0 | 0 | NEW |
| dr_dismissed_it_because_she_was_too_young_for_perimenopause | 1 | 1 | 1 | NEW |
| ended_up_at_the_clinic_with_chest_pain | 1 | 1 | 1 | NEW |
| ended_up_in_the_er_with_palpitations_and_nothing_was_wrong | 1 | 0 | 0 | NEW |
| endocrinologist_and_cardiologist_acted_like_she_was_imagining_it | 1 | 0 | 0 | NEW |
| every_test_came_back_normal_for_2_years | 1 | 1 | 1 | NEW |
| fatigue_now_starting_to_affect_her_job | 1 | 0 | 0 | NEW |
| fatigued_by_2pm_just_when_family_time_starts | 1 | 0 | 0 | NEW |
| fell_asleep_at_her_desk_then_took_5_weeks_sick_leave_and_was_put_on_a_performance_improvement_plan | 1 | 1 | 1 | NEW |
| felt_she_would_collapse_this_weekend | 1 | 0 | 1 | NEW |
| female_pcp_said_there_is_no_such_thing_as_early_perimenopause_and_sent_her_back_to_gyno | 1 | 0 | 0 | NEW |
| ferritin_was_about_20_so_the_doctor_said_all_normal | 1 | 0 | 0 | NEW |
| fibroid_surgery_then_fatigue_took_over | 1 | 1 | 1 | NEW |
| found_out_estrogen_very_low_and_ferritin_not_optimal | 1 | 0 | 0 | NEW |
| found_out_she_was_severely_anemic | 1 | 1 | 1 | NEW |
| full_metabolic_panels_came_back_healthy | 1 | 0 | 0 | NEW |
| got_desperate_and_finally_took_the_hrt_she_had_been_scared_to_start | 1 | 0 | 1 | NEW |
| got_the_kids_off_to_school_at_7am_and_by_845_wanted_to_go_back_to_bed | 1 | 0 | 0 | NEW |
| gp_said_it_is_not_perimenopause_and_blood_work_came_back_normal_again | 1 | 0 | 0 | NEW |
| gp_visit_yesterday_was_the_first_time_she_heard_the_word | 1 | 0 | 0 | NEW |
| gynie_did_not_agree_she_is_in_perimenopause | 1 | 0 | 0 | NEW |
| gyno_fat_shamed_her | 1 | 1 | 1 | NEW |
| had_to_quit_her_job_and_later_was_in_bed_for_6_weeks | 1 | 0 | 1 | NEW |
| had_to_take_a_leave_of_absence_from_work | 1 | 0 | 0 | NEW |
| her_np_blew_her_off | 1 | 1 | 1 | NEW |
| her_teenagers_thought_she_had_dementia | 1 | 1 | 1 | NEW |
| hit_a_brick_wall_at_1pm_on_day_3_of_her_period | 1 | 0 | 0 | NEW |
| husband_asked_why_she_was_being_so_mean | 1 | 1 | 1 | NEW |
| husband_says_she_is_lazy_and_wasting_the_days_away | 1 | 0 | 0 | NEW |
| in_bed_by_noon_after_starting_work_at_9 | 1 | 1 | 1 | NEW |
| iron_was_8_and_her_doctor_did_not_bat_an_eye | 1 | 0 | 1 | NEW |
| kids_made_a_mess_and_all_she_can_do_is_lie_there | 1 | 1 | 1 | NEW |
| knocks_out_on_the_couch_as_soon_as_she_gets_home_from_work | 1 | 0 | 0 | NEW |
| last_nights_dishes_still_in_the_sink | 1 | 0 | 0 | NEW |
| late_to_work_after_sleeping_an_hour_post_school_dropoff | 1 | 1 | 1 | NEW |
| let_it_go_on_until_it_affected_her_work | 1 | 0 | 0 | NEW |
| lost_two_jobs_to_burnout_and_brain_fog | 1 | 0 | 0 | NEW |
| making_small_stupid_mistakes_at_work | 1 | 0 | 1 | NEW |
| male_doctor_looks_at_her_as_if_she_is_nuts | 1 | 0 | 0 | NEW |
| male_doctor_said_maybe_it_is_a_one_off | 1 | 0 | 1 | NEW |
| male_gynecologist_said_it_may_just_be_her_getting_old | 1 | 1 | 1 | NEW |
| middle_schooler_asks_why_she_is_so_tired_at_dinner_time | 1 | 0 | 0 | NEW |
| mind_went_blank_in_front_of_husband | 1 | 0 | 0 | NEW |
| missing_most_of_her_11_year_olds_games_because_she_cannot_move_after_work | 1 | 0 | 0 | NEW |
| napping_on_lunch_breaks_at_work | 1 | 1 | 1 | NEW |
| nearly_called_in_sick_afraid_she_could_not_make_the_long_drive | 1 | 0 | 0 | NEW |
| needs_a_rest_on_her_lunch_break_at_work_most_days | 1 | 0 | 0 | NEW |
| no_period_for_3_months | 1 | 1 | 1 | NEW |
| ob_ran_blood_work_and_said_her_estrogen_was_almost_non_existent | 1 | 0 | 0 | NEW |
| ob_said_she_is_too_young_to_be_having_perimenopause_symptoms | 1 | 0 | 0 | NEW |
| ordering_takeout_because_of_exhaustion | 1 | 0 | 0 | NEW |
| pain_specialist_said_elevated_crp_is_normal_in_perimenopause | 1 | 1 | 1 | NEW |
| pcp_and_gyn_said_yep_sounds_like_perimenopause_but_gave_no_guidance | 1 | 0 | 1 | NEW |
| pcp_ran_hormone_tests_and_said_she_is_not_in_perimenopause | 1 | 0 | 0 | NEW |
| physical_found_no_underlying_issues | 1 | 0 | 0 | NEW |
| planning_vacations_around_her_cycle | 1 | 1 | 1 | NEW |
| pushed_for_an_iron_test_and_it_came_back_slightly_low | 1 | 1 | 1 | NEW |
| putting_off_her_first_embryo_transfer_because_she_is_so_tired | 1 | 0 | 0 | NEW |
| rage_fit_one_afternoon_sent_her_back_to_the_doctor | 1 | 1 | 1 | NEW |
| realised_through_online_research_that_it_was_perimenopause | 1 | 1 | 1 | NEW |
| referred_to_a_neurologist_for_a_brain_mri | 1 | 0 | 0 | NEW |
| resigned_from_her_banking_and_finance_career | 1 | 1 | 1 | NEW |
| searched_crashing_fatigue_and_got_pages_on_perimenopause | 1 | 0 | 0 | NEW |
| shift_change_to_5am_starts_in_a_busy_medical_office | 1 | 1 | 1 | NEW |
| stops_mid_sentence_at_work_and_jokes_about_brain_fog | 1 | 0 | 0 | NEW |
| the_holidays_showed_her_how_far_she_has_fallen | 1 | 0 | 0 | NEW |
| thought_her_first_hot_flash_was_a_heart_attack | 1 | 0 | 1 | NEW |
| turned_away_from_blood_donation_for_low_hemoglobin | 1 | 0 | 0 | NEW |
| two_rounds_of_blood_work_said_she_is_not_premenopausal | 1 | 0 | 0 | NEW |
| unable_to_get_out_of_bed_right_now_because_she_feels_so_weak | 1 | 0 | 0 | NEW |
| video_made_her_realise_she_is_in_perimenopause | 1 | 1 | 1 | NEW |
| waited_2_5_months_for_a_gyn_appointment | 1 | 1 | 1 | NEW |
| waiting_on_another_blood_test_after_multiple_normal_ones | 1 | 0 | 0 | NEW |
| wants_to_lie_down_right_after_her_shower_for_work | 1 | 0 | 0 | NEW |
| was_thankful_for_the_covid_shutdown_because_of_her_exhaustion | 1 | 1 | 1 | NEW |
| went_back_to_her_gyno_twice_begging_for_a_dose_adjustment | 1 | 0 | 0 | NEW |
| went_to_her_doctor_with_fatigue_at_39_and_was_told_it_was_perimenopause | 1 | 0 | 0 | NEW |
| went_to_the_er_thinking_heart_attack_and_was_told_it_was_anxiety | 1 | 0 | 0 | NEW |
| went_to_the_er_with_heart_rate_177_and_all_labs_were_fine | 1 | 1 | 1 | NEW |
| woke_too_early_again_before_a_work_day | 1 | 1 | 1 | NEW |
| would_cry_if_she_cannot_sit_down_on_the_train_home | 1 | 0 | 0 | NEW |

## Solution the row is mainly about (`product_type`) (`product_type`) — 13 distinct tags, 47 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| hrt | 13 | 6 | 8 |  |
| iron_b12 | 13 | 1 | 3 |  |
| telehealth_hrt | 4 | 0 | 1 |  |
| creatine | 3 | 1 | 1 |  |
| magnesium | 3 | 0 | 0 |  |
| book | 2 | 1 | 1 |  |
| menopause_supplement | 2 | 1 | 1 |  |
| test_kit | 2 | 1 | 1 |  |
| caffeine_energy | 1 | 0 | 0 |  |
| nad_other | 1 | 0 | 0 |  |
| nmn | 1 | 0 | 0 |  |
| organ_supplement | 1 | 0 | 0 |  |
| other | 1 | 1 | 1 |  |

## Burned (`burned`) — 1 distinct tags, 17 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| yes | 17 | 3 | 3 |  |

## Gender signal (`gender_signal`) — 4 distinct tags, 567 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| women_community | 339 | 43 | 52 |  |
| woman | 307 | 166 | 196 |  |
| unknown | 18 | 0 | 0 |  |
| man | 1 | 0 | 0 |  |

## Age (her own words) (`age_signal`) — 49 distinct tags, 171 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| 45 | 13 | 9 | 9 | NEW |
| 48 | 13 | 8 | 8 | NEW |
| 44 | 12 | 5 | 5 | NEW |
| 49 | 12 | 6 | 6 | NEW |
| 46 | 10 | 2 | 2 | NEW |
| 40 | 9 | 4 | 4 | NEW |
| 42 | 9 | 4 | 6 | NEW |
| 50 | 9 | 6 | 7 | NEW |
| 41 | 8 | 4 | 4 | NEW |
| 39 | 7 | 2 | 2 | NEW |
| 43 | 5 | 4 | 4 | NEW |
| 47 | 5 | 4 | 5 | NEW |
| 52 | 5 | 3 | 3 | NEW |
| 54 | 4 | 2 | 2 | NEW |
| 38 | 3 | 0 | 0 | NEW |
| 40s | 3 | 2 | 2 | NEW |
| 51 | 3 | 2 | 3 | NEW |
| 53 | 3 | 2 | 3 | NEW |
| 37 | 2 | 0 | 0 | NEW |
| 55 | 2 | 0 | 0 | NEW |
| 61 | 2 | 0 | 0 | NEW |
| almost 49 | 2 | 2 | 2 | NEW |
| early 50s | 2 | 1 | 2 | NEW |
| late 30s | 2 | 1 | 1 | NEW |
| late 40s | 2 | 0 | 0 | NEW |
| 31 | 1 | 0 | 0 | NEW |
| 34 | 1 | 0 | 0 | NEW |
| 36 | 1 | 0 | 0 | NEW |
| 50 at onset | 1 | 1 | 1 | NEW |
| 56 | 1 | 1 | 1 | NEW |
| 57 | 1 | 1 | 1 | NEW |
| 58 | 1 | 1 | 1 | NEW |
| 66 | 1 | 0 | 0 | NEW |
| almost 40 | 1 | 1 | 1 | NEW |
| almost 41 | 1 | 1 | 1 | NEW |
| almost 42 | 1 | 0 | 0 | NEW |
| almost 43 | 1 | 0 | 0 | NEW |
| almost 45 | 1 | 0 | 0 | NEW |
| almost 47 | 1 | 0 | 0 | NEW |
| almost 48 | 1 | 1 | 1 | NEW |
| almost 50 | 1 | 1 | 1 | NEW |
| almost 51 | 1 | 1 | 1 | NEW |
| early 40s | 1 | 0 | 0 | NEW |
| early forties | 1 | 0 | 0 | NEW |
| going to be 45 | 1 | 0 | 0 | NEW |
| mid 40s | 1 | 0 | 0 | NEW |
| mid-40s | 1 | 0 | 0 | NEW |
| nearly 45 | 1 | 0 | 0 | NEW |
| turning 48 | 1 | 1 | 1 | NEW |

## Country (stated, or site is country-specific) (`country`) — 7 distinct tags, 76 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| US | 65 | 9 | 11 | NEW |
| GB | 3 | 0 | 0 | NEW |
| CA | 2 | 1 | 1 | NEW |
| JM | 2 | 2 | 2 | NEW |
| ZA | 2 | 0 | 0 | NEW |
| IN | 1 | 0 | 0 | NEW |
| KE | 1 | 1 | 1 | NEW |

## Source type (`source_type`) — 7 distinct tags, 567 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| youtube_comment | 193 | 118 | 134 |  |
| facebook | 166 | 27 | 28 |  |
| reddit | 117 | 9 | 15 |  |
| forum | 68 | 9 | 12 |  |
| other | 18 | 3 | 5 |  |
| x | 3 | 0 | 1 | NEW |
| trustpilot | 2 | 0 | 1 |  |

## Solidity (`solidity`) — 2 distinct tags, 567 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| VERBATIM | 442 | 157 | 178 | NEW |
| SNIPPET | 125 | 9 | 18 | NEW |

## Collected by (`collected_by`) — 7 distinct tags, 567 rows carry at least one

| Tag | All | Peri stated | Stated+implied | |
|---|---|---|---|---|
| P2C:playwright_public_watch_page_no_login | 193 | 118 | 134 | NEW |
| P2C:firecrawl_search_snippet | 122 | 9 | 17 | NEW |
| P2C:playwright_public_no_login | 122 | 22 | 23 | NEW |
| P2C:curl_public_page | 66 | 10 | 12 | NEW |
| P2C:reused_from_C_playwright_public_no_login | 44 | 5 | 5 | NEW |
| P2C:public_comments_api | 17 | 2 | 4 | NEW |
| P2C:reused_from_C_firecrawl_search_snippet | 3 | 0 | 1 | NEW |

## New tags — meaning and count

Tags below are not in TAGS.md. Where no definition is written, the tag is self-describing: for `failed_solution` it is the plain name of the thing she tried; for `emotional_state` it is the emotion word her quote supports; for `trigger` and `misconception` it is the concrete moment or wrong belief in her own words, snake_cased; for `authority`, `distrusts_<who>` means she says that person failed or dismissed her, a bare name means she cites or relies on them.


### buyer_group

- `peri_meno_community_unstated` (262) — She posted or commented in a perimenopause/menopause venue (Facebook group, r/Perimenopause or r/Menopause, the DC Urban Moms "Perimenopause, Menopause, and Beyond" board, the comment section of a perimenopause video/article) but her own words do not say which stage she is in. Never counted as perimenopause.
- `works_kids_not_stated` (59) — She says she has a job / works; children not mentioned.
- `perimenopause_implied` (30) — Her own words clearly imply perimenopause without the sentence "I am in perimenopause" (e.g. "my peri symptoms", "4 years into this rollercoaster" in a peri thread, cycles changing in her late 40s plus named peri symptoms). Counted next to, never inside, perimenopause_stated.
- `general_tired_adult` (18) — A tired adult whose words give no perimenopause or menopause status and who is not posting in a peri/menopause venue.
- `mom_work_not_stated` (18) — She says she has children; paid work not mentioned.
- `money_stated` (11) — She makes a statement about money, cost, co-pays or insurance.
- `u38_or_near` (9) — She states an age of 38-40 or "almost 40" (kept apart from under_38).
- `surgical_or_medical_menopause` (8) — She states a hysterectomy, oophorectomy, ablation or other medical cause that removes periods as a marker.
- `cannot_take_hrt` (3) — She says she cannot take hormone therapy for a medical reason.
- `faith_stated` (3) — She mentions God, prayer or faith in her own words.
- `fibro` (2) — She states fibromyalgia.
- `money_tight` (2) — She says she cannot afford something.
- `b12_deficiency` (1) — She states a diagnosed B12 deficiency.
- `lc_suspected` (1) — She suspects long COVID.
- `ms` (1) — She states multiple sclerosis.
- `no_doctor_access` (1) — She says she cannot get to a doctor/specialist.
- `no_insurance` (1) — She says she has no health insurance.
- `physician` (1) — The poster says she is a physician.

### pain

- `no_motivation` (27) — She says she has no motivation / cannot be bothered.
- `dizziness_or_vertigo` (22) — Dizzy, lightheaded, vertigo.
- `memory_loss` (21) — Forgetting things (beyond single words).
- `headaches_or_migraines` (20) — Headaches or migraines.
- `sleeping_all_the_time` (19) — She sleeps far more than normal (12-15+ hours, in bed all day).
- `gut_or_nausea` (17) — Bloating, nausea, bowel trouble.
- `sudden_crashing_fatigue` (17) — Tiredness that hits suddenly ("hit a wall", "crashing fatigue").
- `dry_skin_or_eyes` (14) — Dryness (skin, eyes, vaginal).
- `muscle_weakness` (13) — Weak muscles / lost strength.
- `worse_before_or_during_period` (13) — Tiredness or symptoms tied to a point in her cycle.
- `cancel_plans_or_withdraw` (12) — Cancels plans, stops hobbies, withdraws from people.
- `cant_keep_up_with_house_or_chores` (12) — Cannot cook, clean, shop or do chores.
- `felt_like_dying_or_seriously_ill` (11) — She says she felt she was dying / had a serious illness.
- `cant_concentrate` (10) — Cannot focus.
- `heavy_limbs_or_body` (10) — Body/limbs/eyes feel heavy; moving is an effort.

### desire

- `know_it_ends` (5) — Wants to know it will end.
- `answer_or_diagnosis` (2) — Wants an answer / a name for it.
- `function_normally` (2) — Wants to function / feel normal.
- `not_be_alone` (1) — Wants to know others have it too.

### need

- `protect_brain_heart_and_bones` (1) — She says she needs to protect brain, heart and bones long term.

### objection

- `afraid_of_hormones` (5) — She is scared of hormone therapy.
- `doctor_wont_prescribe_or_no_access` (3) — Doctor refuses or she cannot get a prescription.
- `refuses_hrt` (3) — She says she will not take HRT.
- `overwhelmed_by_options` (2) — Too many options / does not know what to do.
- `blood_draws` (1) — Fed up with repeated blood draws.
- `cannot_afford_doctor` (1) — Cannot pay for a doctor.
- `fear_of_long_term_medication` (1) — Anxious about being on a drug for years.
- `fear_of_sleep_aid_addiction` (1) — Fears dependence on sleep medicine.
- `insurance_stopped_covering_it` (1) — It was covered, then was not.
- `insurance_wont_cover` (1) — Insurance does not cover it.
- `never_offered_hrt` (1) — HRT was never offered.
- `not_eligible_for_hrt` (1) — Told she is not eligible.
- `patch_not_absorbing` (1) — HRT patch does not seem to absorb.
- `prefers_no_medical_intervention` (1) — Wants to manage without medical treatment.
- `safety` (1) — General safety worry, cause not named.

### failed_solution

- `blood_tests` (27)
- `progesterone` (23)
- `birth_control` (16)
- `estrogen` (14)
- `b_vitamins` (9)
- `supplements_unspecified` (9)
- `strength_training` (8)
- `testosterone` (7)
- `hydration` (6)
- `b12` (5)
- `functional_or_naturopath` (5)
- `glp1` (5)
- `quit_alcohol` (5)
- `cut_sugar_or_carbs` (4)
- `iud` (4)
- `sleep_study_or_cpap` (4)
- `hysterectomy_or_ablation` (3)
- `melatonin` (3)
- `estroven` (2)
- `meditation_or_yoga` (2)
- `rest_or_pacing` (2)
- `telehealth_clinic` (2)
- `acupuncture` (1)
- `anxiety_med` (1)
- `b_vitamin_injection` (1)
- `beet_chews` (1)
- `beta_blocker` (1)
- `boron` (1)
- `chasteberry` (1)
- `collagen` (1)
- `dhea` (1)
- `fasting` (1)
- `hormone_test_kit` (1)
- `inito_hormone_monitor` (1)
- `iron_infusion` (1)
- `low_dose_naltrexone` (1)
- `mindset` (1)
- `mouth_guard` (1)
- `norethindrone` (1)
- `otc_meds` (1)
- `placenta_injections` (1)
- `prevagen` (1)
- `primal_queen` (1)
- `provitalize` (1)
- `quit_caffeine` (1)
- `shower_or_cold_water` (1)
- `turmeric` (1)
- `valerian` (1)
- `zinc` (1)

### belief

- `outcome_partly_worked` (42) — She says the thing helped a bit / helped some symptoms but not the tiredness fully.
- `its_kids_work_life_load` (10) — She blames her load of work, kids and home.
- `its_vitamin_deficiency` (9) — She blames a vitamin deficiency (D, B12).
- `perimenopause_is_the_cause` (6) — She says perimenopause itself is the cause.
- `does_not_know_cause` (5) — She says she does not know why.
- `its_blood_sugar_or_diet` (5) — Blood sugar, diabetes or diet.
- `its_poor_sleep` (5) — She blames bad sleep.
- `its_low_estrogen` (4) — She blames low estrogen.
- `its_sleep_apnea` (4) — Sleep apnea.
- `its_adhd` (2) — ADHD.
- `its_alcohol` (2) — Alcohol.
- `its_low_testosterone` (2) — She blames low testosterone.
- `maybe_im_just_lazy` (2) — She wonders if she is just lazy.
- `told_its_normal` (2) — She was told it is normal.
- `fears_serious_illness` (1) — She fears a serious illness is behind it.
- `hormone_labs_dont_show_peri` (1) — She says hormone blood tests do not show perimenopause.
- `its_adrenal_or_cortisol` (1) — Adrenals / cortisol.
- `its_inflammation` (1) — Inflammation.
- `its_medication_side_effect` (1) — A medicine she takes.

### emotional_state

- `fear` (31)
- `relief` (28)
- `desperation` (26)
- `frustration` (24)
- `confusion` (21)
- `despair` (21)
- `anger` (15)
- `grief` (14)
- `hope` (10)
- `shame` (9)
- `validation` (8)
- `guilt` (7)
- `loneliness` (5)
- `regret` (5)
- `resignation` (5)
- `acceptance` (4)
- `overwhelm` (4)
- `apathy` (3)
- `defeated` (3)
- `hopelessness` (3)
- `resentment` (3)
- `self_doubt` (3)
- `hurt_by_partner` (2)
- `humor` (1)
- `misery` (1)
- `sadness` (1)
- `skepticism` (1)

### authority

- `distrusts_doctors` (19)
- `her_doctor` (8)
- `distrusts_gyno` (4)
- `distrusts_male_doctor` (2)
- `distrusts_male_gyno` (2)
- `distrusts_pcp` (2)
- `husband_dismisses` (2)
- `pcp` (2)
- `pharmacist` (2)
- `angie_hot_and_flashy` (1)
- `considering_midi_health` (1)
- `creator_videos` (1)
- `distrusts_family_doctor` (1)
- `distrusts_gp` (1)
- `distrusts_np` (1)
- `distrusts_specialists` (1)
- `endocrinologist` (1)
- `functional_or_naturopath` (1)
- `her_provider` (1)
- `husband_misreads` (1)
- `menopause_doctor` (1)
- `midi_health` (1)
- `moms_community` (1)
- `nurse` (1)
- `physician` (1) — The poster says she is a physician.
- `winona` (1)
- `womens_health_service` (1)
- `youtube_women_doctors` (1)

### misconception

- `misattributed_to_peri` (6)
- `thought_it_was_chronic_fatigue` (2)

- `misattributed_to_peri` (misconception) — she, or her doctor, put the tiredness down to perimenopause and it turned out to be something else (low iron, diabetes, B12, a virus).
- `women_community` (gender_signal) — from TAGS.md: the venue is a women-only or perimenopause/menopause community; used alone when her own words give no gender signal, never counted as "woman" by itself.
