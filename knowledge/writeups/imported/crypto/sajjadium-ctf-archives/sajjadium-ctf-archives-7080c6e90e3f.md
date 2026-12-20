# app otp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CCF473D630F85A4`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/LedgerDonjon/2021/crypto/magic-otp/app-otp/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/LedgerDonjon/2021/crypto/magic-otp/app-otp/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

This app can be built in one of 2 modes: client or server. The server app is installed on a single hardware device. The client app is installed on a fleet of hardware devices, initialized with unique seeds and distributed to users. The administrator registers each client device (using its public key) on the server. Once registered, client devices can request OTPs from the server. The server device contains an OTP secret which can be easily rotated if it were to be compromised. This OTP secret is embedded in any piece of software that are used to check the validity of an OTP. The public key of a client device can be revoked if a user loses its device.

## Concept

This app can be built in one of 2 modes: client or server. The server app is installed on a single hardware device. The client app is installed on a fleet of hardware devices, initialized with unique seeds and distributed to users. The administrator registers each client device (using its public key) on the server. Once registered, client devices can request OTPs from the server. The server device contains an OTP secret which can be easily rotated if it were to be compromised. This OTP secret is embedded in any piece of software that are used to check the validity of an OTP. The public key of a client device can be revoked if a user loses its device.

## Objective

Reproduce the documented solution for app otp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Usage

## Phases

### analysis: Usage

Run the server: Run the client: Or use the demo.py script using the latest version of speculos, 1ff15147de4c6ea278c7cde9be34a0feb10fffdd.

**Expected:** speculos.py --api-port 5000 --seed "lake essence common federal aisle amazing spend danger suspect barely verb try" ./bin/app-server.elf
...
speculos.py --api-port 6000 --apdu-port 6001 --seed "wire solve theme picnic matter aunt light volcano time bright produce verify" ./bin/app-client.elf

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/LedgerDonjon/2021/crypto/magic-otp/app-otp/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/LedgerDonjon/2021/crypto/magic-otp/app-otp/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
