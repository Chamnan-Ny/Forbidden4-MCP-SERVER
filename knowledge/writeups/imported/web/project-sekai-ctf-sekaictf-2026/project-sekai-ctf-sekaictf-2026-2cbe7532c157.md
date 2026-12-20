# minions-in-16k

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6190AE094C4987DE`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: game/minions-in-16k/challenge/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

The python zone scripts under tools/zones/ author the level: visuals, collision, jump pads, spawns, powerups, and the elevator all come from the same ZoneBuild calls, so they cannot drift apart. tools/level/check.py runs automatically and fails the build on: colliders with no visible geometry, jump-pad arcs that clip anything (every pad's flight is simulated from 9 trigger-entry points plus steering variants, in the sim's exact integration order), floating powerups, or anything intruding into the elevator shaft. cargo run -p sim --example verify_scenes further walks a scripted player up both staircases and the tube rungs and checks every spawn point can move. Never edit assets/scenes/*.json

## Concept

The python zone scripts under tools/zones/ author the level: visuals, collision, jump pads, spawns, powerups, and the elevator all come from the same ZoneBuild calls, so they cannot drift apart. tools/level/check.py runs automatically and fails the build on: colliders with no visible geometry, jump-pad arcs that clip anything (every pad's flight is simulated from 9 trigger-entry points plus steering variants, in the sim's exact integration order), floating powerups, or anything intruding into the elevator shaft. cargo run -p sim --example verify_scenes further walks a scripted player up both staircases and the tube rungs and checks every spawn point can move. Never edit assets/scenes/*.json

## Objective

Reproduce the documented solution for minions-in-16k and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Level pipeline — single source of truth
- Quick start
- Instance mode (matchmade lobbies)
- Matchmaking backend

## Tools

python, file

## Phases

### exploitation: Level pipeline — single source of truth

The python zone scripts under tools/zones/ author the level: visuals, collision, jump pads, spawns, powerups, and the elevator all come from the same ZoneBuild calls, so they cannot drift apart. tools/level/check.py runs automatically and fails the build on: colliders with no visible geometry, jump-pad arcs that clip anything (every pad's flight is simulated from 9 trigger-entry points plus steering variants, in the sim's exact integration order), floating powerups, or anything intruding into th

```bash
# rebuild everything: glbs + assets/scenes/*.json + manifest + checks
PYTHONPATH=tools python3 tools/zones/build_all.py
cargo build   # the sim embeds the scene JSONs at compile time
```

### analysis: Quick start

Windows client: ./scripts/build-win.sh → dist/minions-in-16k-win/client.exe (cross-compiled, assets embedded, ships as just the exe). Server feature flags live-reload from feature_flags.toml:

```bash
cargo run -p client            # offline --demo vs AI bots (default)
cargo run -p server            # open dev server on 0.0.0.0:4433 (QUIC/UDP)
cargo run -p client -- --remote 127.0.0.1:4433
cargo run -p headless-client -- --remote 127.0.0.1:4433 --count 3

# Netcode latency testing: shape UDP through a local proxy (one-way
# delay, +/-jitter, loss), then point clients at the proxy port.
cargo run -p latency-proxy -- --upstream 127.0.0.1:4433 \
    --listen 0.0.0.0:4435 --delay-ms 80 --jitter-ms 15 --loss 0.02
cargo run -p client -- --remote :4435
```

**Expected:** [features]
powerups = true
kitchen_lava = true

### analysis: Instance mode (matchmade lobbies)

The same server binary becomes a single-match instance when player tokens are present in the environment (never argv — argv is world-readable): Behavior: joins require a valid --key (protocol v5); a duplicate key is a last-wins session takeover (slot, score, and sim state persist; the old connection is closed; rate-limited to one per 2 s and counted in the report). Disconnects keep the slot — crashes and no-shows just lose time. At grace + match the server kicks everyone, POSTs a ranked match re

```bash
PLAYER_TOKENS="team_uuid:key,team_uuid:key,..."   # or PLAYER_TOKENS_FILE
MATCH_ID=match-123
REPORT_URL=https://backend/api/report
REPORT_TOKEN=
server --arena gru-lab-v3 --grace-secs 30 --match-secs 300
```

**Expected:** shows just lose time.

### analysis: Matchmaking backend

rCTF-facing queue (POST /api/queue/join {team_uuid} → poll GET /api/queue/status?team_uuid=), matchmaker (lobbies form when 2+ teams wait >30 s or the queue hits 20; rating-biased sampling, ≤8 per lobby), per-match instance spawning with minted keys, one-shot report ingestion → pairwise Elo (K=32) → anchored public scores (1000..2000 → 1..500) → GET /api/leaderboard. rCTF publication is dry-run logged (target: rctf_dryrun) until the API is live. The local-process instancer spawns real servers; t

```bash
cargo run -p backend    # :8080 — see --help for knobs
```

### analysis: Browser client (wasm + WebTransport)

Browsers can't open raw QUIC, so each instance also runs a WebTransport bridge (--wt-bind, default :4434) that proxies sessions onto its own QUIC endpoint over loopback — one code path for anti-cheat/telemetry. The backend mints a 13-day ECDSA cert per instance (env WT_CERT_DER_B64/WT_KEY_DER_B64) and pins its hash in the player URL: /wasm?host=H&port=P&key=K&certhash=SHA256. Native WT path is smoke-tested (cargo run -p server --example wt_smoke against a running server). The in-browser handshak

```bash
./scripts/build-wasm.sh          # wasm32 build + wasm-bindgen → dist/wasm-pkg/
cargo run -p backend             # serves /wasm (page) + /wasm/pkg/* (bundle)
```

### analysis: Replays, leaderboards, telemetry

Replays are the record of truth: inputs + seed + flag flips reproduce the match bit-exactly (verified cross-architecture, aarch64 ↔ x86_64). The server logs a perf line every 10 s (tick p50/p99/max µs vs the 15.6 ms budget, sim time, snapshot KiB/s, budget overruns, player count), a per-connection conn perf line (RTT, cwnd, lost packets), and a lifetime perf summary on shutdown (SIGINT/SIGTERM are handled gracefully). Reference point: 8-player match on a 4-core arm box runs at ~0.2 % tick budget

```bash
spectator verify  --arena gru-lab-v3   # re-simulate, diff snapshots
spectator leaderboard                  # K/D, damage, accuracy, powerups
spectator serve  --arena gru-lab-v3    # browser replay viewer
```

### analysis: Testing

The full pre-ship loop used in development: workspace tests → build_all → verify_scenes → record a bot match against a real server → spectator verify (0 divergences expected) → build-win.sh.

```bash
cargo test --workspace                            # sim mechanics incl. crouch-jump, elevator
PYTHONPATH=tools python3 tools/zones/build_all.py # level consistency gate
cargo run -p sim --example verify_scenes          # traversal + spawn regressions
```

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `game/minions-in-16k/challenge/README.md`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
