"""Semantic retrieval tests: description, artifact, behavior, aliases."""

from __future__ import annotations

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.playbooks import PlaybookStore, retrieve_for_challenge


def _settings(tmp_path):
    return Settings(
        workspace=tmp_path,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
    )


def _seed(store: PlaybookStore) -> None:
    store.save_playbook(
        {
            "id": "png-pixel-hidden",
            "name": "PNG LSB pixel extraction",
            "category": "stego",
            "subcategory": "lsb_extraction",
            "playbook_type": "technique",
            "aliases": ["hidden in pixels", "invisible image"],
            "description": "Recover a payload hidden in image pixel least significant bits.",
            "required_evidence": [
                {"kind": "artifact", "description": "PNG image", "required": True}
            ],
            "steps": [
                {
                    "phase": "analysis",
                    "title": "Inspect pixels",
                    "action": "Extract the LSB planes from the PNG.",
                    "command": "zsteg image.png",
                    "expected": "hidden payload",
                }
            ],
        }
    )
    store.save_playbook(
        {
            "id": "pcap-http-exfil",
            "name": "PCAP HTTP exfiltration",
            "category": "forensics",
            "subcategory": "network_forensics",
            "playbook_type": "technique",
            "aliases": ["packet capture", "network traffic"],
            "description": "Follow HTTP streams in a packet capture and recover exfiltrated data.",
            "required_evidence": [
                {"kind": "artifact", "description": "pcap capture", "required": True}
            ],
            "steps": [
                {
                    "phase": "analysis",
                    "title": "Follow streams",
                    "action": "Follow TCP streams and export HTTP objects.",
                    "command": "tshark -r capture.pcap -Y http",
                    "expected": "exported object",
                }
            ],
        }
    )
    store.save_playbook(
        {
            "id": "kerberos-pass-key",
            "name": "Kerberos pass-the-key",
            "category": "misc",
            "subcategory": "active_directory",
            "playbook_type": "technique",
            "aliases": ["kerberoasting", "service ticket abuse"],
            "description": "Use a Kerberos key to access SMB admin shares.",
            "steps": [
                {
                    "phase": "analysis",
                    "title": "Use key",
                    "action": "Authenticate with the extracted AES256 key.",
                    "command": "impacket-smbclient -k",
                    "expected": "admin share access",
                }
            ],
        }
    )


def test_artifact_and_behavior_match(tmp_path):
    store = PlaybookStore(_settings(tmp_path))
    _seed(store)
    results = store.search(
        "A PNG image looks normal but the pixels hide a message",
        category="stego",
        kind="playbook",
        limit=5,
    )
    assert results
    assert results[0]["title"] == "PNG LSB pixel extraction"
    reasons = " ".join(results[0].get("match_reasons") or [])
    assert "artifact:" in reasons or "behavior:" in reasons or "alias/" in reasons


def test_alias_and_network_match(tmp_path):
    store = PlaybookStore(_settings(tmp_path))
    _seed(store)
    results = store.search(
        "We captured network traffic and suspect HTTP exfiltration",
        category="forensics",
        kind="playbook",
        limit=5,
    )
    assert results
    assert results[0]["title"] == "PCAP HTTP exfiltration"
    assert results[0].get("match_reasons")


def test_related_concept_match(tmp_path):
    store = PlaybookStore(_settings(tmp_path))
    _seed(store)
    results = store.search(
        "Domain controller logs show service ticket abuse",
        category="misc",
        kind="playbook",
        limit=5,
    )
    assert results
    assert results[0]["title"] == "Kerberos pass-the-key"
    reasons = " ".join(results[0].get("match_reasons") or [])
    assert "alias/" in reasons or "behavior:" in reasons


def test_retrieve_for_challenge_returns_reasons_and_artifacts(tmp_path):
    store = PlaybookStore(_settings(tmp_path))
    _seed(store)
    result = retrieve_for_challenge(
        _settings(tmp_path),
        {
            "name": "Hidden picture",
            "description": "A PNG looks normal but pixels hide a message.",
            "category": "stego",
        },
        {"primary": "stego", "signals": ["image"], "confidence": 0.8},
        attachments=[{"name": "image.png", "kind": "image"}],
        limit=3,
    )
    assert result["count"] >= 1
    top = result["playbooks"][0]
    assert top["title"] == "PNG LSB pixel extraction"
    assert top["match_reasons"]
    assert top["match_explanation"]
