"""Stage 11 - turn a HUMAN-WRITTEN test set into an evaluation file.

People write real messages and annotate, for each one, what it contains (pantry with amounts, requested dish,
servings, constraints, profile). The label is NOT written by hand: the same rule-based solver as the synthetic
data decides yes / no and the reasons, so a human set and the generated set are scored in exactly the same way.

Input  : human_testset/annotations.yaml   (format and examples in human_testset/HOW_TO_WRITE.md)
Output : data/human_test.jsonl            (same fields as data/test.jsonl; tag "human")
         data/human_test_report.md        (what was built, and every problem found in the annotations)

Usage:
  python scripts/11_human_testset.py                       # check + build (exits 1 if an annotation has an error)
  python scripts/11_human_testset.py --lists               # writes the ingredient / dish / constraint names to use
  # then evaluate any model on it, e.g.
  python scripts/02_generate.py --data data/human_test.jsonl --out outputs/human_baseline
  python scripts/03_evaluate.py --run outputs/human_baseline --data data/human_test.jsonl
"""
import argparse
import json
import os
import random
import re
import sys

import yaml

import _common  # noqa: F401  (sets sys.path)
from _common import write_jsonl
from kitchen_ai.data_gen import (INVALID_CATEGORIES, WANT, _dump, ambiguous_for, blocker_kind, make_gold_output,
                                 merged_constraints)
from kitchen_ai.knowledge_base import (ALLERGIES, CUISINES, DIETS, FAMILIES, INGREDIENTS, MEALS, METHOD_CONSTRAINTS,
                                       RECIPES, SPICE, lookup_dish)
from kitchen_ai.solver import choose_open_dish, resolve_request
from kitchen_ai.units import match_ingredient, normalize_unit, to_base

AMOUNT_RE = re.compile(r"^\s*(\d+(?:\.\d+)?|\d+/\d+|\d+ \d+/\d+)\s*([a-zA-Z .]*)$")
CONSTRAINT_KEYS = {"diet", "exclude", "method", "method2", "max_time", "spice", "cuisine", "taste", "meal"}
PROFILE_KEYS = {"diet", "allergies", "likes", "dislikes"}


def parse_qty(q: str) -> float:
    q = q.strip()
    if " " in q:
        whole, frac = q.split(" ", 1)
        return float(whole) + parse_qty(frac)
    if "/" in q:
        a, b = q.split("/")
        return float(a) / float(b)
    return float(q)


def parse_amount(item: str, amount) -> tuple[float | None, str | None]:
    """'200 g' / '0.5 cup' / '1 1/2 cups' / 3 -> amount in the ingredient's base unit."""
    ing = INGREDIENTS[item]
    m = AMOUNT_RE.match(str(amount))
    if not m:
        return None, f"amount {amount!r} for {item}: write a number and a unit, e.g. '200 g', '0.5 cup' or 3"
    qty, unit = parse_qty(m.group(1)), m.group(2).strip() or None
    if unit and normalize_unit(unit) is None and unit not in ("pcs", "piece", "pieces"):
        return None, f"unknown unit {unit!r} for {item}"
    base = to_base(ing, qty, None if unit in ("pcs", "piece", "pieces") else unit)
    if base is None:
        return None, f"cannot convert {amount!r} for {item} (unit {INGREDIENTS[item].unit})"
    return float(base), None


def build(a, rng) -> tuple[dict | None, list[str]]:
    errs = []
    text = (a.get("text") or "").strip()
    if not text:
        return None, ["empty text"]
    label = a.get("label", "valid")
    base = {"input_text": text, "template_ids": [], "negatives": [], "split": "test", "tags": ["human"],
            "author": a.get("author"), "extra_items": list(a.get("extra") or []), "decoy": None}
    if label == "invalid":
        t = a.get("invalid_type")
        if t not in INVALID_CATEGORIES:
            return None, [f"invalid_type must be one of {INVALID_CATEGORIES}"]
        ex = {**base, "input_valid": False, "category": "invalid_" + t, "pantry": {}, "pantry_names": {},
              "constraints": {}, "message_constraints": {}, "servings": None, "requested_dish": None,
              "requested_dish_text": None, "request_type": None, "request_kind": None, "profile": None,
              "gold": {"label": "invalid", "feasible": [], "blockers": [], "dish": None}}
        ex["gold_output"] = _dump(make_gold_output(ex, rng))
        return ex, []
    if label != "valid":
        return None, ["label must be 'valid' or 'invalid'"]

    pantry, names = {}, {}
    for written, amount in (a.get("pantry") or {}).items():
        item = written if written in INGREDIENTS else match_ingredient(str(written))
        if item is None:
            errs.append(f"pantry item {written!r} is not in the knowledge base: use a name from lists/ingredients.txt, "
                        f"or move it to 'extra' if no dish needs it")
            continue
        q, e = parse_amount(item, amount)
        if e:
            errs.append(e)
            continue
        pantry[item] = pantry.get(item, 0.0) + q
        names[item] = str(written)
    if not pantry:
        errs.append("a valid message needs at least one pantry item")

    cons = dict(a.get("constraints") or {})
    for k, v in cons.items():
        if k not in CONSTRAINT_KEYS:
            errs.append(f"unknown constraint {k!r} (allowed: {sorted(CONSTRAINT_KEYS)})")
    for d in cons.get("diet", []) or []:
        if d not in DIETS and d not in ALLERGIES:
            errs.append(f"unknown diet {d!r}")
    for k in ("method", "method2"):
        if cons.get(k) and cons[k] not in METHOD_CONSTRAINTS:
            errs.append(f"unknown {k} {cons[k]!r} (allowed: {METHOD_CONSTRAINTS})")
    if cons.get("spice") and cons["spice"] not in SPICE:
        errs.append(f"spice must be one of {SPICE}")
    if cons.get("cuisine") and cons["cuisine"] not in CUISINES:
        errs.append(f"cuisine must be one of {CUISINES}")
    if cons.get("taste") and cons["taste"] not in ("sweet", "savory"):
        errs.append("taste must be sweet or savory")
    if cons.get("meal") and cons["meal"] not in MEALS:
        errs.append(f"meal must be one of {MEALS}")
    excl = []
    for x in cons.get("exclude", []) or []:
        item = x if x in INGREDIENTS else match_ingredient(str(x))
        if item is None:
            errs.append(f"excluded item {x!r} is not in the knowledge base")
        else:
            excl.append(item)
    msg_cons = {k: v for k, v in cons.items() if k not in ("diet", "exclude") and v}
    if cons.get("diet"):
        msg_cons["diet_text"] = list(cons["diet"])
    if excl:
        msg_cons["exclude_text"] = excl
    profile = a.get("profile") or None
    if profile:
        for k in profile:
            if k not in PROFILE_KEYS:
                errs.append(f"unknown profile field {k!r} (allowed: {sorted(PROFILE_KEYS)})")
        for k in ("likes", "dislikes"):
            fixed = []
            for x in profile.get(k, []) or []:
                item = x if x in INGREDIENTS else match_ingredient(str(x))
                if item is None:
                    errs.append(f"profile {k} item {x!r} is not in the knowledge base")
                else:
                    fixed.append(item)
            if fixed:
                profile[k] = fixed

    dish_text = (a.get("dish") or "").strip() or None
    kind = name = None
    if dish_text:
        hit = lookup_dish(dish_text)
        if hit is None:
            errs.append(f"dish {dish_text!r} is not in the knowledge base (see lists/dishes.txt); the system only "
                        f"knows these dishes, so leave such messages out for now")
        else:
            kind, name = hit
    if errs:
        return None, errs

    merged = merged_constraints(msg_cons, profile)
    srv = a.get("servings")
    gold: dict = {"blockers": [], "dish": None}
    ok_plan, ok_all = choose_open_dish(pantry, merged, srv)
    gold["feasible"] = [p.recipe for p in ok_all]
    if dish_text:
        plan = resolve_request(kind, name, pantry, merged, srv)
        gold.update(label="yes" if plan.feasible else "no", blockers=plan.blockers, dish=plan.recipe, plan=plan.__dict__)
        if plan.feasible:
            cat = "specific_yes"
        else:
            kinds = {blocker_kind(b) for b in plan.blockers}
            inv = {v: k for k, v in WANT.items() if k.startswith("specific_no")}
            cat = inv.get(next(iter(kinds))) if len(kinds) == 1 else "specific_no_mixed"
    else:
        gold["label"] = "yes" if ok_plan else "no"
        cat = "open_yes" if ok_plan else "open_no"
        if ok_plan:
            gold.update(dish=ok_plan.recipe, plan=ok_plan.__dict__)
        else:
            gold["open_no_reason"] = "No. Nothing you have makes a complete dish that fits your request."
    ex = {**base, "input_valid": True, "category": cat, "request_type": "specific" if dish_text else "open",
          "request_kind": kind, "requested_dish": name, "requested_dish_text": dish_text, "servings": srv,
          "pantry": {k: round(v, 2) for k, v in pantry.items()}, "pantry_names": names, "constraints": merged,
          "message_constraints": {k: v for k, v in msg_cons.items() if v}, "profile": profile, "gold": gold}
    warn = []
    if ambiguous_for(pantry, merged):
        warn.append("WARNING: an item is ambiguous for this diet (e.g. curry paste for vegan): the label may be debatable")
    ex["gold_output"] = _dump(make_gold_output(ex, rng))
    return ex, warn


def write_lists(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "ingredients.txt"), "w") as f:
        for n, ing in sorted(INGREDIENTS.items()):
            f.write(f"{n}  [{ing.unit}]" + (f"  (also: {', '.join(ing.aliases)})" if ing.aliases else "") + "\n")
    with open(os.path.join(out_dir, "dishes.txt"), "w") as f:
        for fam in sorted(FAMILIES.values(), key=lambda x: x.name):
            f.write(f"{fam.name}: {', '.join(fam.variants)}\n")
    with open(os.path.join(out_dir, "constraints.txt"), "w") as f:
        f.write(f"diet (also allergies): {', '.join(DIETS)}\nallergies: {', '.join(ALLERGIES)}\n"
                f"method / method2: {', '.join(METHOD_CONSTRAINTS)}\nspice: {', '.join(SPICE)}\n"
                f"cuisine: {', '.join(CUISINES)}\ntaste: sweet, savory\nmeal: {', '.join(MEALS)}\n"
                f"max_time: minutes (total time)\nexclude: ingredient names\n"
                f"invalid_type: {', '.join(INVALID_CATEGORIES)}\n")
    print(f"wrote {out_dir}/ingredients.txt, dishes.txt, constraints.txt")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--annotations", default="human_testset/annotations.yaml")
    ap.add_argument("--out", default="data/human_test.jsonl")
    ap.add_argument("--include_examples", action="store_true", help="also keep the worked examples (example: true)")
    ap.add_argument("--lists", action="store_true", help="write human_testset/lists/*.txt and exit")
    a = ap.parse_args()
    if a.lists:
        write_lists(os.path.join(os.path.dirname(a.annotations), "lists"))
        return
    with open(a.annotations, encoding="utf-8") as f:
        rows = yaml.safe_load(f) or []
    rng = random.Random(0)
    built, problems = [], []
    for i, r in enumerate(rows):
        if r.get("example") and not a.include_examples:
            continue
        rid = r.get("id") or f"row{i + 1}"
        ex, msgs = build(r, rng)
        if ex is None:
            problems += [f"- **{rid}**: {m}" for m in msgs]
            continue
        problems += [f"- **{rid}**: {m}" for m in msgs]
        ex["id"], ex["group_id"] = f"human_{rid}", f"h_{rid}"
        built.append(ex)
    write_jsonl(a.out, built)
    from collections import Counter
    cats = Counter(e["category"] for e in built)
    labels = Counter(e["gold"]["label"] for e in built)
    rep = [f"# Human-written test set\n\n{len(built)} examples built from {a.annotations}.\n",
           f"Labels: {dict(labels)}\n", f"Categories: {dict(cats)}\n",
           "\n## Problems\n" + ("\n".join(problems) if problems else "none") + "\n",
           "\n## Examples and their labels\n"]
    for e in built:
        why = "; ".join(f"{b['type']} {b.get('item', '')}" for b in e["gold"]["blockers"])
        rep.append(f"- {e['id']}: **{e['gold']['label']}** {e['gold'].get('dish') or ''} {('(' + why + ')') if why else ''}")
    with open(os.path.join(os.path.dirname(a.out) or ".", "human_test_report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(rep) + "\n")
    print(f"built {len(built)} examples -> {a.out}; labels {dict(labels)}")
    errors = [p for p in problems if "WARNING" not in p]
    if errors:
        print("\n".join(errors))
        sys.exit(f"{len(errors)} annotation problems: fix them (see the report) and run again")


if __name__ == "__main__":
    main()
