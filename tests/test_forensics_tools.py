from __future__ import annotations

import io
import zipfile
from pathlib import Path

import pytest

from ctf_hunter_mcp import tools_forensics


def test_manual_step_and_writeup_are_visible(tools):
    submitted = tools.submit_challenge(
        name="Manual Forensics",
        description="pcap with a downloaded tool and DNS exfil",
        category="forensics",
    )
    challenge_id = submitted["challenge_id"]
    step = tools_forensics.record_step(
        challenge_id,
        title="pcap triage",
        phase="analysis",
        action="Exported HTTP objects and clustered DNS labels.",
        command="tshark -r capture.pcap -q -z io,phs",
        output="4 HTTP objects, 1 DNS cluster",
    )
    assert step["ok"]
    finding = tools.record_finding(
        challenge_id,
        kind="flag_candidate",
        value="AICA{manual_step_flag}",
        source="ledger row ADJ-00001",
        confidence=0.9,
    )
    assert finding["ok"]
    report = tools.generate_writeup(challenge_id, include_markdown=True)
    markdown = report["markdown"]
    assert "pcap triage" in markdown
    assert "AICA{manual_step_flag}" in markdown
    assert "No findings" not in markdown
    assert "No steps recorded" not in markdown
    assert "Evidence Chain" in markdown


def test_attach_evidence_links_file_and_row(tools):
    submitted = tools.submit_challenge(
        name="Evidence Attach",
        description="decrypted ledger",
        category="forensics",
    )
    challenge_id = submitted["challenge_id"]
    tools.record_finding(
        challenge_id,
        kind="flag_candidate",
        value="AICA{evidence_attach_flag}",
        source="decrypted ledger",
        confidence=0.9,
    )
    workspace = Path(submitted["challenge"]["workspace"])
    evidence = workspace / "ledger_2026-11.csv"
    evidence.write_text(
        "date,invoice,customer,item\n"
        "2026-11-28,ADJ-00001,owner,AICA{evidence_attach_flag}\n",
        encoding="utf-8",
    )
    attached = tools_forensics.attach_evidence(
        challenge_id,
        path=str(evidence),
        candidate="AICA{evidence_attach_flag}",
        note="reconciliation row",
        row="ADJ-00001",
    )
    assert attached["ok"]
    assert attached["evidence"]["sha256"]
    assert attached["evidence"]["row"] == "ADJ-00001"
    report = tools.generate_writeup(challenge_id, include_markdown=True)
    assert "Evidence Chain" in report["markdown"]
    assert "ADJ-00001" in report["markdown"]


def test_pcap_chain_on_krorma_if_available(tools, tmp_path):
    pcap = Path("/mnt/hgfs/CTF/AICA/krorma.pcap")
    if not pcap.is_file():
        pytest.skip("krorma.pcap is not mounted")
    import shutil

    if not shutil.which("tshark"):
        pytest.skip("tshark is not installed")

    import shutil

    local_pcap = tmp_path / "input" / "krorma.pcap"
    local_pcap.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(pcap, local_pcap)
    submitted = tools.submit_challenge(
        name="krorma regression",
        description="catalogue sync tool and DNS exfiltration",
        category="forensics",
        flag_regex=r"AICA\{[^}]+\}",
        files=[str(local_pcap)],
    )
    challenge_id = submitted["challenge_id"]
    analyzed = tools.analyze_challenge(
        challenge_id, include_timeline=False, include_leads=False
    )
    assert analyzed["ok"]
    assert analyzed["pcap"]["counts"]["objects"] >= 4
    assert analyzed["pcap"]["hostnames"][0]["hostname"] == "PTEAH-POS01"
    triage = tools_forensics.pcap_triage(challenge_id, max_objects=10)
    assert triage["ok"]
    assert triage["counts"]["objects"] >= 4
    assert triage["counts"]["hostnames"] >= 1
    assert triage["hostnames"][0]["hostname"] == "PTEAH-POS01"
    clusters = triage["dns"]["clusters"]
    assert clusters and clusters[0]["suffix"] == "196b659c.k7.mekongcdn.net"
    assert clusters[0]["count"] >= 40

    decoded = tools_forensics.decode_dns_exfil(
        challenge_id,
        domain="196b659c.k7.mekongcdn.net",
    )
    assert decoded["ok"]
    assert decoded["chunks"] == 43
    assert decoded["encoding"] == "base32"
    assert decoded["ciphertext_len"] == 1179
    assert decoded["crc32_ok"] is True
    assert decoded["header"]["hex"] == "e88a70031271e015"

    seed = tools_forensics.recover_prng_seed(
        "h-5cfhaaysohqbk",
        challenge_id,
        center_ms=1795884432472,
        window_ms=2000,
        draws=["randbytes:16", "randbytes:8"],
        target_index=1,
    )
    assert seed["match"]["seed"] == 1795884432381
    salt = seed["match"]["draws_hex"][0]
    nonce = seed["match"]["draws_hex"][1]

    image = next(item for item in triage["objects"] if item["display_name"].endswith("v=2"))
    stego = tools_forensics.stego_palette_sampler(
        challenge_id,
        image_path=image["path"],
        preset="krorma",
    )
    assert stego["bytes_hex"].startswith("dafdcf30")
    assert stego["class_histogram"] == {"0": 34, "1": 28, "2": 29, "3": 37}

    kdf = tools_forensics.kdf_search(
        [
            f"file:{stego['out_path']}",
            f"hex:{salt}",
            "text:pteah-pos01",
        ],
        {"type": "magic", "value": "504b0304"},
        challenge_id=challenge_id,
        ciphertext_path=decoded["out_path"],
        nonce=nonce,
    )
    assert kdf["ok"] and kdf["match"], kdf
    payload = bytes.fromhex(kdf["match"]["data_hex"])
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        names = archive.namelist()
    assert "ledger_2026-11.csv" in names
