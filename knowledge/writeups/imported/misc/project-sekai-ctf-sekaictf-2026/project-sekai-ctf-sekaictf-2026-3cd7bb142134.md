# tools/editor/

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A85CF8E787CC4CA7`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: game/minions-in-16k/challenge/tools/editor/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/tools/editor/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

The server: serves the HTML / JS / CSS on every GET /arena.json, runs cargo run --release -p sim --example dump_arena and returns the result (each wall tagged with its themed Gru's-lab zone) on POST /save, splits the edited JSON into per-zone files under assets/scenes/.json and writes a flat tools/editor/edits.json backup. The client's demo mode loads assets/scenes/ if present, so edits apply on the next cargo run -p client -- --demo.

## Concept

The server: serves the HTML / JS / CSS on every GET /arena.json, runs cargo run --release -p sim --example dump_arena and returns the result (each wall tagged with its themed Gru's-lab zone) on POST /save, splits the edited JSON into per-zone files under assets/scenes/.json and writes a flat tools/editor/edits.json backup. The client's demo mode loads assets/scenes/ if present, so edits apply on the next cargo run -p client -- --demo.

## Objective

Reproduce the documented solution for tools/editor/ and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Usage
- Per-zone split
- Per-zone split (command 2)

## Tools

python, file

## Phases

### analysis: Usage

The server: serves the HTML / JS / CSS on every GET /arena.json, runs cargo run --release -p sim --example dump_arena and returns the result (each wall tagged with its themed Gru's-lab zone) on POST /save, splits the edited JSON into per-zone files under assets/scenes/.json and writes a flat tools/editor/edits.json backup. The client's demo mode loads assets/scenes/ if present, so edits apply on the next cargo run -p client -- --demo.

```bash
python3 tools/editor/serve.py           # default http://127.0.0.1:8080/
```

**Expected:** returns the result (each wall tagged with its themed Gru's-lab zone) on POST /save, splits the edited JSON into per-zone files under assets/scenes/.

### analysis: Per-zone split

The themed zones live under assets/scenes/: manifest.json — floor/ceiling + zone order machine_room.json, sports.json, bathrooms.json, sleeping.json, kitchen.json, secret.json, outer.json — each has walls, jump_pads, spawn_points, and a props slot (for .glb references, not yet wired into the client). Write-back is automatic: the editor's ⇪ apply POSTs the full arena, which the server splits by zone and rewrites the matching files. Bootstrap (first time, or to reset from the baked arena): Round-t

```bash
cargo run --release -p sim --example export_scenes
```

### analysis: Per-zone split (command 2)

The themed zones live under assets/scenes/: manifest.json — floor/ceiling + zone order machine_room.json, sports.json, bathrooms.json, sleeping.json, kitchen.json, secret.json, outer.json — each has walls, jump_pads, spawn_points, and a props slot (for .glb references, not yet wired into the client). Write-back is automatic: the editor's ⇪ apply POSTs the full arena, which the server splits by zone and rewrites the matching files. Bootstrap (first time, or to reset from the baked arena): Round-t

```bash
cargo run --release -p sim --example verify_scenes
```

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `game/minions-in-16k/challenge/tools/editor/README.md`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/tools/editor/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
