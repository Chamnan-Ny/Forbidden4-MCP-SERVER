# Blinky

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6B3601F0B36A80A2`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/R3CTF/2026/Blinky/readme.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/R3CTF/2026/Blinky/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

Description A silicon startup is shopping around a "secure by construction" MIPS64r6 soft-core, and the marketing is bold: even if you own the machine in user mode, you can never redirect control flow into our kernel. Their proof of confidence is very straightforward, the routine that prints their crown-jewel flag sits at a fixed, publicly documented kernel address, and they'll happily boot whatever user-mode code you send them. The magic word is Pointer Authentication (PAC). Every indirect jump that lands in the kernel is checked by a hardware gate: a pointer forged without the secret key faults instead of jumping, and the gate stops answering after a few loud failures. No key is readable from user mode, and there is no instruction that will sign a pointer for you. They shipped you the whole RTL to look at. They think that's safe. Prove them wrong.

## Concept

Description A silicon startup is shopping around a "secure by construction" MIPS64r6 soft-core, and the marketing is bold: even if you own the machine in user mode, you can never redirect control flow into our kernel. Their proof of confidence is very straightforward, the routine that prints their crown-jewel flag sits at a fixed, publicly documented kernel address, and they'll happily boot whatever user-mode code you send them. The magic word is Pointer Authentication (PAC). Every indirect jump that lands in the kernel is checked by a hardware gate: a pointer forged without the secret key faults instead of jumping, and the gate stops answering after a few loud failures. No key is readable from user mode, and there is no instruction that will sign a pointer for you. They shipped you the whole RTL to look at. They think that's safe. Prove them wrong.

## Objective

Reach the flag routine at 0x2030 with a pointer the PAC gate accepts, and let the kernel print the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Your objective
- ABI
- Build your submission
- Run it locally

## Tools

curl, file, docker

## Phases

### analysis: Your objective

Reach the flag routine at 0x2030 with a pointer the PAC gate accepts, and let the kernel print the flag.

Documented artifact:
63       56 55                                           0
+-----------+-----------------------------------------------+
|  PAC tag  |          kernel virtual address               |   jr pointer = (tag << 56) | VA
+-----------+-----------------------------------------------+

### analysis: ABI

Your submission is the USER region only: loaded at 0x0, must fit below 0x2000. Anything at >= 0x2000 is DISCARDED. The RTL, full memory map, and a build container are in the challenge attachment.

Documented artifact:
entry (eret target) ..... 0x0c
  exception vector ........ 0x00
  FLAG / WIN .............. 0x2030

  stdout MMIO ............. 0x20000010  sb/sd a byte; sd "HALT\\n" stops the sim
  cycle counter MMIO ...... 0x20000000  lw to read the cycle count
  kernel region ........... [0x2000, 0x100000)

### analysis: Build your submission

Put your user-mode code in .section .boot,"ax" and keep it below 0x2000; the entry (the eret target) is 0x0c. You can build it with the provided container: build.sh assembles (-mabi=64 -O0 -mips64r6), links with script.ld, and emits your USER region only as exploit.bin (raw @ 0x0) and exploit.mem ($readmemh). If you already have the mips64el binutils on your host, skip Docker and run ./build.sh exploit.s directly. (example_submission.mem was built exactly this way.)

```bash
docker build -t blinky-build .
docker run --rm -v "$PWD:<REDACTED_SECRET>" blinky-build exploit.s   # -> exploit.bin + exploit.mem
```

### analysis: Run it locally

run_local.sh splices a submission .mem (your user region, = 0x2000) into ./memory.mem, then runs SOC_run_sim (which reads ./memory.mem and prints stdout until HALT). With no args it runs the shipped example: It also runs inside the Docker image: The server's key is randomised per run, so you must recover the *real* tag against a live instance.

```bash
./run_local.sh                            # example_submission.mem + example_kernel.mem
#   -> "example submission: user-mode OK" then "HALT"

./run_local.sh exploit.mem                # your submission + example_kernel.mem
```

### analysis: Run it locally (command 2)

run_local.sh splices a submission .mem (your user region, = 0x2000) into ./memory.mem, then runs SOC_run_sim (which reads ./memory.mem and prints stdout until HALT). With no args it runs the shipped example: It also runs inside the Docker image: The server's key is randomised per run, so you must recover the *real* tag against a live instance.

```bash
docker run --rm -v "$PWD:<REDACTED_SECRET>" --entrypoint /opt/blinky-build/run_local.sh \
       blinky-build exploit.mem
```

### analysis: Submit

Upload exploit.mem (raw user region @ 0x0) to the server; it keeps only your user region (< 0x2000), splices it under its secret kernel, runs the sim, and returns stdout:

```bash
curl --data-binary @exploit.mem http://HOST:PORT/submit
# or use the web form at http://HOST:PORT/
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/R3CTF/2026/Blinky/readme.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/R3CTF/2026/Blinky/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
