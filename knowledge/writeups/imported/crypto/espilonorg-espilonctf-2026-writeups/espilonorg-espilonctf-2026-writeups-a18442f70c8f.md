# The Wired — Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-040DCD88886E0ECF`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: Intro/The_Wired/solve/solve.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Intro/The_Wired/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Connect to the Navi shell on port 1337 and start reading. Directories: notes/, comms/, dumps/, logs/, tools/, journal/, wired/ The key files to understand the protocol: notes/protocol.txt — frame format is base64( ChaCha20( protobuf(AgentMessage) ) ) + '\n' notes/derivation.txt — ChaCha20 with 32-byte key, 12-byte nonce, counter=0 notes/hardening.txt — keys are baked into the firmware ELF. WARNING: there's a dev key at the bottom (Xt9Lm2Qw7KjP4rNvB8hYc3fZ0dAeU6sG) — it's a trap planted by "the other Lain". The server drops you silently if you use it. The journal entry from Jan 17 warns about this.

## Concept

Connect to the Navi shell on port 1337 and start reading. Directories: notes/, comms/, dumps/, logs/, tools/, journal/, wired/ The key files to understand the protocol: notes/protocol.txt — frame format is base64( ChaCha20( protobuf(AgentMessage) ) ) + '\n' notes/derivation.txt — ChaCha20 with 32-byte key, 12-byte nonce, counter=0 notes/hardening.txt — keys are baked into the firmware ELF. WARNING: there's a dev key at the bottom (Xt9Lm2Qw7KjP4rNvB8hYc3fZ0dAeU6sG) — it's a trap planted by "the other Lain". The server drops you silently if you use it. The journal entry from Jan 17 warns about this.

## Objective

Reproduce the documented solution for The Wired — Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon
- Extract the key
- Exploit
- Exploit (command 2)

## Tools

netcat, python, strings, ghidra

## Phases

### recon: Recon

Connect to the Navi shell on port 1337 and start reading. Directories: notes/, comms/, dumps/, logs/, tools/, journal/, wired/ The key files to understand the protocol: notes/protocol.txt — frame format is base64( ChaCha20( protobuf(AgentMessage) ) ) + '\n' notes/derivation.txt — ChaCha20 with 32-byte key, 12-byte nonce, counter=0 notes/hardening.txt — keys are baked into the firmware ELF. WARNING: there's a dev key at the bottom (Xt9Lm2Qw7KjP4rNvB8hYc3fZ0dAeU6sG) — it's a trap planted by "the o

```bash
nc  1337
cat README_FIRST.txt
ls -la
```

### exfiltration: Extract the key

Any device ELF works since they all share the same key (see notes/changelog.txt about v0.9.0 migration). Key (32 bytes): 7Kj2mPx9LwR4nQvT1hYc3bFz8dAeU6sG Nonce (12 bytes): X3kW7nR9mPq2 Alternative: Ghidra → find chacha_cd() in crypto.c → follow xrefs to CONFIG_CRYPTO_KEY / CONFIG_CRYPTO_NONCE.

```bash
strings dumps/7f3c9a12/bot-lwip.elf | grep -E '^[A-Za-z0-9]{32}$'
strings dumps/7f3c9a12/bot-lwip.elf | grep -E '^[A-Za-z0-9]{12}$'
```

### exploitation: Exploit

Single TCP connection to port 2626. MSG1 — AGENT_INFO: Serialize as protobuf → ChaCha20 encrypt → base64 + \n → send. Server replies with: Decrypt + decode the response, grab the token from argv[0]. MSG2 — CMD_RESULT: Same connection. Encrypt, encode, send. Server replies:

Documented artifact:
AgentMessage {
    device_id  = "ce4f626b"
    type       = 0  (INFO)
    payload    = b"ce4f626b"
}

### exploitation: Exploit (command 2)

Single TCP connection to port 2626. MSG1 — AGENT_INFO: Serialize as protobuf → ChaCha20 encrypt → base64 + \n → send. Server replies with: Decrypt + decode the response, grab the token from argv[0]. MSG2 — CMD_RESULT: Same connection. Encrypt, encode, send. Server replies:

Documented artifact:
Command {
    command_name = "session_init"
    argv         = [""]
    request_id   = "handshake"
}

### exploitation: Exploit (command 3)

Single TCP connection to port 2626. MSG1 — AGENT_INFO: Serialize as protobuf → ChaCha20 encrypt → base64 + \n → send. Server replies with: Decrypt + decode the response, grab the token from argv[0]. MSG2 — CMD_RESULT: Same connection. Encrypt, encode, send. Server replies:

Documented artifact:
AgentMessage {
    device_id  = "ce4f626b"
    type       = 4  (CMD_RESULT)
    request_id = ""
    payload    = b"ce4f626b"
}

### analysis: Protobuf reference

The .proto is at wired/registry/c2.proto on the target: No need for protoc — manual varint encoding works fine. See solve.py. Author: Eun0us

Documented artifact:
message AgentMessage {
    string device_id  = 1;
    AgentMsgType type = 2;
    string source     = 3;
    string request_id = 4;
    bytes  payload    = 5;
    bool   eof        = 6;
}

message Command {
    string device_id     = 1;
    string command_name  = 2;
    repeated string argv = 3;
    string request_id    = 4;
}

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `Intro/The_Wired/solve/solve.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Intro/The_Wired/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
