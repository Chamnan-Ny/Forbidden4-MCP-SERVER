from __future__ import annotations


def test_khmer_detect_and_transliterate():
    from ctf_hunter_mcp import khmer

    text = "ឡូយមែនប្រូ"
    assert khmer.contains_khmer(text)
    assert khmer.khmer_ratio(text) == 1.0
    result = khmer.decode_text(text)
    assert result["detected"] == "khmer"
    assert "loy" in result["transliteration"]
    assert "cool" in result["meaning"].lower()
    assert "LOYMESBRO" in result["candidates"]


def test_khmer_lexicon_places_and_greetings():
    from ctf_hunter_mcp import khmer

    assert khmer.decode_text("សួស្តី")["candidates"][0] == "SUOSTEI"
    assert "CAMBODIA" in khmer.decode_text("កម្ពុជា")["candidates"]
    assert "ANGKORWAT" in khmer.decode_text("អង្គរវត្ត")["candidates"]


def test_khmer_decode_tool_text():
    from ctf_hunter_mcp import tools_khmer

    result = tools_khmer.khmer_decode(text="ឡូយមែនប្រូ")
    assert result["ok"]
    assert result["best"]["candidates"][0] == "LOYMESBRO"

    transliterated = tools_khmer.khmer_transliterate("អរគុណ")
    assert transliterated["ok"]
    assert "ORKUN" in transliterated["candidates"]

    lexicon = tools_khmer.khmer_lexicon(query="cool")
    assert lexicon["ok"] and lexicon["count"] >= 1


def test_khmer_status_preflight():
    from ctf_hunter_mcp import tools_khmer

    status = tools_khmer.khmer_status()
    assert status["ok"]
    assert status["tesseract"]
    assert status["khmer_model_cache"] or status["khmer_model_system"]
    assert status["lexicon_entries"] >= 30

