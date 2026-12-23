import csv,collections as C,json
S='/tmp/claude-0/s/723280983650/scratchpad/step1/'
h=open(S+'databank-header.csv').read().strip().split(',')
rows=[]
for f in ('B-reviews.csv','C-social.csv'):
    rows+=list(csv.DictReader(open(S+f)))
M={ # merge synonyms: canonical <- variants, per column
'pain':{'smells_old_on_self':['old_person_smell','new_smell_on_self','musty_smell'],'smell_stays_or_returns_after_washing':['smell_persists_after_washing','odour_after_washing','odour_returns_same_day'],'smell_in_clothes_bedding_home':['smell_in_clothes','smell_in_bedding','smell_in_home','smell_on_clothes_or_bedding','smell_in_bedroom','smell_on_furniture'],'underarm_or_intimate_odour':['underarm_odour','armpit_odour','intimate_area_odour','underbreast_odour'],'menopause_odour':['menopause_or_perimenopause_odour','menopause_pile_up'],'sweating':['sweating'],'dry_or_irritated_skin':['dry_skin','rash_or_itch','skin_irritation'],'partner_smells':['partner_smells'],'parent_or_relative_smells':['parent_smells','relative_smells'],'looks_or_smells_like_my_parent':['smells_like_relative']},
'desire':{'not_smell_old':['not_smell_old','not_smell_like_old_person','stop_the_smell'],'smell_pleasant':['pleasant_scent','smell_good'],'prevent_it':['prevent_it'],'spare_or_help_loved_one':['spare_feelings','help_loved_one'],'closeness':['closeness_affection','keep_closeness'],'be_told_honestly':['be_told_honestly']},
'need':{'gentle_on_skin':['gentle_on_skin'],'affordable':['affordable_price','affordable'],'light_or_no_scent':['light_or_no_scent','fragrance_free']},
'objection':{'too_expensive':['too_expensive','price_too_high'],'it_wont_or_didnt_work':['no_difference','doubts_it_works'],'just_ordinary_soap':['nothing_special','regular_soap_is_enough'],'bar_too_small_or_melts':['bar_used_up_fast','too_small','short_lasting_bar'],'skin_reaction_or_dry':['skin_reaction','dries_skin','soap_irritates','soap_drying'],'marketing_invention':['marketing_invention','marketing_or_ageism'],'dislikes_scent':['dislikes_scent','dislikes_soap_smell'],'poor_lather':['poor_lather','lathers_poorly'],'not_what_it_claims':['ingredients_not_as_claimed','fake_or_wrong_soap'],'offended_by_label':['offended_by_old_age_message','insulting_label'],'wears_off':['wears_off','short_lived_effect']},
'failed_solution':{'deodorant_all_types':['deodorant','clinical_antiperspirant','natural_deodorant'],'regular_soap':['regular_soap_failed','regular_soap','soap_wash'],'other_persimmon_soap':['other_persimmon_brand','persimmon_soap','off_brand_persimmon','non_japanese_persimmon'],'extra_washing':['extra_showers','extra_washing','scrubbing','double_cleansing'],'laundry_fixes':['laundry_detergent','laundry','changed_detergent','laundry_prewash','extra_laundry','oxyclean','long_wash','secret_laundry','bleach','borax'],'antibacterial_soap':['antibacterial_soap','hibiclens'],'acid_washes':['glycolic_acid','benzoyl_peroxide'],'lume':['lume'],'home_cleaning_or_air':['cleaning_room','air_freshener','air_purifier','air_ioniser','ozone','carpet_clean','threw_out_couch','odour_spray']},
'belief':{'persimmon_worked':['outcome_worked','persimmon_works'],'no_different_from_normal_soap':['outcome_no_difference','same_as_ordinary_soap'],'washing_is_enough':['regular_washing_works','hygiene_is_the_cause'],'cannot_smell_it_on_self':['cannot_smell_it_on_self','cannot_smell_yourself','unsure_or_unaware_if_i_smell'],'marketing':['just_marketing','nonenal_is_marketing'],'made_in_japan_or_real_tannin_matters':['expected_or_values_japan_made','must_be_japanese','must_have_tannins','active_ingredient_matters']},
'emotional_state':{'fear_worry_shame_split':[],'worried_or_fearful':['worried','fear','anxious'],'ashamed_or_embarrassed':['embarrassed','self_conscious','ashamed_or_guilty'],'angry_or_deceived':['angry','deceived','annoyed'],'sad_or_hurt':['sad','hurt','hurt_or_sad'],'sceptical':['sceptical','skeptical']},
'buyer_group':{'self':['self'],'self_prevention':['self_prevention'],'partner':['husband_or_partner','partner'],'child_or_grandchild':['parent','adult_child','grandchild'],'care_worker':['care_worker']},
}
tags=list(M)+['trigger','misconception','awareness','authority']
base=[x for x in rows if x['burned']!='suspected_promo']
per=[x for x in rows if x not in base]
inv={k:{v:c for c,vs in d.items() for v in vs} for k,d in M.items()}
def tally(rs,k):
    c=C.Counter()
    for x in rs:
        c.update({inv.get(k,{}).get(t.strip(),t.strip()) for t in x[k].split(';') if t.strip()})
    return c
if __name__=='__main__':
    ids=[x['id'] for x in rows]; assert len(ids)==len(set(ids))
    with open(S+'2C-databank.csv','w',newline='') as f:
        w=csv.DictWriter(f,h); w.writeheader(); w.writerows(rows)
    out=[f'# 2C tally (script: merge.py). {len(rows)} rows, {len(per)} suspected promotion left out, base {len(base)}\n']
    for k in tags+['emotional_state']:
        if k=='emotional_state' and any(o.startswith('## emotional_state') for o in out): continue
        c=tally(base,k); n=sum(1 for x in base if x[k].strip())
        out.append(f'## {k}: {n} rows tagged, {len(c)} distinct\n'+' · '.join(f'{a} ({b})' for a,b in c.most_common())+'\n')
    out.append('## source types\n'+' · '.join(f'{a} ({b})' for a,b in C.Counter(x['platform'] for x in base).most_common()))
    out.append('\n## stars\n'+str(C.Counter(x['stars'] or 'none' for x in base)))
    out.append('\n## burned\n'+str(C.Counter(x['burned'] for x in base)))
    open(S+'2C-tally.md','w').write('\n'.join(out)); print('\n'.join(o[:1900] for o in out))
