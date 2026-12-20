# Portable GPU-ECM (CGBN) pipeline

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A234ACCD986B87E2`
> Repository: acisoru/ctfcup2026-quals
> Original path: crypto/iso/solve/gmp-ecm-portable/README.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/crypto/iso/solve/gmp-ecm-portable/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

The patch patches/0001-custom-cgbn-kernel.patch: adds a compile-time custom kernel ECM_CUSTOM_BITS / ECM_CUSTOM_TPI; drops unused large stock kernels to reduce build time; selects the custom kernel for the target N size. Build picks kernel_bits = round_up(N_bits + 6, 128) and TPI = 16 for kernels up to 4096 bits, TPI = 32 above that.

## Concept

The patch patches/0001-custom-cgbn-kernel.patch: adds a compile-time custom kernel ECM_CUSTOM_BITS / ECM_CUSTOM_TPI; drops unused large stock kernels to reduce build time; selects the custom kernel for the target N size. Build picks kernel_bits = round_up(N_bits + 6, 128) and TPI = 16 for kernels up to 4096 bits, TPI = 32 above that.

## Objective

Reproduce the documented solution for Portable GPU-ECM (CGBN) pipeline and recover the flag.

## Prerequisites

- Debian/Ubuntu: Also required: NVIDIA driver + CUDA toolkit (nvcc, cuda.h, libcudart). Build on the machine where you will run it: the CUDA runtime path is baked in at link time. Install: sudo apt install -y git build-essential automake autoconf libtool m4 libgmp-dev nvidia-cuda-toolkit

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Requirements
- Build
- Build (command 2)
- Run

## Tools

python, file, git

## Phases

### analysis: Requirements

Debian/Ubuntu: Also required: NVIDIA driver + CUDA toolkit (nvcc, cuda.h, libcudart). Build on the machine where you will run it: the CUDA runtime path is baked in at link time.

```bash
sudo apt update
sudo apt install -y git build-essential automake autoconf libtool m4 libgmp-dev nvidia-cuda-toolkit
```

### analysis: Build

For 2300 bits this builds a 2432-bit kernel with TPI=16 and installs bin/ecm. Build info is written to build-info.txt. Common options: sm is auto-detected with nvidia-smi (e.g. RTX 4090 -> 89, H100 -> 90). For a build host without a GPU, pass it explicitly.

```bash
cd /home/ubuntu/gmp-ecm-portable
./build.sh --bits 2300
```

### analysis: Build (command 2)

For 2300 bits this builds a 2432-bit kernel with TPI=16 and installs bin/ecm. Build info is written to build-info.txt. Common options: sm is auto-detected with nvidia-smi (e.g. RTX 4090 -> 89, H100 -> 90). For a build host without a GPU, pass it explicitly.

```bash
./build.sh --bits 5000 --sm 89          # custom 5120-bit kernel, TPI=32
./build.sh --bits 2300 --jobs 32
./build.sh --bits 2300 --generic        # no -march=native
./build.sh --bits 2300 --clean          # wipe build/src and clone again
```

### analysis: Run

Useful options: Example with small-factor stripping:

```bash
./factor.py --n /home/ubuntu/n.txt \
    --b1 3M --b2 10M \
    --devices 0,1,2 --threads 32 --waves 2
```

### analysis: Run (command 2)

Useful options: Example with small-factor stripping:

```bash
./factor.py --n n.txt --b1 3M --b2 10M \
    --devices 0,1,2 --threads 32 --waves 4 --trial-limit 1000000
```

### analysis: How probability scales

Each wave adds len(devices) * curves independent ECM curves. The cumulative probability for a factor with expected curve count Nexp is: Nexp depends on B1/B2 and factor size, not on the bit size of N. Larger N only increases the cost per curve.

Documented artifact:
P(k waves) = 1 - exp(-k * curves_per_wave / Nexp)

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `crypto/iso/solve/gmp-ecm-portable/README.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/crypto/iso/solve/gmp-ecm-portable/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
