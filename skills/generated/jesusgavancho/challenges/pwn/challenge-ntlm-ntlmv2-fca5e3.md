---
id: challenge-ntlm-ntlmv2-fca5e3
name: ntlm ntlmv2
description: The NTLM hash format is a bit comfused, but it looks like the following. When cracking, we can copy them as they are and paste it.
category: pwn
triggers: [ntlm ntlmv2, general, unknown, ntlm, ntlmv2]
tools: [hashcat, john]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-b912d907b6c1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# ntlm ntlmv2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-b912d907b6c1.json` (`TECH-A48E55D66CB42E2B`)
**Source validation:** `imported`

## When to use

- ntlm ntlmv2
- general
- Unknown

## Steps

### 1. Hash Formats

The NTLM hash format is a bit comfused, but it looks like the following. When cracking, we can copy them as they are and paste it.

```bash
# NTLM
b4b9b02e6f09a9bd760f388b67351e2b

# NTLMv2 (NetNTLMv2)
admin::EXAMPLE:aaaaaaaaaaaaaaaa:05e616169cf91bd88952bc3ef021dbaf:010100000000000080fc3d82a538d90182f1dba634ba98dd000000000100100053006b005400410052006e00520064000300100053006b005400410052006e0052006400020010006700480068007500670042006200470004001000670048006800750067004200620047000700080080fc3d82a538d901060004000200000008003000300000000000000000000000003000007c8dad06f879f804f9ee43a11aeaf5bf40609db4020697af76cd06f80d81241b0a0010000000000000000000000000000000000009001a0063006900660073002f00310030002e0032002e0034002e0033000000000000000000
```

### 2. Decrypt

There are online cracking tools sucy as CrackStation available. Using John TheRipper, it might work without specyfing the hash format by detecting automatically, so try the following command.

```bash
john --wordlist=wordlist.txt hash.txt
```

## Placeholders to review

`EXAMPLE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
