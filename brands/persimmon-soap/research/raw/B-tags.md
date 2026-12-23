# B-tags: tag vocabulary for B-reviews.csv

Tags are snake_case, joined with ";". A blank cell means the quote does not support a tag. Counts are rows in B-reviews.csv, all products.

**Where to find the special ones**
- Did it work: `belief` column, tags `outcome_worked`, `outcome_no_difference`, `outcome_worse`, `outcome_unsure`.
- Regular soap failed first: `failed_solution` = `regular_soap_failed`. If regular soap was only less good, it is `regular_soap_less_good`.
- Could not smell it: `belief` = `cannot_smell_it_on_self`. Not knowing if they have it: `unsure_or_unaware_if_i_smell`.
- Told by someone: `trigger` = `told_by_family` or `partner_noticed_smell`.
- Gender: `age_signal` has `woman` or `man`, only when the reviewer's own words say so.


## pain

- `old_person_smell` (66)
- `body_odour` (52)
- `underarm_odour` (20)
- `menopause_or_perimenopause_odour` (19)
- `rash_or_itch` (16)
- `odour_after_washing` (15): smell still there soon after washing, with any product
- `dry_skin` (13)
- `musty_smell` (11)
- `sweating` (10)
- `odour_returns_same_day` (9)
- `smell_on_clothes_or_bedding` (9)
- `sour_or_bad_smell_on_me` (6)
- `illness_or_medication_odour` (3)
- `foot_odour` (1)

## desire

- `not_smell_old` (44)
- `pleasant_scent` (39)
- `feel_fresh_clean` (32)
- `soft_skin` (20)
- `help_loved_one` (19)
- `confidence` (16)
- `closeness_affection` (8)
- `compliments` (4)
- `certainty_peace_of_mind` (2)

## need

- `gentle_on_skin` (28)
- `long_lasting_effect` (22)
- `one_time_purchase` (10)
- `affordable_price` (9)
- `natural_ingredients` (5)
- `long_lasting_bar` (5)
- `light_or_no_scent` (5)
- `good_lather` (4)
- `clear_origin` (3)
- `easy_to_open_pack` (1)

## objection

- `too_expensive` (86)
- `no_difference` (81): did not see the promised effect; can also be about a sister product such as the deodorant
- `dislikes_scent` (43)
- `bar_used_up_fast` (39)
- `unwanted_subscription` (36)
- `nothing_special` (32)
- `skin_reaction` (27)
- `too_small` (27)
- `poor_lather` (26)
- `made_in_china` (25)
- `feels_like_scam_or_false_ad` (21): says scam, lie, false or misleading
- `dries_skin` (20)
- `ingredients_not_as_claimed` (17)
- `no_scent` (16)
- `slow_or_missing_delivery` (16)
- `poor_service_or_refund` (13)
- `wears_off` (7)
- `leaves_residue` (6)
- `inconsistent_batches` (5)
- `colour_or_look_problem` (4): bar looks wrong, or it stains
- `packaging_fault` (4)
- `offended_by_old_age_message` (3)
- `wasteful_packaging` (1)
- `long_leave_on_time` (1)

## failed_solution

- `deodorant` (13)
- `regular_soap_failed` (11)
- `regular_soap_less_good` (9)
- `other_persimmon_brand` (8)
- `many_products` (6)
- `clinical_antiperspirant` (4)
- `laundry_detergent` (2)
- `antibacterial_soap` (1)
- `glycolic_acid` (1)
- `lume` (1)
- `hibiclens` (1)
- `natural_deodorant` (1)
- `wipes` (1)

## trigger

- `menopause_or_perimenopause` (15)
- `just_in_case` (12): bought without knowing they have the smell
- `noticed_own_smell` (9)
- `illness_or_medication` (8)
- `read_or_researched` (8)
- `saw_ad_or_social_post` (8)
- `asked_others_if_i_smell` (5)
- `partner_noticed_smell` (5)
- `told_by_family` (4)
- `friend_recommended` (3)
- `parent_smelled` (2)
- `getting_older` (2)
- `after_childbirth` (2)
- `smelled_pillow` (1)
- `hormone_change` (1)

## misconception

- `poor_hygiene_causes_it` (6): assumes washing more or being clean prevents it
- `not_my_problem` (6): says the smell is something other people have
- `did_not_realise_i_smelled` (1)
- `blamed_clothes_fabric` (1)
- `blamed_deodorant` (1)

## belief

- `outcome_worked` (186): smell got better, or "it works"
- `outcome_no_difference` (76)
- `outcome_unsure` (32)
- `same_as_ordinary_soap` (24)
- `unsure_or_unaware_if_i_smell` (19)
- `others_judge_my_smell` (11)
- `expected_or_values_japan_made` (10)
- `outcome_worse` (8)
- `active_ingredient_matters` (8)
- `cannot_smell_it_on_self` (8)
- `chemicals_are_harmful` (4)
- `just_marketing` (3)
- `body_chemistry_differs` (1)
- `regular_soap_not_made_for_this` (1)
- `natural_is_better` (1)

## emotional_state

- `delighted` (41)
- `deceived` (29)
- `angry` (26)
- `disappointed` (26)
- `confident` (15)
- `relieved` (13)
- `grateful` (12)
- `hopeful` (11)
- `worried` (7)
- `skeptical` (6)
- `embarrassed` (3)
- `ashamed_or_guilty` (3)
- `offended` (3)
- `hurt_or_sad` (2)

## awareness

- `most_aware` (29): has bought or used persimmon soap before
- `problem_aware` (2)
- `unaware` (2)

## authority

- `social_media` (5)
- `doctor` (2)

## burned

`yes` when the reviewer says they were misled, charged without consent or wasted money. Blank otherwise. (75 rows)

## buyer_group

- `self` (292)
- `unknown` (192)
- `husband_or_partner` (53)
- `parent` (9)
- `other_family_or_dependant` (7)
- `gift` (5)

## age_signal

- `unknown` (448)
- `older_age_not_stated` (31)
- `woman` (14)
- `menopause` (11)
- `man` (6)
- `perimenopause` (6)
- `age_60s` (4)
- `partner_80s` (2)
- `age_70` (2)
- `parent_90s` (2)
- `age_72` (1)
- `age_65` (1)
- `parent_older_age_not_stated` (1)
- `age_71` (1)
- `parent_70s` (1)
- `partner_older_age_not_stated` (1)
- `age_70s` (1)
- `age_83` (1)
- `age_66` (1)
- `age_73` (1)
- `age_61` (1)
- `age_43` (1)
- `age_81` (1)
- `age_75` (1)
- `age_58` (1)
- `age_74` (1)
- `age_41` (1)
- `age_40` (1)
- `age_69` (1)

## source_type

- `independent_review` (161)
- `seller_hosted_review` (153)
- `marketplace_review_snippet` (115)
- `marketplace_review` (66)
- `seller_hosted_review_syndicated` (37)

## solidity

- `VERBATIM` (417)
- `SNIPPET` (115)

`age_43` means the reviewer states 43. `age_60s` means they say their 60s. `partner_80s` and `parent_70s` are the age of the person it was bought for.

`seller_hosted_review` means the seller runs the review page and can filter it. `seller_hosted_review_syndicated` means the review was written on the brand's site and copied to Walmart or Target. `SNIPPET` means Amazon showed only part of the review; `VERBATIM` means the full text was read.
