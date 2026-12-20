from __future__ import annotations


def test_arx_invert_tool():
    from ctf_hunter_mcp import tools_runtime

    ops = [
        {"op": "add", "dst": 0, "imm": 7},
        {"op": "rol", "dst": 0, "imm": 5},
        {"op": "xor", "dst": 0, "imm": 0x1234},
    ]
    target = ((0xDEADBEEF + 7) & 0xFFFFFFFF)
    target = ((target << 5) | (target >> 27)) & 0xFFFFFFFF
    target ^= 0x1234
    result = tools_runtime.arx_invert(ops=ops, target_hex=target.to_bytes(4, "little").hex())
    assert result["ok"]
    assert result["start"] == [0xDEADBEEF]
    assert result["verified"]


def test_record_attempt_feedback_accepts_novel_name(tools):
    submitted = tools.submit_challenge(
        name="novel technique", description="test", category="reverse"
    )
    result = tools.record_attempt_feedback(
        submitted["challenge_id"],
        technique_name="custom register VM trace inversion",
        status="success",
        success=True,
        category="reverse",
        subcategory="custom_vm",
    )
    assert result["ok"]
    assert result["attempt_id"]
