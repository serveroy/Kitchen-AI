"""Stage 1b (GPU, optional but recommended) - make the dataset's TEXT less template-like with an LLM,
without ever changing a label.

The rule-based generator (stage 1) decides every label and every recipe. This stage only rewords:
  A. inputs:  a share of the VALID user messages is rewritten as a person would type it (word order,
              casual style, merged sentences). Kept ONLY if all checks pass:
                - the same numbers (number words count as digits), no new numbers;
                - every pantry item is still named, no new knowledge-base ingredient appears;
                - every constraint / request keyword (no, without, allergic, vegan, oven, minutes, people,
                  the dish name, the cuisine ...) is still there, and negations did not disappear;
                - length within 0.5x-2x;
                - an LLM equivalence check answers YES ("same ingredients, amounts, request and limits?").
              Invalid inputs are never rewritten (an LLM tends to "fix" exactly what makes them invalid).
  B. outputs: a share of the gold answers gets its "explanation" and recipe "steps" reworded. Every other
              field must stay identical, and the new gold must pass the verifier exactly like the original
              (task success, all ingredients grounded, quantities within the pantry, constraints respected,
              blocker recall 1.0 for "no" answers). Otherwise the rule-based answer is kept.
Anything that fails a check silently keeps the original text, so the dataset is never worse than stage 1.
The original texts are kept in input_text_template / gold_output_template, and the examples are tagged
llm_input / llm_output, so metrics can be split by them.

Usage (after stage 1, on one GPU):
  CUDA_VISIBLE_DEVICES=0 python scripts/01b_llm_augment.py --data data
  python scripts/01b_llm_augment.py --data data --backend mock     # CPU dry run of the whole pipeline
"""
import argparse
import json
import os
import random
import re
import sys

import _common  # noqa: F401  (sets sys.path)
from _common import read_jsonl, write_json
from kitchen_ai.dataset_io import write_dataset_files
from kitchen_ai.knowledge_base import CUISINES
from kitchen_ai.verifier import _one_edit, parse_output, scan_text_ingredients, verify

PARA_SYSTEM = """You rewrite messages that users send to a cooking assistant, so they sound like different real people.
Rules:
- Keep EVERY ingredient, with exactly the same amount and unit (write amounts as digits, e.g. "2 eggs", "200 g").
- Keep the requested dish (same name), the number of people, and every limit or preference (diet, allergy,
  equipment, time, spice, cuisine, meal, likes/dislikes, profile) with the same meaning.
- Do not add, remove, fix or guess anything. Do not answer the question.
- Change the style freely: order, casual or formal tone, one paragraph or a list, short or chatty.
Reply with the rewritten message only."""

EQUIV_SYSTEM = """You compare two messages sent to a cooking assistant.
Answer YES only if they contain exactly the same ingredients with the same amounts, the same request
(same dish or an open question, same number of people) and the same limits and preferences. Otherwise answer NO.
Reply with one word: YES or NO."""

OUT_SYSTEM = """You polish the answers of a cooking assistant. You get one JSON answer.
Rewrite ONLY the "explanation" text and, if there is a recipe, the "steps" (a list of strings), in clear,
natural, varied English. Rules:
- Keep the meaning: the same decision, the same reasons, the same dish, every ingredient name exactly as
  written in the recipe, every number and unit.
- In the explanation, keep every ingredient, limit and amount that the original mentions.
- In the steps, keep the same order of actions and use only ingredients listed in the recipe; you may
  merge or split steps and add cooking cues (until golden, until soft), but no new ingredients.
- Change NOTHING else in the JSON.
Reply with the full JSON object only, no code fences."""

NUM_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
             "ten": 10, "eleven": 11, "twelve": 12, "dozen": 12, "half": 0.5}
NUM_RE = re.compile(r"\d+(?:[.,]\d+)?|\b(?:" + "|".join(NUM_WORDS) + r")\b", re.I)
NEG_RE = re.compile(r"\b(?:no|not|without|never|avoid|can't|cannot|don't|doesn't|won't|off limits|allergic)\b|n't\b", re.I)
KEEP_WORDS = ["vegan", "vegetarian", "pescatarian", "halal", "kosher", "gluten", "dairy", "lactose", "nut", "nuts",
              "peanut", "peanuts", "soy", "sesame", "shellfish", "pork", "alcohol", "low-carb", "keto", "allergic",
              "allergy", "allergies", "minutes", "minute", "min", "hour", "hours", "oven", "microwave", "blender",
              "grill", "air fryer", "slow cooker", "pressure cooker", "stove", "spicy", "hot", "mild", "sweet",
              "savory", "savoury", "breakfast", "lunch", "dinner", "dessert", "snack", "people", "person",
              "servings", "serves", "profile", "like", "likes", "love", "hate", "dislike", "dislikes",
              *[c.lower() for c in CUISINES]]
KEEP_RE = {w: re.compile(r"\b" + re.escape(w) + r"\b", re.I) for w in KEEP_WORDS}


def numbers(text: str) -> list[float]:
    out = []
    for m in NUM_RE.findall(text):
        w = m.lower()
        out.append(float(NUM_WORDS[w]) if w in NUM_WORDS else float(w.replace(",", ".")))
    return sorted(out)


def named(name: str, text_low: str) -> bool:
    """name appears in the text, also with one typo (the inputs contain deliberate typos)."""
    name = name.lower()
    if name in text_low:
        return True
    words, k = re.findall(r"[a-z']+", text_low), len(name.split())
    return any(_one_edit(" ".join(words[i:i + k]), name) for i in range(len(words) - k + 1))


def input_ok(ex: dict, new: str) -> tuple[bool, str]:
    old = ex["input_text"]
    if not (0.5 <= len(new) / max(1, len(old)) <= 2.0):
        return False, "length"
    if numbers(new) != numbers(old):
        return False, "numbers"
    low = new.lower()
    for item, shown in (ex.get("pantry_names") or {}).items():
        if not named(shown, low) and not named(item, low) and item not in scan_text_ingredients(new):
            return False, "item_missing"
    for extra in ex.get("extra_items") or []:
        if not named(extra, low):
            return False, "item_missing"
    allowed = set(scan_text_ingredients(old)) | set(ex.get("pantry") or {})
    if set(scan_text_ingredients(new)) - allowed:
        return False, "item_added"
    for w, rx in KEEP_RE.items():
        if rx.search(old) and not rx.search(new):
            return False, "keyword"
    dish = ex.get("requested_dish_text")
    if dish and dish.lower() not in low:
        return False, "dish"
    if len(NEG_RE.findall(new)) < len(NEG_RE.findall(old)):
        return False, "negation"
    return True, "ok"


def output_ok(ex: dict, new_text: str) -> tuple[bool, str, str | None]:
    obj, _ = parse_output(new_text)
    old = json.loads(ex["gold_output"])
    if obj is None:
        return False, "unparseable", None

    def frozen(o):
        o = json.loads(json.dumps(o))
        o.pop("explanation", None)
        if isinstance(o.get("recipe"), dict):
            o["recipe"].pop("steps", None)
        return o
    if frozen(obj) != frozen(old):
        return False, "other_fields_changed", None
    if not isinstance(obj.get("explanation"), str) or not obj["explanation"].strip():
        return False, "explanation", None
    if old.get("recipe") and (not isinstance(obj["recipe"].get("steps"), list) or not obj["recipe"]["steps"]
                              or not all(isinstance(s, str) and s.strip() for s in obj["recipe"]["steps"])):
        return False, "steps", None
    if not set(numbers(old["explanation"])) <= set(numbers(obj["explanation"])):
        return False, "numbers", None
    new_s = json.dumps(obj, ensure_ascii=False)
    r_old, r_new = verify(ex, ex["gold_output"]), verify(ex, new_s)
    for k in ("task_success", "schema_valid", "label_correct"):
        if not r_new[k]:
            return False, "verifier_" + k, None
    for k in ("steps_hallucinated", "unlisted_in_steps", "constraint_violations", "over_pantry", "complete_issues"):
        if len(r_new.get(k) or []) > len(r_old.get(k) or []):
            return False, "verifier_" + k, None
    if r_old.get("blocker_recall") is not None and (r_new.get("blocker_recall") or 0) < r_old["blocker_recall"]:
        return False, "verifier_blocker_recall", None
    return True, "ok", new_s


def run_llm(a, convs, temperature, max_new_tokens):
    if not convs:
        return []
    if a.backend == "mock":  # CPU dry run: echo (inputs get a greeting; outputs come back unchanged)
        out = []
        for c in convs:
            sys_txt, user = c[0]["content"], c[-1]["content"]
            if sys_txt is EQUIV_SYSTEM:
                out.append("YES")
            elif sys_txt is PARA_SYSTEM:
                out.append("Hi! " + user)
            else:
                out.append(user)
        return out
    from kitchen_ai.inference import generate
    return generate(a.model, convs, backend=a.backend, max_new_tokens=max_new_tokens, temperature=temperature,
                    gpu_memory_utilization=a.gpu_memory_utilization, max_model_len=a.max_model_len,
                    tensor_parallel=a.tensor_parallel, batch_size=a.batch_size)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data")
    ap.add_argument("--model", default="Qwen/Qwen3-30B-A3B-Instruct-2507", help="writer (a different, bigger model "
                    "than the one we fine-tune)")
    ap.add_argument("--backend", default="vllm", choices=["vllm", "hf", "mock"])
    ap.add_argument("--p_input", type=float, default=0.5, help="share of valid inputs to reword")
    ap.add_argument("--p_output", type=float, default=0.5, help="share of valid gold answers to reword")
    ap.add_argument("--no_equiv_check", action="store_true", help="skip the LLM equivalence check of inputs")
    ap.add_argument("--gpu_memory_utilization", type=float, default=0.88)
    ap.add_argument("--max_model_len", type=int, default=4096)
    ap.add_argument("--tensor_parallel", type=int, default=1)
    ap.add_argument("--batch_size", type=int, default=16)
    ap.add_argument("--val_frac", type=float, default=0.05)
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()

    path = os.path.join(a.data, "all.jsonl")
    data = read_jsonl(path)
    if any("input_text_template" in e or "gold_output_template" in e for e in data):
        sys.exit(f"{path} is already augmented: rebuild it with stage 1 first")
    rng = random.Random(a.seed)
    valid = [e for e in data if e["input_valid"]]
    pick_in = [e for e in valid if rng.random() < a.p_input]
    pick_out = [e for e in valid if rng.random() < a.p_output]
    report = {"inputs_tried": len(pick_in), "outputs_tried": len(pick_out), "input_rejects": {}, "output_rejects": {}}

    # A. inputs
    paras = run_llm(a, [[{"role": "system", "content": PARA_SYSTEM}, {"role": "user", "content": e["input_text"]}]
                        for e in pick_in], temperature=0.8, max_new_tokens=512)
    cand = []
    for e, p in zip(pick_in, paras):
        p = p.strip().strip('"').strip()
        ok, why = input_ok(e, p)
        if ok:
            cand.append((e, p))
        else:
            report["input_rejects"][why] = report["input_rejects"].get(why, 0) + 1
    if not a.no_equiv_check:
        ans = run_llm(a, [[{"role": "system", "content": EQUIV_SYSTEM},
                           {"role": "user", "content": f"Message A:\n{e['input_text']}\n\nMessage B:\n{p}"}]
                          for e, p in cand], temperature=0.0, max_new_tokens=4)
        kept = [(e, p) for (e, p), x in zip(cand, ans) if x.strip().upper().startswith("YES")]
        report["input_rejects"]["llm_not_equivalent"] = len(cand) - len(kept)
        cand = kept
    for e, p in cand:
        e["input_text_template"], e["input_text"] = e["input_text"], p
        e["tags"] = e.get("tags", []) + ["llm_input"]
    report["inputs_kept"] = len(cand)

    # B. outputs (explanation + steps)
    outs = run_llm(a, [[{"role": "system", "content": OUT_SYSTEM}, {"role": "user", "content": e["gold_output"]}]
                       for e in pick_out], temperature=0.6, max_new_tokens=1536)
    kept = 0
    for e, o in zip(pick_out, outs):
        ok, why, new_s = output_ok(e, o)
        if ok:
            e["gold_output_template"], e["gold_output"] = e["gold_output"], new_s
            e["tags"] = e.get("tags", []) + ["llm_output"]
            kept += 1
        else:
            report["output_rejects"][why] = report["output_rejects"].get(why, 0) + 1
    report["outputs_kept"] = kept

    # no duplicate inputs after rewording
    seen = {}
    for e in data:
        if e["input_text"] in seen and "input_text_template" in e:
            e["input_text"] = e.pop("input_text_template")
            e["tags"] = [t for t in e["tags"] if t != "llm_input"]
            report["inputs_kept"] -= 1
        seen[e["input_text"]] = e["id"]

    write_dataset_files(data, a.data, a.val_frac, a.seed)
    write_json(os.path.join(a.data, "augment_report.json"), report)
    print(json.dumps(report, indent=1))
    print(f"rewrote {a.data}/ (kept {report['inputs_kept']}/{len(pick_in)} inputs, {kept}/{len(pick_out)} answers)")


if __name__ == "__main__":
    main()
