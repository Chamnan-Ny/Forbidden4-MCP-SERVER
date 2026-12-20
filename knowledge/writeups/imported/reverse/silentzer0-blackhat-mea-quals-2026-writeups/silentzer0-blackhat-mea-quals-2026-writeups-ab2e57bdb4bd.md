# extended-license — solution files

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F2A189440A50528E`
> Repository: silentzer0/BlackHat-MEA-Quals-2026-Writeups
> Original path: reversing/extended-license/solution/README.md
> Source: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/reversing/extended-license/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `python_bytecode`
**Platform:** Unknown
**Difficulty:** 

## Description

With no arguments the script locates the challenge next to itself and writes to ../recovered/. Both can be overridden: solve.py accepts the distributed ZIP, the inner tar.gz, or the raw challenge ELF, and verifies its SHA256 before doing anything. Note the argument is a path to the *challenge*, not to the script. Running python3 solution/solve.py from inside solution/ looks for solution/solution/solve.py and fails — just use python3 solve.py.

## Concept

With no arguments the script locates the challenge next to itself and writes to ../recovered/. Both can be overridden: solve.py accepts the distributed ZIP, the inner tar.gz, or the raw challenge ELF, and verifies its SHA256 before doing anything. Note the argument is a path to the *challenge*, not to the script. Running python3 solution/solve.py from inside solution/ looks for solution/solution/solve.py and fails — just use python3 solve.py.

## Objective

Reproduce the documented solution for extended-license — solution files and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Get the flag (offline — no root, no Docker, no eBPF)
- Get the flag (offline — no root, no Docker, no eBPF) (command 2)
- Get the flag (offline — no root, no Docker, no eBPF) (command 3)
- Re-deriving the constants instead of trusting them

## Tools

python, file, docker

## Phases

### flag_recovery: Get the flag (offline — no root, no Docker, no eBPF)

With no arguments the script locates the challenge next to itself and writes to ../recovered/. Both can be overridden: solve.py accepts the distributed ZIP, the inner tar.gz, or the raw challenge ELF, and verifies its SHA256 before doing anything. Note the argument is a path to the *challenge*, not to the script. Running python3 solution/solve.py from inside solution/ looks for solution/solution/solve.py and fails — just use python3 solve.py.

```bash
source ~/pwnEnv/bin/activate            # needs pycryptodome
python3 solve.py                        # works from any directory
```

### flag_recovery: Get the flag (offline — no root, no Docker, no eBPF) (command 2)

With no arguments the script locates the challenge next to itself and writes to ../recovered/. Both can be overridden: solve.py accepts the distributed ZIP, the inner tar.gz, or the raw challenge ELF, and verifies its SHA256 before doing anything. Note the argument is a path to the *challenge*, not to the script. Running python3 solution/solve.py from inside solution/ looks for solution/solution/solve.py and fails — just use python3 solve.py.

Documented artifact:
Challenge: .../reversing/extended/extended-license.tar.zip
Username : xorionxarcheryxseedx
License  : .../reversing/extended/recovered/license.dat (72 binary bytes, no newline)
<REDACTED_FLAG>

### flag_recovery: Get the flag (offline — no root, no Docker, no eBPF) (command 3)

With no arguments the script locates the challenge next to itself and writes to ../recovered/. Both can be overridden: solve.py accepts the distributed ZIP, the inner tar.gz, or the raw challenge ELF, and verifies its SHA256 before doing anything. Note the argument is a path to the *challenge*, not to the script. Running python3 solution/solve.py from inside solution/ looks for solution/solution/solve.py and fails — just use python3 solve.py.

```bash
python3 solve.py extended-license.tar.zip --out-dir recovered      # from extended/
python3 solve.py ../extended-license.tar.zip --out-dir ../recovered # from solution/
```

### analysis: Re-deriving the constants instead of trusting them

solve.py hard-codes TARGET (the 512-bit comparison constant). To rebuild it from a live capture: To re-derive the license prefix:

```bash
# inside the privileged container, next to ./challenge
gcc -O2 -fPIC -shared -o bit_oracle.so bit_oracle.c -ldl
LD_PRELOAD=$PWD/bit_oracle.so ./challenge 2>oracle.log     # 512 [o] lines

python3 solve.py ../extended-license.tar.zip --target-from-oracle oracle.log
# TARGET rebuilt from oracle log: matches
```

### analysis: Re-deriving the constants instead of trusting them (command 2)

solve.py hard-codes TARGET (the 512-bit comparison constant). To rebuild it from a live capture: To re-derive the license prefix:

```bash
gcc -O2 -fPIC -shared -o scan.so scan_cmp.c -ldl
python3 extract_prefix.py          # -> BHLCNS_
```

### analysis: End-to-end (let the binary itself validate the license)

SUDO_USER matters: the binary derives the account name from SUDO_UID / SUDO_USER / /proc/self/loginuid, and only the 20-byte xorionxarcheryxseedx passes the CRC32 gate.

```bash
unzip -q extended-license.tar.zip && tar xzf extended-license.tar.gz
docker build -t chalrun solution/
python3 solution/solve.py challenge --out-dir .
docker run --rm --privileged -v "$PWD":/w -w /w chalrun bash -c \
  'mount -t tracefs nodev /sys/kernel/tracing 2>/dev/null;
   SUDO_USER=xorionxarcheryxseedx ./challenge'
# Congrats: <REDACTED_FLAG>
```

## Source

- Repository: `silentzer0/BlackHat-MEA-Quals-2026-Writeups`
- Path: `reversing/extended-license/solution/README.md`
- Commit: `5d4a24c41fa92d292ebdf54de5c030b1b0e54f78`
- URL: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/reversing/extended-license/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
