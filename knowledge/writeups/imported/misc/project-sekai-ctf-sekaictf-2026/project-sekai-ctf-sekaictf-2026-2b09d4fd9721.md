# Release Checklist

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0BAA31292A55B562`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: game/minions-in-16k/challenge/docs/release.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/docs/release.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

Linux/macOS host build: Windows cross-compile from Linux/WSL:

## Concept

Linux/macOS host build: Windows cross-compile from Linux/WSL:

## Objective

Reproduce the documented solution for Release Checklist and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Build
- Build (command 2)
- Validation
- Validation (command 2)

## Tools

file

## Phases

### analysis: Build

Linux/macOS host build: Windows cross-compile from Linux/WSL:

```bash
cargo build --release -p client
```

### analysis: Build (command 2)

Linux/macOS host build: Windows cross-compile from Linux/WSL:

```bash
scripts/build-win.sh
```

### analysis: Validation

Run before publishing: Manual smoke: Verify the first screen is the playable demo, the minion variants load, and no local config.toml is shipped next to the binary.

```bash
cargo fmt --check
cargo check -p client -p server -p spectator
cargo test -p protocol -p sim
cargo run -p sim --example verify_scenes
```

### analysis: Validation (command 2)

Run before publishing: Manual smoke: Verify the first screen is the playable demo, the minion variants load, and no local config.toml is shipped next to the binary.

```bash
cargo run -p client -- --demo
```

### analysis: Spectator

Offline replay viewer: Replay determinism:

```bash
cargo run -p spectator -- serve replays/.mrpl --bind 127.0.0.1:8080
```

### analysis: Spectator (command 2)

Offline replay viewer: Replay determinism:

```bash
cargo run -p spectator -- verify replays/.mrpl --arena gru-lab
```

### analysis: Operator Telemetry

Run the server through the lightweight dashboard during test matches:

```bash
RUST_LOG=info cargo run -p server 2>&1 | scripts/telemetry-dashboard.py
```

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `game/minions-in-16k/challenge/docs/release.md`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/docs/release.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
