# Day 27 — Binary Reverse Engineering: "Compiler Says What" (compiler-attribution)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0BC07026F828AC53`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-27/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-27/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Each question opens with *"In evidence.zip, …"*. The 12 d27 ids fall into four groups. Digests (2). d27_artifact_sha256_1, _2 (pattern: exactly 64 lowercase hex): the SHA-256 of d27 member 1 and member 2, in ZIP central-directory order, counted from 1. Per-build header facts (4). These are worded as "Use the unique d27-- member whose basename ends gcc.elf" (or tcc.elf). d27_analysis_gcc_format, d27_analysis_tcc_format (enum {elf, pe, pe_cli, jar, wasm, neko_bytecode}): classify the final bytes by magic and parsed container. d27_analysis_gcc_machine, d27_analysis_tcc_machine (integer, base 10): "Read the ELF e_machine field and submit its unsigned base-10 numeric value (… do not substitute an architecture label)." Per-build config (2). These use the same "unique member whose basename ends gcc.elf" clause, followed by the HCFG recipe below. d27_analysis_gcc_config_campaign, d27_analysis_gc

## Concept

Each question opens with *"In evidence.zip, …"*. The 12 d27 ids fall into four groups. Digests (2). d27_artifact_sha256_1, _2 (pattern: exactly 64 lowercase hex): the SHA-256 of d27 member 1 and member 2, in ZIP central-directory order, counted from 1. Per-build header facts (4). These are worded as "Use the unique d27-- member whose basename ends gcc.elf" (or tcc.elf). d27_analysis_gcc_format, d27_analysis_tcc_format (enum {elf, pe, pe_cli, jar, wasm, neko_bytecode}): classify the final bytes by magic and parsed container. d27_analysis_gcc_machine, d27_analysis_tcc_machine (integer, base 10): "Read the ELF e_machine field and submit its unsigned base-10 numeric value (… do not substitute an architecture label)." Per-build config (2). These use the same "unique member whose basename ends gcc.elf" clause, followed by the HCFG recipe below. d27_analysis_gcc_config_campaign, d27_analysis_gc

## Objective

Reproduce the documented solution for Day 27 — Binary Reverse Engineering: "Compiler Says What" (compiler-attribution) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The lane and what was new on Day 27
- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 8. Reproduce offline

## Tools

python, strings, file, git

## Phases

### analysis: 1. The lane and what was new on Day 27

The Binary lane is cumulative. One delivery, an AES-encrypted evidence.zip (password infected, 35,900,240 bytes and 37 members in our base variant), holds one sample per day so far. The base asks 12 questions of each day's sample, so Day 27 has 27 × 12 = 324 questions, ids d01_* to d27_*. Every component from Day 1 to Day 26 already had a judge-confirmed reader, so the only new work was d27. drift.md (written by tools/qdiff.py against Day 26) reports 312 shared ids, 0 changed, 12 new and 0 gone.

**Expected:** d27--sample-gcc.elf   108155 bytes   sha256 be518baa…6dba7   (our base variant)
d27--sample-tcc.elf   462379 bytes   sha256 35388a5d…3c2f9   (our base variant)

### exploitation: 3. The solve path by hand

Step 1: open the archive and list the d27 members in central-directory order. The zip is AES-encrypted, so macOS unzip cannot read it (it skips each member with need PK compat. v5.1 (can do v4.5)). pyzipper from the project venv can. The script below covers steps 1 to 4. It was run on a copy of the delivery under /tmp, and every value it prints is variant-specific: On our base delivery it prints the following (all values variant-specific; the JSON lines are shortened here): ('Global\\HuntressBR2

```python
# /tmp/d27-binary/scripts/d27.py   — run: .venv/bin/python -I scripts/d27.py 
import sys, hashlib, struct, zlib, json, pyzipper
z = pyzipper.AESZipFile(sys.argv[1]); z.setpassword(b"infected")
names = [i.filename for i in z.infolist() if i.filename.split("/")[-1].startswith("d27--")]
print("d27 members in central-directory order:", names)
records = []
for n in names:
    b = z.read(n)
    print(n, len(b), hashlib.sha256(b).hexdigest())
    print("  magic", b[:4], "EI_CLASS", b[4], "EI_DATA", b[5], "e_machine", struct.unpack_from("<H", b, 18)[0])
    pos = len(b)
    while True:                                   # scan backward for HCFG, first CRC-valid record wins
        pos = b.rfind(b"HCFG", 0, pos)
        if pos < 0: print("  no CRC-valid HCFG"); break
        ver, key, ln, crc = b[pos+4], b[pos+5], *struct.unpack_from("<HI", b, pos+6)
        dec = bytes(x ^ key for x in b[pos+12:pos+12+ln])
        if zlib.crc32(dec) == crc:
            print(f"  HCFG at {pos} ({len(b)-pos} bytes from end) version={ver} key=<REDACTED_FLAG> len={ln} crc=<REDACTED_FLAG>")
            print("  ", json.loads(dec)); records.append(dec); break
print("decoded records byte-for-byte equal:", len(records) == 2 and records[0] == records[1])
```

**Expected:** d27 members in central-directory order: ['d27--sample-gcc.elf', 'd27--sample-tcc.elf']
d27--sample-gcc.elf 108155 be518baa77cde42b0abebe7476b64f1f9e6b6290aee77a0eaa512efaefa6dba7
  magic b'\x7fELF' EI_CLASS 2 EI_DATA 1 e_machine 62
  HCFG at 107776 (379 bytes from end) version=1 key=0xc1 len=367 crc=0x577e10d4
   {'campaign': 'BR27-000', 'domain': 'node-000.day27.example.invalid', 'ipv4': '{target_ip}', 'url': 'https://node-000.day27.example.invalid/api/BR27-000', 'mutex': 'Global\\HuntressBR27_000', ...}
d27--sample-tcc.elf 462379 35388a5def0e464ccce17b3cd3b0719f43bdf49cbff4fb28231b50552bc3c2f9
  magic b'\x7fELF' EI_CLASS 2 EI_DATA 1 e_machine 62
  HCFG at 462000 (379 bytes from end) version=1 key=0xc1 len=367 crc=0x577e10d4
   {... the same object ...}
decoded records byte-for-byte equal: True

### exploitation: 3. The solve path by hand (command 2)

Step 1: open the archive and list the d27 members in central-directory order. The zip is AES-encrypted, so macOS unzip cannot read it (it skips each member with need PK compat. v5.1 (can do v4.5)). pyzipper from the project venv can. The script below covers steps 1 to 4. It was run on a copy of the delivery under /tmp, and every value it prints is variant-specific: On our base delivery it prints the following (all values variant-specific; the JSON lines are shortened here): ('Global\\HuntressBR2

```python
# /tmp/d27-binary/scripts/fp.py   — run: .venv/bin/python -I scripts/fp.py 
import sys, io, pyzipper
from elftools.elf.elffile import ELFFile
z = pyzipper.AESZipFile(sys.argv[1]); z.setpassword(b"infected")
for n in ("d27--sample-gcc.elf", "d27--sample-tcc.elf"):
    b = z.read(n); e = ELFFile(io.BytesIO(b))
    print(n, e.elfclass, "LE" if e.little_endian else "BE", e["e_type"], e["e_machine"],
          "section headers end at", e["e_shoff"] + e["e_shnum"] * e["e_shentsize"])
    print("  sections:", " ".join(s.name for s in e.iter_sections() if s.name))
    print("  segments:", " ".join(s["p_type"] for s in e.iter_segments()))
    print("  interp:", [s.get_interp_name() for s in e.iter_segments() if s["p_type"] == "PT_INTERP"])
    print("  strings:", {w.decode(): b.count(w) for w in (b"tcc_backtrace", b"tcc_state", b"/home/buildozer/aports/main/musl/src/1.2.4")})
```

**Expected:** d27 members in central-directory order: ['d27--sample-gcc.elf', 'd27--sample-tcc.elf']
d27--sample-gcc.elf 108155 be518baa77cde42b0abebe7476b64f1f9e6b6290aee77a0eaa512efaefa6dba7
  magic b'\x7fELF' EI_CLASS 2 EI_DATA 1 e_machine 62
  HCFG at 107776 (379 bytes from end) version=1 key=0xc1 len=367 crc=0x577e10d4
   {'campaign': 'BR27-000', 'domain': 'node-000.day27.example.invalid', 'ipv4': '{target_ip}', 'url': 'https://node-000.day27.example.invalid/api/BR27-000', 'mutex': 'Global\\HuntressBR27_000', ...}
d27--sample-tcc.elf 462379 35388a5def0e464ccce17b3cd3b0719f43bdf49cbff4fb28231b50552bc3c2f9
  magic b'\x7fELF' EI_CLASS 2 EI_DATA 1 e_machine 62
  HCFG at 462000 (379 bytes from end) version=1 key=0xc1 len=367 crc=0x577e10d4
   {... the same object ...}
decoded records byte-for-byte equal: True

### analysis: 8. Reproduce offline

These commands make no Game Master request. They work on a copy (about 0.9 GB in all), so nothing inside challenges/ is touched. They were run as written; afterwards no file under solvers/, tools/, the day-27 attempt folders or challenges/_ledger/ was newer than the scripts (challenges/ is git-ignored, so git status alone would not show a change there). Save the two Python blocks of section 3 and the one below as $W/scripts/d27.py, $W/scripts/fp.py and $W/scripts/replay.py first. The solver repl

```bash
R=~/huntress-ctf
W=/tmp/d27-binary; mkdir -p $W/scripts
cp -R $R/challenges/day-27/binary-reverse-engineering-day-27-compiler-attribution $W/base
cp -R $W/base/time_trial $W/tt; cp -R $W/base/mastery $W/mastery
# by hand: the d27 members, digests, e_machine and the HCFG record (scripts in section 3)
cd $W && $R/.venv/bin/python -I scripts/d27.py base/artifact/evidence.zip
$R/.venv/bin/python -I scripts/fp.py base/artifact/evidence.zip
# the same on the timed variants: tt/artifact/evidence.zip, mastery/artifact/delivery-NN/evidence.zip
```

**Expected:** show a change there).

### analysis: 8. Reproduce offline (command 2)

These commands make no Game Master request. They work on a copy (about 0.9 GB in all), so nothing inside challenges/ is touched. They were run as written; afterwards no file under solvers/, tools/, the day-27 attempt folders or challenges/_ledger/ was newer than the scripts (challenges/ is git-ignored, so git status alone would not show a change there). Save the two Python blocks of section 3 and the one below as $W/scripts/d27.py, $W/scripts/fp.py and $W/scripts/replay.py first. The solver repl

```python
# /tmp/d27-binary/scripts/replay.py  — run: .venv/bin/python -B scripts/replay.py  
import sys, json, time, glob, os
repo, adir = sys.argv[1], sys.argv[2]
sys.path[:0] = [os.path.join(repo, "tools")]
import run
att = json.load(open(os.path.join(adir, "attempt.json")))
paths = sorted(glob.glob(os.path.join(adir, "artifact", "**", "*.zip"), recursive=True))
blobs = [open(p, "rb").read() for p in paths]
solver = run.load_solver(os.path.join(repo, "solvers/binary/evidence.py"))
t = time.time(); got = {}
for n, qs, files, ctx in run.split_sets(att, blobs):
    ctx = dict(ctx, attempt=att)
    ans = solver.solve_set(qs, files, ctx)
    for q in qs:
        v = ans.get(q["qid"])
        got[q["answer_id"]] = v if v is None or isinstance(v, str) else json.dumps(v, separators=(",", ":"))
dt = time.time() - t
key = json.load(open(os.path.join(adir, "key.json")))["answers"]
diff = [k for k in key if got.get(k) != key[k]]
for k in diff: print("DIFF", k, repr(got.get(k))[:200], "| key:", repr(key[k])[:200])
print(f"answered {sum(v is not None for v in got.values())} of {len(got)} in {dt:.2f}s; differ from key.json: {len(diff)}")
```

**Expected:** show a change there).

### analysis: 8. Reproduce offline (command 3)

These commands make no Game Master request. They work on a copy (about 0.9 GB in all), so nothing inside challenges/ is touched. They were run as written; afterwards no file under solvers/, tools/, the day-27 attempt folders or challenges/_ledger/ was newer than the scripts (challenges/ is git-ignored, so git status alone would not show a change there). Save the two Python blocks of section 3 and the one below as $W/scripts/d27.py, $W/scripts/fp.py and $W/scripts/replay.py first. The solver repl

```bash
cd $W
for d in base tt mastery; do
  PYTHONDONTWRITEBYTECODE=1 $R/.venv/bin/python -B scripts/replay.py $R $W/$d 2>$W/$d.stderr
done
# answered 324 of 324 in 1.42s; differ from key.json: 0      (1.39 s on a second run)
# answered 324 of 324 in 3.66s; differ from key.json: 0      (3.52 s)
# answered 3564 of 3564 in 39.63s; differ from key.json: 0   (38.84 s)
```

**Expected:** show a change there).

## Lessons Learned

- The rewording guard cost a second verify pass. The bank pass of a cumulative lane runs
- Untimed submits waited behind clocks in other processes for 5.1 s in total. The bank batch was ready at
- Where the 4.9 s behind Team A's 09:00:10 went (our reading of the local timestamps, not a measured
- The Mastery's run was mostly download. Inside the Mastery's 20.29 s to CORRECT, 12.96 s went to downloading
- Fix packet and helpers. The BASE_OPEN after the first pass made the opener write fixpacket.md and
- The forecast was clean. forecast_timed.py --back 3 (started 09:00:10) laid today's Time Trial contract over 30

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-27/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-27/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
