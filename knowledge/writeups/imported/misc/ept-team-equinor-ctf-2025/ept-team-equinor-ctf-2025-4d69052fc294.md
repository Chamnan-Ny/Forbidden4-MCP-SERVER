# Cubeguessr

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D5433BACDABF4557`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/misc/Cubeguessr/Girls Night Out/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/misc/Cubeguessr/Girls%20Night%20Out/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

Write-Up Author: SirAlexiner Final Flag:

## Concept

Minecraft’s bedrock generation pattern at Y=4 (in the affected versions) is deterministic given a seed and chunk coordinates. That means the 16×16 bedrock layout of a chunk can act as a fingerprint: if you can reconstruct that pattern, you can run a pattern search across chunk coordinates to find the chunk location. Two complementary attack strategies were used: Bedrock pattern search: reconstruct the chunk’s Y=4 pattern and brute-force-search it across the world generation space — accurate enough to produce exact chunk coordinate, using additional position data we can match the exact coordinates (5001 points). Offset exploit: use server-sent position updates that occur *immediately after a

## Objective

Reproduce the documented solution for Cubeguessr and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 🧩 Data Extraction and Parsing
- 🧭 Offset Exploit — The Fast Path
- 🔄 Solver Pipeline (`CubeGuessr.py`)
- 🏁 Final Result

## Tools

python, file

## Phases

### exfiltration: 🧩 Data Extraction and Parsing

The server sent raw chunk payloads over a websocket. We deliberately selected Minecraft 1.12 for exploitation, so the chunk payloads were in the 1.12-style format (palette + packed longs). I wrote a custom parser (minecraft_chunk_parser.py) because no readily available tool parsed that exact JSONL/websocket chunk representation sent by the server. Key points: The website’s render distance setting (1–10) mattered: setting it to 1 ensured the server sent exactly one loadChunk packet per round — th

```python
from minecraft_chunk_parser import MinecraftChunkParser

MinecraftChunkParser.generate_pattern_file(
    "chunk_data.jsonl",
    target_block_id=112,
    layer_y=4,
    output_dir="./"
)
```

**Expected:** output format (see example.

### exploitation: 🧭 Offset Exploit — The Fast Path

A smart observation shared by bludsoe (Discord) was that immediately after submitting a guess, the websocket sends a position update containing an offset. Using that offset: When the first round’s chunk is correctly identified (via bedrock search), subsequent rounds can be solved using only these offsets — no additional heavy searches required. In short: Bedrock search for round 1 to get a base chunk. For rounds 2–5, read the first position message after submitResponse and apply it to the previo

Documented artifact:
next_chunk_x = previous_correct_chunk_x + offset_x
next_chunk_z = previous_correct_chunk_z + offset_z

### exploitation: 🔄 Solver Pipeline (`CubeGuessr.py`)

High-level flow implemented in CubeGuessr.py: Server must be started and in a game with the version set to 1.12 and render distance set to 1. 1. Connect via Socket.IO to the challenge server. 2. Listen for events: loadChunk → capture chunk payload to chunk_data.jsonl position → receive in-chunk coordinates (0–16) and offset messages submitResponse → get confirmation/correct coordinates and offsets 3. Parse chunk with MinecraftChunkParser.generate_pattern_file(...) to produce a pattern_chunk_X_Z.

```bash
yes | python3 ./CubeGuessr.py
```

**Expected:** output.

### analysis: 🏁 Final Result

Using the combined approach of a first-round bedrock fingerprint and subsequent offset exploitation, I reliably scored the five rounds and recovered the flag:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/misc/Cubeguessr/Girls Night Out/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/misc/Cubeguessr/Girls%20Night%20Out/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
