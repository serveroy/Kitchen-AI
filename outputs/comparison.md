# Kitchen AI - model comparison

| metric | baseline | sft | dpo |
|---|---|---|---|
| task_success_rate | 0.263 | 0.672 (+0.409) | 0.534 (+0.271) |
| strict_json_rate | 0.999 | 1.000 (+0.001) | 0.997 (-0.001) |
| schema_valid_rate | 0.571 | 1.000 (+0.429) | 0.913 (+0.342) |
| accuracy | 0.703 | 0.879 (+0.176) | 0.862 (+0.159) |
| macro_f1 | 0.592 | 0.885 (+0.294) | 0.865 (+0.274) |
| false_yes_rate (lower is better) | 0.741 | 0.313 (-0.428) | 0.369 (-0.372) |
| false_no_rate (lower is better) | 0.040 | 0.054 (+0.014) | 0.048 (+0.008) |
| request_type_accuracy | 0.984 | 1.000 (+0.016) | 0.999 (+0.015) |
| ingredient_precision | 0.971 | 0.967 (-0.003) | 0.983 (+0.013) |
| hallucination_rate (lower is better) | 0.276 | 0.129 (-0.147) | 0.072 (-0.205) |
| quantity_compliance_rate | 0.865 | 0.726 (-0.139) | 0.698 (-0.167) |
| constraint_satisfaction_rate | 0.868 | 0.913 (+0.045) | 0.903 (+0.035) |
| recipe_complete_rate | 0.801 | 0.772 (-0.029) | 0.735 (-0.066) |
| dish_match_rate | 0.987 | 0.986 (-0.001) | 0.961 (-0.026) |
| blocker_recall | 0.779 | 0.848 (+0.069) | 0.828 (+0.049) |
| preference_satisfaction | 0.973 | 0.942 (-0.031) | 0.963 (-0.010) |
| rouge_l | 0.312 | 0.909 (+0.597) | 0.836 (+0.524) |
| judge_recipe_quality | 3.444 | 3.521 (+0.076) | 3.209 (-0.235) |
| judge_explanation_quality | 3.477 | 3.313 (-0.163) | 3.087 (-0.390) |
| judge_soft_constraints_ok | 0.937 | 0.933 (-0.003) | 0.877 (-0.060) |

95% bootstrap CI of task success: baseline: [0.244, 0.282], sft: [0.652, 0.694], dpo: [0.513, 0.555]

## Task success by input category

| category | baseline | sft | dpo |
|---|---|---|---|
| invalid_gibberish | 1.000 | 1.000 | 0.906 |
| invalid_missing_quantities | 0.094 | 0.906 | 0.000 |
| invalid_no_ingredients | 0.375 | 1.000 | 0.000 |
| invalid_non_english | 0.938 | 1.000 | 0.062 |
| invalid_non_food_items | 1.000 | 1.000 | 0.062 |
| invalid_non_food_request | 1.000 | 1.000 | 0.469 |
| invalid_off_topic | 1.000 | 1.000 | 1.000 |
| invalid_unrealistic_quantity | 0.531 | 1.000 | 0.000 |
| open_no | 0.000 | 0.885 | 0.779 |
| open_yes | 0.309 | 0.527 | 0.436 |
| specific_no_constraint | 0.000 | 0.733 | 0.704 |
| specific_no_insufficient | 0.000 | 0.593 | 0.515 |
| specific_no_missing | 0.012 | 0.444 | 0.402 |
| specific_yes | 0.265 | 0.705 | 0.663 |

## Task success on hard cases and unseen phrasing

| tag | n | baseline | sft | dpo |
|---|---|---|---|---|
| counterfactual | 155 | 0.148 | 0.632 | 0.606 |
| has_profile | 503 | 0.129 | 0.640 | 0.537 |
| heldout_template | 1044 | 0.273 | 0.670 | 0.536 |
| near_boundary | 40 | 0.000 | 0.325 | 0.200 |
| negative | 11 | 0.364 | 1.000 | 0.000 |
| open_no_allergy | 25 | 0.000 | 1.000 | 0.720 |
| open_no_diet | 52 | 0.000 | 0.865 | 0.788 |
| open_no_no_cook | 27 | 0.000 | 0.815 | 0.815 |
| paraphrase | 170 | 0.171 | 0.688 | 0.594 |
| passive_time | 9 | 0.000 | 0.556 | 0.333 |
| profile | 335 | 0.140 | 0.600 | 0.481 |
| profile_allergy | 2 | 0.000 | 1.000 | 1.000 |
| seen_templates | 1039 | 0.253 | 0.675 | 0.531 |
| servings_scaling | 48 | 0.000 | 0.812 | 0.812 |
| two_recipes | 188 | 0.277 | 0.431 | 0.388 |
| zero_quantity | 9 | 0.000 | 0.778 | 0.667 |

## Paired significance (exact McNemar on task success, vs baseline)

- sft: fixed 973 examples, broke 121, p = 7.09e-166
- dpo: fixed 824 examples, broke 260, p = 9.04e-69

## Confusion matrix - baseline (rows = gold, cols = predicted)

| gold \ pred | invalid | yes | no | other |
|---|---|---|---|---|
| invalid | 190 | 44 | 19 | 3 |
| yes | 12 | 1190 | 50 | 0 |
| no | 65 | 426 | 84 | 0 |

## Confusion matrix - sft (rows = gold, cols = predicted)

| gold \ pred | invalid | yes | no | other |
|---|---|---|---|---|
| invalid | 253 | 3 | 0 | 0 |
| yes | 2 | 1183 | 67 | 0 |
| no | 0 | 180 | 395 | 0 |

## Confusion matrix - dpo (rows = gold, cols = predicted)

| gold \ pred | invalid | yes | no | other |
|---|---|---|---|---|
| invalid | 249 | 2 | 5 | 0 |
| yes | 3 | 1184 | 60 | 5 |
| no | 0 | 212 | 362 | 1 |
