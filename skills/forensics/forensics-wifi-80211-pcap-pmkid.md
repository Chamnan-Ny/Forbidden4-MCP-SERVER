---
id: forensics-wifi-80211-pcap-pmkid
name: Wi-Fi 802.11 PCAP, WPA handshake, and PMKID analysis
description: "Parse 802.11/radiotap captures, identify SSIDs/BSSIDs/hidden networks, extract EAPOL 4-way handshakes or PMKIDs, decrypt with a recovered PSK, and analyze rogue/deauth activity."
category: forensics
triggers: ["wifi pcap", "wi-fi pcap", "802.11", "wpa", "wpa2", "pmkid", "eapol", "4-way handshake", "deauth", "wireless pcap", "radiotap"]
tools: ["python3"]
optional_tools: ["python3", "tshark", "aircrack-ng", "hashcat", "hcxdumptool", "hcxtools", "iw", "wireshark"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, challenge-pentesting-wifi-f1d2be]
references: [skill:forensics-category-overview, skill:challenge-pentesting-wifi-f1d2be]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://wiki.wireshark.org/Wi-Fi"
source_license: "Reference-documentation"
---
# Wi-Fi 802.11 PCAP, WPA handshake, and PMKID analysis

Use for authorized wireless packet captures in CTF challenges/labs.

## Workflow

1. **Identify capture type and networks.** Check pcap linktype (802.11=105, radiotap=127), channel/frequency, monitor mode metadata, SSID/BSSID/station addresses, beacon/probe/association frames, hidden SSID clues from probe/association frames, and encryption flags (WPA/WPA2/WPA3/Enterprise). Use `tshark -Y 'wlan.fc.type_subtype == 8'` for beacons and EAPOL filters.
2. **Extract credentials material.** WPA/WPA2 4-way handshake: EAPOL key messages M1-M4 between authenticator/station; capture SSID, ANonce (M1), SNonce (M3), MIC (M2/M4), and replay counter. PMKID: `RSN PMKID` in EAPOL M1 (capture as `WPA*01*PMKID*MAC_AP*MAC_STA*ESSID*...`). Also look for WPS PIN exchanges, WPA3 SAE commit/confirm, and enterprise EAP identities.
3. **Recover/decrypt.** Run offline wordlist/rules with aircrack-ng/hashcat against the handshake/PMKID to recover the PSK; derive PMK/PTK and decrypt with tshark/Wireshark using the PSK. Verify plaintext frames/DHCP/HTTP/flag. If the challenge supplies the key, decrypt directly.
4. **Analyze wireless events.** Detect deauth/disassoc floods, rogue APs with same SSID, KARMA/probe responses, evil-twin behavior, weak open networks, and client probing history. Correlate MAC randomization, vendor OUIs, channels, and timing.
5. **Evidence.** Record pcap frame numbers, SSID/BSSID/station, handshake messages, PMKID/PTK derivation inputs, wordlist/result, and decrypted payload hashes. Never transmit deauth/frames; analyze offline only.

## Research basis

- Primary reference: https://wiki.wireshark.org/Wi-Fi and https://www.wi-fi.org/discover-wi-fi/security
- Secondary reference: https://www.wi-fi.org/knowledge-center/white-papers (WPA2/WPA3 overview)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:1_000_000] if path.is_file() else b""
lower = data.lower()
signals = [term.decode() for term in [b"wlan", b"radiotap", b"eapol", b"pmkid", b"wpa", b"beacon", b"deauth"] if term in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "pcap_magic:", data[:4].hex(), "signals:", signals)
print("next: tshark -r capture -Y 'wlan || eapol' -V; extract M1-M4/PMKID and SSID")
```
