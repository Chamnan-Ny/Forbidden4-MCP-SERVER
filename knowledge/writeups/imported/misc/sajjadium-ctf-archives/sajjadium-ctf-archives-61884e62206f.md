# flakey-ci

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E7079218F044B439`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/MapleCTF/2023/misc/flakey_ci/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/MapleCTF/2023/misc/flakey_ci/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

nix We recently deployed a new CI system with Nix, but it seems a little flakey, and has been a bit of a special snowflake of a service. Perhaps one might even say it's a little bit rooted. But don't worry, we run the builds unprivileged and sandboxed! There is no way you could root our CI box and steal our /flag.

## Concept

nix We recently deployed a new CI system with Nix, but it seems a little flakey, and has been a bit of a special snowflake of a service. Perhaps one might even say it's a little bit rooted. But don't worry, we run the builds unprivileged and sandboxed! There is no way you could root our CI box and steal our /flag.

## Objective

Reproduce the documented solution for flakey-ci and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

netcat, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** nix run .#nixosConfigurations.boxMicro.config.microvm.declaredRunner
nc localhost 1337

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
nix run .#dockerImage.copyToDockerDaemon
docker run --rm --device=/dev/kvm -p 1337:1337 flakey-ci
nc localhost 1337

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/MapleCTF/2023/misc/flakey_ci/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/MapleCTF/2023/misc/flakey_ci/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
