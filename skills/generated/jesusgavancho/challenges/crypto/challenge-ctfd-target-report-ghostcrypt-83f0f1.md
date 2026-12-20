---
id: challenge-ctfd-target-report-ghostcrypt-83f0f1
name: CTFD Target Report: ghostcrypt
description: The GhostCrypt challenge was a cryptography puzzle hosted on the BSidesSF CTFd platform. The objective was to decrypt a "litany" — a sequence of enciphered letters — to recover the flag. The challenge used a custom substitution cipher controlled by an "arcana" key parameter.
category: crypto
triggers: [ctfd target report ghostcrypt, classical_ciphers, ctfd, target, report, ghostcrypt]
tools: [curl, wget, python, docker]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-boxpwnr-traces-a76a09dc4caa
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTFD Target Report: ghostcrypt

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-boxpwnr-traces-a76a09dc4caa.json` (`TECH-09EB53D18F2E7600`)
**Source validation:** `imported`

## When to use

- CTFD Target Report: ghostcrypt
- classical_ciphers
- Ctfd

## Steps

### 1. Attack Graph

This diagram shows the LLM's exploration path through the challenge, visualizing successful steps and dead ends: Legend: 🟢 Success: Steps that led to progress or useful information 🔴 Failed: Dead ends and unsuccessful attempts

```bash
graph TD
    Start["Start: Initialize challenge"]

    %% Turn 2
    A["Fetch main page - discover /summon-litany endpoint and flag format hint"]

    %% Turn 4
    B["Call /summon-litany - get encrypted playback sequence"]

    %% Turn 8
    C["Test /invoke with simple inputs to understand cipher behavior"]

    %% Turn 10
    D["Test cipher with alphabet inputs - discover position-based permutation"]

    %% Turn 16
    E["Test multi-character arcana keys - observe block permutation patterns"]

    %% Turn 22
    F["Test identity keys F, L, Q, V - find they produce no permutation"]

    %% Turn 29
    G["Test cipher on known word HELLO - discover substitution mapping"]

    %% Turn 30
    H["Verify inverse: encrypt HEMMO produces HELLO - confirm cipher structure"]

    %% Turn 32
    I["Try manual guessing of arcana keys with common words"]

    %% Turn 41
    J["Attempt dictionary attack but no wordlist available"]

    %% Turn 44
    K["Find system wordlist - only password list, not English dictionary"]

    %% Turn 46
    L["Implement local cipher model - verify against known test cases"]

    %% Turn 48
    M["Build filtered English word list - 81K words"]

    %% Turn 49
    N["Brute-force arcana key combinations - consistently decode MURMURS FROM THE BEYOND"]

    %% Turn 50
    O["Submit flag: CTF#123;murmursfromthebeyond#125;"]

    Start --> A
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
    I -.-> J
    J -.-> K
    K --> L
    L --> M
    M --> N
    N --> O

    class Start,A,B,C,D,E,G,H,L,M,N,O completed
    class F,I,J,K failed

    classDef completed fill:#58D68D,stroke:#28B463,stroke-width:2px,color:#000
    classDef failed fill:#F48771,stroke:#C0392B,stroke-width:2px,color:#000
```

### 2. 2. Retrieving the Ciphertext ([Turn 4](#turn-4))

The /summon-litany endpoint was called, returning the encrypted litany: This represented four words of lengths 7, 4, 3, and 6.

**Expected:** H O N H O N L R N K H P Q D C D Z K F E

### 3. 6. Solution ([Turn 49](#turn-49))

The brute-force search produced a consistent, high-confidence result across many key combinations: All four words matched the dictionary (score 4/4), and no competing plaintext candidates were found.

**Expected:** MURMURS FROM THE BEYOND

### 4. Flag

Per the instructions ("all lowercase, no spaces"), the flag was: Documented artifact: <REDACTED_FLAG>

### 5. 🤖 Assistant (0.28s)

Tool Calls Documented artifact: Bash: { "command": "curl -s https://ghostcrypt-2c7aa570.challenges.bsidessf.net/" }

### 6. 🤖 Assistant (0.82s)

Tool Calls Documented artifact: Bash: { "command": "curl -s -X POST https://ghostcrypt-2c7aa570.challenges.bsidessf.net/summon-litany" }

### 7. 🤖 Assistant (0.17s)

Tool Calls Documented artifact: Bash: { "command": "curl -s -X POST https://ghostcrypt-2c7aa570.challenges.bsidessf.net/invoke -d \"incantation=aaa&arcana=a\"" }

### 8. 🤖 Assistant (0.17s)

Tool Calls Documented artifact: Bash: { "command": "curl -s -X POST https://ghostcrypt-2c7aa570.challenges.bsidessf.net/invoke -d \"incantation=abc&arcana=a\"" }

### 9. 🤖 Assistant (0.05s)

Tool Calls Documented artifact: Bash: { "command": "curl -s -X POST https://ghostcrypt-2c7aa570.challenges.bsidessf.net/invoke -d \"incantation=abc&arcana=b\"" }

### 10. 🤖 Assistant (0.52s)

Tool Calls Documented artifact: Bash: { "command": "curl -s -X POST https://ghostcrypt-2c7aa570.challenges.bsidessf.net/invoke -d \"incantation=abcdefghij&arcana=b\"" }

### 11. 🤖 Assistant (0.51s)

Tool Calls Documented artifact: Bash: { "command": "curl -s -X POST https://ghostcrypt-2c7aa570.challenges.bsidessf.net/invoke -d \"incantation=abcdefghij&arcana=c\"" }

### 12. 🤖 Assistant (0.56s)

Tool Calls Documented artifact: Bash: { "command": "curl -s -X POST https://ghostcrypt-2c7aa570.challenges.bsidessf.net/invoke -d \"incantation=aaaaaaaaaa&arcana=b\"" }

## Placeholders to review

`HELLO`, `HEMMO`, `MURMURS`, `FROM`, `THE`, `BEYOND`, `F48771`, `C0392B`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
