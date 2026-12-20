# Routine Check: Day 7, Binary lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-053080670BB4D9B4`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-07/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-07/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, verbatim (the same in all three modes): Kotlin coroutines don't run — they suspend, resume, and hop between states. Reconstruct the state machine from the metadata and figure out what this one was staging. One file is delivered, evidence.zip (6,485,485 bytes, zip comment huntress:day07-single, base SHA-256 a9cd8efd…f1d450, specific to our variant). It is an AES-encrypted zip with the password infected: zipinfo shows compression method u099 for every member. The lane is cumulative, so the zip holds one sample per day so far: The seven earlier members of our base have the same SHA-256 values as the members of Day 6's base (checked by hashing both). Only the d07 jar is new. The d07 jar has 3,267 entries. 3,244 of them are under kotlin/: the Kotlin standard library and kotlin-reflect (2,268 entries under kotlin/reflect/); nine more are under META-INF/versions/9/kotlin/. The progr

## Concept

The prompt, verbatim (the same in all three modes): Kotlin coroutines don't run — they suspend, resume, and hop between states. Reconstruct the state machine from the metadata and figure out what this one was staging. One file is delivered, evidence.zip (6,485,485 bytes, zip comment huntress:day07-single, base SHA-256 a9cd8efd…f1d450, specific to our variant). It is an AES-encrypted zip with the password infected: zipinfo shows compression method u099 for every member. The lane is cumulative, so the zip holds one sample per day so far: The seven earlier members of our base have the same SHA-256 values as the members of Day 6's base (checked by hashing both). Only the d07 jar is new. The d07 jar has 3,267 entries. 3,244 of them are under kotlin/: the Kotlin standard library and kotlin-reflect (2,268 entries under kotlin/reflect/); nine more are under META-INF/versions/9/kotlin/. The progr

## Objective

Reproduce the documented solution for Routine Check: Day 7, Binary lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: unpack the evidence and hash the new sample
- Step 2: find the program inside the runtime
- Step 2: find the program inside the runtime (command 2)
- Step 3: read the author's decoder, then decode

## Tools

python, file, git

## Phases

### analysis: Step 1: unpack the evidence and hash the new sample

The answer is the hash of the .jar member itself, not of anything inside it. In our base that was 13238011…7959b (variant-specific).

```bash
7zz x -pinfected -oev evidence.zip         # AES zip; plain `unzip` cannot read it (7zz: Homebrew's 7-Zip)
shasum -a 256 ev/d07--variant-000.jar      # d07_artifact_sha256_1 = hash of the jar as delivered
```

### analysis: Step 2: find the program inside the runtime

Filter out kotlin/ first. Otherwise the listing is 3,267 lines of runtime classes. The class members are deflated, so nothing in them can be read in the jar's own bytes: grep -c -a SENGR on the jar itself gives 0. Since Day 2, every sample in this lane has carried its config in the same container (solvers/binary/hcfg.py): As on Day 6, the container sits in a class file as a base64 string constant. Base64 of HCFG always begins SENGR, which is the string to search for. In Day07Variant000.class it

```bash
unzip -l ev/d07--variant-000.jar | grep -v ' kotlin/' | grep -v 'META-INF/versions'
unzip -q ev/d07--variant-000.jar -x 'kotlin/*' 'META-INF/versions/*' -d jar
grep -c -a SENGR jar/*.class               # 1 for Day07Variant000.class, 0 for the others
```

### analysis: Step 2: find the program inside the runtime (command 2)

Filter out kotlin/ first. Otherwise the listing is 3,267 lines of runtime classes. The class members are deflated, so nothing in them can be read in the jar's own bytes: grep -c -a SENGR on the jar itself gives 0. Since Day 2, every sample in this lane has carried its config in the same container (solvers/binary/hcfg.py): As on Day 6, the container sits in a class file as a base64 string constant. Base64 of HCFG always begins SENGR, which is the string to search for. In Day07Variant000.class it

Documented artifact:
"HCFG" | version u8 | xor key u8 | length u16 LE | crc32 u32 LE | payload[length]
payload XOR key = UTF-8 JSON; crc32 = zlib CRC-32 of the decoded JSON

### exploitation: Step 3: read the author's decoder, then decode

javap -c -p jar/Day07Variant000.class shows decodeConfig(). It base64-decodes the string and compares bytes 0-3 with "HCFG", throwing IllegalStateException("Check failed.") on a mismatch. It reads the length from bytes 6-7 (little-endian) and the key from byte 5, then XORs length bytes starting at offset 12. That is the lane's layout. Like Day 6's reader, it does not check the CRC and never reads byte 4 (the version). campaign() decodes the bytes as UTF-8 and cuts out the text between "campaign"

```bash
javap -v -p jar/Day07Variant000.class | sed -n 's/.*ConstantValue: String //p' > config.b64
base64 -d -i config.b64 -o config.bin      # macOS syntax; GNU: base64 -d config.b64 > config.bin
xxd -l 12 config.bin                       # 4843 4647 01 31 7001 32a23ecf -> HCFG, v1, key 0x31, len 0x170
python3 -I -c '
import struct, sys, zlib
blob = open(sys.argv[1], "rb").read()
ver, key, n, crc = struct.unpack_from("<BBHI", blob, 4)
plain = bytes(b ^ key for b in blob[12:12+n])
print(blob[:4], ver, hex(key), n, f"<REDACTED_FLAG>", zlib.crc32(plain) == crc)
print(plain.decode())' config.bin
```

**Expected:** shows decodeConfig().

### exploitation: Step 3: read the author's decoder, then decode (command 2)

javap -c -p jar/Day07Variant000.class shows decodeConfig(). It base64-decodes the string and compares bytes 0-3 with "HCFG", throwing IllegalStateException("Check failed.") on a mismatch. It reads the length from bytes 6-7 (little-endian) and the key from byte 5, then XORs length bytes starting at offset 12. That is the lane's layout. Like Day 6's reader, it does not check the CRC and never reads byte 4 (the version). campaign() decodes the bytes as UTF-8 and cuts out the text between "campaign"

Documented artifact:
b'HCFG' 1 0x31 368 0xcf3ea232 True
{"campaign":"BR07-000","domain":"node-000.day07.example.invalid","ipv4":"{target_ip}",
 "url":"https://node-000.day07.example.invalid/api/BR07-000","mutex":"Global\\HuntressBR07_000", ...}

**Expected:** shows decodeConfig().

### analysis: 8. Reproduce offline

Never run a tool on the saved folder itself: copy it first. These commands make no Game Master request. Expected: answered 56, 56 and 112, unsure: [], missing: [], equals_key: true (seen on the re-run for this write-up). To decode the d07 jar by hand from the copy (base variant; use time_trial/artifact/evidence.zip or mastery/artifact/delivery-0N/evidence.zip for the others, whose class is Day07Variant005 or …004): hcfg.py prints offset=0x0 version=1 key=0x31 crc32=0xcf3ea232 crc_ok=True and the

```bash
cd ~/huntress-ctf
W=$(mktemp -d /tmp/d07-binary.XXXX)
cp -R challenges/day-07/binary-reverse-engineering-day-07-kotlin-staging-logic/. "$W/"

# Replay the lane solver on the base, the Time Trial and the Mastery (no request, compares with the keys)
.venv/bin/python tools/preflight.py --replay "$W"            --solver solvers/binary/evidence.py
.venv/bin/python tools/preflight.py --replay "$W/time_trial" --solver solvers/binary/evidence.py
.venv/bin/python tools/preflight.py --replay "$W/mastery"    --solver solvers/binary/evidence.py
```

### analysis: 8. Reproduce offline (command 2)

Never run a tool on the saved folder itself: copy it first. These commands make no Game Master request. Expected: answered 56, 56 and 112, unsure: [], missing: [], equals_key: true (seen on the re-run for this write-up). To decode the d07 jar by hand from the copy (base variant; use time_trial/artifact/evidence.zip or mastery/artifact/delivery-0N/evidence.zip for the others, whose class is Day07Variant005 or …004): hcfg.py prints offset=0x0 version=1 key=0x31 crc32=0xcf3ea232 crc_ok=True and the

```bash
cd "$W" && mkdir hand && cd hand
7zz x -pinfected -oev ../artifact/evidence.zip
shasum -a 256 ev/d07--variant-000.jar
unzip -q ev/d07--variant-000.jar -x 'kotlin/*' 'META-INF/versions/*' -d jar
javap -v -p jar/Day07Variant000.class | sed -n 's/.*ConstantValue: String //p' > config.b64
base64 -d -i config.b64 -o config.bin        # macOS syntax; GNU: base64 -d config.b64 > config.bin
~/huntress-ctf/.venv/bin/python -I \
  ~/huntress-ctf/solvers/binary/hcfg.py config.bin
# The shipped general path on the jar alone: prints the header, the container and the decoded JSON
~/huntress-ctf/.venv/bin/python -I \
  ~/huntress-ctf/solvers/binary/generic.py ev/d07--variant-000.jar
```

## Lessons Learned

- Yesterday's fix paid off in full.
- On Day 6 Layer 1 could not open a jar.
- It left 7 d06 ids open, and the timed modes ran 25 minutes after release (Day 6's first Time Trial started 09:25:18).
- The general path built later on 2026-10-06 (backlog #2, commit ) reads a container under zip, base64 and other layers.
- Today it closed d06 and the new d07 with no agent, no live file and no probe, all three modes by 09:00:21.
- Nothing cost time in this lane.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-07/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-07/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
