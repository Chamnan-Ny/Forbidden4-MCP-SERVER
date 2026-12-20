---
id: challenge-objective-10-game-cartridge-vol-2-16d6c2
name: OBJECTIVE 10 - Game Cartridge Vol 2
description: _Completed by 2.72% of challenge participants_
category: misc
triggers: [objective 10 - game cartridge vol 2, encoding, sans holiday hack challenge 2023, objective, game, cartridge, vol]
tools: [file]
artifacts: [.log]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2023-7bd1eb4445a0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 10 - Game Cartridge Vol 2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2023-7bd1eb4445a0.json` (`TECH-B095FC1FF251A409`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 10 - Game Cartridge Vol 2
- encoding
- SANS Holiday Hack Challenge 2023

## Steps

### 1. PROCEDURE :

If we look at the script.js file in the browser’s console we can see a global variable being declared at the start: Const ROM_FILENAME = “rom/game”; Further down on line 142 we find the following: The script also outputs the result to console (probably a left-over artefact from when the author was troubleshooting the script) – but it’s useful for us to verify the above. We can now download the rom files for the game from the following URLS: https://gamegosling.com/vol2-akHB27gg6pN0/rom/game0.gb

```bash
let ranNum = Math.round(Math.random()).toString()
  let filename = ROM_FILENAME + ranNum + ".gb";
  console.log(filename);
```

**Expected:** outputs the result to console (probably a left-over artefact from when the author was troubleshooting the script) – but it’s useful for us to verify the above.

### 2. PROCEDURE : (command 2)

If we look at the script.js file in the browser’s console we can see a global variable being declared at the start: Const ROM_FILENAME = “rom/game”; Further down on line 142 we find the following: The script also outputs the result to console (probably a left-over artefact from when the author was troubleshooting the script) – but it’s useful for us to verify the above. We can now download the rom files for the game from the following URLS: https://gamegosling.com/vol2-akHB27gg6pN0/rom/game0.gb

```bash
xxd game0.gb > game0.hex
xxd game1.gb > game1.hex
diff game0.hex game1.hex
```

**Expected:** outputs the result to console (probably a left-over artefact from when the author was troubleshooting the script) – but it’s useful for us to verify the above.

### 3. PROCEDURE : (command 3)

If we look at the script.js file in the browser’s console we can see a global variable being declared at the start: Const ROM_FILENAME = “rom/game”; Further down on line 142 we find the following: The script also outputs the result to console (probably a left-over artefact from when the author was troubleshooting the script) – but it’s useful for us to verify the above. We can now download the rom files for the game from the following URLS: https://gamegosling.com/vol2-akHB27gg6pN0/rom/game0.gb

```bash
Hex0:  00016a80: 2080 0c80 0b00 000f f807 0000 0000 0f10   ...............
```

**Expected:** outputs the result to console (probably a left-over artefact from when the author was troubleshooting the script) – but it’s useful for us to verify the above.

## Placeholders to review

`ROM_FILENAME`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
