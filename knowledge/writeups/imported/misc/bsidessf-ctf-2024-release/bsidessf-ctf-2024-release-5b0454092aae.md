# GS1-128/Code 128 barcode encoder

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5DD9EE652C131D2F`
> Repository: BSidesSF/ctf-2024-release
> Original path: safer-streets/solution/code128/README.md
> Source: https://github.com/BSidesSF/ctf-2024-release/blob/cec10dbf504f0ec5d92672fb51f4dc1299cdca73/safer-streets/solution/code128/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 2024 Release
**Difficulty:** 

## Description

The main library, code128.[ch], doesn't have any dependencies. The test program depends on libpng, so make sure to install that first. On Debian/Ubuntu, run: On Windows, with MSYS2, run: Details on how to install and setup MSYS2 environment on Windows can be found here and here . Then run make. The result is a test program that creates png files of barcode data passed on the commandline. On Windows, to build the libraries and the test program for different architectures, you should open Powershell and run: The regression tests require zbar. Install zbar on Debian/Ubuntu by: Or on OSX: Then run make check.

## Concept

The main library, code128.[ch], doesn't have any dependencies. The test program depends on libpng, so make sure to install that first. On Debian/Ubuntu, run: On Windows, with MSYS2, run: Details on how to install and setup MSYS2 environment on Windows can be found here and here . Then run make. The result is a test program that creates png files of barcode data passed on the commandline. On Windows, to build the libraries and the test program for different architectures, you should open Powershell and run: The regression tests require zbar. Install zbar on Debian/Ubuntu by: Or on OSX: Then run make check.

## Objective

Reproduce the documented solution for GS1-128/Code 128 barcode encoder and recover the flag.

## Prerequisites

- Install: sudo apt install libpng-dev; sudo apt install zbar-tools; brew install zbar

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Compiling and testing
- Compiling and testing (command 2)
- Compiling and testing (command 3)

## Phases

### analysis: Compiling and testing

The main library, code128.[ch], doesn't have any dependencies. The test program depends on libpng, so make sure to install that first. On Debian/Ubuntu, run: On Windows, with MSYS2, run: Details on how to install and setup MSYS2 environment on Windows can be found here and here . Then run make. The result is a test program that creates png files of barcode data passed on the commandline. On Windows, to build the libraries and the test program for different architectures, you should open Powershe

```bash
sudo apt install libpng-dev
```

**Expected:** The result is a test program that creates png files of barcode data passed on the commandline.

### analysis: Compiling and testing (command 2)

The main library, code128.[ch], doesn't have any dependencies. The test program depends on libpng, so make sure to install that first. On Debian/Ubuntu, run: On Windows, with MSYS2, run: Details on how to install and setup MSYS2 environment on Windows can be found here and here . Then run make. The result is a test program that creates png files of barcode data passed on the commandline. On Windows, to build the libraries and the test program for different architectures, you should open Powershe

```bash
pacman -S --needed base-devel mingw-w64-x86_64-toolchain
pacman -S mingw-w64-x86_64-libpng
```

**Expected:** The result is a test program that creates png files of barcode data passed on the commandline.

### analysis: Compiling and testing (command 3)

The main library, code128.[ch], doesn't have any dependencies. The test program depends on libpng, so make sure to install that first. On Debian/Ubuntu, run: On Windows, with MSYS2, run: Details on how to install and setup MSYS2 environment on Windows can be found here and here . Then run make. The result is a test program that creates png files of barcode data passed on the commandline. On Windows, to build the libraries and the test program for different architectures, you should open Powershe

```bash
mingw-32-make.exe all
```

**Expected:** The result is a test program that creates png files of barcode data passed on the commandline.

## Source

- Repository: `BSidesSF/ctf-2024-release`
- Path: `safer-streets/solution/code128/README.md`
- Commit: `cec10dbf504f0ec5d92672fb51f4dc1299cdca73`
- URL: https://github.com/BSidesSF/ctf-2024-release/blob/cec10dbf504f0ec5d92672fb51f4dc1299cdca73/safer-streets/solution/code128/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
