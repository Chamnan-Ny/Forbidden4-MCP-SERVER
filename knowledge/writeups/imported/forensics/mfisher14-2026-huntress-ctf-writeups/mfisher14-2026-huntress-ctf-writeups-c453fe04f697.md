# Universal Appeal — Day 20, Metadata Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E27B514EB0E2269`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-20/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-20/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (the same in all three modes): A macOS deployment includes thin and universal binaries mixed with archives. Enumerate every CPU type and identify what truly supports the advertised fleet. A *thin* Mach-O holds code for one architecture. A *universal* (fat) Mach-O starts with a table of several architecture slices, and each slice is a complete thin Mach-O. An *archive* here would be an ar static library of Mach-O objects. "What truly supports the advertised fleet" hints that a fat table might list a CPU type that its slice does not really carry. No delivery of the day held a fat file or an archive, so none of that was ever tested (docs/retro/day-20/retro.md: "none delivered"). Base delivery: metadata-day-20-evidence.zip, SHA-256 ebabe0728645387e69ea7547e33f9fea1d2c867358429112398487e598167360, 203 bytes. It is not encrypted and holds one member, macos-001.bin (56 bytes). Base quest

## Concept

Prompt (the same in all three modes): A macOS deployment includes thin and universal binaries mixed with archives. Enumerate every CPU type and identify what truly supports the advertised fleet. A *thin* Mach-O holds code for one architecture. A *universal* (fat) Mach-O starts with a table of several architecture slices, and each slice is a complete thin Mach-O. An *archive* here would be an ar static library of Mach-O objects. "What truly supports the advertised fleet" hints that a fat table might list a CPU type that its slice does not really carry. No delivery of the day held a fat file or an archive, so none of that was ever tested (docs/retro/day-20/retro.md: "none delivered"). Base delivery: metadata-day-20-evidence.zip, SHA-256 ebabe0728645387e69ea7547e33f9fea1d2c867358429112398487e598167360, 203 bytes. It is not encrypted and holds one member, macos-001.bin (56 bytes). Base quest

## Objective

Reproduce the documented solution for Universal Appeal — Day 20, Metadata Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3.2 The synthesis question (timed modes only)
- 8. Reproduce offline
- 8. Reproduce offline (command 2)
- 8. Reproduce offline (command 3)

## Tools

python, strings, file, git

## Phases

### analysis: 3.2 The synthesis question (timed modes only)

Hash the four named files with SHA-256 and sort the filenames by digest. Run this in a folder where the Time Trial's evidence.zip was unzipped (for a Mastery set, its evidence-0N.zip): That is our Time Trial's answer, and it is variant-specific. evidence-note.txt (it holds a case id) and document-001.pdf change bytes between variants, so the order changes too. The five Mastery sets gave four different orders.

```bash
python3 -c "import hashlib,json; fs=['evidence-note.txt','document-001.pdf','shortcut-001.lnk','macos-001.bin']; \
    print(json.dumps(sorted(fs, key=lambda f: hashlib.sha256(open(f,'rb').read()).hexdigest()), separators=(',',':')))"
["shortcut-001.lnk","macos-001.bin","document-001.pdf","evidence-note.txt"]
```

### analysis: 8. Reproduce offline

These commands make no Game Master request. They copy the saved attempt to a temporary folder and point the tools there with HUNTRESS_CHALLENGES, so nothing in the repository is rewritten. The copy carries no ledger, so the replay uses the tracked seed (conventions.json) alone. Run them from the repository root: Expected (the seconds vary): To see what Layer 1 saw at 09:00:02, replay the base with the solver of the tag armed for the day: It prints ['d20-macho-001-macho-cpu-type-set'] and NO SYNO

```bash
cd ~/huntress-ctf
W=$(mktemp -d); mkdir -p "$W/day-20"
cp -R challenges/day-20/metadata-forensics-day-20-universal-appeal "$W/day-20/"
A="$W/day-20/metadata-forensics-day-20-universal-appeal"
for m in "" /time_trial /mastery; do
  HUNTRESS_CHALLENGES="$W" .venv/bin/python tools/preflight.py --replay "$A$m" |
    .venv/bin/python -c 'import json,sys; r=json.load(sys.stdin); print(r["questions"], r["answered"], r["unsure"], r["equals_key"], r["seconds"])'
done
```

**Expected:** 1 1 [] True 0.002
25 25 [] True 0.065
125 125 [] True 0.146

### analysis: 8. Reproduce offline (command 2)

These commands make no Game Master request. They copy the saved attempt to a temporary folder and point the tools there with HUNTRESS_CHALLENGES, so nothing in the repository is rewritten. The copy carries no ledger, so the replay uses the tracked seed (conventions.json) alone. Run them from the repository root: Expected (the seconds vary): To see what Layer 1 saw at 09:00:02, replay the base with the solver of the tag armed for the day: It prints ['d20-macho-001-macho-cpu-type-set'] and NO SYNO

```bash
S=$(mktemp -d); git archive  solvers | tar -x -C "$S"
HUNTRESS_CHALLENGES="$W" .venv/bin/python tools/preflight.py --replay "$A" \
    --solver "$S/solvers/metadata-forensics/properties_strict.py" |
  .venv/bin/python -c 'import json,sys; r=json.load(sys.stdin); print(r["missing"]); print(r["solver_stderr"].splitlines()[-1])'
```

**Expected:** 1 1 [] True 0.002
25 25 [] True 0.065
125 125 [] True 0.146

### analysis: 8. Reproduce offline (command 3)

These commands make no Game Master request. They copy the saved attempt to a temporary folder and point the tools there with HUNTRESS_CHALLENGES, so nothing in the repository is rewritten. The copy carries no ledger, so the replay uses the tracked seed (conventions.json) alone. Run them from the repository root: Expected (the seconds vary): To see what Layer 1 saw at 09:00:02, replay the base with the solver of the tag armed for the day: It prints ['d20-macho-001-macho-cpu-type-set'] and NO SYNO

```bash
mkdir "$W/x" && unzip -q "$A/time_trial/artifact/evidence.zip" -d "$W/x"
(cd "$W/x" && python3 -c "import hashlib,json; fs=['evidence-note.txt','document-001.pdf','shortcut-001.lnk','macos-001.bin']; print(json.dumps(sorted(fs, key=lambda f: hashlib.sha256(open(f,'rb').read()).hexdigest()), separators=(',',':')))")
```

**Expected:** 1 1 [] True 0.002
25 25 [] True 0.065
125 125 [] True 0.146

## Lessons Learned

- Where the 80 seconds went (_open/metadata-forensics.log, _open/timing.jsonl, _logs/ALERTS.log, docs/retro/day-20/retro.md).
- Local clock, except the CORRECT marks, which are the Game Master's.
- docs/retro/day-20/retro.md splits the 77 s from MISSING to CORRECT as 26 s of diagnosis, 40 s writing the patch, 9.6 s to the resume and 1.45 s of probing.
- The leader (Team B) had all three modes by 09:00:17.
- On Day 19 a new property that *had* a nearby reader (elf.e_machine_u16_hex, tried as elf.e_machine) was closed by Layer 1 alone with one probe: base +3.3 s, Mastery +12.8 s (docs/retro/day-19/review.md).
- The Day 20 look-ahead (docs/retro/day-20/predictions-metadata-forensics.md) ranked a "Mach-O architecture field" first, at 30 to 40 %.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-20/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-20/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
