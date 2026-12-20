"""Researched external skill adaptations: metadata, coverage, and integrity."""

from __future__ import annotations

import collections
from pathlib import Path

from ctf_hunter_mcp.skills import parse_skill

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def _researched_skills():
    items = []
    for path in sorted(SKILLS.rglob("*.md")):
        skill = parse_skill(path)
        if skill and skill.source_url:
            items.append(skill)
    return items


def test_researched_skills_are_attributed_valid_and_unique():
    researched = _researched_skills()
    github = [skill for skill in researched if skill.source_type != "documentation"]
    documentation = [skill for skill in researched if skill.source_type == "documentation"]
    assert len(github) >= 96
    assert len(documentation) >= 65
    ids = collections.Counter(skill.id for skill in researched)
    assert all(count == 1 for count in ids.values())
    by_category = collections.Counter(skill.category for skill in researched)
    for category in (
        "active-directory", "crypto", "forensics", "misc", "osint",
        "pwn", "reverse", "stego", "web",
    ):
        assert by_category[category] >= 4, (category, by_category)
    licenses = {skill.source_license for skill in github}
    assert licenses <= {"MIT", "Apache-2.0"}
    assert "MIT" in licenses and "Apache-2.0" in licenses
    assert {skill.source_license for skill in documentation} == {"Reference-documentation"}
    for skill in github:
        assert skill.source_url.startswith("https://github.com/")
    for skill in documentation:
        assert skill.source_url.startswith("https://")
        assert "github.com" not in skill.source_url
    for skill in researched:
        assert skill.auto and skill.trusted
        assert skill.version == "1.0.0"
        assert skill.depends_on and skill.references
        assert skill.created_at == "2026-12-20"
        assert len(skill.body.strip()) > 400


def test_researched_skills_cover_identifier_gap_ids_and_valid_dependencies():
    all_skills = [
        skill for path in SKILLS.rglob("*.md")
        if (skill := parse_skill(path)) is not None
    ]
    all_ids = {skill.id for skill in all_skills}
    assert len(all_skills) == len(list(SKILLS.rglob("*.md")))
    assert len(all_ids) == len(all_skills)
    researched = [skill for skill in all_skills if skill.source_url]
    gap_ids = {
        "misc-multistage-state-bus",
        "misc-multistage-attack-tree",
        "pwn-glibc-heap-fsop-modern",
        "pwn-kernel-qemu-escape-chain",
        "crypto-lattice-cvp-hnp-lwe",
        "crypto-zkp-r1cs-proof-audit",
        "reverse-vm-lifting-trace-inversion",
        "reverse-binary-diff-patch-to-exploit",
        "web-auth-chain-jwt-oauth-saml",
        "web-request-smuggling-desync",
        "forensics-raid-lvm-encrypted-volumes",
        "forensics-deep-memory-rootkit-credentials",
        "stego-jpeg-dct-adaptive-steganalysis",
        "osint-case-provenance-hypothesis-audit",
        "misc-ai-llm-mcp-redteam",
        "ad-hybrid-entra-cloud-identity-chain",
        "misc-engagement-state-ledger",
        "misc-vulnerability-research-orchestration",
        "reverse-vulnerability-audit-input-screening",
        "forensics-malware-triage-config-extraction",
        "forensics-cloud-incident-response",
        "osint-external-attack-surface-mapping",
        "misc-ai-agentic-mcp-excessive-agency",
        "misc-web3-defi-bug-classes-audit",
        "misc-web3-foundry-fork-poc",
        "misc-cloud-aws-iam-sts-enumeration",
        "misc-eks-gke-aks-managed-k8s-attack",
        "ad-mssql-exchange-lateral-chains",
        "pwn-format-string-arbitrary-write",
        "web-business-logic-state-machine-mapping",
        "web-websocket-cswsh-injection",
        "web-cache-poisoning-deception",
        "web-llm-prompt-injection-agency",
        "crypto-lfsr-berlekamp-massey",
        "crypto-side-channel-power-analysis",
        "crypto-whitebox-dca-dfa",
        "pwn-kernel-dirtypipe-dirtycred",
        "forensics-ot-ics-protocol-pcap",
        "forensics-zfs-btrfs-xfs-f2fs-recovery",
        "forensics-quic-http3-decrypt",
        "osint-flight-maritime-tracking",
        "osint-satellite-chronolocation-shadow",
        "reverse-fpga-bitstream-icestorm-trellis",
        "reverse-python-bytecode-marshal",
        "misc-rfid-nfc-mifare-proxmark",
        "ad-adcs-esc15-application-policy",
        "ad-dpapi-lsa-credential-extraction",
        "reverse-android-frida-dynamic-instrumentation",
        "reverse-ios-macho-objc-swift-analysis",
        "misc-gcp-iam-metadata-workload-identity",
        "ad-entra-id-prt-graph-token-abuse",
        "forensics-docker-oci-image-layer-analysis",
        "forensics-wifi-80211-pcap-pmkid",
        "misc-bluetooth-ble-gatt-pcap-analysis",
        "forensics-linux-auditd-ebpf-trace-analysis",
        "misc-sdr-dvb-p25-lora-telemetry",
        "web-python-pickle-pyyaml-deserialization",
        "forensics-voip-sip-rtp-pcap",
        "web-webrtc-stun-turn-ssrf",
        "misc-ros2-dds-robotics",
        "misc-mavlink-drone-telemetry",
        "misc-automotive-doip-someip-lin-flexray",
        "misc-zigbee-thread-matter-zwave",
        "misc-tpm2-measured-boot-attestation",
        "misc-secure-boot-trustzone-tee-android-avb",
        "misc-iot-mqtt-coap-amqp",
        "pwn-macos-xnu-kernel-exploitation",
        "pwn-ios-kernel-trustzone-exploitation",
        "pwn-android-kernel-avb-trustzone",
        "reverse-powerpc-sparc-binaries",
        "reverse-avr-xtensa-esp32-firmware",
        "forensics-smb3-kerberos-ipsec-decryption",
        "forensics-dicom-hl7-fhir",
        "forensics-printer-nvram-embedded-flash",
        "web-webauthn-fido2-passkeys",
        "web-graphql-federation-grpc-reflection",
        "pwn-browser-sandbox-ipc-mojo-jit",
        "crypto-hash-based-signatures-xmss-lms",
        "crypto-zkvm-threshold-mpc-audit",
        "crypto-pq-implementation-side-channel",
        "misc-cloud-oci-alibaba-iam-metadata",
        "misc-cloud-cloudflare-firebase-supabase",
        "web-oauth-pkce-mixup-redirect",
        "web-saml-xsw-assertion-confusion",
        "web-http-response-splitting-crlf",
        "web-php-filter-chain-lfi-rce",
        "web-nosql-mongodb-operator-injection",
        "web-server-side-prototype-pollution",
        "web-postmessage-origin-confusion",
        "web-dns-rebinding-ssrf-bypass",
        "web-cookie-tossing-session-fixation",
        "web-multipart-parser-upload-confusion",
        "web-http-parameter-pollution-verb-tamper",
        "web-ssti-engine-fingerprint-rce",
    }
    assert gap_ids <= {skill.id for skill in researched}
    for skill in researched:
        for dependency in skill.depends_on:
            assert dependency in all_ids, (skill.id, dependency)
        for reference in skill.references:
            if reference.startswith("skill:"):
                assert reference.removeprefix("skill:") in all_ids, (skill.id, reference)
