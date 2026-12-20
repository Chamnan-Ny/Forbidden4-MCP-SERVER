# Spy infiltration (by @will i hack)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DEE727B84223AA24`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/crypto/hard/spy-infiltration/walkthrough.md
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/crypto/hard/spy-infiltration/walkthrough.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

You are a spy who has successfully infiltrated a high-tech company. Your mission is to steal a critical password used by the company's IoT devices to communicate with their central server. This password is the key to unlocking their secure communication network. After weeks of covert operations, you have finally gained access to the company's configuration software. However, the password remains hidden, encrypted within the configuration data. The software interface provides limited access, and the encryption mechanism is designed to keep intruders at bay. Your task is to analyze the configuration software, exploit its vulnerabilities, and exfiltrate the hidden password. Use your cryptographic skills and ingenuity to uncover the secret. Can you outsmart the system and retrieve the password without being detected? The fate of your mission depends on it.

## Concept

You are a spy who has successfully infiltrated a high-tech company. Your mission is to steal a critical password used by the company's IoT devices to communicate with their central server. This password is the key to unlocking their secure communication network. After weeks of covert operations, you have finally gained access to the company's configuration software. However, the password remains hidden, encrypted within the configuration data. The software interface provides limited access, and the encryption mechanism is designed to keep intruders at bay. Your task is to analyze the configuration software, exploit its vulnerabilities, and exfiltrate the hidden password. Use your cryptographic skills and ingenuity to uncover the secret. Can you outsmart the system and retrieve the password without being detected? The fate of your mission depends on it.

## Objective

Reproduce the documented solution for Spy infiltration (by @will i hack) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The exploit:
- The exploit: (command 2)
- The exploit: (command 3)

## Tools

python

## Phases

### exploitation: The exploit:

First we need to determine the block size. We can do this by sending increasing lengths of input until we find two encrypted blocks that are the same. Since AES works on 16-byte blocks, we can start with 32 bytes of input, which is the minimum required length to guarantee two identical blocks. However it is likely that our controlled block is not exactly aligned to 16 bytes, so we add one byte at a time until we find two identical blocks. With that we know the padding we need to add to align our

```python
def get_encrypted_message(user_input: str) -> str:
    url = "http://localhost:5000"
    payload = {
        "comment": user_input,
        "baud_rate": "9600",
        "timezone": "UTC",
        "mode": "default",
    }
    resp = requests.post(f"{url}/config", json=payload)
    resp.raise_for_status()
    resp = requests.get(f"{url}/config/download")
    resp.raise_for_status()
    return resp.json().get("encrypted_config", "")

def get_blocks(msg: str) -> list[str]:
    b = b64decode(msg).hex()
    blocks: list[str] = []
    while len(b) > 32:
        blocks.append(b[:32])
        b = b[32:]
    return blocks

def find_block_size():
    user_input = "a" * 31
    for _ in range(0, 15):
        user_input += "a"
        msg = get_encrypted_message(user_input)
        b = get_blocks(msg)
        if b[2] == b[3]:
            print(f"Found matching blocks at input length {len(user_input)}")
            return len(user_input)

    raise ValueError("Block size not found")
```

### exploitation: The exploit: (command 2)

First we need to determine the block size. We can do this by sending increasing lengths of input until we find two encrypted blocks that are the same. Since AES works on 16-byte blocks, we can start with 32 bytes of input, which is the minimum required length to guarantee two identical blocks. However it is likely that our controlled block is not exactly aligned to 16 bytes, so we add one byte at a time until we find two identical blocks. With that we know the padding we need to add to align our

Documented artifact:
Block 0: d7e05cc32a271584202f26ba1a54b841
Block 1: 57c89e0ca26acc81bd1ee0268c28c776
Block 2: ceb92d853f3c366bd5504caea209fc81
Block 3: ceb92d853f3c366bd5504caea209fc81
Block 4: f4efe2437ec3194ac12f49125a1667fa
Block 5: e83a6535f3b89b2ec1b04fe2c805e3e3
Block 6: e0501644732b32ea43990cd748e43380
Block 7: d5805e5328e51e1a68094e48541105a9
Block 8: 9f25e69a38a2b1f0eeba53d9c64aa0ed

### exploitation: The exploit: (command 3)

First we need to determine the block size. We can do this by sending increasing lengths of input until we find two encrypted blocks that are the same. Since AES works on 16-byte blocks, we can start with 32 bytes of input, which is the minimum required length to guarantee two identical blocks. However it is likely that our controlled block is not exactly aligned to 16 bytes, so we add one byte at a time until we find two identical blocks. With that we know the padding we need to add to align our

```python
from string import printable

padding_length = find_block_size() - 32#
padding = "a" * padding_length
secret = ""

for i in range(1, 16):
    user_input = "a" * (padding_length - 1)
    known_bytes = "a" * (15 + i)
    for b in printable:
        guess = known_bytes + chr(b)
        message = padding + guess + known_bytes
        msg = get_encrypted_message(message)
        if b[2] == b[3]:
            secret += chr(b)
            print(f"Found byte: {chr(b)}")
            break
```

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/crypto/hard/spy-infiltration/walkthrough.md`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/crypto/hard/spy-infiltration/walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
