# Public Protocol Notes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-112B69BE5D7A22A6`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: game/minions-in-16k/challenge/docs/public-protocol.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/docs/public-protocol.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

QUIC over UDP. One bidirectional stream per client connection. The first client message must be ClientMessage::Join. All messages are length-prefixed with a little-endian u32, followed by a bincode payload. Maximum payload size is 64 KiB.

## Concept

QUIC over UDP. One bidirectional stream per client connection. The first client message must be ClientMessage::Join. All messages are length-prefixed with a little-endian u32, followed by a bincode payload. Maximum payload size is 64 KiB.

## Objective

Reproduce the documented solution for Public Protocol Notes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Client To Server
- Client To Server (command 2)
- Server To Client
- Server To Client (command 2)

## Phases

### analysis: Client To Server

name must be non-empty and at most 24 bytes. key is a per-match access key. It is required when the server runs in instance mode (matchmade lobbies) and ignored otherwise. variant selects the minion variant from the selection screen (0..=3). yaw is wrapped into [-π, π) by the server. Buttons is a u16 bitfield: 1 << 0: forward 1 << 1: back 1 << 2: left 1 << 3: right 1 << 4: jump 1 << 5: fire 1 << 6: crouch Fp is a signed 16.16 fixed-point integer.

```rust
enum ClientMessage {
    Join {
        protocol_version: u16,
        name: String,
        key: Option,
        variant: u8,
    },
    Input(Input),
    Leave,
}
```

### analysis: Client To Server (command 2)

name must be non-empty and at most 24 bytes. key is a per-match access key. It is required when the server runs in instance mode (matchmade lobbies) and ignored otherwise. variant selects the minion variant from the selection screen (0..=3). yaw is wrapped into [-π, π) by the server. Buttons is a u16 bitfield: 1 << 0: forward 1 << 1: back 1 << 2: left 1 << 3: right 1 << 4: jump 1 << 5: fire 1 << 6: crouch Fp is a signed 16.16 fixed-point integer.

```rust
struct Input {
    tick: u64,
    buttons: Buttons,
    yaw: Fp,
    pitch: Fp,
}
```

### analysis: Server To Client

Roster is the live scoreboard, broadcast every second and on roster changes. Names, picked minions, latency, and score are server-authoritative. GameOver is the only trigger for the client's game-over flow; connection loss is not a result. Snapshot is the world-state sync. Over the network it rides UNRELIABLE datagrams (newest wins; clients drop stale ticks). Events carries a tick's events on the RELIABLE stream so kills, damage, and explosions are never lost to a dropped datagram. Most client s

```rust
enum ServerMessage {
    Roster(Vec),
    GameOver { standings: Vec },
    Welcome { your_id: u8, tick_rate_hz: u16 },
    Reject { reason: String },
    PlayerJoined { id: u8, name: String },
    PlayerLeft { id: u8 },
    Snapshot(Snapshot),
    Events { tick: u64, events: Vec },
}
```

### analysis: Server To Client (command 2)

Roster is the live scoreboard, broadcast every second and on roster changes. Names, picked minions, latency, and score are server-authoritative. GameOver is the only trigger for the client's game-over flow; connection loss is not a result. Snapshot is the world-state sync. Over the network it rides UNRELIABLE datagrams (newest wins; clients drop stale ticks). Events carries a tick's events on the RELIABLE stream so kills, damage, and explosions are never lost to a dropped datagram. Most client s

```rust
struct RosterEntry {
    id: u8,
    name: String,
    variant: u8,
    rtt_ms: u16,
    kills: u16,
    deaths: u16,
    connected: bool,
}
```

### analysis: Server To Client (command 3)

Roster is the live scoreboard, broadcast every second and on roster changes. Names, picked minions, latency, and score are server-authoritative. GameOver is the only trigger for the client's game-over flow; connection loss is not a result. Snapshot is the world-state sync. Over the network it rides UNRELIABLE datagrams (newest wins; clients drop stale ticks). Events carries a tick's events on the RELIABLE stream so kills, damage, and explosions are never lost to a dropped datagram. Most client s

```rust
struct Snapshot {
    tick: u64,
    players: Vec,
    projectiles: Vec,
    powerups_up: Vec,
    events: Vec,
}
```

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `game/minions-in-16k/challenge/docs/public-protocol.md`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/docs/public-protocol.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
