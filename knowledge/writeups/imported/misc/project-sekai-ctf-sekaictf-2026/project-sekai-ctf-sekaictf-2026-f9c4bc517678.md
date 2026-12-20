# tools/

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9018C84C409283CC`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: game/minions-in-16k/challenge/tools/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/tools/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

Single zone scripts can be run individually, but build_all.py is the canonical entry point — it also writes the manifest and runs tools/level/check.py (invisible-wall / pad-landing / elevator-shaft checks).

## Concept

Single zone scripts can be run individually, but build_all.py is the canonical entry point — it also writes the manifest and runs tools/level/check.py (invisible-wall / pad-landing / elevator-shaft checks).

## Objective

Reproduce the documented solution for tools/ and recover the flag.

## Prerequisites

- Install: pip install pygltflib trimesh numpy pillow

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Rebuild

## Tools

python, file

## Phases

### analysis: Rebuild

Single zone scripts can be run individually, but build_all.py is the canonical entry point — it also writes the manifest and runs tools/level/check.py (invisible-wall / pad-landing / elevator-shaft checks).

```bash
# One-time setup
pip install pygltflib trimesh numpy pillow

# Build the whole level: glbs + scene JSONs + manifest + consistency check
PYTHONPATH=tools python3 tools/zones/build_all.py

# The sim embeds assets/scenes/*.json at compile time, so afterwards:
cargo build

# Character (separate from the level)
PYTHONPATH=tools python3 tools/minion/minion.py

# Render previews (optional)
python3 tools/preview/contact_sheet.py
PYTHONPATH=tools python3 tools/map_v3/build_lab_v3.py
```

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `game/minions-in-16k/challenge/tools/README.md`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/minions-in-16k/challenge/tools/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
