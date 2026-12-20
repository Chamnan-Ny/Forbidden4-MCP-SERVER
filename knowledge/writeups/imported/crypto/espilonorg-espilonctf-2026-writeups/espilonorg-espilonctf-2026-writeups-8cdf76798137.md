# The Wired

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F3F047B5479CD397`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: Intro/The_Wired/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Intro/The_Wired/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

Something was interrupted. The agents are still flashed. The link is broken. The devices continue to boot, identify themselves, and wait for instructions they never receive. You have gained access to a machine that was once used to administer a fleet of ESP32-based agents. Logs, firmware dumps, technical notes — everything is still there. The coordination point is still listening. If you can understand how the agents communicate, prove your identity, and complete the handshake — the coordinator will tell you what it knows. Ports: 1337: Navi Shell (investigation) 2626: C2 Coordinator Format: <REDACTED_FLAG> "No matter where you go, everyone's connected."*

## Concept

Something was interrupted. The agents are still flashed. The link is broken. The devices continue to boot, identify themselves, and wait for instructions they never receive. You have gained access to a machine that was once used to administer a fleet of ESP32-based agents. Logs, firmware dumps, technical notes — everything is still there. The coordination point is still listening. If you can understand how the agents communicate, prove your identity, and complete the handshake — the coordinator will tell you what it knows. Ports: 1337: Navi Shell (investigation) 2626: C2 Coordinator Format: <REDACTED_FLAG> "No matter where you go, everyone's connected."*

## Objective

Reproduce the documented solution for The Wired and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Explore the investigation machine
- Step 2 — Identify the target device
- Step 4 — Extract the ChaCha20 key
- Step 5 — Send the two-message handshake

## Tools

netcat, python, strings, ghidra, git, pycryptodome

## Phases

### analysis: Step 1 — Explore the investigation machine

Directories present: notes/, comms/, dumps/, logs/, tools/, journal/, wired/ Critical files: notes/protocol.txt — frame format: base64( ChaCha20( protobuf(AgentMessage) ) ) + '\n' notes/derivation.txt — ChaCha20 key is 32 bytes, nonce is 12 bytes, counter=0 notes/hardening.txt — warns about a trap dev key at the bottom; Jan 17 journal entry confirms the key Xt9Lm2Qw7KjP4rNvB8hYc3fZ0dAeU6sG is planted bait tools/devices.json — lists all known device IDs with roles

```bash
nc  1337
cat README_FIRST.txt
ls -la
```

### analysis: Step 2 — Identify the target device

Read notes/eiri.txt and tools/devices.json: Regular devices receive a heartbeat response. Only ce4f626b triggers the flag path.

Documented artifact:
Device: ce4f626b
Alias:  Eiri_Master
Role:   root-coordinator
Status: quarantine

### exfiltration: Step 4 — Extract the ChaCha20 key

Key (32 bytes): 7Kj2mPx9LwR4nQvT1hYc3bFz8dAeU6sG Nonce (12 bytes): X3kW7nR9mPq2 Do not use the key found in notes/hardening.txt — it is a honeypot.

```bash
strings dumps/7f3c9a12/bot-lwip.elf | grep -E '^[A-Za-z0-9]{32}$'
strings dumps/7f3c9a12/bot-lwip.elf | grep -E '^[A-Za-z0-9]{12}$'
```

### analysis: Step 5 — Send the two-message handshake

The server replies:

```python
import base64, socket
from Crypto.Cipher import ChaCha20

HOST = ""
PORT = 2626
KEY   = b"7Kj2mPx9LwR4nQvT1hYc3bFz8dAeU6sG"
NONCE = b"X3kW7nR9mPq2"

def encrypt_frame(plaintext):
    cipher = ChaCha20.new(key=KEY, nonce=NONCE)
    return base64.b64encode(cipher.encrypt(plaintext)) + b"\n"

def decrypt_frame(frame):
    raw = base64.b64decode(frame.strip())
    cipher = ChaCha20.new(key=KEY, nonce=NONCE)
    return cipher.decrypt(raw)

# Manually encode AgentMessage as protobuf
# field 1 (device_id) = "ce4f626b", field 2 (type) = 0 (INFO), field 5 (payload) = b"ce4f626b"
def encode_agent_info():
    dev_id = b"ce4f626b"
    msg = b""
    msg += b"\x0a" + bytes([len(dev_id)]) + dev_id   # field 1 = device_id
    msg += b"\x10\x00"                                  # field 2 = type 0 (INFO)
    msg += b"\x2a" + bytes([len(dev_id)]) + dev_id   # field 5 = payload
    return msg

with socket.create_connection((HOST, PORT)) as s:
    # MSG1 — AGENT_INFO
    s.sendall(encrypt_frame(encode_agent_info()))
    resp_raw = s.recv(4096)
    resp_pb = decrypt_frame(resp_raw)

    # Extract token from argv[0] in the Command protobuf response
    # (parse manually or use protobuf library)
    token = <REDACTED_SECRET>

    # MSG2 — CMD_RESULT (type=4)
    def encode_cmd_result(token):
        dev_id = b"ce4f626b"
        msg = b""
        msg += b"\x0a" + bytes([len(dev_id)]) + dev_id
        msg += b"\x10\x04"                                      # type 4 = CMD_RESULT
        msg += b"\x22" + bytes([len(token)]) + token.encode()  # field 4 = request_id
        msg += b"\x2a" + bytes([len(dev_id)]) + dev_id
        return msg

    s.sendall(encrypt_frame(encode_cmd_result(token)))
    flag_resp = s.recv(4096)
    flag_pb = decrypt_frame(flag_resp)
    print(flag_pb)
```

### analysis: Step 5 — Send the two-message handshake (command 2)

The server replies:

Documented artifact:
Command {
    command_name = "flag"
    argv         = ["<REDACTED_FLAG>"]
}

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `Intro/The_Wired/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Intro/The_Wired/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
