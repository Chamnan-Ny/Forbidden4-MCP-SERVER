# Event Horizon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-36D1CE1EB39769A6`
> Repository: Elyasuuuuu/write-up
> Original path: TryHackMe/Event Horizon.md
> Source: https://github.com/Elyasuuuuu/write-up/blob/601933df3314a85d7fd873102befe0d8d300a458/TryHackMe/Event%20Horizon.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Flag values intentionally omitted. Complete the room on TryHackMe.*

## Concept

In the same SMTP TCP stream, extract the multipart MIME message: Plain-text body — social engineering text urging the victim to run an attached script as Administrator Attachment — eventhorizon.ps1 (Base64-encoded PowerShell) Decode the attachment: The script is a distraction (black hole mass calculations). The last line contains the download command for the second-stage payload radius.ps1.

## Objective

Reproduce the documented solution for Event Horizon and recover the flag.

## Prerequisites

- Decompile payload.bin with ILSpy (VS Code extension) or dnSpy. Locate the GruntStager class → ExecuteStager method. The AESSetupKey is a Base64-encoded string just before the stager initiates its encrypted connection to the C2 server. This is the answer to the "initial AES key" question — the key embedded in the stage-0 binary, not the session key derived later.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- SMTP brute-force and successful login
- Phase 2 — Phishing Email Analysis
- Locate radius.ps1 in PCAP
- Decompress the .NET payload

## Tools

python, file, wireshark, tshark, git

## Phases

### exploitation: SMTP brute-force and successful login

Filter Wireshark for smtp or pop. Around the successful SMTP authentication (packet ~4665), follow the TCP stream. Credentials are Base64-encoded in the AUTH LOGIN exchange: Alternatively, filter POP3 for successful logins: Follow the matching TCP stream for the email:password pair.

```bash
echo "dG9tLmRvbUBldmVudGhvcml6b24udGht" | base64 -d
echo "cGFzc3dvcmQ=" | base64 -d
```

**Expected:** pop && frame contains "+OK Mailbox"

### analysis: Phase 2 — Phishing Email Analysis

In the same SMTP TCP stream, extract the multipart MIME message: Plain-text body — social engineering text urging the victim to run an attached script as Administrator Attachment — eventhorizon.ps1 (Base64-encoded PowerShell) Decode the attachment: The script is a distraction (black hole mass calculations). The last line contains the download command for the second-stage payload radius.ps1.

```bash
echo "" | base64 -d > eventhorizon.ps1
```

### analysis: Locate radius.ps1 in PCAP

Find the HTTP GET for radius.ps1 (packet ~4722): Follow the TCP stream or export the HTTP object.

**Expected:** http://{target_ip}/radius.ps1

### analysis: Decompress the .NET payload

radius.ps1 contains a Base64 blob compressed with DeflateStream. Extract and decompress: Verify with file payload.bin — expect PE32 / .NET executable (MZ header). Submit the MD5 to VirusTotal — detections reference Covenant C2.

```python
import base64, zlib

blob = ""
compressed = base64.b64decode(blob)
decompressed = zlib.decompress(compressed, -15)

with open("payload.bin", "wb") as f:
    f.write(decompressed)
```

### exploitation: Phase 5 — Covenant C2 Traffic Decryption

Clone CovenantDecryptor:

```bash
git clone https://github.com/naacbin/CovenantDecryptor.git
cd CovenantDecryptor && pip install -r requirements.txt
```

### exfiltration: Extract C2 traffic from PCAP

Find the Covenant HTTP stream (GET to test.html, POST data starting ~packet 4742). Export or extract Base64/URL-encoded C2 data: Or follow the HTTP stream in Wireshark and grep for C2 parameters:

```bash
tshark -r traffic.pcapng -Y "http.request.method == POST" \
  -T fields -e http.file_data > post_data.txt
```

### exfiltration: Extract C2 traffic from PCAP (command 2)

Find the Covenant HTTP stream (GET to test.html, POST data starting ~packet 4742). Export or extract Base64/URL-encoded C2 data: Or follow the HTTP stream in Wireshark and grep for C2 parameters:

```bash
grep -oP 'i=[a-f0-9]+&data=[A-Za-z0-9+/=]+&session=[\w-]+|eyJ[A-Za-z0-9+/=]+' traffic.txt > c2_data.txt
```

### exploitation: Step 3 — Recover session AES key

If stage-0 response parsing fails, extract only the server response (packet ~4745) to a separate file and retry without -s 1.

```bash
python3 decrypt_covenant_traffic.py key \
  -i c2_data.txt -k "" -t base64 \
  -r keys/privkey1.pem -s 1
```

**Fallback:** If stage-0 response parsing fails, extract only the server response (packet ~4745) to a separate file and retry without -s 1.

### exploitation: Step 4 — Decrypt all C2 messages

The decrypted output reveals: System enumeration (hostname, domain, OS) mimikatz execution and privilege escalation to SYSTEM Administrator NTLM hash in the credential dump SAM database contents

```bash
python3 decrypt_covenant_traffic.py decrypt \
  -i c2_data.txt -k "" -t hex -s 2
```

### flag_recovery: Phase 6 — Final Flag (Screenshot Exfiltration)

In the decrypted C2 output, response messages ~15–16 contain a large Base64 blob. Save it to a file, strip non-Base64 characters, and decode: Open the PNG — it is a desktop screenshot containing the final flag text.

```bash
base64 -d flag.b64 > flag.bin
file flag.bin
# PNG image data
```

**Expected:** output, response messages ~15–16 contain a large Base64 blob.

## Source

- Repository: `Elyasuuuuu/write-up`
- Path: `TryHackMe/Event Horizon.md`
- Commit: `601933df3314a85d7fd873102befe0d8d300a458`
- URL: https://github.com/Elyasuuuuu/write-up/blob/601933df3314a85d7fd873102befe0d8d300a458/TryHackMe/Event%20Horizon.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
