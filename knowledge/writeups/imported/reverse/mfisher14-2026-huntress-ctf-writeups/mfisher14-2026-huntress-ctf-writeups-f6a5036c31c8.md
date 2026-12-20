# Day 19 Binary: "Jack in the Box" (static unpacking)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7DF131EA10D02BDE`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-19/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Unknown
**Difficulty:** 

## Description

"Ours" is the Game Master's own solved_by.at from each result.json. No first-solve board was saved for Day 19 (there is no docs/retro/day-19/first-bloods.md, and docs/team-solves.md lists only our own team's solves), so the last column says "not recorded" rather than guess. The lane was DONE at 09:02:26 (challenges/day-19/_open/status.jsonl). The judge returned no incorrect in any of the three modes. Every concrete value below (hashes, keys, offsets inside the payload, the decoded config) is variant-specific: it is what our delivery held. Other variants carry other keys and strings, which is why the solver reads them from the bytes. The 32-hex flags the Game Master returned are left out.

## Concept

"Ours" is the Game Master's own solved_by.at from each result.json. No first-solve board was saved for Day 19 (there is no docs/retro/day-19/first-bloods.md, and docs/team-solves.md lists only our own team's solves), so the last column says "not recorded" rather than guess. The lane was DONE at 09:02:26 (challenges/day-19/_open/status.jsonl). The judge returned no incorrect in any of the three modes. Every concrete value below (hashes, keys, offsets inside the payload, the decoded config) is variant-specific: it is what our delivery held. Other variants carry other keys and strings, which is why the solver reads them from the bytes. The 32-hex flags the Game Master returned are left out.

## Objective

Reproduce the documented solution for Day 19 Binary: "Jack in the Box" (static unpacking) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- Step 2: find the overlay
- Step 3: unpack
- Step 4: the HCFG record

## Tools

python, strings, file

## Phases

### exploitation: 3. The solve path by hand

All snippets read a member extracted from the zip. To extract one:

```python
import pyzipper
with pyzipper.AESZipFile("evidence.zip") as z:
    z.setpassword(b"infected")
    name = [n for n in z.namelist() if n.startswith("d19--")][0]   # namelist() is central-directory order
    d = z.read(name)
```

### analysis: Step 2: find the overlay

Parse the ELF headers and see where the program ends. In our member the two PT_LOAD segments end at file offsets 4676 and 8856, the last section (.shstrtab) ends at 9080, and the section header table (27 entries of 64 bytes from e_shoff 9080) ends at 10808. The file is 11232 bytes. Everything from 10808 to the end is an overlay that no loader maps, and it starts with the ASCII magic PK19: PK19 occurs once in our member, so find and rfind agree here; rfind is what the wording asks for.

```python
off = d.rfind(b"PK19")   # 10808  -> overlay_offset (the question says "final", so take the last one)
size = len(d) - off      # 424    -> overlay_size
```

### analysis: Step 3: unpack

The first 12 header bytes of our overlay are 50 4b 31 39 01 21 a4 00 7c 01 00 00: the magic, a byte 0x01 at 4 that no question uses, k1 = 0x21 at +5, k2 = 0xa4 at +6, a zero at +7, and the packed length 380 (u32le) at +8. Then come 32 bytes of SHA-256 and the 380 packed bytes, which run exactly to the end of the file (44 + 380 = 424). The stored digest is what makes this safe: if the magic, the keys or the transform were wrong, the SHA-256 would not match, and you would know before submitting an

```python
import hashlib, struct
k1, k2 = d[off + 5], d[off + 6]
plen = struct.unpack_from("> n) | (x << (8 - n))) & 0xFF
unpacked = bytes(ror8(b ^ k2, 3) ^ k1 for b in d[off + 44:off + 44 + plen])
assert hashlib.sha256(unpacked).digest() == digest
```

### analysis: Step 4: the HCFG record

The unpacked bytes begin with HCFG: hcfg_version is version, written in base 10: 1. config_crc32_hex is the header field, f"<REDACTED_FLAG>": 0xd02e2211 (variant-specific). config_campaign, config_domain, config_mutex, config_url are the JSON strings, without JSON quotes and with JSON escapes undone. The question calls them config.campaign and so on, but the decoded JSON has no config key: it is one flat object, and config. means its top-level member (hence cfg[f] below). Our base gave BR19-000, nod

```python
import json, zlib
assert unpacked[:4] == b"HCFG"
version, key = unpacked[4], unpacked[5]           # 1 and 0x91 for our base
ln, crc = struct.unpack_from("<HI", unpacked, 6)  # payload length 368, CRC-32 0xd02e2211
payload = bytes(b ^ key for b in unpacked[12:12 + ln])
assert zlib.crc32(payload) == crc
cfg = json.loads(payload.decode("utf-8"))
```

### analysis: On the morning

The lane's entry point is solvers/binary/evidence.py (solve_set(questions, files, ctx)). It splits the contract by the dNN_ prefix and gives each prefix to that day's module; a day with no module (there is no d19.py) goes to solvers/binary/generic.py, which answers from the executable header and from a CRC-32-gated search for an HCFG container (in clear and under the encodings earlier days used). Any id still None is then offered to fields_.py if that file exists (generic.hook_answers). The arme

**Expected:** $ .venv/bin/python -I solvers/binary/fields_d19.py /tmp/d19-binary/x/d19--variant-000.elf
overlay (10808, 424, 380)
{'version': 1, 'key': 145, 'crc': 3492684305, 'config': {'campaign': 'BR19-000', ...}}

### analysis: 8. Reproduce offline

Make no Game Master request and never work in the saved folder; copy it first. Commands from the repository root: 1. The whole d19 block by hand. Save this as /tmp/d19-binary/scripts/pk19.py: Then run it on the base, the Time Trial and each Mastery delivery, and compare with the key.json beside each: 2. The Day 19 live fix and today's generic reader on the extracted member: 3. The whole contract with the lane solver, against the judged keys (preflight.py --replay makes no Game Master request; ru

```bash
cd ~/huntress-ctf
PY=$PWD/.venv/bin/python
BASE=challenges/day-19/binary-reverse-engineering-day-19-static-unpacking
rm -rf /tmp/d19-binary && mkdir -p /tmp/d19-binary/x /tmp/d19-binary/scripts
cp -R "$BASE" /tmp/d19-binary/attempt
```

### analysis: 8. Reproduce offline (command 2)

Make no Game Master request and never work in the saved folder; copy it first. Commands from the repository root: 1. The whole d19 block by hand. Save this as /tmp/d19-binary/scripts/pk19.py: Then run it on the base, the Time Trial and each Mastery delivery, and compare with the key.json beside each: 2. The Day 19 live fix and today's generic reader on the extracted member: 3. The whole contract with the lane solver, against the judged keys (preflight.py --replay makes no Game Master request; ru

```python
"""Unpack the d19 PK19 overlay of one evidence.zip and print the d19 answers."""
import hashlib, json, struct, sys, zlib
import pyzipper

zpath, outdir = sys.argv[1], sys.argv[2]
with pyzipper.AESZipFile(zpath) as z:
    z.setpassword(b"infected")
    name = [n for n in z.namelist() if n.startswith("d19--")][0]  # member 1, central-directory order
    d = z.read(name)
open(f"{outdir}/{name}", "wb").write(d)

ror8 = lambda x, n: ((x >> n) | (x << (8 - n))) & 0xFF
off = d.rfind(b"PK19")                                   # the FINAL overlay magic
k1, k2 = d[off + 5], d[off + 6]
plen = struct.unpack_from("<I", d, off + 8)[0]
digest = d[off + 12:off + 44]
unpacked = bytes(ror8(b ^ k2, 3) ^ k1 for b in d[off + 44:off + 44 + plen])
assert hashlib.sha256(unpacked).digest() == digest, "unpacked SHA-256 does not match"

assert unpacked[:4] == b"HCFG"
version, key = unpacked[4], unpacked[5]
ln, crc = struct.unpack_from("<HI", unpacked, 6)
payload = bytes(b ^ key for b in unpacked[12:12 + ln])
assert zlib.crc32(payload) == crc, "CRC-32 does not match"
cfg = json.loads(payload.decode("utf-8"))

print("member", name, len(d), "bytes")
print("artifact_sha256_1", hashlib.sha256(d).hexdigest())
print("e_machine", struct.unpack_from("<H", d, 18)[0], "(62 = EM_X86_64)")
print(f"k1=<REDACTED_FLAG> k2=<REDACTED_FLAG> packed_len={plen} hcfg_xor_key=<REDACTED_FLAG>")
print("overlay_offset", off)
print("overlay_size", len(d) - off)
print("hcfg_version", version)
print("config_crc32_hex", f"<REDACTED_FLAG>")
for f in ("campaign", "domain", "mutex", "url"):
    print("config_" + f, cfg[f])
```

### analysis: 8. Reproduce offline (command 3)

Make no Game Master request and never work in the saved folder; copy it first. Commands from the repository root: 1. The whole d19 block by hand. Save this as /tmp/d19-binary/scripts/pk19.py: Then run it on the base, the Time Trial and each Mastery delivery, and compare with the key.json beside each: 2. The Day 19 live fix and today's generic reader on the extracted member: 3. The whole contract with the lane solver, against the judged keys (preflight.py --replay makes no Game Master request; ru

```bash
$PY -I /tmp/d19-binary/scripts/pk19.py /tmp/d19-binary/attempt/artifact/evidence.zip /tmp/d19-binary/x
# member d19--variant-000.elf 11232 bytes ... overlay_offset 10808, overlay_size 424, hcfg_version 1,
# config_crc32_hex 0xd02e2211, config_campaign BR19-000, ...   (variant-specific)
$PY -I /tmp/d19-binary/scripts/pk19.py /tmp/d19-binary/attempt/time_trial/artifact/evidence.zip /tmp/d19-binary/x
for n in 1 2 3 4 5; do
  $PY -I /tmp/d19-binary/scripts/pk19.py /tmp/d19-binary/attempt/mastery/artifact/delivery-0$n/evidence.zip /tmp/d19-binary/x
done
```

## Lessons Learned

- The config moved out of the file, and nothing on the armed tree looked past the end of the ELF. Day 19's
- The fix was quick because the question was the specification. Every config question spelled out the layout
- A reworded "absent" sentence silently turned a correct none into a missing answer. The guard against a day
- A regular attempt rejoins; it does not re-roll. With no deadline, every start returns the same open attempt,
- Mind what the lane's tests assume. The Day 19 commit (5858e1b) notes that, run after the day,
- What to check first next time, on a config day:

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-19/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
