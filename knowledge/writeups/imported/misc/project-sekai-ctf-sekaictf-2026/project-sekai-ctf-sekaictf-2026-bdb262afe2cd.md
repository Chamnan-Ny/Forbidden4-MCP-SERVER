# rCTF patch — Minions instancer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-48C7753BF7421187`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: game/minions-in-16k/challenge/rctf-patch/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/rctf-patch/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

minions-instancer.ts — the instancer provider. It forwards queue intake to this repo's backend (/api/queue/{join,status,leave}), signs every call with the per-challenge queueSecret (Authorization: Bearer …), binds team_uuid = user.id, forwards the optional startDate/endDate event window, and tolerates a team holding multiple concurrent instances (per-team concurrency ramp). index.ts.patch — registers the provider as instancer/minions-instancer.

## Concept

minions-instancer.ts — the instancer provider. It forwards queue intake to this repo's backend (/api/queue/{join,status,leave}), signs every call with the per-challenge queueSecret (Authorization: Bearer …), binds team_uuid = user.id, forwards the optional startDate/endDate event window, and tolerates a team holding multiple concurrent instances (per-team concurrency ramp). index.ts.patch — registers the provider as instancer/minions-instancer.

## Objective

Reproduce the documented solution for rCTF patch — Minions instancer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Backend side (this repo)

## Tools

git

## Phases

### analysis: Backend side (this repo)

See the backend --help for the full flag set (calibration/decay are built in; event-hours/--max-concurrent-per-team drive the per-team concurrency ramp; unset --event-hours keeps the cap pinned at 1).

```bash
RCTF_SECRET= QUEUE_SECRET= cargo run -p backend -- \
  --rctf-url http://:3000 --instancer local \
  --event-hours 48 --max-concurrent-per-team 4 \
  --replay-bucket /srv/minions/replays
```

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `game/minions-in-16k/challenge/rctf-patch/README.md`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/rctf-patch/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
