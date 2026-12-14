# Kitchen AI: LLM course final project

Kitchen AI reads a free-text description of **what you have at home** (ingredients with quantities, plus optional constraints such as vegan or "under 20 minutes") and answers in **strict JSON**:

* `invalid_input` with a short reason, when the request is not a proper Kitchen AI request, or
* `can_cook: yes/no` with an explanation, plus a **structured recipe** (ingredients, quantities, steps) when the answer is yes.

Guides: [`RUN_GUIDE.md`](RUN_GUIDE.md) (how to run it) and [`CODEBASE_GUIDE.md`](CODEBASE_GUIDE.md) (what each file does).

The project measures how well a small open model (**Qwen3-4B**) does this zero-shot, fine-tunes it with **LoRA** on a synthetic dataset, and measures it again on the same test set.

```
 knowledge base ─► dataset generator ─► audit ─► 70/30 split ─► baseline eval ─► LoRA SFT ─► re-eval ─► comparison
 (176 ingredients,  (valid / invalid     (leakage,  (by group,     (verifier +     (TRL)       (same       (+ McNemar,
 208 dish families, inputs; gold +       invariants, stratified)  optional judge)              test set)   bootstrap CI)
  357 variants,      negative outputs)    review sheet)                             └─► optional DPO (uses the negatives)
  38 substitution groups)
```

---

## 1. Project layout

```
kitchen-ai/
├── kitchen_ai/                 # library code
│   ├── kb/                     # the knowledge base as JSON (easy to audit and extend)
│   │   ├── ingredients.json    #   176 ingredients: unit, aliases, diet flags, ambiguous diets, densities, piece weights
│   │   ├── substitutions.json  #   38 substitution groups with conversion ratios (any oil, any milk, lime for lemon...)
│   │   └── recipes_*.json      #   208 dish families / 357 variants (18 cuisines, 8 cooking methods); every item is required, substitutable or optional
│   ├── knowledge_base.py       # loads and validates the KB (families, variants, roles, active/total/passive time)
│   ├── units.py                # unit parsing/conversion (g/ml/pcs), ingredient-name matching
│   ├── solver.py               # deterministic "can I cook it?" solver = source of ground truth
│   ├── prompts.py              # SYSTEM PROMPT: formal input/output contract
│   ├── phrasing.py             # phrasing template banks; every 5th template is held out for the test split
│   ├── data_gen.py             # synthetic inputs, gold outputs, negative outputs, group-level split
│   ├── verifier.py             # rule-based verifier (format, decision, grounding, constraints)
│   ├── metrics.py              # aggregate metrics, bootstrap CI, McNemar test, ROUGE-L
│   ├── judge.py                # optional LLM-as-a-judge (Gemma-3-12B-IT by default)
│   └── inference.py            # batched generation with vLLM or HF transformers
├── scripts/
│   ├── 00_smoke_test.py        # 10-20 min run of EVERY stage with tiny settings (run this first on the GPU machine)
│   ├── 01_build_dataset.py     # stage 1: data + 70/30 split (+ SFT / DPO files)
│   ├── 02_generate.py          # stage 2: run a model (optionally + LoRA adapter) on the test set
│   ├── 03_evaluate.py          # stage 3: verifier metrics (+ optional judge)
│   ├── 04_train_lora.py        # stage 4: LoRA / QLoRA SFT
│   ├── 05_train_dpo.py         # stage 5 (optional): DPO on (gold, negative) pairs
│   ├── 06_compare.py           # stage 6: comparison table, McNemar, chart
│   ├── 07_meta_eval.py         # sanity check of the evaluation itself (verifier + judge)
│   ├── 08_audit_dataset.py     # dataset audit: distribution, leakage, near-duplicates, invariants, review sheet
│   ├── 09_kb_report.py         # human-readable report of the whole KB, for a manual audit
│   └── 10_independent_labeler.py  # a second LLM re-checks a sample of gold labels; disagreements go to a sheet
├── tests/                      # 1,390 unit tests of units, matching and every recipe in the KB (pytest)
├── run_all.sh                  # the whole pipeline in one command
└── requirements.txt
```

---

## 2. How to run

### 2.1 Installation (Linux + NVIDIA GPU)

```bash
python -m venv .venv && source .venv/bin/activate
pip install -U pip
pip install -r requirements.txt      # if vLLM fails to install, skip it and use --backend hf
huggingface-cli login                # only if you use a gated model (Gemma requires accepting its licence on HF)
```

Check the GPUs: `nvidia-smi` (model, VRAM, how many). Then run the smoke test. It runs every stage
(dataset, audit, generation, evaluation, LoRA, DPO) with tiny settings and stops at the first one that breaks:

```bash
python scripts/00_smoke_test.py                                # bf16 + vLLM (Ampere or newer)
python scripts/00_smoke_test.py --backend hf --fp16 --qlora    # older or smaller GPUs
pytest -q tests                                                # CPU: KB and unit tests (1,390 tests, ~1 s)
```

### 2.2 One command

```bash
bash run_all.sh                       # 1 GPU with >= 24 GB
GPU=2 bash run_all.sh                 # use GPU #2
JUDGE=google/gemma-3-12b-it bash run_all.sh   # also run the LLM judge
```

Results end up in `outputs/comparison.md` and `outputs/comparison.png`.

### 2.3 Step by step (recommended the first time)

```bash
# 1) Dataset + 70/30 split. CPU only, about 4 minutes for 20,000 inputs.
python scripts/01_build_dataset.py --n 20000
# 1a) GPU: LLM rewording of ~half the inputs and answers; every rewrite is checked, labels never change
CUDA_VISIBLE_DEVICES=0 python scripts/01b_llm_augment.py --data data      # --backend mock = CPU dry run
cat data/samples.md                   # one example of every category, with gold + negative outputs

# 1b) Check the data and the evaluation itself (CPU). Both must pass before any GPU time is spent.
python scripts/07_meta_eval.py --data data/all.jsonl   # gold must pass 100%, every negative must be caught
python scripts/08_audit_dataset.py                     # distribution, leakage, invariants -> outputs/audit/
python scripts/09_kb_report.py                         # outputs/kb_report.md, to read the KB by hand
#    then review outputs/audit/review_sheet.md (150 stratified examples) by hand

# 1c) Optional (GPU): an independent LLM re-checks 600 gold labels; review its disagreements by hand
python scripts/10_independent_labeler.py --n 600


# 2) Baseline: zero-shot Qwen3-4B with the same system prompt
python scripts/02_generate.py --model Qwen/Qwen3-4B-Instruct-2507 --out outputs/baseline --limit 50   # smoke test
python scripts/02_generate.py --model Qwen/Qwen3-4B-Instruct-2507 --out outputs/baseline
python scripts/03_evaluate.py --run outputs/baseline

# 3) LoRA fine-tuning on the 70% train split
python scripts/04_train_lora.py --out checkpoints/sft

# 4) Re-evaluate on the SAME 30% test split
python scripts/02_generate.py --model Qwen/Qwen3-4B-Instruct-2507 --adapter checkpoints/sft --out outputs/sft
python scripts/03_evaluate.py --run outputs/sft

# 5) Compare
python scripts/06_compare.py --runs baseline=outputs/baseline sft=outputs/sft

# Optional: LLM judge (on any run)
python scripts/03_evaluate.py --run outputs/sft --judge_model google/gemma-3-12b-it --judge_n 300
python scripts/07_meta_eval.py --judge_model google/gemma-3-12b-it      # is the judge trustworthy?

# Optional: DPO with the negative outputs, then evaluate
python scripts/05_train_dpo.py --sft_adapter checkpoints/sft --out checkpoints/dpo --max_pairs 3000
python scripts/02_generate.py --model checkpoints/dpo/merged_sft --adapter checkpoints/dpo --out outputs/dpo
python scripts/03_evaluate.py --run outputs/dpo
python scripts/06_compare.py --runs baseline=outputs/baseline sft=outputs/sft dpo=outputs/dpo
```

Every script has `--help`. All randomness is seeded (`--seed 42`), so the dataset and split are reproducible.

### 2.4 What each run produces

| file | content |
|---|---|
| `data/stats.json` | number of examples per category / label / negative type, per split |
| `outputs/<run>/predictions.jsonl` | raw model outputs |
| `outputs/<run>/per_example.jsonl` | every verifier check per example (for error analysis) |
| `outputs/<run>/metrics.json` | all metrics, including the confusion matrix and per-category success |
| `outputs/comparison.md/.png` | before/after table, McNemar p-value, chart |

---

## 3. Fitting the code to your GPUs

**Short version:** `python scripts/check_gpus.py --gpus <ids>` looks at the free memory of the GPUs you may
use and prints the settings and commands; `GPUS=<ids> bash run_all.sh` applies them. The step-by-step
instructions are in [`RUN_GUIDE.md`](RUN_GUIDE.md). The rest of this section explains the numbers.


### 3.1 How much memory each stage needs

Qwen3-4B has about 4B parameters, so the weights alone take **about 8 GB in bf16** and about 2.5 GB in 4-bit.

| stage | what lives in VRAM | approx. VRAM |
|---|---|---|
| Inference (vLLM) | weights 8 GB + KV cache | 12 GB minimum, 16 GB+ comfortable |
| LoRA SFT (bf16, grad. checkpointing, batch 4 × 2048 tokens) | weights 8 GB + LoRA/optimizer ~0.3 GB + activations | about 18-22 GB |
| QLoRA SFT (4-bit base) | weights ~2.5 GB + activations | 8-12 GB |
| Judge Gemma-3-12B (vLLM, bf16) | weights ~24 GB + KV cache | 32 GB+ (or 2 GPUs) |
| Judge Gemma-3-12B 4-bit (HF) | ~8 GB | 12 GB+ |

### 3.2 Settings by VRAM per GPU

| VRAM per GPU (examples) | training (`04_train_lora.py`) | inference (`02_generate.py`) | judge |
|---|---|---|---|
| **80 GB** (A100-80, H100) | `--batch_size 16 --grad_accum 1 --no_grad_ckpt` | default | default vLLM |
| **40-48 GB** (A100-40, A6000, L40S) | `--batch_size 8 --grad_accum 2` (add `--no_grad_ckpt` on 48 GB if it fits) | default | default vLLM |
| **24 GB** (RTX 3090/4090, A10, L4) | **default** (`--batch_size 4 --grad_accum 4`) | default | `--judge_tensor_parallel 2` (2 GPUs) or `--judge_backend hf --judge_4bit` |
| **16 GB** (V100-16, T4, RTX 4080) | `--qlora --batch_size 4 --grad_accum 4`, or bf16 with `--batch_size 1 --grad_accum 16 --max_length 2048` | `--gpu_memory_utilization 0.9 --max_model_len 3072` | `--judge_backend hf --judge_4bit` |
| **≤ 12 GB** (RTX 3060/4070) | `--qlora --batch_size 1 --grad_accum 16` | `--backend hf --load_in_4bit --batch_size 8` | use a smaller judge (e.g. `google/gemma-3-4b-it`) or skip it |

Rules of thumb:

* **Keep the effective batch size at about 16**: `batch_size × grad_accum × num_gpus ≈ 16`. If you halve `batch_size`, double `grad_accum`. Then the results stay comparable across machines.
* **Out of memory while training?** Lower `--batch_size`, then `--max_length 2048` (only the very longest examples are over 2k tokens; they get truncated), then `--qlora`.
* **Out of memory in vLLM?** Lower `--max_model_len` (3072 is enough) or raise `--gpu_memory_utilization` to 0.9. Do not run two vLLM processes on the same GPU.
* **GPU without bf16** (V100, T4, RTX 20xx): add `--fp16` to training and `--dtype float16` to generation (`--judge_dtype float16` for the judge).
* **FlashAttention** (Ampere or newer, `pip install flash-attn`): `--attn flash_attention_2` trains faster.

### 3.3 Several GPUs

* **Training, data parallel (DDP)**: every GPU holds a full copy of the model, so the per-GPU table above still applies.
  ```bash
  accelerate launch --num_processes 4 scripts/04_train_lora.py --batch_size 4 --grad_accum 1   # 4×4×1 = 16
  ```
  QLoRA works with DDP too. The script places each process on its own GPU through `LOCAL_RANK`.
* **Inference of the 4B model**: one GPU is enough (the ~2,100 test examples take a few minutes with vLLM). Use the other GPUs to run things **in parallel**: for example, baseline generation on GPU 0 and training on GPU 1:
  ```bash
  CUDA_VISIBLE_DEVICES=0 python scripts/02_generate.py --out outputs/baseline &
  CUDA_VISIBLE_DEVICES=1 python scripts/04_train_lora.py --out checkpoints/sft
  ```
* **A model that doesn't fit on one GPU** (for example the 12B judge on 24 GB cards): split it with tensor parallelism, `--judge_tensor_parallel 2` (or `--tensor_parallel 2` in `02_generate.py`). This needs 2 or 4 GPUs of the same type.

### 3.4 Rough running times (ASSUMPTION, not measured)

| step | 1× A100-80 | 1× RTX 4090 |
|---|---|---|
| dataset (20,000 inputs, CPU) | about 4 min | about 4 min |
| LLM rewording 1b (Qwen3-30B-A3B, ~10,000 + ~10,000 rewrites + checks) | about 40-90 min | FP8 writer or skip |
| generation, ~6,000 examples (vLLM) | about 10-25 min | about 25-45 min |
| LoRA SFT, 2 epochs, ~13,300 examples (the system prompt is ~1.3k tokens) | about 2-3.5 h | about 4-7 h |
| DPO (optional), 1 epoch, 3,000 pairs | about 30-60 min | about 1-2 h |
| judge, 300 examples (12B) | about 3-5 min | needs 2 GPUs or 4-bit |

---

## 4. Key decisions and why

| # | Decision | Why |
|---|---|---|
| 1 | **Strict JSON output with a fixed schema** (`prompts.py`) | Free-text answers can't be evaluated automatically. A schema makes every property (decision, ingredients, quantities, time) machine-checkable. "Format validity" becomes a metric of its own, and it is exactly what fine-tuning is expected to fix. |
| 2 | **Synthetic data from a recipe knowledge base + deterministic solver**, not LLM-generated labels | The label "can I cook X?" is **computed** (ingredients present, quantities ≥ requirement scaled to servings, constraints satisfied), so the ground truth is exact and the evaluation is reproducible. An LLM-labelled dataset would bake the labeller's mistakes into both training and testing. |
| 3 | **Labels follow the text**: after rendering an input, quantities are re-parsed from the rendered text and the solver recomputes the label. Samples whose label doesn't match the intended category are re-drawn. | Rounding or unit conversion (e.g. 250 ml → "1 cup") could otherwise silently flip a label. |
| 4 | **Two kinds of requests**: *specific* ("Can I make pancakes?") and *open* ("What can I make?") | These are the two natural user intents. They stress different skills (checking a known recipe vs. finding a feasible one). |
| 5 | **"No" cases come in clean types**: missing required ingredient, insufficient quantity, violated hard constraint (specific requests), and open requests where nothing is possible | Each failure reason gets its own per-category score, and a category is kept only if ALL its blockers are of that type. A NO is produced only from a provable reason: a missing **required** ingredient is removed together with every allowed substitute; optional items (garnish, extra flavour) never cause a NO; seasonings are never the reason. |
| 6 | **9 invalid-input types** (off-topic, no ingredients, missing quantities, unrealistic quantity, non-food items, non-food request, non-English incl. an English list with a foreign question, gibberish, several dishes asked at once) | They cover "not about cooking", "missing something essential" and "nonsense values". For now the model only has to say `invalid_input` (reason text is not scored). Scoring the reason is a possible extension (see §8). |
| 7 | **Negative (wrong) outputs are generated for every input, but NOT used in SFT** | SFT should only imitate correct answers. The negatives (16 typed errors: wrong decision, hallucinated ingredient, ingredient used only in the steps, quantity exceeded, the same item split over several lines, a unit that can't be checked, a specific item swapped for another of its kind, a known dish missing a required ingredient, constraint violation, wrong dish, wrong reason, broken format, schema violation, false invalid, answering an invalid input, ...) have two uses: (a) **DPO** chosen/rejected pairs (`05_train_dpo.py`), and (b) **testing the evaluator**: the verifier must reject 100% of them (`07_meta_eval.py`), and the judge must rank gold above them. |
| 8 | **For invalid inputs, the gold output is the refusal** (`invalid_input`). The negatives are outputs that answer anyway or have a broken format. | "Correct output" always means "the right answer for this input". For an invalid input, the right answer is to refuse. |
| 9 | **70/30 split by GROUP, decided at generation time, stratified by category** | A group is one input plus its paraphrase and its counterfactual twin (below). The whole group, with all its outputs, stays on one side, so no near-copy of a test input is ever trained on. The audit verifies 0 exact duplicates and < 1% near-duplicates (word 3-gram Jaccard ≥ 0.8) between train and test. 5% of train groups are held out to monitor eval loss. |
| 10 | **Base model: `Qwen/Qwen3-4B-Instruct-2507`** | Qwen3-4B is a good choice: strong instruction following and JSON ability for its size, Apache-2.0 licence, and small enough for LoRA on a single 24 GB GPU. The *Instruct-2507* release is the non-thinking variant, so it answers directly without `<think>` blocks. That is faster and makes the JSON contract easier to keep. The newer Qwen3.5-4B exists, but at the time of writing it needs development versions of transformers/vLLM. It's a possible extra comparison, not the default. |
| 11 | **Same system prompt for baseline and fine-tuned model; greedy decoding** | The comparison isolates the effect of fine-tuning, and evaluation is deterministic. |
| 12 | **LoRA (r=16, α=32, all linear layers, lr 2e-4, 2 epochs, loss on the answer only)** | Standard, well-tested LoRA settings. Adapting all linear layers works better than attention-only. Training only on the completion means the model learns to *produce* answers, not to memorise the system prompt. The adapter is small (tens of MB) and can be loaded on top of the base model in vLLM. |
| 13 | **Rule-based verifier as the primary evaluator; LLM judge (Gemma-3-12B-IT) only as a secondary one** | Most of what matters (format, decision, hallucinated ingredients, quantities, diet/time/oven/servings constraints) is checked **exactly** by rules. An LLM judge is slower, noisier and biased, so it is used only for what rules can't check: recipe coherence, explanation quality, taste/meal constraints. A judge from a **different model family** (Gemma vs Qwen) avoids self-preference bias. It is reference-guided (it sees the solver's facts), and its reliability is measured. So the judge is **recommended but not required**. |
| 14 | **Headline metric: Task Success** (strict JSON + schema valid + correct decision + for "yes": recipe grounded in the pantry in both the ingredient list and the steps, convertible quantities whose per-item sum is available, a complete recipe, constraints met, right dish; for a specific "no": at least one true reason named)
, reported with a 95% bootstrap CI and an exact McNemar test before vs. after | One number that answers "did the system do its job end to end?", plus standard statistics to show that the improvement is not noise. The detailed metrics explain *why* it moved. |
| 15 | **Only water, salt and black pepper are free**; everything else must be in the pantry | This makes "grounding" well defined. Without it, every recipe could "assume" oil, sugar, flour, and so on. |
| 16 | **Dish families with variants** ("pancakes" → classic / banana / blueberry) | A user asking for "pancakes" may get any variant they can make; asking for "banana pancakes" means exactly that variant. The verifier accepts any name of the family for a family request. |
| 17 | **Every recipe item has a role**: required, substitutable (a group with conversion ratios: any cooking oil, any milk, lime for lemon, cooked rice for rice...), or optional | Real cooks substitute and skip garnish. Without roles, "no basil → can't make pasta" would be taught as a fact, which is wrong. The gold explanation names every substitution and every skipped optional item. |
| 18 | **Active vs total time** (and the reason for passive time: soaking, rising, chilling) | "I have 30 minutes" must rule out overnight oats and falafel from dried chickpeas, even though the hands-on time is 5-40 minutes. Time limits apply to the total. |
| 19 | **User profile** (diet, allergies, likes, dislikes) inside the input text, plus counterfactual pairs | Diet and allergies are hard constraints; likes/dislikes are soft (they change which dish is suggested, never the yes/no answer). In ~8% of groups only the profile changes and the gold answer flips, which teaches the model to actually read the profile. |
| 20 | **Held-out phrasing templates**: every 5th template of every phrasing bank is used only in test (in about half of the test inputs) | Measures whether the model learned the task rather than the templates: task success is reported separately for "seen templates" and "held-out templates". |
| 21 | **Ambiguous diet facts are never asked** (e.g. "is parmesan vegetarian?", "is oat milk gluten-free?") | Such examples are rejected at generation time, so no label depends on a fact that real products disagree on. |


---

## 5. Input/output contract (summary)

See `kitchen_ai/prompts.py` for the exact text given to the model.

**Valid input** = English text with (a) at least one food ingredient, **each with a numeric quantity**, and (b) a cooking request, specific or open. If there is no request, the input counts as open. It may include constraints: diet (vegan, vegetarian, pescatarian, gluten-free, dairy-free, nut-free, egg-free, halal, kosher, low-carb), allergies (nuts, eggs, dairy, gluten, soy, sesame, shellfish), taste (sweet/savory), spice (spicy/mild), cuisine (Italian, Mexican, Asian, Indian, Middle Eastern, American), meal (breakfast/main/dessert/snack), time limit (total time), equipment (no oven, no blender, no grill, no air fryer, no slow cooker, no pressure cooker, only a microwave, no cooking), excluded ingredients, servings. It may include a user profile ("Profile: vegan; allergic to nuts; likes mushrooms; dislikes olives.", or the same in plain sentences): diet and allergies are hard constraints, likes and dislikes are soft. "0 eggs" means the user has no eggs.


**Output, invalid input:**
```json
{"status": "invalid_input", "reason": "Some ingredients have no quantity; please give an amount for each one."}
```
**Output, valid input** (`recipe` is non-null if and only if `can_cook` is `"yes"`; units ∈ g, kg, ml, l, pcs, tsp, tbsp, cup):
```json
{"status": "ok", "request_type": "specific", "can_cook": "yes", "dish": "Pancakes",
 "explanation": "Yes, you can make pancakes for 2 servings: ...",
 "recipe": {"title": "Pancakes", "servings": 2, "time_minutes": 20,
            "active_minutes": 20,
            "ingredients": [{"name": "flour", "quantity": 150, "unit": "g"}, ...],
            "steps": ["Whisk flour, sugar and baking powder in a bowl.", "..."]}}
```

---

## 6. Dataset

Defaults: `--n 20000` inputs, **60% yes / 28% no / 12% invalid**, 4 negative outputs per input. With the
default seed: 13,976 train inputs (13,287 for SFT + 689 for eval loss), 6,024 test inputs, ~53,000 DPO pairs
(DPO uses 3,000 of them, balanced per error type).

| category | share | gold | how it is built |
|---|---|---|---|
| specific_yes | 33% | yes | the variant or the family ("pancakes") is requested; 70% of pantries hold 1.2-3× the need, ~20% only 1.0-1.12× (boundary), ~25% use a substitute, optional items present with p = 0.6; 0-2 satisfied constraints |
| open_yes | 27% | yes | pantry built around one recipe (30%: two recipes); taste, meal, cuisine and spice constraints allowed; the suggested dish is the best feasible one (no disliked items, liked items first, a real meal rather than a dip) |
| specific_no_missing | 8% | no | one required, non-seasoning slot is removed together with every allowed substitute; 10% written as "0 X" |
| specific_no_insufficient | 8% | no | one required item at 20-80% of the need, 45% of them **near the boundary** (85-97%), **or** enough for the default servings but 2-3× more servings requested |
| specific_no_constraint | 7% | no | everything is available, but a hard constraint is violated: diet / allergy (also from the profile; kosher also forbids meat with dairy), exclusion, total time (incl. soaking/rising/chilling), equipment (no oven, no blender, no grill, no air fryer, no slow cooker, no pressure cooker, microwave only, no cooking), spicy / mild |
| open_no | 5% | no | every substantial item violates the diet / allergy, or needs cooking when no cooking is possible; only seasonings are left |
| invalid_* (9 types) | 12% (1.33% each) | invalid | off-topic, no ingredients, missing quantities (never only on a seasoning), unrealistic or negative quantity, non-food items, non-food request, non-English (40% of them mixed: English list, foreign question), gibberish, multiple dishes in one message |

**Hard cases on purpose** (counts for the default build): ~650 paraphrase siblings, ~350 counterfactual profile twins,
~160 near-boundary quantities, ~180 servings scaling, ~65 "0 X" items, ~60 passive-time traps, ~1,170 inputs with a profile.

**Balanced dishes:** the KB has more vegetarian and stovetop dishes than a real home menu, so `data_gen.pick_recipe` draws
dishes with weights (raking over two margins, capped to 0.25-4×) that target, per example, 32% meat / 14% fish / 30%
eggs-or-dairy vegetarian / 24% plant-only, and 42% stovetop / 20% oven / 12% no-cook / 8% grill / 6% air fryer / 5% microwave /
4% slow cooker / 3% pressure cooker, plus 25% sweet and 18% breakfast, and by cuisine region 26% generic / 16% American / 16%
Asian (Japanese, Korean, Thai, Chinese, Vietnamese) / 8% Mexican / 7% Italian / 6% each Mediterranean (Greek, Spanish),
Middle Eastern, Indian / 3% each French, British / 1.5% each African, Caribbean. With the default build every one of the 357 dishes
appears and the 10 most common dishes are ~10% of the examples.

**Dataset v5 additions (how real messages differ from templates):**
* **Unknown items** (30% of valid inputs): things outside the KB (capers, bbq sauce, cola, saffron...) that no dish needs. The
  model must ignore them; the verifier accepts them as listed (no amount check).
* **Fuzzy amounts:** number words ("two eggs", "a dozen eggs") and hedges ("about 200 g") that mean the same number.
* **Typos** in ~4% of item names ("mniced pork") and **brand names** (Philadelphia, Heinz, Kikkoman, Barilla...).
* **Long pantries:** 15% of pantries get 9-17 extra items (up to ~30 lines); **party servings** 8/10/12 in 7% of requests.
* **Two equipment limits** at once ("no oven and no air fryer"), and a **low-carb** diet. Lifestyle diets (vegan,
  vegetarian, low-carb, gluten-free) are weighted up, so they are asked about at least as often as rare allergies.
* **Amounts as people write them:** "1/2 cup", "1 ½ cups", "half a cup", "2 teaspoons", "200 grams", "1 pound".
* **Several reasons for "no":** ~40% of the missing / not-enough examples have 2-3 problems at once, and the answer must
  name all of them.
* **Look-alikes that are not substitutes** (~290 examples): peanut butter but no butter, coconut milk but no milk,
  egg noodles but no eggs, sweet potatoes but no potatoes... The answer is "no" and says the look-alike can't replace it.
* **Held-out constraint pairs (compositional generalization):** 8 pairs (vegan + time limit, gluten-free + no oven,
  low-carb + exclusion, halal + no oven, dairy-free + mild, kosher + mild, vegetarian + no blender, gluten-free +
  vegetarian) never appear together in train; ~80 test examples combine them (tag `heldout_combo`).
* **Human-written test set** (`human_testset/`, `scripts/11_human_testset.py`): people write real messages and only
  annotate what they contain; the solver gives the label. `run_all.sh` evaluates it automatically when entries exist.
  See `human_testset/HOW_TO_WRITE.md`.
* **18 cuisines:** 29 new dish families (Japanese, Korean, Thai, Vietnamese, Greek, Spanish, French, African,
  Caribbean) and 9 new ingredients (gochujang, mirin, nori, plantains, chorizo, bean sprouts, rice paper, berbere,
  jerk seasoning). "Asian" also accepts a Japanese/Korean/Thai/Chinese/Vietnamese dish, "Mediterranean" a Greek/Spanish one.
* **Held-out dishes:** 18 dish families (10%) never appear in train, not as the request and not as the answer. About 10%
  of the test set uses them (tag `heldout_dish`), so the metrics show whether the model learnt the rules or the dishes.
* **LLM rewording (stage 1b, GPU):** Qwen3-30B-A3B rewrites ~50% of valid inputs and ~50% of gold explanations/steps.
  An input rewrite is kept only if the numbers, every pantry item, every constraint keyword, the dish name and the
  negations are still there and an LLM equivalence check says YES; an answer rewrite only if every other JSON field is
  unchanged and it passes the verifier exactly as the rule-based answer does. Otherwise the original text stays, so labels
  never change. Tags `llm_input` / `llm_output`; the originals are kept in `input_text_template` / `gold_output_template`.
  DPO keeps the rule-based gold as "chosen", so chosen and rejected differ only in the error, not in style.

**Surface variety:** 6 pantry layouts, many item formats ("200g flour", "flour: 200 g", "eggs x3", "2 cans of chickpeas",
"1 stick of butter"), mixed units (g/kg/oz/lb/ml/l/cups/tbsp/cans/sticks), ingredient aliases (mince, courgette, garbanzo
beans...), 20+ phrasings for every request, constraint and profile item, and random ordering. Every 5th phrasing template
is held out for the test split.

### 6.1 Data quality validation (exit criteria)

| check | how | target | result (default build) |
|---|---|---|---|
| KB consistency | `pytest tests` (times, roles, steps mention only the recipe's items, method words, plausible amounts, substitutes convertible, aliases unique, the exact pantry of every recipe is feasible) | 100% | 1,390 / 1,390 |
| gold outputs pass the verifier | `07_meta_eval.py` | 100% | 100% |
| adversarial negatives rejected | `07_meta_eval.py` | 100% | 100% (all 16 types) |
| labels reproducible from the stored pantry by the solver | `08_audit_dataset.py` | 100% | 100% |
| train/test exact duplicates; groups in both splits; held-out templates in train | `08_audit_dataset.py` | 0 | 0 / 0 / 0 |
| train/test near-duplicates (Jaccard ≥ 0.8) | `08_audit_dataset.py` | < 1% | 0.05% |
| label and category shares | `08_audit_dataset.py` | within ±2 points | all within |
| manual review | `outputs/audit/review_sheet.md`, 150 stratified examples | 0 errors | to do by a person (the errors found in the developer's own pass were fixed in the generator / KB) |
| independent LLM check | `10_independent_labeler.py` (GPU) | every disagreement reviewed | to run |

## 7. Metrics

| group | metric | definition |
|---|---|---|
| **Headline** | **Task Success Rate** (+95% bootstrap CI) | share of test inputs answered completely correctly (see decision #14) |
| Format | Strict JSON rate | output is exactly one JSON object (no markdown fences or extra text) |
| | Schema-compliance rate | object follows the contract (required keys, enums, types, recipe iff yes) |
| Classification | Accuracy, **Macro-F1**, confusion matrix | 3 classes: invalid / yes / no (plus "other" for unparseable) |
| | Invalid-input P / R / F1 | binary detection of invalid inputs |
| | False-yes rate / false-no rate | among valid inputs: said "yes" when it can't be cooked (the dangerous error) / said "no" when it can |
| | Request-type accuracy | specific vs open recognised correctly |
| Faithfulness / grounding | **Ingredient precision** (1 − hallucination) | share of recipe ingredients that exist in the pantry (staples excluded) |
| | Hallucination rate | share of recipes with at least one ingredient not in the pantry |
| | Quantity compliance | share of recipes where every quantity ≤ the available amount (after unit conversion) |
| | Constraint-satisfaction rate | diet & allergies (incl. kosher meat/dairy), exclusions, time limit, equipment, spicy/mild, cuisine of known dishes, servings (rule-checked) |
| | Dish match | the recipe is the requested dish (specific requests) |
| | Recipe completeness | ≥ 2 steps, and a known dish contains all its required ingredients (or allowed substitutes) |
| | Unlisted-in-steps rate | share of recipes whose steps use a pantry item missing from the ingredient list (reported, not a failure) |
| | Preference satisfaction | for users with dislikes: share of correct "yes" recipes that avoid a disliked item whenever the gold answer could |
| Explanation | Blocker recall | for correct "no" answers: share of the true reasons (missing item / violated constraint) named in the explanation. A specific "no" with recall 0 is not counted as a task success. |
| Similarity | ROUGE-L F1, BERTScore (optional) | recipe text vs. the gold recipe (specific requests). Secondary, because a different but valid recipe is fine. |
| LLM judge (optional) | recipe quality 1-5, explanation quality 1-5, soft-constraint ok | G-Eval style rubric, reference-guided, Gemma-3-12B-IT |
| Comparison | exact McNemar test | paired test of task success, baseline vs. fine-tuned (how many examples were fixed vs. broken) |
| Robustness | task success by tag | seen vs. held-out templates, near-boundary, servings scaling, counterfactual, paraphrase, with/without profile |
| Meta-evaluation | gold pass rate, negative detection rate, judge pairwise accuracy | is the evaluation itself trustworthy? |

---

## 8. Assumptions, limitations, extensions

**Assumptions (marked as such in the code):**
* English only. Water, salt and black pepper are always available.
* Approximate kitchen densities and piece weights for unit conversion (e.g. 1 cup flour ≈ 127 g, 1 egg ≈ 50 g, 1 stick of butter = 113 g, 1 can of beans ≈ 240 g drained). An amount that cannot be converted (no density or piece weight) is never guessed: the verifier rejects it.
* Constraints are optional in a valid input. Only ingredients and quantities, plus an explicit or implicit request, are required.
* "Unrealistic quantity" means negative, or ≥ 20× a generous home-kitchen maximum. Valid inputs stay well below that, so there is no grey zone. "0 X" is valid and means the user has none.

**Limitations:**
* Labels come from a knowledge base of 357 recipe variants. In *open* "no" cases, a creative model could propose a dish outside the KB. We reduce this by building such pantries only from diet- or allergy-incompatible items or from items that need cooking when "no cooking" is required, plus seasonings. The LLM judge and the independent labeler can flag remaining disagreements.
* Substitution groups and optional items are a modelling choice (documented in `kb/substitutions.json` and `outputs/kb_report.md`); someone may disagree with a single entry, which is why the KB report exists.

* Template-based text is less diverse than real user text. Results on real users may be lower.
* Taste, meal-type and cuisine constraints of a model's *own* (non-KB) recipe can only be checked by the judge.

**Possible extensions:**
* Paraphrase the inputs with a larger LLM (keeping the structured metadata) to make the text more natural.
* Require an `error_type` field for invalid inputs and score it (classification F1). That is the "explain why it is invalid" extension.
* Add Hebrew inputs. Hold out whole recipes to measure generalisation to unseen dishes. Compare against Qwen3.5-4B or a thinking-mode baseline (`--enable_thinking` with `Qwen/Qwen3-4B`).
