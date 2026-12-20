# Pool Party: Day 6, Binary lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CFAC70DD1E18513A`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-06/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-06/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, verbatim (the same in all three modes): Every Java class file carries its own phone book: the constant pool. Names, methods, invocations — it's all in there. Dive in and take attendance. One file is delivered, evidence.zip (1,919,090 bytes, zip comment huntress:day06-single, base SHA-256 f3f8f329…f7f8b6, specific to our variant). It is an AES-encrypted zip (compression method 99, shown as u099 by zipinfo) with the password infected. The lane is cumulative, so the zip holds one sample for each day so far. In our base variant: The jar is an ordinary zip. Besides a META-INF/ directory entry it holds three deflated members (unzip -lv shows Defl:N for each): META-INF/MANIFEST.MF (102 bytes), Day06Variant000.class (2,975 bytes) and Day06Variant000$Result.class (1,215 bytes). The manifest names Main-Class: Day06Variant000 and Created-By: Huntress CTF deterministic factory. The class

## Concept

The prompt, verbatim (the same in all three modes): Every Java class file carries its own phone book: the constant pool. Names, methods, invocations — it's all in there. Dive in and take attendance. One file is delivered, evidence.zip (1,919,090 bytes, zip comment huntress:day06-single, base SHA-256 f3f8f329…f7f8b6, specific to our variant). It is an AES-encrypted zip (compression method 99, shown as u099 by zipinfo) with the password infected. The lane is cumulative, so the zip holds one sample for each day so far. In our base variant: The jar is an ordinary zip. Besides a META-INF/ directory entry it holds three deflated members (unzip -lv shows Defl:N for each): META-INF/MANIFEST.MF (102 bytes), Day06Variant000.class (2,975 bytes) and Day06Variant000$Result.class (1,215 bytes). The manifest names Main-Class: Day06Variant000 and Created-By: Huntress CTF deterministic factory. The class

## Objective

Reproduce the documented solution for Pool Party: Day 6, Binary lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: unpack the evidence and hash the jar
- Step 2: open the jar and find the container
- Step 2: open the jar and find the container (command 2)
- Step 3: decode it

## Tools

python, file, git

## Phases

### analysis: Step 1: unpack the evidence and hash the jar

The hash of the jar as delivered (not of anything inside it) is d06_artifact_sha256_1. In our base it was 6571ad6e…ae6c (variant-specific), and the opener's batch had it accepted at 09:00:02.

```bash
7zz x -pinfected -oev evidence.zip            # AES zip; plain `unzip` cannot read it (7zz: Homebrew's 7-Zip)
shasum -a 256 ev/*                            # d06_artifact_sha256_1 = hash of the .jar
```

### analysis: Step 2: open the jar and find the container

Since Day 2, every sample in this lane has carried its config in the same container (solvers/binary/hcfg.py): In an ELF or PE you can find it by searching for the bytes HCFG. That does not work here, for two reasons: 1. The class files are deflated inside the jar, so nothing of them is readable in the jar's own bytes. grep -c -a SENGR ev/d06--variant-000.jar gives 0 and the same grep on the extracted class gives 1. 2. Inside the class, the container is base64 text. javap -v shows a field static

```bash
unzip -l ev/d06--variant-000.jar              # MANIFEST.MF + two .class members
unzip -q ev/d06--variant-000.jar -d jar
cat jar/META-INF/MANIFEST.MF
javap -v jar/Day06Variant000.class | less   # the constant pool, fields and bytecode
```

**Expected:** shows a field static final java.

### analysis: Step 2: open the jar and find the container (command 2)

Since Day 2, every sample in this lane has carried its config in the same container (solvers/binary/hcfg.py): In an ELF or PE you can find it by searching for the bytes HCFG. That does not work here, for two reasons: 1. The class files are deflated inside the jar, so nothing of them is readable in the jar's own bytes. grep -c -a SENGR ev/d06--variant-000.jar gives 0 and the same grep on the extracted class gives 1. 2. Inside the class, the container is base64 text. javap -v shows a field static

Documented artifact:
"HCFG" | version u8 | xor key u8 | length u16 LE | crc32 u32 LE | payload[length]
payload XOR key = UTF-8 JSON; crc32 = zlib CRC-32 of the decoded JSON

**Expected:** shows a field static final java.

### exploitation: Step 3: decode it

Output for our base (variant-specific values): .venv/bin/python solvers/binary/hcfg.py config.bin prints the same container member by member. Pointed at the jar itself, it prints no config container, which is the Layer 1 gap in one line (section 7).

```bash
javap -v jar/Day06Variant000.class | sed -n 's/.*ConstantValue: String //p' > config.b64
base64 -d -i config.b64 -o config.bin       # macOS syntax; GNU: base64 -d config.b64 > config.bin
xxd -l 16 config.bin        # 4843 4647 01 71 7001 31c91b12 ...  ->  HCFG, v1, key 0x71, len 0x170
python3 -I -c '
import struct, sys, zlib
blob = open(sys.argv[1], "rb").read()
ver, key, n, crc = struct.unpack_from("<BBHI", blob, 4)
plain = bytes(b ^ key for b in blob[12:12+n])
print(blob[:4], ver, hex(key), n, f"<REDACTED_FLAG>", zlib.crc32(plain) == crc)
print(plain.decode())' config.bin
```

**Expected:** Output for our base (variant-specific values): .

### exploitation: Step 3: decode it (command 2)

Output for our base (variant-specific values): .venv/bin/python solvers/binary/hcfg.py config.bin prints the same container member by member. Pointed at the jar itself, it prints no config container, which is the Layer 1 gap in one line (section 7).

Documented artifact:
b'HCFG' 1 0x71 368 0x121bc931 True
{"campaign":"BR06-000","domain":"node-000.day06.example.invalid","ipv4":"{target_ip}",
 "url":"https://node-000.day06.example.invalid/api/BR06-000","mutex":"Global\\HuntressBR06_000", ...}

**Expected:** Output for our base (variant-specific values): .

### analysis: 8. Reproduce offline

Never run a tool on the saved folder itself: copy it first. These commands make no Game Master request. Expected: answered 48, 48 and 96, unsure: [], missing: [], equals_key: true. On the base the key is the 41 ids our batch had accepted (verdicts.jsonl (41 accepted of 48 ids)), because the other 7 were closed by the teammate and never judged for us. The two learned names come back plain because labels.pick finds them in challenges/_ledger/binary.jsonl and in the working-tree conventions.json. B

```bash
cd ~/huntress-ctf
W=$(mktemp -d /tmp/d06-binary.XXXX)
cp -R challenges/day-06/binary-reverse-engineering-day-06-java-bytecode-loader/. "$W/"

# Replay the lane solver on the base, the Time Trial and the Mastery (no request, compares with the keys)
.venv/bin/python tools/preflight.py --replay "$W"            --solver solvers/binary/evidence.py
.venv/bin/python tools/preflight.py --replay "$W/time_trial" --solver solvers/binary/evidence.py
.venv/bin/python tools/preflight.py --replay "$W/mastery"    --solver solvers/binary/evidence.py
```

**Expected:** returned those two ids unsure, as the Time Trial's solver.

### analysis: 8. Reproduce offline (command 2)

Never run a tool on the saved folder itself: copy it first. These commands make no Game Master request. Expected: answered 48, 48 and 96, unsure: [], missing: [], equals_key: true. On the base the key is the 41 ids our batch had accepted (verdicts.jsonl (41 accepted of 48 ids)), because the other 7 were closed by the teammate and never judged for us. The two learned names come back plain because labels.pick finds them in challenges/_ledger/binary.jsonl and in the working-tree conventions.json. B

```bash
cd "$W" && mkdir hand && cd hand
7zz x -pinfected -oev ../artifact/evidence.zip
unzip -q ev/d06--variant-000.jar -d jar
javap -v jar/Day06Variant000.class | sed -n 's/.*ConstantValue: String //p' > config.b64
base64 -d -i config.b64 -o config.bin        # macOS syntax; GNU: base64 -d config.b64 > config.bin
~/huntress-ctf/.venv/bin/python -I \
  ~/huntress-ctf/solvers/binary/hcfg.py config.bin
```

**Expected:** returned those two ids unsure, as the Time Trial's solver.

## Lessons Learned

- The armed export's generic.py neither opens archives nor decodes base64 before searching for HCFG.
- It banked the 41 earlier-day ids and d06_artifact_sha256_1 at 09:00:02, and left 7 d06 ids MISSING (_open/binary-reverse-engineering.log).
- The stderr line sample: none (no valid container and no recognised header) is the tell for this case.
- Check first next time: a new day's sample that is an archive or a managed format.
- Unzip it, then grep the members for HCFG and for its base64 form SENGR before anything else.
- The Time Trial started 25 minutes after the opener stopped the lane, and most of that time passed before any agent work on this lane shows on disk.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-06/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-06/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
