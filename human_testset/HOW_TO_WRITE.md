# Writing the human test set

Goal: ~100-150 messages written by people (not by the generator), to measure the models on real language.
The label is computed by the same solver as the synthetic data, so you only describe WHAT the message says.

## Steps
1. Write the message first, the way you would really type it to a cooking assistant (short, long, typos, lists,
   "a can of", "half a cup", "like 200g"...). Do not look at the generated data while writing.
2. Then annotate it in `annotations.yaml` (copy one of the worked examples at the top).
3. Run `python scripts/11_human_testset.py`. It checks every entry, builds `data/human_test.jsonl` and writes
   `data/human_test_report.md` with the label of each message and the reasons.
4. Read the report. If a label looks wrong to you, do not change it: write it down. A disagreement between a person
   and the solver is a finding for the report (a limitation of the knowledge base or of the rules).

## Fields
| field | what to write |
|---|---|
| `id` | short unique id, e.g. `roy01` |
| `author` | your name (lets us check that the set is not one person's style) |
| `text` | the message exactly as written |
| `label` | `valid`, or `invalid` (off-topic, no ingredients, an item without an amount, absurd amount, non-food item, non-food dish, not English, gibberish, several dishes at once) |
| `invalid_type` | only for invalid: one of the names in `lists/constraints.txt` |
| `pantry` | every food item the message lists, with the amount the PERSON wrote: `200 g`, `0.5 cup`, `1 1/2 cups`, `2 tbsp`, or a bare number for items counted in pieces/cans (`eggs: 3`, `canned chickpeas: 1`). Use names from `lists/ingredients.txt` (aliases also work). |
| `extra` | items the person listed that are not in the list and no dish needs (capers, cola...) |
| `dish` | the requested dish as written (`pancakes`, `carbonara`); leave out for "what can I make?". It must be in `lists/dishes.txt`. |
| `servings` | number of people, if the message says it |
| `constraints` | `diet: [vegan]`, `exclude: [mushrooms]`, `method: no_oven`, `method2: no_blender`, `max_time: 30`, `spice: spicy`, `cuisine: thai`, `taste: sweet`, `meal: breakfast` |
| `profile` | if the message has a profile: `diet`, `allergies: [nut-free]`, `likes: [...]`, `dislikes: [...]` |

## Rules of thumb
* If the person gave an item without an amount ("some oil", "chicken"), the message is **invalid** (missing_quantities).
  Water, salt and pepper never need to be listed.
* Do not "fix" the message to make it valid. Typos, odd order and chatty text are the point.
* Mix the cases: roughly 60% that should be yes, 25-30% no, 10-15% invalid; specific dishes and open questions;
  some with constraints or a profile.
* Run `python scripts/11_human_testset.py --lists` to (re)write the name lists in `human_testset/lists/`.

## Evaluate
```bash
python scripts/02_generate.py --data data/human_test.jsonl --out outputs/human_baseline
python scripts/02_generate.py --data data/human_test.jsonl --adapter checkpoints/sft --out outputs/human_sft
python scripts/03_evaluate.py --run outputs/human_baseline --data data/human_test.jsonl
python scripts/03_evaluate.py --run outputs/human_sft --data data/human_test.jsonl
python scripts/06_compare.py --runs baseline=outputs/human_baseline sft=outputs/human_sft --out outputs/human
```
