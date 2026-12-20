# untrustworthy (pwn 451p, 3 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-451CC1F7732FE999`
> Repository: p4-team/ctf
> Original path: 2018-07-28-real-world-quals/untrustworthy/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-28-real-world-quals/untrustworthy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2018 07 28 Real World Quals
**Difficulty:** 

## Description

1. Spawn worker by calling server.exe API exposed via Microsoft RPC 2. Copy pre-existing fail_plugin.dll to a temporary (writable) file 3. Send auth::PluginBasedAuth request over worker pipe using the temporary file as plugin 4. Attempt to modify the temporary file between sha256 validation and LoadLibraryA by exploiting worker race-condition on plugin loading The modification is to return success from auth plugin API. 5. Receive auth response over worker pipe The exploit repeats steps 2..5, to improve chance of winning the race-condition. Without any tuning, the 100 iterations are sufficient to reliably receive the flag. Full exploit is attached here.

## Concept

1. Spawn worker by calling server.exe API exposed via Microsoft RPC 2. Copy pre-existing fail_plugin.dll to a temporary (writable) file 3. Send auth::PluginBasedAuth request over worker pipe using the temporary file as plugin 4. Attempt to modify the temporary file between sha256 validation and LoadLibraryA by exploiting worker race-condition on plugin loading The modification is to return success from auth plugin API. 5. Receive auth response over worker pipe The exploit repeats steps 2..5, to improve chance of winning the race-condition. Without any tuning, the 100 iterations are sufficient to reliably receive the flag. Full exploit is attached here.

## Objective

Reproduce the documented solution for untrustworthy (pwn 451p, 3 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

file

## Phases

### exploitation: Exploitation

1. Spawn worker by calling server.exe API exposed via Microsoft RPC 2. Copy pre-existing fail_plugin.dll to a temporary (writable) file 3. Send auth::PluginBasedAuth request over worker pipe using the temporary file as plugin 4. Attempt to modify the temporary file between sha256 validation and LoadLibraryA by exploiting worker race-condition on plugin loading The modification is to return success from auth plugin API. 5. Receive auth response over worker pipe The exploit repeats steps 2..5, to

**Expected:** return success from auth plugin API.

## Source

- Repository: `p4-team/ctf`
- Path: `2018-07-28-real-world-quals/untrustworthy/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-28-real-world-quals/untrustworthy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
