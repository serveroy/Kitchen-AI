"""Stage 1 - build the synthetic dataset and the 70/30 split.

Outputs (in --out, default data/):
  all.jsonl        every example with metadata, gold output and negative outputs
  train.jsonl      ~70% (split per GROUP at generation time, stratified by category: paraphrases and
                   counterfactual profile pairs never straddle train and test)
  test.jsonl       ~30% (about half of its examples use held-out phrasing templates never seen in train)
  sft_train.jsonl  prompt/completion pairs for LoRA-SFT (gold outputs only)
  sft_val.jsonl    small held-out part of train for monitoring eval loss
  dpo_train.jsonl  prompt/chosen/rejected triples (gold vs each negative), for optional DPO
  stats.json       counts per category / label / negative type
  samples.md       a few human-readable examples (good for the report / slides)

Usage: python scripts/01_build_dataset.py --n 20000
"""
import argparse
import json

import _common  # noqa: F401  (sets sys.path)
from kitchen_ai.data_gen import generate_dataset
from kitchen_ai.dataset_io import write_dataset_files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=20000, help="number of INPUTS to generate (60/28/12 yes/no/invalid)")
    ap.add_argument("--negatives", type=int, default=4, help="negative outputs per input")
    ap.add_argument("--test_frac", type=float, default=0.3)
    ap.add_argument("--val_frac", type=float, default=0.05, help="share of TRAIN kept for eval loss")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out", default="data")
    a = ap.parse_args()

    data = generate_dataset(a.n, a.negatives, a.seed, a.test_frac)
    stats = write_dataset_files(data, a.out, a.val_frac, a.seed)
    print(json.dumps({k: v for k, v in stats.items() if k != "all"} | {"all_n": len(data)}, indent=1)[:2000])
    print(f"wrote dataset to {a.out}/")


if __name__ == "__main__":
    main()
