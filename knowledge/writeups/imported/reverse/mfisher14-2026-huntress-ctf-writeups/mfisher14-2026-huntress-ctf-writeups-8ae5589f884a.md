# Binary, Day 18: " Flow State" (control flow reconstruction)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6EAB463E36EB9F1E`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-18/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-18/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (the same in all three modes): "Follow the calls and the program tells you its story. Reconstruct the call graph, read the API intent at each edge, and prove no injection hides in the flow." None of the 216 questions asks about a call graph, an API, or injection. The day's new sample does contain that story (see "What else is in the d18 sample" below). The twelve new questions ask the same container facts as every native sample since Day 9. Delivery. One evidence.zip (SHA-256 2e8dcfbe...6c0e6a9dad on the base), an AES-encrypted zip with the password infected, holding 21 members. There is one sample per day from d01 to d18. d03 has a .dll and a .runtimeconfig.json, d15 has a -stripped and a -symbolized ELF, and d16 has a -compact and a -direct WebAssembly module. d06 and d07 are jars, and d08 is a 67 MB ELF. The one new member is d18--variant-000.elf (16,544 bytes). Questions. Ther

## Concept

Prompt (the same in all three modes): "Follow the calls and the program tells you its story. Reconstruct the call graph, read the API intent at each edge, and prove no injection hides in the flow." None of the 216 questions asks about a call graph, an API, or injection. The day's new sample does contain that story (see "What else is in the d18 sample" below). The twelve new questions ask the same container facts as every native sample since Day 9. Delivery. One evidence.zip (SHA-256 2e8dcfbe...6c0e6a9dad on the base), an AES-encrypted zip with the password infected, holding 21 members. There is one sample per day from d01 to d18. d03 has a .dll and a .runtimeconfig.json, d15 has a -stripped and a -symbolized ELF, and d16 has a -compact and a -direct WebAssembly module. d06 and d07 are jars, and d08 is a 67 MB ELF. The one new member is d18--variant-000.elf (16,544 bytes). Questions. Ther

## Objective

Reproduce the documented solution for Binary, Day 18: " Flow State" (control flow reconstruction) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: get the member out
- Step 2: find and decode the HCFG container
- Step 2: find and decode the HCFG container (command 2)
- Step 2: find and decode the HCFG container (command 3)

## Tools

python, strings, file, git

## Phases

### analysis: Step 1: get the member out

The zip is AES-encrypted, so the standard zipfile module cannot read it. Use 7-Zip or pyzipper: The shasum output is d18_artifact_sha256_1. It is the hash of the member, not of evidence.zip. For our base variant it was 00882cd984852d5cc186662a6cb7859c1cf465f7af60349bc5ffe89e3543a98e (variant-specific). file says ELF 64-bit LSB executable, x86-64, ... dynamically linked, ... not stripped. That gives: d18_analysis_format = elf, the judged label for an ELF (binary.format/elf in the seed; ELF and EL

```bash
cd ~/huntress-ctf
mkdir -p /tmp/d18-binary/hand
7zz x -pinfected -o/tmp/d18-binary/hand \
  challenges/day-18/binary-reverse-engineering-day-18-control-flow-reconstruction/artifact/evidence.zip \
  d18--variant-000.elf
shasum -a 256 /tmp/d18-binary/hand/d18--variant-000.elf
file /tmp/d18-binary/hand/d18--variant-000.elf
```

**Expected:** output is d18_artifact_sha256_1.

### exploitation: Step 2: find and decode the HCFG container

Like every native sample since Day 2, the config is stored in the lane's HCFG container: A quick look shows the header: That is version 1, key 0x31, length 0x016f = 367, and CRC 0xd55cf099. The script below finds every literal HCFG, decodes the payload, checks the CRC, checks that the payload is a JSON object, and names the section the record sits in (run it from the repository root): Output for the base variant (values are variant-specific): The remaining eight d18 answers come from this output

```bash
xxd -s 8512 -l 16 /tmp/d18-binary/hand/d18--variant-000.elf
# 00002140: 4843 4647 0131 6f01 99f0 5cd5 4a13 5250  HCFG.1o...\.J.RP
```

**Expected:** shows the header: That is version 1, key 0x31, length 0x016f = 367, and CRC 0xd55cf099.

### exploitation: Step 2: find and decode the HCFG container (command 2)

Like every native sample since Day 2, the config is stored in the lane's HCFG container: A quick look shows the header: That is version 1, key 0x31, length 0x016f = 367, and CRC 0xd55cf099. The script below finds every literal HCFG, decodes the payload, checks the CRC, checks that the payload is a JSON object, and names the section the record sits in (run it from the repository root): Output for the base variant (values are variant-specific): The remaining eight d18 answers come from this output

```bash
cat > /tmp/d18-binary/hcfg.py <<'EOF'
import sys, struct, zlib, json
from elftools.elf.elffile import ELFFile
p = sys.argv[1]
data = open(p, 'rb').read()
f = ELFFile(open(p, 'rb'))
print('class', f.elfclass, 'type', f['e_type'], 'machine', f['e_machine'], 'raw e_machine', struct.unpack_from('<H', data, 18)[0])
off = data.find(b'HCFG')
while off != -1:
    ver, key, ln, crc = data[off+4], data[off+5], *struct.unpack_from('<HI', data, off+6)
    payload = bytes(b ^ key for b in data[off+12:off+12+ln])
    ok = zlib.crc32(payload) == crc
    try:
        obj = json.loads(payload) if ok else None
    except ValueError:
        obj = None
    sec = [s.name for s in f.iter_sections() if s['sh_offset'] <= off < s['sh_offset'] + s['sh_size'] and s['sh_type'] != 'SHT_NOBITS']
    print(f'HCFG at {off} (<REDACTED_FLAG>) in {sec} version={ver} key=<REDACTED_FLAG> len={ln} crc32=<REDACTED_FLAG> crc_ok={ok} json={isinstance(obj, dict)}')
    if isinstance(obj, dict):
        print(json.dumps(obj, indent=1))
    off = data.find(b'HCFG', off + 1)
EOF
.venv/bin/python -I /tmp/d18-binary/hcfg.py /tmp/d18-binary/hand/d18--variant-000.elf
```

**Expected:** shows the header: That is version 1, key 0x31, length 0x016f = 367, and CRC 0xd55cf099.

### exploitation: Step 2: find and decode the HCFG container (command 3)

Like every native sample since Day 2, the config is stored in the lane's HCFG container: A quick look shows the header: That is version 1, key 0x31, length 0x016f = 367, and CRC 0xd55cf099. The script below finds every literal HCFG, decodes the payload, checks the CRC, checks that the payload is a JSON object, and names the section the record sits in (run it from the repository root): Output for the base variant (values are variant-specific): The remaining eight d18 answers come from this output

```text
class 64 type ET_EXEC machine EM_X86_64 raw e_machine 62
HCFG at 8512 (0x2140) in ['.rodata'] version=1 key=0x31 len=367 crc32=0xd55cf099 crc_ok=True json=True
{
 "campaign": "BR18-000",
 "domain": "node-000.day18.example.invalid",
 "ipv4": "{target_ip}",
 "url": "https://node-000.day18.example.invalid/api/BR18-000",
 "mutex": "Global\\HuntressBR18_000",
 ...
}
```

**Expected:** shows the header: That is version 1, key 0x31, length 0x016f = 367, and CRC 0xd55cf099.

### analysis: Step 3: the two reworded families (old samples)

hcfg_storage. Apply the stated rule to each sample's one CRC-valid record. The tokens were the same as Day 17's keys, on every variant: d08, d09, d11, d13: base64. These samples hold no literal HCFG whose payload is CRC-valid JSON (d08 has one CRC-failing HCFG in .text, d09 the two decoys above, d11 and d13 none). The record appears only after decoding a Base64 text. This finds it: On the base the Base64 texts start at 18366768 (d08), 30696 (d09), 368272 (d11) and 560188 (d13), and those are exa

```bash
cat > /tmp/d18-binary/b64hcfg.py <<'EOF'
import sys, re, base64, struct, zlib
data = open(sys.argv[1], 'rb').read()
for m in re.finditer(rb'[A-Za-z0-9+/]{40,}={0,2}', data):
    try:
        raw = base64.b64decode(m.group(0), validate=True)
    except ValueError:
        continue
    if raw[:4] != b'HCFG':
        continue
    key, ln, crc = raw[5], *struct.unpack_from('<HI', raw, 6)
    payload = bytes(b ^ key for b in raw[12:12+ln])
    print(f'base64 text at {m.start()} decodes to HCFG version={raw[4]} key=<REDACTED_FLAG> len={ln} crc_ok={zlib.crc32(payload) == crc}')
EOF
.venv/bin/python -I /tmp/d18-binary/b64hcfg.py /tmp/d18-binary/hand/d09--variant-000.elf
# base64 text at 30696 decodes to HCFG version=1 key=0x51 len=368 crc_ok=True
```

### analysis: Step 3: the two reworded families (old samples) (command 2)

hcfg_storage. Apply the stated rule to each sample's one CRC-valid record. The tokens were the same as Day 17's keys, on every variant: d08, d09, d11, d13: base64. These samples hold no literal HCFG whose payload is CRC-valid JSON (d08 has one CRC-failing HCFG in .text, d09 the two decoys above, d11 and d13 none). The record appears only after decoding a Base64 text. This finds it: On the base the Base64 texts start at 18366768 (d08), 30696 (d09), 368272 (d11) and 560188 (d13), and those are exa

```bash
.venv/bin/python -I -c "
import sys,struct
from elftools.elf.elffile import ELFFile
p=sys.argv[1]; d=open(p,'rb').read(); f=ELFFile(open(p,'rb'))
at=d.find(b'HCFG')
seg=[s for s in f.iter_segments() if s['p_type']=='PT_LOAD' and s['p_offset']<=at<s['p_offset']+s['p_filesz']][0]
va=seg['p_vaddr']+at-seg['p_offset']; print('record VA', hex(va))
t=f.get_section_by_name('.text'); code=t.data()
imm=struct.pack('<Q',va)
for i in range(len(code)-10):
  if code[i] in (0x48,0x49) and 0xb8<=code[i+1]<=0xbf and code[i+2:i+10]==imm: print('movabs at', hex(t['sh_addr']+i), code[i:i+10].hex())
" /tmp/d18-binary/hand/d12--variant-000.elf
# record VA 0x4153f0
# movabs at 0x401167 48b8f053410000000000
```

### analysis: Step 3: the two reworded families (old samples) (command 3)

hcfg_storage. Apply the stated rule to each sample's one CRC-valid record. The tokens were the same as Day 17's keys, on every variant: d08, d09, d11, d13: base64. These samples hold no literal HCFG whose payload is CRC-valid JSON (d08 has one CRC-failing HCFG in .text, d09 the two decoys above, d11 and d13 none). The record appears only after decoding a Base64 text. This finds it: On the base the Base64 texts start at 18366768 (d08), 30696 (d09), 368272 (d11) and 560188 (d13), and those are exa

```bash
cat > /tmp/d18-binary/first_symbol.py <<'EOF'
"""First symbol-table name matching a regex, in the traversal the d02 question states."""
import re, struct, sys

def elf_names(path):
    from elftools.elf.elffile import ELFFile
    f = ELFFile(open(path, 'rb'))
    for sec in f.iter_sections():                 # section-header order
        if sec['sh_type'] == 'SHT_SYMTAB':        # SHT_SYMTAB only, not .dynsym
            for sym in sec.iter_symbols():        # entry order
                yield sym.name

def pe_names(path):
    d = open(path, 'rb').read()
    pe = struct.unpack_from('<I', d, 0x3c)[0]
    ptr, count = struct.unpack_from('<II', d, pe + 4 + 8)   # PointerToSymbolTable, NumberOfSymbols
    strtab = ptr + 18 * count
    i = 0
    while i < count:
        rec = d[ptr + 18 * i: ptr + 18 * (i + 1)]
        if rec[:4] == b'\0\0\0\0':                 # long name: offset into the COFF string table
            off = struct.unpack_from('<I', rec, 4)[0]
            name = d[strtab + off: d.index(b'\0', strtab + off)]
        else:
            name = rec[:8].rstrip(b'\0')
        yield name.decode('latin-1')
        i += 1 + rec[17]                           # skip auxiliary records

path, pattern = sys.argv[1], re.compile(sys.argv[2])
names = elf_names(path) if open(path, 'rb').read(4) == b'\x7fELF' else pe_names(path)
print(next((n for n in names if n and pattern.search(n)), 'none'))
EOF
.venv/bin/python -I /tmp/d18-binary/first_symbol.py /tmp/d18-binary/hand/d02--variant-000.elf 'DiscoveryEngine.*score'
# _ZNK15DiscoveryEngine5scoreEPKc
.venv/bin/python -I /tmp/d18-binary/first_symbol.py /tmp/d18-binary/hand/d02--variant-000.elf 'ZTI.*DiscoveryEngine'
# _ZTI15DiscoveryEngine
```

### analysis: What else is in the d18 sample (not asked)

The symbol table and strings show a gfortran program: imports _gfortran_select_string, _gfortran_get_environment_variable_i4 and others from libgfortran.so.5, the source name variant-000.f90, local functions event_failure.0, event_sandbox.1, event_decoy.2, event_success.3 and MAIN, and objects jumptable.0.5, options.4.6 and encoded_config.4. The strings also hold HUNTRESS_HOST_MODEL, analysis, sandbox, workstation, and a dynamic-trace template: So the "call graph" and "no injection" of the promp

**Expected:** {"schema":"huntress.binary.dynamic_trace.v1","branch":" ... ,"campaign":"BR18-000","family":"fortran_indirect_flow_trace","effects":"modeled_process_access_no_injection","network":"none"}

### analysis: 7. Reproduce offline

These commands send no Game Master request. Run everything on a copy: tools/preflight.py --replay reads the attempt folder, and tools/run.py would write into it. Each line is: questions, answered, unsure ids, missing ids, equal to key.json, seconds. The JSON also carries the solver's stderr under solver_stderr; its [generic d18] lines show the sample, header, container and cross-check described above. The .exe symbol forms can be checked on their own with the catalog's command line:

```bash
cd ~/huntress-ctf
mkdir -p /tmp/d18-binary/day-18
cp -R challenges/day-18/binary-reverse-engineering-day-18-control-flow-reconstruction /tmp/d18-binary/day-18/

# base, Time Trial and Mastery: replay the shipped solver against each saved key.json
for d in "" /time_trial /mastery; do
  .venv/bin/python tools/preflight.py \
    --replay "/tmp/d18-binary/day-18/binary-reverse-engineering-day-18-control-flow-reconstruction$d" \
    --solver solvers/binary/evidence.py 2>/dev/null |
  .venv/bin/python -c 'import json,sys; r=json.load(sys.stdin); print(r["questions"], r["answered"], r["unsure"], r["missing"], r["equals_key"], r["seconds"])'
done
# 216 216 [] [] True 0.804
# 216 216 [] [] True 0.816
# 864 864 [] [] True 3.099
```

**Expected:** show the sample, header, container and cross-check described above.

### analysis: 7. Reproduce offline (command 2)

These commands send no Game Master request. Run everything on a copy: tools/preflight.py --replay reads the attempt folder, and tools/run.py would write into it. Each line is: questions, answered, unsure ids, missing ids, equal to key.json, seconds. The JSON also carries the solver's stderr under solver_stderr; its [generic d18] lines show the sample, header, container and cross-check described above. The .exe symbol forms can be checked on their own with the catalog's command line:

```bash
7zz x -pinfected -o/tmp/d18-binary/m2 \
  /tmp/d18-binary/day-18/binary-reverse-engineering-day-18-control-flow-reconstruction/mastery/artifact/delivery-02/evidence.zip \
  d02--variant-000.exe
.venv/bin/python solvers/binary/field_catalog.py /tmp/d18-binary/m2/d02--variant-000.exe mangled_score_symbol typeinfo_symbol
#   mangled_score_symbol = '.text$_ZNK15DiscoveryEngine5scoreEPKc'
#   typeinfo_symbol = '.rdata$_ZTI15DiscoveryEngine'
```

**Expected:** show the sample, header, container and cross-check described above.

## Lessons Learned

- The look-ahead's main bet held. docs/retro/day-18/predictions-binary.md, scenario S15 (p .45): "d18: a
- qdiff's "8 CHANGED" was against Day 17's 09:00 base, not against the last judged text. Day 17's saved
- The prompt is not the questions. The prompt talks about call graphs and injection, and the questions are
- hcfg_offset is a file offset. The symbol table offers a tempting 0x402140, but the judged answer is
- A CRC check alone does not find the record. A zero-length HCFG decoy carries CRC 0, the CRC-32 of an empty
- members/ is not the whole delivery. tools/unpack.py skipped d08--variant-000.elf (67,264,576 bytes,
- The base's 5.2 s wait was the governor holding an untimed submit while two other lanes' clocks ran. It is
- After the day: notes.md says that solvers/binary/mk_judged_syntax.py --write is due before the next

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-18/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-18/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
