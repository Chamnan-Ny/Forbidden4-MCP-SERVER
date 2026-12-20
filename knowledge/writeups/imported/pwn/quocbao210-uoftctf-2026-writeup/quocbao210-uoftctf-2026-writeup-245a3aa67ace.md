# extended-eBPF — Write up (35 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9BDFE68B9A761674`
> Repository: quocbao210/UofTCTF-2026-WriteUp
> Original path: UofTCTF/Pwn/extended-eBPF/WRITEUP.md
> Source: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Pwn/extended-eBPF/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** UofTCTF
**Difficulty:** 

## Description

This is a Linux kernel exploitation challenge wrapped in an “eBPF is cool” theme. The service boots a custom Linux kernel inside QEMU. You can log in as the unprivileged user ctf, but the real flag is stored at /flag with permissions that prevent ctf from reading it. The “extension” is a patch to the eBPF verifier that accidentally (intentionally, for the CTF) makes the verifier unsound. The hidden trick: The verifier thinks a pointer arithmetic is safe, but at runtime it becomes out-of-bounds. That gives you kernel memory read/write, which you can use to become root and read /flag.

## Concept

This is a Linux kernel exploitation challenge wrapped in an “eBPF is cool” theme. The service boots a custom Linux kernel inside QEMU. You can log in as the unprivileged user ctf, but the real flag is stored at /flag with permissions that prevent ctf from reading it. The “extension” is a patch to the eBPF verifier that accidentally (intentionally, for the CTF) makes the verifier unsound. The hidden trick: The verifier thinks a pointer arithmetic is safe, but at runtime it becomes out-of-bounds. That gives you kernel memory read/write, which you can use to become root and read /flag.

## Objective

Reproduce the documented solution for extended-eBPF — Write up (35 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 7) Running the solve (remote)

## Tools

netcat, python

## Phases

### exploitation: 7) Running the solve (remote)

The automation script is solve/run_remote.py. It does: 1. Compile exploit.c into a static binary using Zig. 2. Connect to nc {target_ip} 5000. 3. Solve the proof-of-work. 4. Log in as ctf. 5. Upload the exploit via base64. 6. Run it and print the flag. Run:

```bash
python3 solve/run_remote.py
```

## Source

- Repository: `quocbao210/UofTCTF-2026-WriteUp`
- Path: `UofTCTF/Pwn/extended-eBPF/WRITEUP.md`
- Commit: `2fa6a29f1e60a85bdb174d9b7f10e5648166675d`
- URL: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Pwn/extended-eBPF/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
