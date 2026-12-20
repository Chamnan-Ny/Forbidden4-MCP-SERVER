"""Write-up auto-category quality benchmark."""

from __future__ import annotations

import json
from pathlib import Path

from ctf_hunter_mcp.classifier import classify_writeup_text, score_writeup_text
from ctf_hunter_mcp.playbooks import infer_writeup_category

FIXTURE = Path(__file__).parent / "fixtures" / "writeup_category_bench.json"


def _cases():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def test_writeup_benchmark_accuracy():
    cases = _cases()
    correct = 0
    misses: list[tuple[str, str]] = []
    for case in cases:
        predicted = classify_writeup_text(case["text"])["primary"]
        if predicted == case["category"]:
            correct += 1
        else:
            misses.append((case["category"], predicted))
    accuracy = correct / len(cases)
    assert accuracy >= 0.85, f"accuracy={accuracy:.2f} misses={misses}"


def test_generic_writeups_stay_misc():
    generic = [
        "The HTTP service returns JSON. See the GitHub repo, image, metadata, base64 and hash.",
        "Beginner write-up: registration, login page, dashboard screenshot and a short summary.",
        "Install Python, run the script, submit the flag, and read the output.",
    ]
    for text in generic:
        scores, _signals = score_writeup_text(text)
        assert max(scores.values()) < 10, scores
        assert classify_writeup_text(text)["primary"] == "misc"
        assert infer_writeup_category(text) == "misc"


def test_strong_signals_win_over_single_generic_term():
    # A crypto write-up that merely mentions GitHub/HTTP still classifies crypto.
    text = (
        "The GitHub repo contains the RSA modulus. Use a lattice attack on the "
        "nonce, then decrypt the AES ciphertext."
    )
    result = classify_writeup_text(text)
    assert result["primary"] == "crypto"
    assert result["score"] >= 10
    assert result["signals"]


def test_path_label_still_beats_text(tmp_path):
    path = tmp_path / "web" / "crypto-looking.md"
    path.parent.mkdir()
    path.write_text("RSA modulus, AES cipher, decrypt...", encoding="utf-8")
    assert infer_writeup_category(path.read_text(encoding="utf-8"), path=path) == "web"


def test_mixed_evidence_falls_back_to_misc():
    # One web keyword and one crypto keyword are not enough to guess.
    text = "The admin panel is odd. RSA is also mentioned once in a comment."
    result = classify_writeup_text(text)
    assert result["primary"] == "misc"


def test_local_logistic_model_is_used():
    from ctf_hunter_mcp.classifier import model_available

    assert model_available() is True
    result = classify_writeup_text(
        "A web challenge about a login form; the summary mentions http and github "
        "but no strong vulnerability keyword appears here at all."
    )
    assert "model_primary" in result and "model_confidence" in result
    assert result["model"] in {"model", "keywords", "keywords+model"}
