# OBJECTIVE 10 - Game Cartridge Vol 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B095FC1FF251A409`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2023
> Original path: OBJECTIVE 10 - Game Cartridge Vol 2 .md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2010%20-%20Game%20Cartridge%20Vol%202%20.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** SANS Holiday Hack Challenge 2023
**Difficulty:** 

## Description

_Completed by 2.72% of challenge participants_

## Concept

_Completed by 2.72% of challenge participants_

## Objective

_Completed by 2.72% of challenge participants_

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)
- PROCEDURE : (command 3)

## Tools

file

## Phases

### analysis: PROCEDURE :

If we look at the script.js file in the browser’s console we can see a global variable being declared at the start: Const ROM_FILENAME = “rom/game”; Further down on line 142 we find the following: The script also outputs the result to console (probably a left-over artefact from when the author was troubleshooting the script) – but it’s useful for us to verify the above. We can now download the rom files for the game from the following URLS: https://gamegosling.com/vol2-akHB27gg6pN0/rom/game0.gb

```javascript
let ranNum = Math.round(Math.random()).toString()
  let filename = ROM_FILENAME + ranNum + ".gb";
  console.log(filename);
```

**Expected:** outputs the result to console (probably a left-over artefact from when the author was troubleshooting the script) – but it’s useful for us to verify the above.

### analysis: PROCEDURE : (command 2)

If we look at the script.js file in the browser’s console we can see a global variable being declared at the start: Const ROM_FILENAME = “rom/game”; Further down on line 142 we find the following: The script also outputs the result to console (probably a left-over artefact from when the author was troubleshooting the script) – but it’s useful for us to verify the above. We can now download the rom files for the game from the following URLS: https://gamegosling.com/vol2-akHB27gg6pN0/rom/game0.gb

```bash
xxd game0.gb > game0.hex
xxd game1.gb > game1.hex
diff game0.hex game1.hex
```

**Expected:** outputs the result to console (probably a left-over artefact from when the author was troubleshooting the script) – but it’s useful for us to verify the above.

### analysis: PROCEDURE : (command 3)

If we look at the script.js file in the browser’s console we can see a global variable being declared at the start: Const ROM_FILENAME = “rom/game”; Further down on line 142 we find the following: The script also outputs the result to console (probably a left-over artefact from when the author was troubleshooting the script) – but it’s useful for us to verify the above. We can now download the rom files for the game from the following URLS: https://gamegosling.com/vol2-akHB27gg6pN0/rom/game0.gb

```bash
Hex0:  00016a80: 2080 0c80 0b00 000f f807 0000 0000 0f10   ...............
```

**Expected:** outputs the result to console (probably a left-over artefact from when the author was troubleshooting the script) – but it’s useful for us to verify the above.

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2023`
- Path: `OBJECTIVE 10 - Game Cartridge Vol 2 .md`
- Commit: `ca1bcfe001b310f6186a0b959ae05824e829dd6e`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2010%20-%20Game%20Cartridge%20Vol%202%20.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
