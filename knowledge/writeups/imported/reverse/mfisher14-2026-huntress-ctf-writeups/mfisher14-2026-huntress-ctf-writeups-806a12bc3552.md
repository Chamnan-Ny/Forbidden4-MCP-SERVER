# Day 25 — Binary Reverse Engineering: "Out of Bounds"

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6BF39B3B6B45DFF6`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-25/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-25/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt / delivery. The attempt (attempt.json) delivers one artifact, evidence.zip (35.7 MB, AES-encrypted, password infected). This is the lane's single cumulative evidence archive: it carries one sample set per day of the event. On Day 25 it holds the Days 1–24 members plus two new ones: d25--sample-vulnerable.jar — 8282 bytes d25--sample-corrected.jar — 8417 bytes Both are ordinary ZIP/JAR containers. Each holds 9 ZIP entries: two directory entries (META-INF/, day25/), the META-INF/MANIFEST.MF, and six .class files under day25/ (vulnerable000*.class or corrected000*.class), including a parse_frame class that is where the vulnerable/corrected difference lives. That the patch is localized there is visible in the sizes: the five non-parse_frame classes differ between the two jars only by the length of the role name repeated in the constant pool (vulnerable is one byte longer than correcte

## Concept

Prompt / delivery. The attempt (attempt.json) delivers one artifact, evidence.zip (35.7 MB, AES-encrypted, password infected). This is the lane's single cumulative evidence archive: it carries one sample set per day of the event. On Day 25 it holds the Days 1–24 members plus two new ones: d25--sample-vulnerable.jar — 8282 bytes d25--sample-corrected.jar — 8417 bytes Both are ordinary ZIP/JAR containers. Each holds 9 ZIP entries: two directory entries (META-INF/, day25/), the META-INF/MANIFEST.MF, and six .class files under day25/ (vulnerable000*.class or corrected000*.class), including a parse_frame class that is where the vulnerable/corrected difference lives. That the patch is localized there is visible in the sizes: the five non-parse_frame classes differ between the two jars only by the length of the role name repeated in the constant pool (vulnerable is one byte longer than correcte

## Objective

Reproduce the documented solution for Day 25 — Binary Reverse Engineering: "Out of Bounds" and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The solve path by hand
- 2. The solve path by hand (command 2)
- 2. The solve path by hand (command 3)
- 7. Reproduce offline

## Tools

python, strings, file

## Phases

### exploitation: 2. The solve path by hand

Everything needed is in the two jars. Here is the whole path from the encrypted archive to each kind of answer, using only Python's stdlib plus pyzipper (for the AES outer zip). Step 0 — open the encrypted archive. The outer evidence.zip is AES, password infected, so stock zipfile fails with "File … is encrypted". Use pyzipper: zf.namelist() returns names in central-directory order, which is exactly the order the _1/_2 questions want. Member 1 is the vulnerable jar, member 2 the corrected jar. S

```python
import pyzipper, re
zf = pyzipper.AESZipFile('artifact/evidence.zip'); zf.setpassword(b'infected')
d25 = [n for n in zf.namelist() if re.search(r'(^|/)d25--', n)]   # central-directory order
# -> ['d25--sample-vulnerable.jar', 'd25--sample-corrected.jar']
```

**Expected:** returns names in central-directory order, which is exactly the order the _1/_2 questions want.

### exploitation: 2. The solve path by hand (command 2)

Everything needed is in the two jars. Here is the whole path from the encrypted archive to each kind of answer, using only Python's stdlib plus pyzipper (for the AES outer zip). Step 0 — open the encrypted archive. The outer evidence.zip is AES, password infected, so stock zipfile fails with "File … is encrypted". Use pyzipper: zf.namelist() returns names in central-directory order, which is exactly the order the _1/_2 questions want. Member 1 is the vulnerable jar, member 2 the corrected jar. S

```python
import hashlib
for i, n in enumerate(d25, 1):
    print(i, hashlib.sha256(zf.read(n)).hexdigest())
```

**Expected:** returns names in central-directory order, which is exactly the order the _1/_2 questions want.

### exploitation: 2. The solve path by hand (command 3)

Everything needed is in the two jars. Here is the whole path from the encrypted archive to each kind of answer, using only Python's stdlib plus pyzipper (for the AES outer zip). Step 0 — open the encrypted archive. The outer evidence.zip is AES, password infected, so stock zipfile fails with "File … is encrypted". Use pyzipper: zf.namelist() returns names in central-directory order, which is exactly the order the _1/_2 questions want. Member 1 is the vulnerable jar, member 2 the corrected jar. S

```python
import io, base64, zlib, json
def decode_hcfg(jar_bytes):
    jz = pyzipper.AESZipFile(io.BytesIO(jar_bytes))
    for cn in jz.namelist():
        if not cn.endswith('.class'):
            continue
        cb = jz.read(cn)
        for m in re.finditer(rb'[A-Za-z0-9+/]{80,}={0,2}', cb):   # Base64 constants >= 80 chars
            dec = base64.b64decode(m.group(0))
            if len(dec) >= 12 and dec[:4] == b'HCFG':
                key  = dec[5]
                plen = int.from_bytes(dec[6:8], 'little')
                crc  = int.from_bytes(dec[8:12], 'little')
                payload = bytes(c ^ key for c in dec[12:12 + plen])
                if zlib.crc32(payload) & 0xffffffff == crc:        # CRC-gated: no false positives
                    return dec[4], key, json.loads(payload.decode())
    return None

for n in d25:
    ver, key, cfg = decode_hcfg(zf.read(n))
    print(n, 'ver', ver, 'xorkey', hex(key), json.dumps(cfg, sort_keys=True))
```

**Expected:** returns names in central-directory order, which is exactly the order the _1/_2 questions want.

### analysis: 7. Reproduce offline

All of the following runs from local files only — no Game Master request, no token. Use the repo venv. Do not run tools/run.py against the saved attempt (even --offline rewrites files inside the attempt folder); copy first if you want to replay the solver. (a) By-hand verification of every d25 answer (this is the exact script used to check this write-up, and it prints values that match key.json): (b) Compare against the banked key: (c) Replay the shipped solver on a copy (never in place — tools/

```bash
cd ~/huntress-ctf/challenges/day-25/binary-reverse-engineering-day-25-synthetic-vulnerability-root-cause
~/huntress-ctf/.venv/bin/python -I - <<'PY'
import pyzipper, io, re, base64, zlib, json, hashlib
zf = pyzipper.AESZipFile('artifact/evidence.zip'); zf.setpassword(b'infected')
d25 = [n for n in zf.namelist() if re.search(r'(^|/)d25--', n)]
for i, n in enumerate(d25, 1):
    print(f"sha256_{i}", hashlib.sha256(zf.read(n)).hexdigest())
def hcfg(jar):
    jz = pyzipper.AESZipFile(io.BytesIO(jar))
    for cn in jz.namelist():
        if cn.endswith('.class'):
            for m in re.finditer(rb'[A-Za-z0-9+/]{80,}={0,2}', jz.read(cn)):
                d = base64.b64decode(m.group(0))
                if d[:4] == b'HCFG':
                    k = d[5]; pl = int.from_bytes(d[6:8],'little'); crc = int.from_bytes(d[8:12],'little')
                    p = bytes(c ^ k for c in d[12:12+pl])
                    if zlib.crc32(p) & 0xffffffff == crc:
                        return d[4], k, json.loads(p.decode())
cfgs = [hcfg(zf.read(n)) for n in d25]
print("formats: jar, jar  (both members are PK/ZIP with .class files)")
print("configs byte-equal:", cfgs[0][2] == cfgs[1][2])
print("common config:", json.dumps({k: cfgs[0][2][k] for k in ('campaign','domain','mutex','url')}))
PY
```

**Expected:** shows the d25 trace quoted in §3 (6 plain from generic.

### analysis: 7. Reproduce offline (command 2)

All of the following runs from local files only — no Game Master request, no token. Use the repo venv. Do not run tools/run.py against the saved attempt (even --offline rewrites files inside the attempt folder); copy first if you want to replay the solver. (a) By-hand verification of every d25 answer (this is the exact script used to check this write-up, and it prints values that match key.json): (b) Compare against the banked key: (c) Replay the shipped solver on a copy (never in place — tools/

```bash
~/huntress-ctf/.venv/bin/python -I -c "import json; k=json.load(open('key.json'))['answers']; print({i:v for i,v in k.items() if i.startswith('d25')})"
```

**Expected:** shows the d25 trace quoted in §3 (6 plain from generic.

### analysis: 7. Reproduce offline (command 3)

All of the following runs from local files only — no Game Master request, no token. Use the repo venv. Do not run tools/run.py against the saved attempt (even --offline rewrites files inside the attempt folder); copy first if you want to replay the solver. (a) By-hand verification of every d25 answer (this is the exact script used to check this write-up, and it prints values that match key.json): (b) Compare against the banked key: (c) Replay the shipped solver on a copy (never in place — tools/

```bash
cp -R ~/huntress-ctf/challenges/day-25/binary-reverse-engineering-day-25-synthetic-vulnerability-root-cause /tmp/d25-binary-replay
cd ~/huntress-ctf
.venv/bin/python tools/preflight.py --replay /tmp/d25-binary-replay --solver solvers/binary/evidence.py
```

**Expected:** shows the d25 trace quoted in §3 (6 plain from generic.

## Lessons Learned

- Open the archive with AES support. Stock zipfile.read() throws "File … is encrypted"; reach for pyzipper (in .venv) and setpassword(b'infected') straight away. Every member of evidence.zip is AES; the inner jars are plain ZIP.
- Central-directory order is the member order. namelist() already returns it; don't re-sort. Member 1 = vulnerable, member 2 = corrected this day, but always take the order from the archive, not from the filename.
- Trust the CRC gate, not string position. Scan all classfiles for Base64 ≥ 80 chars, decode, and accept only a CRC-valid HCFG. Don't assume the first long constant is the config, and don't assume a particular class holds it.
- Check equality before using the "common" value. If a future variant's vulnerable and corrected configs ever differ, the config_* (common) ids must return None, not a guess — that is exactly what generic._patch_diff_common_diverges (row 507) enforces: it detects divergent role-build configs and force
- What to check first next time: confirm the day really is a two-build patch-diff (two role members with vulnerable/corrected in the name), decode both, diff the JSON, then answer. The code already handled all of this; the only morning risk the look-ahead flagged was structural (a harder multi-record

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-25/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-25/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
