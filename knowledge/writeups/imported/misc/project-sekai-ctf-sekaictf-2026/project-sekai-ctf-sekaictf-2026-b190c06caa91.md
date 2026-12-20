# Matchmaking Backend And Live Replay Plan

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B86702193F39552`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: game/minions-in-16k/challenge/docs/matchmaking-backend-and-live-replay-plan.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/docs/matchmaking-backend-and-live-replay-plan.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

Queue eligible rCTF players into recurring match ticks. Start isolated game instances with fixed player groups. Collect rank reports from each instance after the tick ends. Update internal Elo-style ratings from match results. Convert ratings into public leaderboard scores and publish them through rCTF dynamic scoring. Preserve match replays and make them viewable in a browser. Add a live replay mechanism so spectators/admins can open a browser and watch an active match as a 3D scene.

## Concept

Queue eligible rCTF players into recurring match ticks. Start isolated game instances with fixed player groups. Collect rank reports from each instance after the tick ends. Update internal Elo-style ratings from match results. Convert ratings into public leaderboard scores and publish them through rCTF dynamic scoring. Preserve match replays and make them viewable in a browser. Add a live replay mechanism so spectators/admins can open a browser and watch an active match as a 3D scene.

## Objective

Queue eligible rCTF players into recurring match ticks. Start isolated game instances with fixed player groups. Collect rank reports from each instance after the tick ends. Update internal Elo-style ratings from match results. Convert ratings into public leaderboard scores and publish them through rCTF dynamic scoring. Preserve match replays and make them viewable in a browser. Add a live replay mechanism so spectators/admins can open a browser and watch an active match as a 3D scene.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Matchmaking
- Elo Updates
- Leaderboard Score
- Replay Stream Format

## Tools

file

## Phases

### analysis: Matchmaking

Config: Algorithm: 1. Pull all eligible queued players. 2. Shuffle the unassigned set. 3. Pick a random seed player. 4. Fill the group by weighted sampling near the seed rating. 5. Remove chosen players without replacement. 6. Leave leftovers queued for the next tick. Rating buckets: nearby: abs(player.rating - seed.rating) seed.rating + nearby_band Weight: This gives mostly fair matches while keeping enough randomness that players cannot perfectly predict match composition.

Documented artifact:
matchmaking:
  players_per_instance: 4
  tick_length_seconds: 300
  min_players_to_start: 4
  max_queue_wait_seconds: 600

  rating:
    initial: 1500
    k: 32

  leaderboard:
    min_score: 1
    max_score: 500

  sampling:
    nearby_band: 200
    temperature: 400
    weights:
      nearby: 0.70
      lower: 0.15
      higher: 0.15

**Expected:** weight(seed, player) = exp(-abs(seed.rating - player.rating) / temperature)

### analysis: Elo Updates

Each match result is treated as pairwise comparisons. Result validation should reject or quarantine reports with unknown match ids, wrong instance signatures, unknown players, missing assigned players, duplicates, impossible rank values, duration outside tolerance, or severe anti-cheat kick/ban states that change eligibility.

**Expected:** delta = average(actual(player, opponent) - expected(player, opponent))
rating += k * delta

expected(a, b) = 1 / (1 + 10 ^ ((rating_b - rating_a) / 400))

rank(a)  actual = 1.0
rank(a) > rank(b) => actual = 0.0
same rank        => actual = 0.5

### analysis: Leaderboard Score

Public score should be normalized from current rating into the rCTF score range. If min_rating == max_rating, assign everyone the midpoint of the score range at launch.

**Expected:** normalized = (rating - min_rating) / (max_rating - min_rating)
score = round(min_score + normalized * (max_score - min_score))

### analysis: Replay Stream Format

Use a versioned envelope around compact binary or JSON payloads. Frame kinds: hello: stream metadata, map id, assets, tick rate, protocol version snapshot: authoritative world snapshot delta: changes since previous snapshot event: shots, hits, kills, respawns, anti-cheat probes, objective events leaderboard: current match leaderboard chat: optional system/player messages if supported end: final ranks and replay checksum For the first live version, full snapshots at a fixed rate are simpler and r

**Expected:** ReplayEnvelope {
  version
  session_id
  match_id
  sequence
  server_time_ms
  kind
  payload
}

### analysis: Live Replay Browser Viewer

Routes: Viewer features: 3D scene rendering in browser. live/pause toggle scrubber for buffered live history player follow camera free camera top-down tactical camera current leaderboard overlay kill feed or event log anti-cheat event markers for admins replay speed controls for recorded replays Live playback should keep a client-side buffer, probably 1-3 seconds for admin viewing and 10-30 seconds for public viewing. A delay matters because public live spectating can leak positions and undermin

**Expected:** GET /replays/:session_id
GET /live/:session_id
GET /api/replays/:session_id
GET /api/live
WS  /ws/live/:session_id

### analysis: Replay Storage

Use an append-only file per match: The .mrpl format can be a magic header, format version, metadata block, compressed sequence of replay envelopes, and final checksum. Use zstd for archived files, with no compression or light per-message compression for live transport.

**Expected:** replays/
  2026-06-06/
    match_.mrpl

### analysis: Backend APIs

Queue: Matches: Replays: Admin:

**Expected:** POST /api/queue/join
POST /api/queue/leave
GET  /api/queue/status
...
GET /api/matches/current
GET /api/matches/:id
POST /api/instances/:id/report
...
GET /api/replays
GET /api/replays/:session_id
GET /api/replays/:session_id/download
GET /api/live
WS  /ws/live/:session_id
...
GET  /admin/ticks
GET  /admin/matches
GET  /admin/instances
POST /admin/tick/run
POST /admin/matches/:id/quarantine
POST /admin/scores/publish

## Failed Approaches / Negative Results

- If the game never starts, return players to queue.
- If the game starts but report is invalid, quarantine match and do not update ratings.
- If score publishing fails, keep rating update committed and retry publication.
- If replay recording fails but result is valid, keep the result and mark replay unavailable.
- If anti-cheat kicks a player, include them in the rank report with a disqualified status.

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `game/minions-in-16k/challenge/docs/matchmaking-backend-and-live-replay-plan.md`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/docs/matchmaking-backend-and-live-replay-plan.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
