# The Return of the Yeti

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8F2B9F59658B915`
> Repository: Elyasuuuuu/write-up
> Original path: TryHackMe/AdventOfCyber'23-1-the-return-of-the-yeti.md
> Source: https://github.com/Elyasuuuuu/write-up/blob/601933df3314a85d7fd873102befe0d8d300a458/TryHackMe/AdventOfCyber'23-1-the-return-of-the-yeti.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Advent of Cyber '23 — Side Quest 1. Van Spy captured WiFi traffic from an AntarctiCrafts intern's network. You receive VanSpy.pcapng and must reconstruct the attacker's actions. Objectives: Identify the WiFi network name and password Name the suspicious tool used by the attacker Recover the CyberPolice case number and yetikey1.txt content from the RDP session

## Concept

After WiFi decryption, an RDP session to {target_ip} appears, encrypted with TLS.

## Objective

Reproduce the documented solution for The Return of the Yeti and recover the flag.

## Prerequisites

- Install: pip install pyrdp

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Question 1 — WiFi network name
- Question 2 — WiFi password
- Question 2 — WiFi password (command 2)

## Tools

file, wireshark, tshark, hashcat

## Phases

### recon: Reconnaissance

Download VanSpy.pcapng.zip from the room and extract it. Tools: Wireshark — PCAP analysis aircrack-ng or hashcat — WPA cracking tshark — format conversion PyRDP — RDP session replay Open the capture and inspect 802.11 traffic (beacon frames, EAPOL handshake).

```bash
# Convert if aircrack-ng rejects .pcapng
tshark -F pcap -r VanSpy.pcapng -w VanSpy.pcap
```

### analysis: Question 1 — WiFi network name

Beacon frames advertise the SSID in cleartext. Wireshark filter: Or use Wireless → WLAN Traffic to list networks. Submit the SSID on TryHackMe.

**Expected:** wlan.ssid

### analysis: Question 2 — WiFi password

The network uses WPA2-PSK (AES). The PCAP contains a complete 4-way handshake, enabling offline dictionary attack. Method A — aircrack-ng Method B — hashcat Extract handshake with cap2hashcat: Decrypt WiFi traffic in Wireshark: Type: wpa-pwd Key: : 802.11 frames become readable TCP/TLS/RDP traffic.

```bash
tshark -F pcap -r VanSpy.pcapng -w VanSpy.pcap

# Note BSSID from Wireless → WLAN Traffic
aircrack-ng -w /usr/share/wordlists/rockyou.txt -b  VanSpy.pcap
```

**Expected:** Edit → Preferences → Protocols → IEEE 802.11 → Decryption Keys → Edit

### analysis: Question 2 — WiFi password (command 2)

The network uses WPA2-PSK (AES). The PCAP contains a complete 4-way handshake, enabling offline dictionary attack. Method A — aircrack-ng Method B — hashcat Extract handshake with cap2hashcat: Decrypt WiFi traffic in Wireshark: Type: wpa-pwd Key: : 802.11 frames become readable TCP/TLS/RDP traffic.

```bash
hashcat -m 22000 handshake.hc22000 /usr/share/wordlists/rockyou.txt
```

**Expected:** Edit → Preferences → Protocols → IEEE 802.11 → Decryption Keys → Edit

### exploitation: Question 3 — Attacker's suspicious tool

Room hint: *"Van Spy had planted a backdoor"*. Classic backdoor port → 4444. Wireshark filter: Follow TCP Stream reveals a PowerShell session on INTERN-PC: 1. Backdoor psh4444.exe on Desktop 2. Download of a credential-theft tool from GitHub 3. Certificate export: 4. Base64 exfiltration of the .pfx file Here mimikatz exports the Remote Desktop certificate from LOCAL_MACHINE — not for NTLM dumping, but to decrypt the TLS-wrapped RDP session in the PCAP.

Documented artifact:
tcp.port == 4444

**Expected:** reveals a PowerShell session on INTERN-PC: 1.

### exploitation: Question 3 — Attacker's suspicious tool (command 2)

Room hint: *"Van Spy had planted a backdoor"*. Classic backdoor port → 4444. Wireshark filter: Follow TCP Stream reveals a PowerShell session on INTERN-PC: 1. Backdoor psh4444.exe on Desktop 2. Download of a credential-theft tool from GitHub 3. Certificate export: 4. Base64 exfiltration of the .pfx file Here mimikatz exports the Remote Desktop certificate from LOCAL_MACHINE — not for NTLM dumping, but to decrypt the TLS-wrapped RDP session in the PCAP.

```bash
cmd /c mimikatz.exe privilege::debug token:<REDACTED_SECRET> crypto::capi "crypto::certificates /systemstore:LOCAL_MACHINE /store:\`"Remote Desktop\`" /export" exit
```

**Expected:** reveals a PowerShell session on INTERN-PC: 1.

### exploitation: Step 1 — Recover the RDP certificate

From the TCP stream on port 4444, copy the Base64 .pfx string and decode: Try the tool name as the PFX password.

**Expected:** [IO.File]::WriteAllBytes("cert.pfx", [Convert]::FromBase64String("MIIJuQ..."))

### exploitation: Step 2 — Configure Wireshark TLS decryption

IP: {target_ip}, port: 3389, protocol: rdp Key file: cert.pfx, password:

**Expected:** Edit → Preferences → Protocols → TLS → RSA keys list

### analysis: Step 3 — Export RDP PDUs

Save as rdp-export.pcap.

```bash
File → Export PDUs to File → OSI Layer 7
```

### analysis: Step 4 — Replay with PyRDP

Watch the session: Elf McSkidy connects, files a CyberPolice report, and copies yetikey1.txt to the clipboard. Q4: Case number visible in the complaint form on screen Q5: yetikey1.txt content shown in PyRDP clipboard panel during Get-Content

```bash
pip install pyrdp
pyrdp-convert -f replay rdp-export.pcap
pyrdp-player exported.pyrdp
```

## Lessons Learned

- A dense forensics side quest covering WiFi, credential theft tooling, and encrypted remote desktop analysis in one PCAP.

## Source

- Repository: `Elyasuuuuu/write-up`
- Path: `TryHackMe/AdventOfCyber'23-1-the-return-of-the-yeti.md`
- Commit: `601933df3314a85d7fd873102befe0d8d300a458`
- URL: https://github.com/Elyasuuuuu/write-up/blob/601933df3314a85d7fd873102befe0d8d300a458/TryHackMe/AdventOfCyber'23-1-the-return-of-the-yeti.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
