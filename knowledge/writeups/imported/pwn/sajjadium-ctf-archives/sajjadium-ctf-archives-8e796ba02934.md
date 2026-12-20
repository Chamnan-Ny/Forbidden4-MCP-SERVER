# SDS Protocol

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-433DF71D5A40106E`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/RITSEC/2024/pwn/Battelle_Challenge/SDS_Manual.pdf
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/RITSEC/2024/pwn/Battelle_Challenge/SDS_Manual.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

The following services are implemented in SDS: Initiate Diagnostic Session ($20) Return To Normal ($21) Security Access ($22) Read Memory By Address ($23) Read DID By ID ($24) Programming Mode ($25) Request Download ($26) Transfer Data ($27)

## Concept

The following services are implemented in SDS: Initiate Diagnostic Session ($20) Return To Normal ($21) Security Access ($22) Read Memory By Address ($23) Read DID By ID ($24) Programming Mode ($25) Request Download ($26) Transfer Data ($27)

## Objective

Reproduce the documented solution for SDS Protocol and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Engine Control Module
- Body Control Module
- 1.2 cansend
- Example:

## Phases

### analysis: Engine Control Module

The ECU ID for the ECM is

**Expected:** 7E0

### analysis: Body Control Module

The ECU ID for the BCM is . The BCM only supports the ReadDIDByID($24) message.

**Expected:** 7C0

### analysis: 1.2 cansend

The cansend utility allows for the tester to send CAN messages to ECUs. The utility is fixed to the interface.

**Expected:** can0

### analysis: Example:

This will send an InitiateDiagnosticSession($20) message to the ECM

**Expected:** cansend 7e0#022001

### exfiltration: 1.3 candump

The cansend utility will retrieve all the can messages sent on the CAN network. To clear the buffer, there is a subfunction

**Expected:** clear

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/RITSEC/2024/pwn/Battelle_Challenge/SDS_Manual.pdf`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/RITSEC/2024/pwn/Battelle_Challenge/SDS_Manual.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
