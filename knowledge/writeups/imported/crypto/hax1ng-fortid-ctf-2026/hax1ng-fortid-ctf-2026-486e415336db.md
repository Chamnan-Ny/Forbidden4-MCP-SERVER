# Hacker Cinema

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8486615B31BB80C5`
> Repository: hax1ng/fortid-ctf-2026
> Original path: crypto/hacker-cinema/README.md
> Source: https://github.com/hax1ng/fortid-ctf-2026/blob/974ccc47ea3deba589d771499d692bb5cba86c5e/crypto/hacker-cinema/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** Unknown
**Difficulty:** 

## Description

A small web app lets you reserve a free ticket to a screening of *Hackers* (1995). Each ticket is a JSON object plus an ECDSA (secp256k1) signature, rendered into a QR code. Regular tickets always carry "winner": false; the prize checker only hands over the flag when you submit a validly signed ticket with "winner": true.

## Concept

Reproduce the documented solution for Hacker Cinema and recover the flag.

## Objective

Reproduce the documented solution for Hacker Cinema and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- The vulnerability — ECDSA nonce reuse via a PHP calendar quirk
- Exploitation
- Running it

## Tools

python

## Phases

### analysis: The vulnerability — ECDSA nonce reuse via a PHP calendar quirk

The app derives its "deterministic" ECDSA nonce k from an HMAC over a few ticket fields, including a date produced by kiosk_partition_date() — the '@'-based API. The date actually *signed* into the ticket comes from ticket_date_from_timestamp() — the createFromFormat('U', …) API. If those two dates ever disagree for the same seat, two different messages get signed under the same nonce. Pinning PHP 8.4.16 (as the challenge Dockerfile does) and probing year-zero timestamps finds exactly such a pai

**Expected:** timestamp      ticket_date (signed)   kiosk_partition_date (nonce)
-62164800000   0000-01-29             0000-01-29
-62164713600   0000-01-30             0000-01-29
...
k = (z1 - z2) · (s1 - s2)⁻¹  mod n
d = (s1·k - z1) · r⁻¹         mod n

### exploitation: Exploitation

solve.py automates the whole chain: 1. POST /buy twice with the same seat and the two crafted screening timestamps. 2. Download each /ticket.png, decode the QR with zbarimg, and read the signed JSON envelope. 3. Confirm the two r values match (nonce reuse), then solve for k and d. 4. Forge a "winner": true ticket, sign it with the stolen key (any nonzero nonce works now — the solver uses k = 1), re-encode it as a QR, and POST it to /check. The JSON must be canonicalised exactly like the server (

```python
def canonical_json(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)

def message_hash(ticket):
    digest = hashlib.sha256(canonical_json(ticket).encode()).digest()
    return int.from_bytes(digest, "big") % N
```

### analysis: Running it

Perform the documented Running it step.

```bash
python3 solve.py https://        # or http://127.0.0.1:8080 locally
```

**Expected:** [+] ticket dates: 0000-01-29 / 0000-01-30
[+] repeated r: cce12a03ad30c57d48a4a8a2fc3e04daff3c1a69a153aa9b51aed49000dfe422
[+] recovered nonce:      486daf055629d98fa7f509af77bb78472dda5f299634bea2ea8097bba9c9e518
[+] recovered private key: 500569f8c30933fee71549dd60f9b9c23337ddd0052937756348d1a2f86b390c
[+] wrote forged winner QR to forged-ticket-remote.png
[+] flag:

## Lessons Learned

- A deterministic nonce is only safe if it is bound to the exact bytes
- "Equivalent" standard-library calls can diverge at edge cases
- Repeated r across two ECDSA signatures = instant private-key recovery.
- Always probe hidden/over-permissive input ranges — the giant negative

## Source

- Repository: `hax1ng/fortid-ctf-2026`
- Path: `crypto/hacker-cinema/README.md`
- Commit: `974ccc47ea3deba589d771499d692bb5cba86c5e`
- URL: https://github.com/hax1ng/fortid-ctf-2026/blob/974ccc47ea3deba589d771499d692bb5cba86c5e/crypto/hacker-cinema/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
