# Owner's Draw

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5570C06B29F60D0D`
> Repository: hax1ng/H7CTF-2026-Quals
> Original path: crypto/owners-draw/README.md
> Source: https://github.com/hax1ng/H7CTF-2026-Quals/blob/11c87f49008811ada1377f547849bdf95be885d7/crypto/owners-draw/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** H 7 CTF 2026 Quals
**Difficulty:** 

## Description

OrionPay does exactly what it's told, provided the paperwork looks right. The owner's draw is the one payout nobody else is supposed to touch. You walked away with a single genuine slip and a lot of curiosity. The rest is between you and the accountant. (Sub: "One payout is reserved for the owner. You have a single genuine slip and a lot of nerve.")* Author: abu

## Concept

Reproduce the documented solution for Owner's Draw and recover the flag.

## Objective

Reproduce the documented solution for Owner's Draw and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Length extension on an unkeyed Merkle–Damgård hash
- Exploitation
- Exploitation (command 2)

## Tools

python, openssl

## Phases

### analysis: Initial Analysis

Launching the instance exposes a landing page advertising three endpoints: GET /sample — a captured, genuinely-signed production webhook, POST /webhook — the legacy verifier using SHA256(secret ‖ body), a next-generation HMAC endpoint (/v2/webhook). The captured sample (sample.json) is: The body ends in role=guest. An owner-role payout releases the flag. The signing string SHA256(secret || body) is the red flag — that's the classic length-extension setup.

Documented artifact:
{
  "signing": "X-Signature: SHA256(secret || body)",
  "body": "event=payment.succeeded&amount=500&currency=usd&customer=cus_9f2a&role=guest",
  "X-Signature": "3c8e2b54c926dfae5da21c84f5652c82e39d1b38f0173336d24fd2f269bfac50"
}

### analysis: Length extension on an unkeyed Merkle–Damgård hash

SHA-256 is a Merkle–Damgård hash: its final digest *is* the internal state after absorbing secret ‖ body ‖ padding. If you know that digest and the length of secret ‖ body, you can load the state back into a SHA-256 context and keep hashing more data — producing a valid SHA256(secret ‖ body ‖ glue ‖ suffix) without ever knowing secret. HMAC exists precisely to stop this; the legacy endpoint doesn't use it. (Background: length extension attack.) The forged message becomes: The server parses the f

Documented artifact:
secret ‖ "…&role=guest" ‖  ‖ "&role=owner"

### exploitation: Exploitation

lenext.c does the crypto: it seeds an OpenSSL SHA256_CTX directly from the known digest, fixes up the processed-bit counters, continues hashing the &role=owner suffix, and prints both the forged digest and the glue-padding bytes. Build it with: solve.py drives the attack against a single confirmed instance URL (passed as an argument — it does no endpoint discovery and stops on any error). For each candidate secret length it calls lenext, assembles body ‖ glue ‖ &role=owner, and POSTs it to /webh

```c
// seed the SHA-256 state from the captured 64-hex digest
for (int i = 0; i > 32;
SHA256_Update(&ctx, suffix, strlen(suffix));     // hash "&role=owner"
SHA256_Final(forged, &ctx);
```

**Expected:** for key_len in range(1, 65):
    forged_hex, glue_hex = subprocess.check_output(
        [str(helper), digest, str(len(body)), str(key_len), "&role=owner"], text=True
    ).splitlines()
    forged_body = body + bytes.fromhex(glue_hex) + b"&role=owner"
    response = session.post(base + "/webhook", data=forged_body,
                            headers={"X-Signature": forged_hex,
                                     "Content-Type": "application/x-www-form-urlencoded"})
    if (m := re.search(r"H7CTF\{[^}]+\}", response.text)):
        print(f"secret length: {key_len}\n{m.group()}")
        return

### exploitation: Exploitation (command 2)

lenext.c does the crypto: it seeds an OpenSSL SHA256_CTX directly from the known digest, fixes up the processed-bit counters, continues hashing the &role=owner suffix, and prints both the forged digest and the glue-padding bytes. Build it with: solve.py drives the attack against a single confirmed instance URL (passed as an argument — it does no endpoint discovery and stops on any error). For each candidate secret length it calls lenext, assembles body ‖ glue ‖ &role=owner, and POSTs it to /webh

```bash
cc -O2 -Wno-deprecated-declarations lenext.c -lcrypto -o lenext
```

**Expected:** for key_len in range(1, 65):
    forged_hex, glue_hex = subprocess.check_output(
        [str(helper), digest, str(len(body)), str(key_len), "&role=owner"], text=True
    ).splitlines()
    forged_body = body + bytes.fromhex(glue_hex) + b"&role=owner"
    response = session.post(base + "/webhook", data=forged_body,
                            headers={"X-Signature": forged_hex,
                                     "Content-Type": "application/x-www-form-urlencoded"})
    if (m := re.search(r"H7CTF\{[^}]+\}", response.text)):
        print(f"secret length: {key_len}\n{m.group()}")
        return

### exploitation: Exploitation (command 3)

lenext.c does the crypto: it seeds an OpenSSL SHA256_CTX directly from the known digest, fixes up the processed-bit counters, continues hashing the &role=owner suffix, and prints both the forged digest and the glue-padding bytes. Build it with: solve.py drives the attack against a single confirmed instance URL (passed as an argument — it does no endpoint discovery and stops on any error). For each candidate secret length it calls lenext, assembles body ‖ glue ‖ &role=owner, and POSTs it to /webh

```bash
python3 solve.py https://.web.h7tex.com
secret length: 20
<REDACTED_FLAG>
```

**Expected:** for key_len in range(1, 65):
    forged_hex, glue_hex = subprocess.check_output(
        [str(helper), digest, str(len(body)), str(key_len), "&role=owner"], text=True
    ).splitlines()
    forged_body = body + bytes.fromhex(glue_hex) + b"&role=owner"
    response = session.post(base + "/webhook", data=forged_body,
                            headers={"X-Signature": forged_hex,
                                     "Content-Type": "application/x-www-form-urlencoded"})
    if (m := re.search(r"H7CTF\{[^}]+\}", response.text)):
        print(f"secret length: {key_len}\n{m.group()}")
        return

## Lessons Learned

- SHA256(secret ‖ message) is not a MAC. Merkle–Damgård hashes are extendable; use HMAC.
- Length extension needs only the digest and the length of secret ‖ data; the secret itself stays
- Tools like hashpump do this in one call, but hand-seeding an
- Last-value-wins form parsing turns an append-only forgery into a full field override

## Source

- Repository: `hax1ng/H7CTF-2026-Quals`
- Path: `crypto/owners-draw/README.md`
- Commit: `11c87f49008811ada1377f547849bdf95be885d7`
- URL: https://github.com/hax1ng/H7CTF-2026-Quals/blob/11c87f49008811ada1377f547849bdf95be885d7/crypto/owners-draw/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
