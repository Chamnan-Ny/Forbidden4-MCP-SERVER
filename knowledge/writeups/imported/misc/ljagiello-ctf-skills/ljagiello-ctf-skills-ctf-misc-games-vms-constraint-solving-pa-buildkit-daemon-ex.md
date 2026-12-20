# CTF Misc - Games, VMs & Constraint Solving (Part 3) - BuildKit Daemon Exploitation for Build Secrets (BSidesSF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4569DB5A05855CA8`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#buildkit-daemon-exploitation-for-build-secrets-bsidessf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(builds-as-a-service): Challenge accepts a Dockerfile and builds it. The build environment uses Docker BuildKit with --mount=type=secret,id=flag to inject secrets during build. An exposed BuildKit daemon (tcp://127.0.0.1:1234) allows submitting nested build requests that mount and read the secret.

## Concept

Apply the documented BuildKit Daemon Exploitation for Build Secrets (BSidesSF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented BuildKit Daemon Exploitation for Build Secrets (BSidesSF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (builds-as-a-service): Challenge accepts a Dockerfile and builds it. The build environment uses Docker BuildKit with --mount=type=secret,id=flag to inject secrets during build. An
- BuildKit Daemon Exploitation for Build Secrets (BSidesSF 2026)

## Tools

python, docker

## Phases

### analysis: Recognize BuildKit Daemon Exploitation for Build Secrets (BSidesSF 2026)

(builds-as-a-service): Challenge accepts a Dockerfile and builds it. The build environment uses Docker BuildKit with --mount=type=secret,id=flag to inject secrets during build. An exposed BuildKit daemon (tcp://127.0.0.1:1234) allows submitting nested build requests that mount and read the secret.

### exploitation: BuildKit Daemon Exploitation for Build Secrets (BSidesSF 2026)

Apply the documented buildkit daemon exploitation for build secrets (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

Documented artifact:
FROM moby/buildkit:v0.17.1-rootless
COPY Dockerfile.exploit /tmp/Dockerfile
RUN &1; false
EOF

### analysis: BuildKit Daemon Exploitation for Build Secrets (BSidesSF 2026) (implementation 2)

Apply the documented buildkit daemon exploitation for build secrets (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

Documented artifact:
FROM alpine
RUN --mount=type=secret,id=flag cat /run/secrets/flag; false

### analysis: BuildKit Daemon Exploitation for Build Secrets (BSidesSF 2026) (implementation 3)

Apply the documented buildkit daemon exploitation for build secrets (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

```python
# buildctl du / buildctl debug workers  — enumerate available workers
# buildctl build --progress=plain — trace build output
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#buildkit-daemon-exploitation-for-build-secrets-bsidessf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
