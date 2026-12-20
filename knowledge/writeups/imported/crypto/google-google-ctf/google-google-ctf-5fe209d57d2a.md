# Invalid curve point variant crypto challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7723D1C9B0EE3D23`
> Repository: google/google-ctf
> Original path: 2021/quals/crypto-tiramisu/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/crypto-tiramisu/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2021
**Difficulty:** 

## Description

Server encrypts the flag using a key derived from its private ECDH key. Server sends the encrypted flag to the client, they exchange ECDH keys, and establish a secure channel. The server implements a simple echo service. The client decrypts the flag when it successfully recovers the server's private ECDH key.

## Concept

Server verifies client's key represents a valid point on the curve, however, there's a subtle bug in this check - the server verifies the point is on the client supplied curve, then performs the secret multiplication on the server's hardcoded curve - which could be different from the client's curve. This opens the door to a classic "invalid curve point" attack, with an additional constraint: the invalid, low order point, needs to be a valid point on the client's curve. Finding a point on the curves intersection is possible by lifting its coordinates to the p1\*p2 integer ring using the Chinese Remainder Theorem, see this for additional information. The challenge name, "Tiramisu", means "lift

## Objective

Reproduce the documented solution for Invalid curve point variant crypto challenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How to rebuild the server
- How to run the challenge unit tests
- How to debug healthcheck.py
- How to update the server's private key

## Tools

python, sage

## Phases

### analysis: How to rebuild the server

Perform the documented How to rebuild the server step.

```bash
make -C challenge
```

### analysis: How to run the challenge unit tests

Perform the documented How to run the challenge unit tests step.

```bash
cd challenge
go test -v ./server
```

### analysis: How to debug healthcheck.py

Disable the healthcheck in challenge.yaml, and re-deploy the server: Start port-forwarding to the challenge container: Run healthcheck.py and connect to the forwarded port:

```bash
cd healthcheck
python3 healthcheck.py --port XXXXXX
```

**Expected:** $ kctf chal start
...
$ kctf chal debug port-forward
[*] starting port-forward, ctrl+c to exit
Forwarding from 127.0.0.1:XXXXXX -> 1337

### analysis: How to update the server's private key

Run challenge/cmd/generate_ecdh_key.go: Next, run the full attack: clear CACHED_RESIDUES and CACHED_OFFLINE_START_ROUND in healthcheck/healthcheck.py, run the script locally (see "how to debug healthcheck.py" above) - this could take up to an hour, and update the variables above. Finally, restart both containers.

```bash
cd challenge
go run cmd/generate_ecdh_key -key server_ecdh_private.textproto
```

## Source

- Repository: `google/google-ctf`
- Path: `2021/quals/crypto-tiramisu/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/crypto-tiramisu/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
