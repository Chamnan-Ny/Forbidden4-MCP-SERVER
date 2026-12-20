# Day 28 Binary — " Family Resemblance" (Family Clustering)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-15B4BEB7063BAB64`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-28/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-28/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

One artifact, evidence.zip (base SHA-256 891cf4eb…, variant-specific), an AES-encrypted zip whose password is infected. Inside are the per-day sample members, named by prefix: d01--sample.elf, d02--sample.elf, d03--sample.dll (+ d03--sample.runtimeconfig.json), d06--sample.jar, … up to the three d28 members. Several prefixes ship more than one member (d15 a stripped and a symbolized ELF; d16 two WebAssembly builds; d21 a loader ELF plus a .cmxs plugin; d22/d23 a managed .dll with sidecar DLLs; d24/d25 a "vulnerable" and a "corrected" jar; d27 a GCC and a TCC build; d28 three ELFs). One member (d08--sample.elf, ~67 MB) is over the opener's extraction cap and is read on demand from the archive

## Concept

One artifact, evidence.zip (base SHA-256 891cf4eb…, variant-specific), an AES-encrypted zip whose password is infected. Inside are the per-day sample members, named by prefix: d01--sample.elf, d02--sample.elf, d03--sample.dll (+ d03--sample.runtimeconfig.json), d06--sample.jar, … up to the three d28 members. Several prefixes ship more than one member (d15 a stripped and a symbolized ELF; d16 two WebAssembly builds; d21 a loader ELF plus a .cmxs plugin; d22/d23 a managed .dll with sidecar DLLs; d24/d25 a "vulnerable" and a "corrected" jar; d27 a GCC and a TCC build; d28 three ELFs). One member (d08--sample.elf, ~67 MB) is over the opener's extraction cap and is read on demand from the archive

## Objective

Reproduce the documented solution for Day 28 Binary — " Family Resemblance" (Family Clustering) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The solve path by hand
- The HCFG config container
- 3. The clustering twist: the d28 "false friend"
- 8. Reproduce offline

## Tools

python, strings, file

## Phases

### exploitation: 2. The solve path by hand

A person solves this by opening the archive once and walking each prefix. Everything below is run against the real bytes; the password is always infected.

```python
import pyzipper, hashlib
zf = pyzipper.AESZipFile("evidence.zip"); zf.setpassword(b"infected")
M = {n.split("/")[-1]: zf.read(n) for n in zf.namelist()}
```

### analysis: The HCFG config container

d02 onward hide their C2 config in an HCFG record. The layout every sample uses: The payload is JSON XOR-ed with the one-byte key; crc32 is the zlib CRC-32 of the *decoded* JSON. To read one by hand, find the magic, XOR the payload, and only trust it if the CRC checks (a stray HCFG or a decoy never passes): config_crc32_hex and xor_key_hex are the header's own 0x… fields; campaign, domain, mutex, url are JSON members. (Values like BR02-000 and node-000.day02.example.invalid carry a 000 that is t

```python
import struct, zlib, json
def hcfg(data, pos):
    key = data[pos+5]
    ln  = struct.unpack_from(" {"campaign": "BR02-000", "domain": "node-000.day02.example.invalid", ...}
```

**Expected:** "HCFG" | version u8 | xor-key u8 | length u16 LE | crc32 u32 LE | payload[length]

### analysis: 3. The clustering twist: the d28 "false friend"

The d28 delivery is three ELF builds of one sample: The role-scoped ids are easy: d28_analysis_family_a_format etc. are plain header reads (all three are elf, machine 62), and d28_analysis_false_friend_config_campaign reads the decoy's own record (FF28-000 on our variant). The trap is d28_analysis_config_{campaign,domain,mutex,url} — the *family's common* config. The right procedure is: decode the backward-scanned, CRC-valid HCFG of family-a and family-b, require their decoded payloads to be byt

```python
a = hcfg_backward(M["d28--sample-family-a.elf"])
b = hcfg_backward(M["d28--sample-family-b.elf"])
ff = hcfg_backward(M["d28--sample-false-friend.elf"])
assert a == b                       # the family agrees
# a["campaign"] == "BR28-000"   (false friend: ff["campaign"] == "FF28-000", different XOR key)
```

**Expected:** d28--sample-family-a.elf      "family"  — config byte-for-byte equal
d28--sample-family-b.elf      "family"
d28--sample-false-friend.elf  decoy — a config that only LOOKS like the family's

### analysis: 8. Reproduce offline

Work on a copy — tools like run.py/preflight.py rewrite files inside an attempt folder, so never run them in place on the saved attempt. To check the hand recipes directly against the real bytes (no attempt folder needed): Expected (our variant): d01 count 1, ordered_set_sha256 ca734834…, d28 family campaign BR28-000 (false friend: FF28-000).

```bash
cd ~/huntress-ctf
PY=.venv/bin/python
SRC=challenges/day-28/binary-reverse-engineering-day-28-family-clustering

# 1) Copy the saved base attempt somewhere writable
rm -rf /tmp/d28-binary && cp -R "$SRC" /tmp/d28-binary

# 2) Replay the base offline (no Game Master call) with the shipped solver + day_patch.py.
#    Expect every id to replay to key.json (the day_patch picks replay plain because the
#    accepted names are in the ledger/seed).
$PY tools/preflight.py --replay /tmp/d28-binary

# 3) Replay a timed variant the same way
rm -rf /tmp/d28-tt && cp -R "$SRC/time_trial" /tmp/d28-tt
$PY tools/preflight.py --replay /tmp/d28-tt
rm -rf /tmp/d28-mastery && cp -R "$SRC/mastery" /tmp/d28-mastery
$PY tools/preflight.py --replay /tmp/d28-mastery
```

### analysis: 8. Reproduce offline (command 2)

Work on a copy — tools like run.py/preflight.py rewrite files inside an attempt folder, so never run them in place on the saved attempt. To check the hand recipes directly against the real bytes (no attempt folder needed): Expected (our variant): d01 count 1, ordered_set_sha256 ca734834…, d28 family campaign BR28-000 (false friend: FF28-000).

```bash
cp "$SRC/artifact/evidence.zip" /tmp/ && cd /tmp
.venv/bin/python -I - <<'PY'
import pyzipper, hashlib, struct, zlib, json
zf = pyzipper.AESZipFile("evidence.zip"); zf.setpassword(b"infected")
M = {n.split("/")[-1]: zf.read(n) for n in zf.namelist()}

# d01 structural
d01 = [n for n in zf.namelist() if n.split("/")[-1].startswith("d01--")]
digs = [hashlib.sha256(zf.read(n)).hexdigest() for n in d01]
print("d01 count            :", len(d01))
print("d01 ordered_set_sha256:", hashlib.sha256(":".join(digs).encode()).hexdigest())

# d28 family-common config (verify family-a == family-b, exclude false-friend)
def hcfg_backward(data):
    pos = len(data)
    while True:
        pos = data.rfind(b"HCFG", 0, pos)
        if pos < 0: return None
        key = data[pos+5]; ln = struct.unpack_from("<H", data, pos+6)[0]
        crc = struct.unpack_from("<I", data, pos+8)[0]
        dec = bytes(b ^ key for b in data[pos+12:pos+12+ln])
        if zlib.crc32(dec) == crc:
            return dec, json.loads(dec.decode())
a = hcfg_backward(M["d28--sample-family-a.elf"])
b = hcfg_backward(M["d28--sample-family-b.elf"])
ff = hcfg_backward(M["d28--sample-false-friend.elf"])
assert a[0] == b[0], "family builds disagree"
print("d28 family campaign  :", a[1]["campaign"], "(false friend:", ff[1]["campaign"] + ")")
PY
```

## Lessons Learned

- The time cost was authoring, not compute. The lane STOPped at +43 s with 372 banked and 20
- "Count the handlers" is not "count the functions." The shipped generic function-symbol count
- The false friend is the whole point. For any "family / common / shared" config question, never
- Always gate the HCFG read on its CRC-32. Backward-scan for HCFG, XOR the payload, and accept
- Check first next time: (1) run qdiff to see which old prefixes grew new ids; (2) read the

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-28/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-28/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
