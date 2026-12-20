# Day 31 — Binary Reverse Engineering: " Final Boss" (Reversing Gauntlet)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CFD4FA02B81442AA`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-31/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-31/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt (from attempt.json): The gauntlet: everything you've learned, across platforms and languages, in one campaign. Reconstruct it all, end to end, offline. No hints. Good luck. What is delivered. One artifact, evidence.zip (base delivery SHA-256 02204ab2…e4f4f7, ~36 MB), an AES-encrypted zip whose password is infected. Inside are the day samples from the whole event — ELF, PE/.NET, JARs, WebAssembly, NEKO bytecode and more — plus the one new member, d31--sample.elf. (d08--sample.elf is 67 MB — over the extractor's per-member cap, so it is not expanded into the members directory — but no d31_* question refers to it or to any member other than d31--sample.elf.) The questions. 434 ids, exactly 14 per day prefix d01–d31. Each day's 14 are the same 14 that day asked originally, so the *shapes* differ by day: Day 1 asks ELF class / machine / section names / symbols / a two-instruction d

## Concept

The prompt (from attempt.json): The gauntlet: everything you've learned, across platforms and languages, in one campaign. Reconstruct it all, end to end, offline. No hints. Good luck. What is delivered. One artifact, evidence.zip (base delivery SHA-256 02204ab2…e4f4f7, ~36 MB), an AES-encrypted zip whose password is infected. Inside are the day samples from the whole event — ELF, PE/.NET, JARs, WebAssembly, NEKO bytecode and more — plus the one new member, d31--sample.elf. (d08--sample.elf is 67 MB — over the extractor's per-member cap, so it is not expanded into the members directory — but no d31_* question refers to it or to any member other than d31--sample.elf.) The questions. 434 ids, exactly 14 per day prefix d01–d31. Each day's 14 are the same 14 that day asked originally, so the *shapes* differ by day: Day 1 asks ELF class / machine / section names / symbols / a two-instruction d

## Objective

Reproduce the documented solution for Day 31 — Binary Reverse Engineering: " Final Boss" (Reversing Gauntlet) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The one new structure: the `HGAU` record
- 2. The one new structure: the `HGAU` record (command 2)
- 2. The one new structure: the `HGAU` record (command 3)
- 3. The solve path by hand

## Tools

python, strings, file

## Phases

### analysis: 2. The one new structure: the `HGAU` record

d31--sample.elf is a 506,975-byte ELF64, little-endian, ET_DYN (a PIE shared object), machine 0x3e (x86-64). The d31_* config questions spell out, in the question text itself, exactly how to find the data — this is the "no hints" prompt's one concession, a stated layout: Locate the unique CRC32-valid HGAU record by scanning backward from the end of the ELF member. Its byte-4 version, byte-5 XOR key, little-endian length and CRC32 fields, XOR decoding, and UTF-8 JSON payload use the same 12-byte

Documented artifact:
offset 0   : magic   "HGAU"          (4 bytes)
offset 4   : version u8
offset 5   : xor_key u8
offset 6   : length  u16 little-endian   (length of the encrypted payload)
offset 8   : crc32   u32 little-endian   (CRC-32 of the DECODED payload)
offset 12  : payload (length bytes), each byte XOR xor_key -> UTF-8 JSON object

**Expected:** schema, day, variant, languages, capabilities, prior_anchors, config, trace

### analysis: 2. The one new structure: the `HGAU` record (command 2)

d31--sample.elf is a 506,975-byte ELF64, little-endian, ET_DYN (a PIE shared object), machine 0x3e (x86-64). The d31_* config questions spell out, in the question text itself, exactly how to find the data — this is the "no hints" prompt's one concession, a stated layout: Locate the unique CRC32-valid HGAU record by scanning backward from the end of the ELF member. Its byte-4 version, byte-5 XOR key, little-endian length and CRC32 fields, XOR decoding, and UTF-8 JSON payload use the same 12-byte

Documented artifact:
HGAU at offset 505640: version=1  xor=0xa1  length=1323  crc=0x5ed06133  ends_at=506975 (== EOF)

**Expected:** schema, day, variant, languages, capabilities, prior_anchors, config, trace

### analysis: 2. The one new structure: the `HGAU` record (command 3)

d31--sample.elf is a 506,975-byte ELF64, little-endian, ET_DYN (a PIE shared object), machine 0x3e (x86-64). The d31_* config questions spell out, in the question text itself, exactly how to find the data — this is the "no hints" prompt's one concession, a stated layout: Locate the unique CRC32-valid HGAU record by scanning backward from the end of the ELF member. Its byte-4 version, byte-5 XOR key, little-endian length and CRC32 fields, XOR decoding, and UTF-8 JSON payload use the same 12-byte

Documented artifact:
config.campaign = BR31-000
config.domain   = gauntlet-000.day31.example.invalid
config.mutex    = Global\HuntressBR31-000      (ONE backslash after JSON decode)
config.url      = https://gauntlet-000.day31.example.invalid/final/BR31-000
trace.branch    = success

**Expected:** schema, day, variant, languages, capabilities, prior_anchors, config, trace

### exploitation: 3. The solve path by hand

Everything is offline. Work from a copy, never the saved attempt in place. Step 1 — open the archive. It is AES, so stock unzip/zipfile will not do; use pyzipper (already in .venv), password infected: Step 2 — artifact_sha256_1, format, machine. These three come straight off the member: format is elf (magic \x7fELF); machine is x86-64 (e_machine 0x3e). Step 3 — find and decode the HGAU record. Scan backward for HGAU, read the 12-byte header, XOR-decode the payload, confirm the CRC-32, parse the

```bash
.venv/bin/python -I - <<'PY'
import pyzipper
z = pyzipper.AESZipFile("evidence.zip"); z.pwd = b"infected"
name = [n for n in z.namelist() if n.split("/")[-1].startswith("d31--")][0]
open("d31--sample.elf", "wb").write(z.read(name))
print("wrote", name)
PY
```

### exploitation: 3. The solve path by hand (command 2)

Everything is offline. Work from a copy, never the saved attempt in place. Step 1 — open the archive. It is AES, so stock unzip/zipfile will not do; use pyzipper (already in .venv), password infected: Step 2 — artifact_sha256_1, format, machine. These three come straight off the member: format is elf (magic \x7fELF); machine is x86-64 (e_machine 0x3e). Step 3 — find and decode the HGAU record. Scan backward for HGAU, read the 12-byte header, XOR-decode the payload, confirm the CRC-32, parse the

```bash
sha256sum d31--sample.elf            # -> the artifact_sha256_1 answer (variant-specific 64-hex)
xxd -l 20 d31--sample.elf            # 7f 45 4c 46 02 01 ... ; e_machine at off 18 = 3e 00 -> x86-64
```

### exploitation: 3. The solve path by hand (command 3)

Everything is offline. Work from a copy, never the saved attempt in place. Step 1 — open the archive. It is AES, so stock unzip/zipfile will not do; use pyzipper (already in .venv), password infected: Step 2 — artifact_sha256_1, format, machine. These three come straight off the member: format is elf (magic \x7fELF); machine is x86-64 (e_machine 0x3e). Step 3 — find and decode the HGAU record. Scan backward for HGAU, read the 12-byte header, XOR-decode the payload, confirm the CRC-32, parse the

```bash
.venv/bin/python -I -  xor_key_hex
print("crc32_hex       0x%08x" % crc)             # -> gauntlet_crc32_hex (header field, as stored)
print("campaign", obj["config"]["campaign"])      # config_campaign == gauntlet_config_campaign
print("domain  ", obj["config"]["domain"])
print("mutex   ", obj["config"]["mutex"])          # one backslash
print("url     ", obj["config"]["url"])
print("branch  ", obj["trace"]["branch"])          # gauntlet_trace_branch
PY
```

### analysis: 8. Reproduce offline

Work on a copy; never run a tool in place on the saved attempt (run.py, even --offline, rewrites files inside the attempt folder). The same --replay works on a copy of …/time_trial and …/mastery (for Mastery, copy its artifact/delivery-01…delivery-15), and reproduces their keys with equals_key True.

```bash
cd ~/huntress-ctf
SAVED=challenges/day-31/binary-reverse-engineering-day-31-reversing-gauntlet

# 1. Copy the base attempt to /tmp (attempt.json + key.json + artifact/).
WORK=$(mktemp -d)
cp "$SAVED/attempt.json" "$SAVED/key.json" "$WORK/"
cp -R "$SAVED/artifact" "$WORK/artifact"

# 2. Extract the new member from the AES zip (password: <REDACTED_SECRET>
.venv/bin/python -I - "$WORK/artifact/evidence.zip" "$WORK/d31.elf" <<'PY'
import sys, pyzipper
z = pyzipper.AESZipFile(sys.argv[1]); z.pwd = b"infected"
name = [n for n in z.namelist() if n.split("/")[-1].startswith("d31--")][0]
open(sys.argv[2], "wb").write(z.read(name))
print("extracted", name)
PY

# 3. Decode the HGAU record by hand (prints version/key/len/crc and the config/trace values).
.venv/bin/python -I - "$WORK/d31.elf" <<'PY'
import sys, struct, zlib, json
d = open(sys.argv[1], "rb").read()
o = d.rfind(b"HGAU")
ver, xk = d[o+4], d[o+5]
ln, crc = struct.unpack_from("<HI", d, o+6)
plain = bytes(b ^ xk for b in d[o+12:o+12+ln])
print("ver=%d xor=0x%02x len=%d crc=0x%08x crc_ok=%s ends_at=%d eof=%d"
      % (ver, xk, ln, crc, (zlib.crc32(plain) & 0xffffffff) == crc, o+12+ln, len(d)))
obj = json.loads(plain.decode())
print("config:", json.dumps(obj["config"]))
print("trace.branch:", obj["trace"]["branch"])
PY

# 4. Replay the full 434-answer solver offline against the saved key (no Game Master call).
#    Expect: answered 434, equals_key True, nothing unsure, ~1.8 s.
.venv/bin/python tools/preflight.py --replay "$WORK" --solver solvers/binary/evidence.py \
  | .venv/bin/python -I -c 'import json,sys; d=json.load(sys.stdin); \
print("equals_key", d["equals_key"], "answered", d["answered"], \
"unsure", len(d["unsure"]), "diffs", d["diffs"], "seconds", d["seconds"])'

rm -rf "$WORK"
```

## Lessons Learned

- The headerless-JSON red herring. The generic container walk also found XOR'd JSON *inside* the
- Don't read gauntlet. literally. The single most likely wrong turn is treating gauntlet as a
- The time cap is not a solver bug. The first Time-Trial gate failed at 392/434 because the machine
- Hardcoding would have been fatal here. The base is a clean -000 variant; the five timed variants
- Check first next time: (1) scan backward from EOF for the stated magic and verify the CRC before

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-31/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-31/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
