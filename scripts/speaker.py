"""Shared order of speaker notes for presenter view, handouts and native notes."""


def note_lines(notes):
    yield notes["open"]
    yield notes["say"]
    yield f"〔{notes['point']} · {notes['pause_s']} s〕"
    for turn in notes.get("interactions", []):
        yield turn["prompt"]
        yield f"〔預期回應 {turn['expected']} · 等候或練習 {turn['wait_s']} s〕"
        yield f"〔冷場時〕{turn['fallback']}"
    yield notes["bridge"]
