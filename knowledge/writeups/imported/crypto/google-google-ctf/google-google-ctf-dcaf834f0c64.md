# Remote power analysis challenge - Classical Crypto edition

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62CD2048E487C2B1`
> Repository: google/google-ctf
> Original path: 2022/quals/crypto-electric-mayhem-cls/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2022/quals/crypto-electric-mayhem-cls/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2022
**Difficulty:** 

## Description

The server presents power traces of a secret firmware crypto operation. The goal is to recover the secret key.

## Concept

The server presents power traces of a secret firmware crypto operation. The goal is to recover the secret key.

## Objective

Reproduce the documented solution for Remote power analysis challenge - Post Quantum Crypto edition and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How to rebuild the challenge artifacts
- How to debug healthcheck.py
- How to debug healthcheck.py (command 2)

## Tools

python, git

## Phases

### analysis: How to rebuild the challenge artifacts

Perform the documented How to rebuild the challenge artifacts step.

```bash
git submodule update --init
make -C challenge clean all
```

### analysis: How to debug healthcheck.py

Disable the healthcheck in challenge.yaml, and re-deploy the server: Start port-forwarding to the challenge container: Run healthcheck.py and connect to the forwarded port: In addition, you can examine the logs using kubectl logs [electric-mayhem-container] -c healthcheck. A successful run should print the following:

```bash
cd healthcheck
python3 healthcheck.py --port XXXXXX --capture traces.json.gz
```

**Expected:** $ kctf chal start
...
$ kctf chal debug port-forward
[*] starting port-forward, ctrl+c to exit
Forwarding from 127.0.0.1:XXXXXX -> 1337

### analysis: How to debug healthcheck.py (command 2)

Disable the healthcheck in challenge.yaml, and re-deploy the server: Start port-forwarding to the challenge container: Run healthcheck.py and connect to the forwarded port: In addition, you can examine the logs using kubectl logs [electric-mayhem-container] -c healthcheck. A successful run should print the following:

Documented artifact:
Result: best guess for key index 0 is [0.9619903625357847, 'W']
Progress: best guess is [0.47799873358404277, 'A']
Progress: best guess is [0.5701319548208044, 'B']
Progress: best guess is [0.5701319548208044, 'B']
Progress: best guess is [0.5701319548208044, 'B']
Progress: best guess is [0.5701319548208044, 'B']
Progress: best guess is [0.5701319548208044, 'B']
Progress: best guess is [0.5701319548208044, 'B']
Progress: best guess is [0.5701319548208044, 'B']
Progress: best guess is [0.5701319548208044, 'B']
Progress: best guess is [0.5701319548208044, 'B']
Progress: best guess is [0.5701319548208044, 'B']
Progress: best guess is [0.5830737829585617, 'L']
Progress: best guess is [0.5830737829585617, 'L']
Progress: best guess is [0.5830737829585617, 'L']
Progress: best guess is [0.5830737829585617, 'L']
Progress: best guess is [0.5830737829585617, 'L']
Progress: best guess is [0.5830737829585617, 'L']
Progress: best guess is [0.5830737829585617, 'L']
Progress: best guess is [0.5830737829585617, 'L']
Progress: best guess is [0.5830737829585617, 'L']
Progress: best guess is [0.5830737829585617, 'L']
Progress: best guess is [0.5830737829585617,

**Expected:** $ kctf chal start
...
$ kctf chal debug port-forward
[*] starting port-forward, ctrl+c to exit
Forwarding from 127.0.0.1:XXXXXX -> 1337

### analysis: How to debug healthcheck.py (command 2)

Disable the healthcheck in challenge.yaml, and re-deploy the server: Start port-forwarding to the challenge container: Run healthcheck.py and connect to the forwarded port: In addition, you can examine the logs using kubectl logs [electric-mayhem-container] -c healthcheck. A successful run should print the following:

Documented artifact:
Unpacking 200 ciphertexts
Unpacking hint secretkey
Guessing SK[1]: 100%|██████████| 3329/3329| (-0.9274714769557206, 1834, 17)
Result: best guess for sk coeff 1 is deque([(-0.9274714769557206, 1834, 17), (-0.9158466759734244, 2285, 13), (-0.9038146465878589, 2285, 14)], maxlen=3)
Guessing SK[0]: 100%|██████████| 3329/3329| (-0.7408274265512077, 775, 33)
Result: best guess for sk coeff 0 is deque([(-0.7408274265512077, 775, 33), (-0.5759228719654801, 0, 33), (-0.4983275343446943, 0, 31)], maxlen=3)
ok

**Expected:** $ kctf chal start
...
$ kctf chal debug port-forward
[*] starting port-forward, ctrl+c to exit
Forwarding from 127.0.0.1:XXXXXX -> 1337

## Source

- Repository: `google/google-ctf`
- Path: `2022/quals/crypto-electric-mayhem-cls/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2022/quals/crypto-electric-mayhem-cls/README.md
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2022/quals/crypto-electric-mayhem-pqc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
