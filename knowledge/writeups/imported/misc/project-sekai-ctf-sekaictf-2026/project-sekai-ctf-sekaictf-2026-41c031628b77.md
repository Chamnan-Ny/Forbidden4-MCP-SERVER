# Feature Flag Runbook

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7EF5B1BEE3CF7CF3`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: game/minions-in-16k/challenge/docs/feature-flag-runbook.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/docs/feature-flag-runbook.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

Use deploy/prod.toml as the production baseline. Edit the active file atomically where possible:

## Concept

Use deploy/prod.toml as the production baseline. Edit the active file atomically where possible:

## Objective

Reproduce the documented solution for Feature Flag Runbook and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- File
- powerups
- kitchen_lava
- During A Match

## Tools

file, volatility

## Phases

### analysis: File

Use deploy/prod.toml as the production baseline. Edit the active file atomically where possible:

```bash
tmp="$(mktemp)"
cp /etc/minions-in-16k/feature_flags.toml "$tmp"
sed -i 's/kitchen_lava = true/kitchen_lava = false/' "$tmp"
sudo install -m 0644 "$tmp" /etc/minions-in-16k/feature_flags.toml
rm "$tmp"
```

**Expected:** [features]
powerups = true
kitchen_lava = true

### analysis: `powerups`

Default: true When enabled, the arena spawns quad damage, haste, and banana pickups. Turning this off prevents future pickups from being applied. Players keep effects already granted until their existing effect timers expire. Use during the event: Disable if a powerup interaction creates a pacing problem or exploit path that should not dominate the rest of the match. Enable for escalation rounds where route optimization and item timing should matter. Validation:

```bash
cargo test -p sim feature_flags_disable_powerups_and_lava
```

### analysis: `kitchen_lava`

Default: true When enabled, the kitchen lava scenario starts 30 seconds into each 120-second cycle, remains active for 30 seconds, and deals periodic damage to players inside the kitchen. Use during the event: Disable if the scenario creates a spawn-trap or makes the kitchen unusable for the current challenge. Enable when the round needs more movement pressure and visible mid-game volatility. Validation:

```bash
cargo test -p sim kitchen_lava_scenario_damages_players_in_kitchen
```

### analysis: During A Match

1. Announce the flip internally with wall-clock time, flag, new value, and reason. 2. Edit the configured feature flag file. 3. Watch server logs for feature flag flip. 4. After the match, run replay verification:

```bash
cargo run -p spectator -- verify replays/.mrpl --arena gru-lab
```

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `game/minions-in-16k/challenge/docs/feature-flag-runbook.md`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/docs/feature-flag-runbook.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
