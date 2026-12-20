# Approved-ish — author notes (not for players)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-14A492BC951CA389`
> Repository: WolvSec/WolvCTF-2026-Challenges-Public
> Original path: Web/Approved-ish/README.md
> Source: https://github.com/WolvSec/WolvCTF-2026-Challenges-Public/blob/e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54/Web/Approved-ish/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** WolvCTF 2026 Challenges Public
**Difficulty:** 

## Description

1. Create an alias to sample-v1, put it in a manifest, and approve the manifest. 2. The approval digest records alias IDs but not their targets. Direct PATCH and an exact-case backup restore refuse to change a locked alias. 3. Restore a backup with the alias ID in uppercase and target restricted-v1. The lock check uses the supplied ID's exact case, while the lookup and update use COLLATE NOCASE. 4. The old approval still matches the manifest. Snapshot export resolves the alias again under service authority and returns the restricted shard. The UI supports the entire solve. It also hints that restore accepts legacy case variants. solve/solve.py is the reference solver and healthcheck/healthch

## Concept

1. Create an alias to sample-v1, put it in a manifest, and approve the manifest. 2. The approval digest records alias IDs but not their targets. Direct PATCH and an exact-case backup restore refuse to change a locked alias. 3. Restore a backup with the alias ID in uppercase and target restricted-v1. The lock check uses the supplied ID's exact case, while the lookup and update use COLLATE NOCASE. 4. The old approval still matches the manifest. Snapshot export resolves the alias again under service authority and returns the restricted shard. The UI supports the entire solve. It also hints that restore accepts legacy case variants. solve/solve.py is the reference solver and healthcheck/healthch

## Objective

Reproduce the documented solution for Approved-ish — author notes (not for players) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Build and host
- Build and host (command 2)
- Verification

## Tools

python, file, git, docker

## Phases

### analysis: Build and host

build.sh produces the required dis.tar.gz and copies the current solver and flag into the healthcheck build context. The generated files are ignored by Git. Run it after any UI, solver, or flag change and before KCTF build/start. KCTF exposes HTTPS on internal port 8000 and runs a sidecar that periodically tests the full solve. The solver deletes its workspace on success and attempts deletion after a failed check; a failed delete makes a successful check unhealthy, while a failed check preserves

```bash
./build.sh
kctf chal start
kctf chal status
```

**Fallback:** If deletion itself fails, that workspace can persist until expiry or pod reset.

### analysis: Build and host (command 2)

build.sh produces the required dis.tar.gz and copies the current solver and flag into the healthcheck build context. The generated files are ignored by Git. Run it after any UI, solver, or flag change and before KCTF build/start. KCTF exposes HTTPS on internal port 8000 and runs a sidecar that periodically tests the full solve. The solver deletes its workspace on success and attempts deletion after a failed check; a failed delete makes a successful check unhealthy, while a failed check preserves

```bash
./build.sh
docker compose up --build -d
python3 healthcheck/healthcheck.py http://127.0.0.1:8000
```

**Fallback:** If deletion itself fails, that workspace can persist until expiry or pod reset.

### analysis: Verification

From this directory, after installing challenge/requirements.txt: The request tests cover workspace isolation, denied direct reads, atomic restores, the intended chain, invalid inputs, peer quota, and empty-only eviction at capacity. Local Docker and KCTF kind deployments passed their full-solve healthchecks. Before event deployment, build both KCTF images and confirm kctf chal status is healthy on the event's actual cluster.

```bash
python3 -m unittest discover -s tests -v
./build.sh
python3 solve/solve.py http://127.0.0.1:8000
python3 healthcheck/healthcheck.py http://127.0.0.1:8000
```

## Source

- Repository: `WolvSec/WolvCTF-2026-Challenges-Public`
- Path: `Web/Approved-ish/README.md`
- Commit: `e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54`
- URL: https://github.com/WolvSec/WolvCTF-2026-Challenges-Public/blob/e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54/Web/Approved-ish/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
