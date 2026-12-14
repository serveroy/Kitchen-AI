"""Writes the dataset files from a list of examples. Shared by stage 1 (build) and stage 1b (LLM augmentation),
so the augmented dataset has exactly the same files, split and validation groups."""
from __future__ import annotations

import json
import os
import random

from .data_gen import split_dataset, summarize
from .prompts import build_messages


def _write_jsonl(path, rows):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def sft_row(ex):
    return {"id": ex["id"], "prompt": build_messages(ex["input_text"]),
            "completion": [{"role": "assistant", "content": ex["gold_output"]}]}


def write_dataset_files(data: list[dict], out: str, val_frac: float = 0.05, seed: int = 42) -> dict:
    train, test = split_dataset(data)
    rng = random.Random(seed)
    groups = sorted({e["group_id"] for e in train})
    rng.shuffle(groups)
    val_groups = set(groups[: int(len(groups) * val_frac)])  # validation is split by group as well
    val = [e for e in train if e["group_id"] in val_groups]
    tr = [e for e in train if e["group_id"] not in val_groups]
    rng.shuffle(tr)

    _write_jsonl(os.path.join(out, "all.jsonl"), data)
    _write_jsonl(os.path.join(out, "train.jsonl"), train)
    _write_jsonl(os.path.join(out, "test.jsonl"), test)
    _write_jsonl(os.path.join(out, "sft_train.jsonl"), [sft_row(e) for e in tr])
    _write_jsonl(os.path.join(out, "sft_val.jsonl"), [sft_row(e) for e in val])
    # DPO: "chosen" is the rule-based gold (before any LLM rewording). The negatives were made from it, so chosen and
    # rejected differ only in the error, not in writing style (otherwise DPO could learn "LLM style = good").
    _write_jsonl(os.path.join(out, "dpo_train.jsonl"), [
        {"id": e["id"], "error_type": n["error_type"], "prompt": build_messages(e["input_text"]),
         "chosen": [{"role": "assistant", "content": e.get("gold_output_template", e["gold_output"])}],
         "rejected": [{"role": "assistant", "content": n["output"]}]}
        for e in tr for n in e["negatives"]])
    stats = {"all": summarize(data), "train": summarize(train), "test": summarize(test),
             "sft_train": len(tr), "sft_val": len(val)}
    with open(os.path.join(out, "stats.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)

    with open(os.path.join(out, "samples.md"), "w", encoding="utf-8") as f:
        seen = set()
        for e in data:
            if e["category"] in seen:
                continue
            seen.add(e["category"])
            f.write(f"## {e['category']}\n\n**Input**\n```\n{e['input_text']}\n```\n**Gold output**\n```json\n"
                    f"{json.dumps(json.loads(e['gold_output']), indent=2)}\n```\n")
            for n in e["negatives"]:
                f.write(f"**Negative ({n['error_type']})**\n```\n{n['output'][:600]}\n```\n")
            f.write("\n")
    return stats
