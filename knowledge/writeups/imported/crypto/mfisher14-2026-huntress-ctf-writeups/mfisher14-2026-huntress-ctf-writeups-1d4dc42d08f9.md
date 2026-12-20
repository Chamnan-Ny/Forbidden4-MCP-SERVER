# Crystal Clear: Day 13, Binary lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-834740647421D7BD`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-13/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-13/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, verbatim (the same in all three modes): Crystal compiles to native code with a distinctive shine. Fingerprint the runtime, then follow the DNS labels — this one has somewhere it wants to resolve. One file is delivered, evidence.zip (32,241,637 bytes on the base; its SHA-256 1aea8fe5…0efa2902 is specific to our variant; zip comment huntress:day13-single). It is an AES-encrypted zip with the password infected; 7-Zip and pyzipper read it. The lane is cumulative, so the zip holds one sample per day so far, fourteen members in all. Thirteen are Day 12's member names with the same sizes (drift.md: "1 members new, 0 gone, 13 kept (0 of them changed size)"):

## Concept

The prompt, verbatim (the same in all three modes): Crystal compiles to native code with a distinctive shine. Fingerprint the runtime, then follow the DNS labels — this one has somewhere it wants to resolve. One file is delivered, evidence.zip (32,241,637 bytes on the base; its SHA-256 1aea8fe5…0efa2902 is specific to our variant; zip comment huntress:day13-single). It is an AES-encrypted zip with the password infected; 7-Zip and pyzipper read it. The lane is cumulative, so the zip holds one sample per day so far, fourteen members in all. Thirteen are Day 12's member names with the same sizes (drift.md: "1 members new, 0 gone, 13 kept (0 of them changed size)"):

## Objective

Reproduce the documented solution for Crystal Clear: Day 13, Binary lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, objdump, strings, file

## Phases

### exploitation: 3. The solve path by hand

Everything below was run on a copy of the base delivery. Values shown are from our variant unless the text says otherwise. Unpack and hash. Unpack from artifact/, not from the opener's unpacked view: members/.notes.txt says the 67 MB d08 sample is over the unpacker's limit and only the first 600 of the d07 jar's 3,134 members are written there. Header fields (format, architecture, machine). 7f 45 4c 46 is \x7fELF, byte 4 (02) says 64-bit, byte 5 (01) little-endian, and the 16-bit e_machine at of

```bash
REPO=~/huntress-ctf
ID=binary-reverse-engineering-day-13-crystal-dns-configuration
W=/tmp/d13-binary
mkdir -p "$W/unz" "$W/day-13"
7zz x -pinfected -o"$W/unz" "$REPO/challenges/day-13/$ID/artifact/evidence.zip" d13--variant-000.elf
cd "$W/unz"
shasum -a 256 d13--variant-000.elf     # d13_artifact_sha256_1: 6d141b21…d754e0df (variant-specific)
```

**Expected:** shown are from our variant unless the text says otherwise.

### exploitation: 3. The solve path by hand (command 2)

Everything below was run on a copy of the base delivery. Values shown are from our variant unless the text says otherwise. Unpack and hash. Unpack from artifact/, not from the opener's unpacked view: members/.notes.txt says the 67 MB d08 sample is over the unpacker's limit and only the first 600 of the d07 jar's 3,134 members are written there. Header fields (format, architecture, machine). 7f 45 4c 46 is \x7fELF, byte 4 (02) says 64-bit, byte 5 (01) little-endian, and the 16-bit e_machine at of

```bash
file d13--variant-000.elf
# ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked,
#   interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 3.2.0, not stripped
xxd -l 20 d13--variant-000.elf
# 00000000: 7f45 4c46 0201 0100 0000 0000 0000 0000  .ELF............
# 00000010: 0200 3e00                                ..>.
```

**Expected:** shown are from our variant unless the text says otherwise.

### exploitation: 3. The solve path by hand (command 3)

Everything below was run on a copy of the base delivery. Values shown are from our variant unless the text says otherwise. Unpack and hash. Unpack from artifact/, not from the opener's unpacked view: members/.notes.txt says the 67 MB d08 sample is over the unpacker's limit and only the first 600 of the d07 jar's 3,134 members are written there. Header fields (format, architecture, machine). 7f 45 4c 46 is \x7fELF, byte 4 (02) says 64-bit, byte 5 (01) little-endian, and the 16-bit e_machine at of

```bash
nm d13--variant-000.elf | grep -c 'Crystal::'          # 133
nm d13--variant-000.elf | grep -E ' __crystal_|GC_init$'
# 000000000045cf20 T GC_init
# 000000000040a890 t __crystal_personality
# 000000000040ab60 t __crystal_raise
# 000000000040abb0 t __crystal_raise_cast_failed
# 000000000040aba0 t __crystal_raise_overflow
# 000000000049d790 d __crystal_type_id_to_class_name_map
strings -a d13--variant-000.elf | grep CRYSTAL_
# CRYSTAL_LOAD_DEBUG_INFO
# CRYSTAL_CALLSTACK_FULL_INFO
nm d13--variant-000.elf | grep -E ' \*(decode_config|evaluate)'
# 000000000043f6c0 t *decode_config:String
# 000000000043f5b0 t *evaluate:BehaviorResult
```

**Expected:** shown are from our variant unless the text says otherwise.

### analysis: 8. Reproduce offline

These commands make no Game Master request. They work on a copy, because the tools write into the attempt folder they are given (--replay itself left the copy as it was: the checksums of its files before and after were the same). tools/preflight.py --replay needs the copy to sit under a day-NN// path, or a --solver argument; both are given here. The members/ folder (the opener's unpacked view) is not needed. The columns are questions, answered, the unsure ids, whether the answers equal the key,

```bash
REPO=~/huntress-ctf
ID=binary-reverse-engineering-day-13-crystal-dns-configuration
W=/tmp/d13-binary
mkdir -p "$W/day-13"
rsync -a --exclude members "$REPO/challenges/day-13/$ID/" "$W/day-13/$ID/"
cd "$REPO"
export PYTHONDONTWRITEBYTECODE=1        # no __pycache__ written into the repo
for d in "" /time_trial /mastery; do
  .venv/bin/python tools/preflight.py --replay "$W/day-13/$ID$d" --solver solvers/binary/evidence.py 2>/dev/null |
    .venv/bin/python -c 'import json,sys; j=json.load(sys.stdin); print(j["questions"], j["answered"], j["unsure"], j["equals_key"], j["seconds"])'
done
# 130 130 [] True 0.664
# 130 130 [] True 0.612
# 390 390 [] True 1.777
```

### analysis: 8. Reproduce offline (command 2)

These commands make no Game Master request. They work on a copy, because the tools write into the attempt folder they are given (--replay itself left the copy as it was: the checksums of its files before and after were the same). tools/preflight.py --replay needs the copy to sit under a day-NN// path, or a --solver argument; both are given here. The members/ folder (the opener's unpacked view) is not needed. The columns are questions, answered, the unsure ids, whether the answers equal the key,

```bash
.venv/bin/python solvers/binary/generic.py "$W/unz/d13--variant-000.elf"
#   header: kind=elf container=elf bits=64 endianness=little cpu=x86-64 machine_id=0x3e elf_type=exec
#   config: HCFG at 0x0 version=1 key=0x91 crc32=0xa69b7e61 crc_ok=True members=campaign,domain,ipv4,url,…
#   cross-check: campaign day 13 matches prefix d13; key 0x91 matches 0x11+0x10*(13-5)+0=0x91 (the relation since d07)
#   facts: toolchain_markers={"crystal":["CRYSTAL_","Crystal::"]}
.venv/bin/python solvers/binary/field_catalog.py "$W/unz/d13--variant-000.elf" \
  analysis_hcfg_offset hcfg_size hcfg_section_name hcfg_virtual_address
#   analysis_hcfg_offset = unsure binary.hcfg_offset/base64+d13 [('b64_file_offset', '560188')]
#   hcfg_size = unsure binary.hcfg_size/base64 [('header_and_payload', '380')]
#   hcfg_section_name = unsure binary.hcfg_section_name/elf [('section_name', '.rodata')]
#   hcfg_virtual_address = unsure binary.hcfg_virtual_address/elf [('container_vaddr:hex', '0x488c3c'), ('container_vaddr', '4754492')]
```

### analysis: 8. Reproduce offline (command 3)

These commands make no Game Master request. They work on a copy, because the tools write into the attempt folder they are given (--replay itself left the copy as it was: the checksums of its files before and after were the same). tools/preflight.py --replay needs the copy to sit under a day-NN// path, or a --solver argument; both are given here. The members/ folder (the opener's unpacked view) is not needed. The columns are questions, answered, the unsure ids, whether the answers equal the key,

```bash
.venv/bin/python -c "
import sys, json, time, io, contextlib
sys.path[:0] = ['solvers/binary', 'solvers/common', 'tools']
import evidence
att = json.load(open(sys.argv[1] + '/attempt.json'))
key = json.load(open(sys.argv[1] + '/key.json'))['answers']
qs = [dict(q, qid=q['id'], answer_id=q['id'], member=None) for q in att['questions'] if q['id'].startswith('d13')]
files = {'d13--variant-000.elf': open(sys.argv[2], 'rb').read()}
for _ in range(2):
    t = time.perf_counter()
    with contextlib.redirect_stderr(io.StringIO()):
        out = evidence.solve_set(qs, files, {'set': 1, 'delivery_name': 'evidence.zip', 'delivery': b'', 'attempt': att})
    print(round((time.perf_counter() - t) * 1000, 1), 'ms', len(out), all(out[q['id']] == key[q['id']] for q in qs))
" "$W/day-13/$ID" "$W/unz/d13--variant-000.elf"
# 49.3 ms 10 True
# 17.6 ms 10 True
```

## Lessons Learned

- There was no dead end. The base's batch was answered at 09:00:07.64 and the lane's first clock request
- The look-ahead rule built for Day 12 paid on Day 13. Package B2 (row 215) was a bet that a later sample
- The one measurable loss was 2.55 s of waiting on the base. Binary's answers were ready at 09:00:04.42. The
- field_catalog.py on the command line predicts the wrong thing for this sample. It passes no answer
- Nobody read the sample on the morning, and the triage does not name the stored form. notes.md says so
- The route had no fresh variant again, for the third day running. Both starts said
- Open, not tested today: a PE build of the d13 sample. The judged shape requires an ELF, and the base
- Five critical GM CONTRACT CHANGED timed guidance alerts between 09:00:06 and 09:00:11 were not a fault.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-13/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-13/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
