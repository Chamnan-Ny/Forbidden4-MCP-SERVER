# Map V2 Plan: Vertical Lab Silo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C21B79D80CB8ED4F`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: game/minions-in-16k/challenge/docs/map-v2-plan.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/docs/map-v2-plan.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

More verticality: three playable heights, not just raised platforms. Central landmark: one large cylinder in the middle that players can orient around from any room. Multiple rooms on different floors: each floor has 2-4 themed rooms connected to the central cylinder ring. Cute lab aesthetic: chunky proportions, rounded-looking silhouettes, bright yellow/teal/magenta accents, soft hazard stripes, oversized toy props. CTF readability: no photoreal clutter; props must be recognizable as gameplay devices from a distance. Authoritative collision: keep sim collision deterministic with AABBs. Cylinders can be visual meshes with segmented AABB collision approximations. Props do things: props become

## Concept

More verticality: three playable heights, not just raised platforms. Central landmark: one large cylinder in the middle that players can orient around from any room. Multiple rooms on different floors: each floor has 2-4 themed rooms connected to the central cylinder ring. Cute lab aesthetic: chunky proportions, rounded-looking silhouettes, bright yellow/teal/magenta accents, soft hazard stripes, oversized toy props. CTF readability: no photoreal clutter; props must be recognizable as gameplay devices from a distance. Authoritative collision: keep sim collision deterministic with AABBs. Cylinders can be visual meshes with segmented AABB collision approximations. Props do things: props become

## Objective

Reproduce the documented solution for Map V2 Plan: Vertical Lab Silo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- F0: Main Floor
- F1: Control Catwalk
- F2: Upper Gantry
- Prop Interaction Model

## Phases

### analysis: F0: Main Floor

F0 role: Easiest navigation and spawn floor. Strong ring route around the cylinder. Four cute themed rooms, each with a useful interactive prop. Multiple line-of-sight breaks around the cylinder so the map does not become one big rail arena.

**Expected:** z-
       [ SPORTS TEST BAY ]     [ FREEZER / KITCHEN ]
       spring pads + ball      slippery floor + cabinets
              |                         |
     +--------+-----------+-------------+--------+
     |                    |                      |
     |      outer loop    |      outer loop      |
     |                    |                      |
     |        +-----------+-----------+          |
     |        |   CENTRAL CYLINDER    |          |
     |        | reactor / elevator    |          |
     |        +-----------+-----------+          |
     |                    |                      |
     |      outer loop    |      outer loop      |
     |                    |                      |
     +--------+-----------+-------------+--------+
              |                         |
       [ DORM / BUNK ROOM ]      [ BATHROOMS ]
       spring beds + drawers     hand dryers + stalls
z+

### analysis: F1: Control Catwalk

F1 role: Medium-risk power position. Lets players cross over F0 without hard camping every room. Has exposed catwalks, short rail sightlines, and prop controls that influence F0.

**Expected:** z-
        [ ROCKET CONTROL ]----catwalk----[ JELLY LAB ]
             buttons                       goop vents
                 \                         /
                  \                       /
                 +-------------------------+
                 |  ring catwalk around    |
                 |  central cylinder       |
                 +-------------------------+
                  /                       \
                 /                         \
        [ STORAGE CLAW ]----catwalk----[ LAUNDRY / FAN ]
             crane arm                    wind tunnels
z+

### analysis: F2: Upper Gantry

F2 role: Short visits, not a permanent safe sniper nest. Strong information but weak escape if another player commits upward. Access through elevator, launch tubes, bunk springs, and one maintenance ladder/step-stack.

**Expected:** z-
              +-------------------+
              | observation deck  |
              | low cover + vents |
     +--------+---------+---------+--------+
     |                  |                  |
     |    narrow gantry around silo        |
     |      gaps, jump exits, glass        |
     |                  |                  |
     +--------+---------+---------+--------+
              | trophy / blueprint nook |
              +-------------------------+
z+

### analysis: Prop Interaction Model

The props should be deterministic server-side systems. Visual props live in GLBs; gameplay props live in sim metadata. Proposed data model: Proposed events: This keeps replay/spectator/client synchronized without trusting client-side prop logic.

```rust
pub struct PropSpawn {
    pub id: u16,
    pub kind: PropKind,
    pub trigger: Aabb,
    pub body: Aabb,
    pub cooldown_ticks: Tick,
}

pub enum PropKind {
    Elevator,
    SpringBed,
    HandDryer,
    FreezeRayLeak,
    Conveyor,
    ClawCrane,
    RocketButton,
    GoopVent,
    CabinetDoor,
    BallCannon,
}
```

### analysis: Prop Interaction Model (command 2)

The props should be deterministic server-side systems. Visual props live in GLBs; gameplay props live in sim metadata. Proposed data model: Proposed events: This keeps replay/spectator/client synchronized without trusting client-side prop logic.

```rust
GameEvent::PropActivated { id, kind, actor }
GameEvent::PropState { id, active }
GameEvent::PropImpulse { id, target }
GameEvent::PropDamage { id, target, amount }
```

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `game/minions-in-16k/challenge/docs/map-v2-plan.md`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/docs/map-v2-plan.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
