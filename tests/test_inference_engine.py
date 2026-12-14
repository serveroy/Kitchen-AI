"""vLLM may hold only one engine per process: repeated generate() calls must reuse it (01b calls it three times)."""
import sys
import types

import pytest


class _Out:
    def __init__(self, text):
        self.outputs = [types.SimpleNamespace(text=text)]


def _fake_vllm(made):
    class LLM:
        def __init__(self, model, **kw):
            made.append(model)

        def chat(self, convs, sp, **kw):
            return [_Out("ok") for _ in convs]

    mod = types.ModuleType("vllm")
    mod.LLM = LLM
    mod.SamplingParams = lambda **kw: kw
    return mod


def test_one_engine_reused(monkeypatch):
    from kitchen_ai import inference
    made = []
    monkeypatch.setitem(sys.modules, "vllm", _fake_vllm(made))
    monkeypatch.setattr(inference, "_ENGINES", {})
    conv = [[{"role": "user", "content": "hi"}]]
    assert inference.generate("m", conv, temperature=0.8) == ["ok"]
    assert inference.generate("m", conv, temperature=0.0, max_new_tokens=4) == ["ok"]
    assert inference.generate("m", conv, temperature=0.6) == ["ok"]
    assert made == ["m"]
    with pytest.raises(RuntimeError, match="already loaded"):
        inference.generate("other", conv)
