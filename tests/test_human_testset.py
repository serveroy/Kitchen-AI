"""The human test-set builder: worked examples build, get solver labels, and their gold passes the verifier."""
import importlib
import os
import random
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, ROOT)
H = importlib.import_module("11_human_testset")
from kitchen_ai.verifier import verify  # noqa: E402


def test_worked_examples_build_and_verify():
    rows = yaml.safe_load(open(os.path.join(ROOT, "human_testset", "annotations.yaml")))
    rng = random.Random(0)
    for r in rows:
        ex, msgs = H.build(r, rng)
        assert ex is not None, (r["id"], msgs)
        ex["id"] = r["id"]
        assert verify(ex, ex["gold_output"])["task_success"], r["id"]


def test_bad_annotations_are_reported():
    rng = random.Random(0)
    ex, msgs = H.build({"text": "x", "label": "valid", "pantry": {"unobtainium": "2 g"}}, rng)
    assert ex is None and any("not in the knowledge base" in m for m in msgs)
    ex, msgs = H.build({"text": "x", "label": "valid", "pantry": {"eggs": 2}, "dish": "beef wellington"}, rng)
    assert ex is None and any("dish" in m for m in msgs)
    ex, msgs = H.build({"text": "x", "label": "valid", "pantry": {"flour": "lots"}}, rng)
    assert ex is None
