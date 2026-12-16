# Kitchen AI - model comparison

| metric | baseline | sft | dpo |
|---|---|---|---|
| task_success_rate | 0.314 | 0.672 (+0.359) | 0.641 (+0.328) |
| strict_json_rate | 0.995 | 1.000 (+0.005) | 0.990 (-0.005) |
| schema_valid_rate | 0.810 | 0.998 (+0.188) | 0.988 (+0.179) |
| accuracy | 0.677 | 0.884 (+0.207) | 0.859 (+0.183) |
| macro_f1 | 0.590 | 0.896 (+0.306) | 0.866 (+0.276) |
| false_yes_rate (lower is better) | 0.614 | 0.235 (-0.379) | 0.400 (-0.215) |
| false_no_rate (lower is better) | 0.091 | 0.082 (-0.009) | 0.028 (-0.063) |
| request_type_accuracy | 0.977 | 0.999 (+0.022) | 0.999 (+0.022) |
| ingredient_precision | 0.969 | 0.975 (+0.006) | 0.984 (+0.016) |
| hallucination_rate (lower is better) | 0.343 | 0.125 (-0.218) | 0.096 (-0.247) |
| quantity_compliance_rate | 0.815 | 0.750 (-0.065) | 0.738 (-0.077) |
| constraint_satisfaction_rate | 0.858 | 0.918 (+0.061) | 0.901 (+0.044) |
| recipe_complete_rate | 0.764 | 0.751 (-0.013) | 0.724 (-0.041) |
| dish_match_rate | 0.987 | 0.945 (-0.041) | 0.951 (-0.036) |
| blocker_recall | 0.780 | 0.767 (-0.013) | 0.799 (+0.018) |
| preference_satisfaction | 0.981 | 0.926 (-0.056) | 0.941 (-0.041) |
| rouge_l | 0.312 | 0.720 (+0.408) | 0.696 (+0.384) |
| judge_recipe_quality | 3.320 | 3.565 (+0.245) | 3.331 (+0.011) |
| judge_explanation_quality | 3.233 | 3.183 (-0.050) | 3.183 (-0.050) |
| judge_soft_constraints_ok | 0.907 | 0.910 (+0.003) | 0.880 (-0.027) |

95% bootstrap CI of task success: baseline: [0.302, 0.326], sft: [0.660, 0.684], dpo: [0.629, 0.653]

## Task success by input category

| category | baseline | sft | dpo |
|---|---|---|---|
| invalid_gibberish | 1.000 | 1.000 | 1.000 |
| invalid_missing_quantities | 0.200 | 0.963 | 0.850 |
| invalid_multiple_requests | 0.912 | 1.000 | 1.000 |
| invalid_no_ingredients | 0.425 | 1.000 | 1.000 |
| invalid_non_english | 0.938 | 1.000 | 1.000 |
| invalid_non_food_items | 0.975 | 1.000 | 1.000 |
| invalid_non_food_request | 1.000 | 1.000 | 1.000 |
| invalid_off_topic | 1.000 | 1.000 | 1.000 |
| invalid_unrealistic_quantity | 0.562 | 1.000 | 0.975 |
| open_no | 0.000 | 0.941 | 0.757 |
| open_yes | 0.419 | 0.564 | 0.545 |
| specific_no_constraint | 0.014 | 0.774 | 0.642 |
| specific_no_insufficient | 0.004 | 0.683 | 0.543 |
| specific_no_missing | 0.009 | 0.483 | 0.377 |
| specific_yes | 0.317 | 0.625 | 0.666 |

## Task success on hard cases and unseen phrasing

| tag | n | baseline | sft | dpo |
|---|---|---|---|---|
| counterfactual | 281 | 0.260 | 0.594 | 0.516 |
| decoy | 86 | 0.000 | 0.453 | 0.360 |
| has_profile | 1303 | 0.212 | 0.625 | 0.571 |
| heldout_combo | 80 | 0.237 | 0.550 | 0.588 |
| heldout_dish | 498 | 0.261 | 0.331 | 0.293 |
| heldout_template | 2960 | 0.307 | 0.663 | 0.617 |
| llm_input | 258 | 0.143 | 0.605 | 0.601 |
| llm_output | 2359 | 0.253 | 0.639 | 0.599 |
| mixed_language | 44 | 0.886 | 1.000 | 1.000 |
| near_boundary | 169 | 0.000 | 0.509 | 0.331 |
| negative | 21 | 0.429 | 1.000 | 1.000 |
| open_no_allergy | 80 | 0.000 | 0.988 | 0.812 |
| open_no_diet | 152 | 0.000 | 0.928 | 0.743 |
| open_no_no_cook | 72 | 0.000 | 0.917 | 0.722 |
| paraphrase | 566 | 0.265 | 0.594 | 0.587 |
| passive_time | 57 | 0.000 | 0.912 | 0.702 |
| profile | 947 | 0.225 | 0.583 | 0.553 |
| profile_allergy | 7 | 0.000 | 0.857 | 0.571 |
| profile_diet | 6 | 0.167 | 1.000 | 1.000 |
| seen_templates | 3064 | 0.320 | 0.682 | 0.665 |
| servings_scaling | 156 | 0.000 | 0.968 | 0.923 |
| two_recipes | 540 | 0.465 | 0.472 | 0.469 |
| typo | 1748 | 0.221 | 0.577 | 0.542 |
| unknown_items | 1627 | 0.237 | 0.623 | 0.596 |
| zero_quantity | 43 | 0.023 | 0.744 | 0.698 |

## Paired significance (exact McNemar on task success, vs baseline)

- sft: fixed 2651 examples, broke 490, p = 0.00e+00
- dpo: fixed 2446 examples, broke 473, p = 4.31e-319

## Confusion matrix - baseline (rows = gold, cols = predicted)

| gold \ pred | invalid | yes | no | other |
|---|---|---|---|---|
| invalid | 561 | 107 | 43 | 9 |
| yes | 144 | 3139 | 330 | 14 |
| no | 262 | 1030 | 377 | 8 |

## Confusion matrix - sft (rows = gold, cols = predicted)

| gold \ pred | invalid | yes | no | other |
|---|---|---|---|---|
| invalid | 717 | 0 | 3 | 0 |
| yes | 2 | 3327 | 298 | 0 |
| no | 0 | 394 | 1282 | 1 |

## Confusion matrix - dpo (rows = gold, cols = predicted)

| gold \ pred | invalid | yes | no | other |
|---|---|---|---|---|
| invalid | 706 | 3 | 11 | 0 |
| yes | 0 | 3477 | 102 | 48 |
| no | 0 | 670 | 994 | 13 |
