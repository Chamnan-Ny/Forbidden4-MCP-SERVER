# one-more

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62C0D8EE865E5C52`
> Repository: hax1ng/Cryovault-2026-Quals
> Original path: crypto/one-more/README.md
> Source: https://github.com/hax1ng/Cryovault-2026-Quals/blob/f93878a9e631c8fa68c5a49d1e1add381aec4b5b/crypto/one-more/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

One signature per session, no exceptions. Come back with more than that. wss://one-more.isfcr.xyz We get server.py and client.py: a blind Schnorr signing service on secp256k1. On connect the server sends its per-connection public key X = xG. Then: open → id R — opens a session with a fresh nonce point R = rG. sign → s — answers one scalar challenge per session: s = r + c·x mod n. submit → send a JSON list of signatures [[msg_hex, Rx, Ry, s], ...]. A signature (R, s) on m is valid iff s·G == R + H(R,m)·X, with H(R,m) = SHA256(x || y || m) mod n. The service is *blind*: it only ever sees the scalar c, never the message. To win, hand back more valid signatures on distinct messages than the number of challenges it answered.

## Concept

Reproduce the documented solution for one-more and recover the flag.

## Objective

Reproduce the documented solution for one-more and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Vulnerability / Core Concept
- Vulnerability / Core Concept (command 2)
- Vulnerability / Core Concept (command 3)

## Tools

python

## Phases

### analysis: Initial Analysis

The server enforces exactly what it advertises: sign pops the nonce from the pending set (self.pending.pop(k)), so each session is answered at most once. One session gives one equation s = r + c·x with two unknowns (r, x) — no key recovery, and extra sessions each bring their own independent random nonce. The crucial, deliberate weakness is in the limits: Hundreds of signing sessions can stay open under the *same* key at once. That is exactly the setting in which blind Schnorr falls to the ROS a

```python
MAX_SESSIONS   = 512     # "open" calls per connection
MAX_CONCURRENT = 512     # simultaneous connections
```

### analysis: Vulnerability / Core Concept

Schnorr responses are linear in the challenge. If we hold ℓ = 256 open sessions with nonces R_i, we can combine their eventual responses s_i with any scalar coefficients a_i and a constant k: A real forged signature on a fresh message m_f needs the combined challenge to equal H(R_f, m_f) for the combined nonce R_f. That looks circular — the forged nonce fixes the hash, but the hash is supposed to fix our challenges. ROS breaks the circle by committing to *two* options per session and only decidi

Documented artifact:
(Σ a_i·s_i + k)·G = Σ a_i·R_i + kG + (Σ a_i·c_i)·X

### analysis: Vulnerability / Core Concept (command 2)

Schnorr responses are linear in the challenge. If we hold ℓ = 256 open sessions with nonces R_i, we can combine their eventual responses s_i with any scalar coefficients a_i and a constant k: A real forged signature on a fresh message m_f needs the combined challenge to equal H(R_f, m_f) for the combined nonce R_f. That looks circular — the forged nonce fixes the hash, but the hash is supposed to fix our challenges. ROS breaks the circle by committing to *two* options per session and only decidi

Documented artifact:
rho(t_0,...,t_255) = Σ 2^i · z_i(t_i)   =   Σ a_i·t_i + k        (affine)
with   a_i = 2^i / (c_{i,1} − c_{i,0}) mod n,   k = −Σ a_i·c_{i,0} mod n

### analysis: Vulnerability / Core Concept (command 3)

Schnorr responses are linear in the challenge. If we hold ℓ = 256 open sessions with nonces R_i, we can combine their eventual responses s_i with any scalar coefficients a_i and a constant k: A real forged signature on a fresh message m_f needs the combined challenge to equal H(R_f, m_f) for the combined nonce R_f. That looks circular — the forged nonce fixes the hash, but the hash is supposed to fix our challenges. ROS breaks the circle by committing to *two* options per session and only decidi

Documented artifact:
s_f·G = Σ a_i·(R_i + c_i·X) + kG = (Σ a_i·R_i + kG) + (Σ a_i·c_i)·X
      = (R_f + kX) + rho(c_0,...,c_255)·X = R_f + c_f·X = R_f + H(R_f, m_f)·X

### exploitation: Exploitation

Full exploit in solve.py. The one implementation subtlety that matters: the requests are pipelined so we don't eat one RTT per command, and we only choose each session's challenge after c_f is known. 1. Connect, read X, send open 256 times, collect all R_i. 2. For each R_i make two messages / two challenges c_{i,0}, c_{i,1} (re-roll a nonce in the message on the rare c0 == c1 collision). 3. Build coefficients a_i and constant k: a = (pow(2, i, N) * pow((cs1[i] - cs0[i]) % N, -1, N)) % N constant

```bash
python3 solve.py wss://one-more.isfcr.xyz
```

**Expected:** [+] connected; opening 256 concurrent sessions
[+] received all commitments (2.2s)
[+] received 256 responses (3.3s)
valid 257 answered 256
one more!

### flag_recovery: Flag

Note: the included server.py carries a placeholder flag () — that is the challenge's own source. The real flag above came from the live service.

Documented artifact:

## Lessons Learned

- Blind Schnorr is secure per-session but breaks under concurrency: the ROS
- The trick is deferring the signing challenges until *after* the forgery hash is
- Schnorr's linearity is the lever — responses, nonces, and challenges all combine
- Practical note: pipeline the WebSocket commands and verify the forgery locally

## Source

- Repository: `hax1ng/Cryovault-2026-Quals`
- Path: `crypto/one-more/README.md`
- Commit: `f93878a9e631c8fa68c5a49d1e1add381aec4b5b`
- URL: https://github.com/hax1ng/Cryovault-2026-Quals/blob/f93878a9e631c8fa68c5a49d1e1add381aec4b5b/crypto/one-more/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
