# CTF Web - Auth & Access Control Attacks - Custom Linear MAC/Signature Forgery (Nullcon 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-72AB6EC7602144B3`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/auth-and-access.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-and-access.md#custom-linear-macsignature-forgery-nullcon-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Pasty): Custom MAC built from SHA-256 with linear structure. Each output block is a linear combination of hash blocks and one of N secret blocks.

## Concept

Apply the documented Custom Linear MAC/Signature Forgery (Nullcon 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Custom Linear MAC/Signature Forgery (Nullcon 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- (Pasty): Custom MAC built from SHA-256 with linear structure. Each output block is a linear combination of hash blocks and one of N secret blocks.
- Custom Linear MAC/Signature Forgery (Nullcon 2026)

## Tools

python

## Phases

### analysis: Recognize Custom Linear MAC/Signature Forgery (Nullcon 2026)

(Pasty): Custom MAC built from SHA-256 with linear structure. Each output block is a linear combination of hash blocks and one of N secret blocks.

### exploitation: Custom Linear MAC/Signature Forgery (Nullcon 2026)

Apply the documented custom linear mac/signature forgery (nullcon 2026) technique with challenge-specific parameters and inspect the result.

```python
# Given signature structure: out[i] = hash_block[i] XOR secret[selector] XOR chain
# Recover secret blocks from known pairs
for id, sig in known_pairs:
    h = sha256(id.encode())
    for i in range(num_blocks):
        selector = h[i*8] % num_secrets
        secret = , sig, i)
        secrets[selector] = secret

# Forge for target
target_sig = build_signature(secrets, b"flag")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/auth-and-access.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-and-access.md#custom-linear-macsignature-forgery-nullcon-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
