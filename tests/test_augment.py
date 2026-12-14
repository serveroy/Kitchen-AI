"""Checks of stage 1b: rewordings that change meaning must be rejected, faithful ones kept."""
import importlib
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, ROOT)
aug = importlib.import_module("01b_llm_augment")
from kitchen_ai.data_gen import generate_dataset  # noqa: E402

DATA = generate_dataset(300, seed=7)


def _first(pred):
    return next(e for e in DATA if pred(e))


def test_input_checks():
    e = _first(lambda e: e["input_valid"] and e["constraints"].get("method") == "no_oven" and "typo" not in e["tags"])
    t = e["input_text"]
    assert aug.input_ok(e, "Hey there. " + t)[0]
    item, shown = next(iter(e["pantry_names"].items()))
    assert not aug.input_ok(e, t.replace(shown, "stuff"))[0] or shown.lower() in t.lower().replace(shown, "", 1)
    nums = aug.NUM_RE.findall(t)
    assert not aug.input_ok(e, t.replace(nums[0], "999", 1))[0]
    assert not aug.input_ok(e, t + " Also 3 apples.")[0]


def test_output_checks():
    e = _first(lambda e: e["gold"]["label"] == "yes" and e["category"] == "specific_yes")
    o = json.loads(e["gold_output"])
    good = json.loads(json.dumps(o))
    good["explanation"] = "Good news! " + o["explanation"]
    assert aug.output_ok(e, json.dumps(good))[0]
    bad = json.loads(json.dumps(o))
    bad["recipe"]["steps"].append("Sprinkle with grated parmesan and chopped bacon.")
    assert not aug.output_ok(e, json.dumps(bad))[0]
    bad = json.loads(json.dumps(o))
    bad["recipe"]["ingredients"][0]["quantity"] += 1
    assert not aug.output_ok(e, json.dumps(bad))[0]

    n = _first(lambda e: e["gold"]["label"] == "no" and e["category"] == "specific_no_missing")
    o = json.loads(n["gold_output"])
    bad = dict(o, explanation="No, sorry, you can't make it with what you have.")
    assert not aug.output_ok(n, json.dumps(bad))[0]
    assert aug.output_ok(n, json.dumps(dict(o, explanation="Unfortunately not. " + o["explanation"])))[0]
