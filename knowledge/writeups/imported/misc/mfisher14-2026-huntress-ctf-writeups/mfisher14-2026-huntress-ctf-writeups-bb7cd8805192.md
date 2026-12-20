# Warmups - Day 31 - "One More Thing" (lane: warmups)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0C5D9301A612932C`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-31/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-31/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (all three modes): *"Thirty-two, a little pressure, then sixty-four. Unpack that thought."* Delivery. Base and Time Trial each deliver a single file, blob.txt, one short line of text. The base blob.txt is 196 bytes (SHA-256 0d96...5227); the Time Trial's is a different variant (SHA-256 7b85...9548). Mastery delivers one zip, warmups-day-31-mastery.zip (SHA-256 9eca...55fc), which is not encrypted. It holds 153 files, blob-01.txt through blob-153.txt - one blob per task. There is a single delivery for the whole Mastery, and the question for set *N* names blob-NN.txt. Questions and answer format. Every mode asks the same single question, under answer id message (base and Time Trial) or setN.message (Mastery, 153 of them). The question text is identical for all 153 Mastery sets, so it is one family, not 153 different questions: Decode the assigned blob completely. What exact answer s

## Concept

Prompt (all three modes): *"Thirty-two, a little pressure, then sixty-four. Unpack that thought."* Delivery. Base and Time Trial each deliver a single file, blob.txt, one short line of text. The base blob.txt is 196 bytes (SHA-256 0d96...5227); the Time Trial's is a different variant (SHA-256 7b85...9548). Mastery delivers one zip, warmups-day-31-mastery.zip (SHA-256 9eca...55fc), which is not encrypted. It holds 153 files, blob-01.txt through blob-153.txt - one blob per task. There is a single delivery for the whole Mastery, and the question for set *N* names blob-NN.txt. Questions and answer format. Every mode asks the same single question, under answer id message (base and Time Trial) or setN.message (Mastery, 153 of them). The question text is identical for all 153 Mastery sets, so it is one family, not 153 different questions: Decode the assigned blob completely. What exact answer s

## Objective

Reproduce the documented solution for Warmups - Day 31 - "One More Thing" (lane: warmups) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2.1 Base and Time Trial - one whole-blob chain
- 2.2 Mastery - one numbered record per earlier day's encoding
- 2.2 Mastery - one numbered record per earlier day's encoding (command 2)
- 3. How the solver does it

## Tools

python, file

## Phases

### analysis: 2.1 Base and Time Trial - one whole-blob chain

The riddle is the recipe, read as the encoder's order: "Thirty-two"* - Base32 "a little pressure"* - compression (gzip) "then sixty-four"* - Base64 "Unpack that thought"* - reverse it all So the message was Base32-encoded, then gzipped, then Base64-encoded. To decode you peel the layers in the opposite order: Base64 decode, gunzip, Base32 decode. The base blob.txt begins H4sIAAAA.... H4sI is the tell-tale start of Base64-of-gzip: decoding that Base64 gives bytes 1f 8b 08 00..., the gzip magic. T

```bash
cd challenges/day-31/warmups-day-31
python3 -  bytes, start 1f8b
print("gzip magic:", stage1[:4].hex())  # 1f8b0800
stage2 = gzip.decompress(stage1)        # "a little pressure" -> Base32 text
print(repr(stage2[:40]))                # b'JZUWGZJAO5XXE2ZAMRSWG33ENFXGOIDU...'
stage3 = base64.b32decode(stage2)       # "thirty-two"
print(stage3.decode())
PY
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: quick-piano-fern-76

### analysis: 2.2 Mastery - one numbered record per earlier day's encoding

The Mastery blobs are a different shape, and this is the one thing the base and Time Trial do not show. Each blob-NN.txt is a numbered, tab-separated list of fragments: Each line is one fragment of the same message, and record *K* is encoded with Day K's own encoding scheme. Day 31's Mastery carries records 01 through 31 - one per day of the whole event, a cumulative "greatest hits". Decode each record by its day's method and concatenate in line order: Records 01-09 already spell "Nice work deco

```bash
cd challenges/day-31/warmups-day-31/mastery
python3 - <<'PY'
import zipfile
z = zipfile.ZipFile("artifact/warmups-day-31-mastery.zip")
for line in z.read("blob-01.txt").decode().splitlines()[:9]:
    print(repr(line))
PY
```

**Expected:** show.

### analysis: 2.2 Mastery - one numbered record per earlier day's encoding (command 2)

The Mastery blobs are a different shape, and this is the one thing the base and Time Trial do not show. Each blob-NN.txt is a numbered, tab-separated list of fragments: Each line is one fragment of the same message, and record *K* is encoded with Day K's own encoding scheme. Day 31's Mastery carries records 01 through 31 - one per day of the whole event, a cumulative "greatest hits". Decode each record by its day's method and concatenate in line order: Records 01-09 already spell "Nice work deco

Documented artifact:
'01\tTmlj'
'02\tr j'
'03\t6f726b20'
'04\t01100100 01100101 01100011'
'05\t111 100 105 110'
'06\t147 040 164'
'07\t%68%69%73%20'
'08\t&#119;&#97;&#114;'
'09\t"\\u006d\\u0075\\u0070\\u0021"'

**Expected:** show.

### exploitation: 3. How the solver does it

File: solvers/warmups/crib_decode.py (entry points solve_set and solve_blob). It wraps the layered decoder layered_decode.py and a large family of strict/format readers (formats_more.py with formats_tables.py, esolang*.py, byte_order.py, lossy_codes.py, lossy_ciphers.py, fractionated_morse.py, subst_fill.py, and the shared solvers/common/unwrap.py envelope walker). Generic machinery (nothing Day-31-specific). solve_blob(data, budget, day, retry) runs a bounded search over compositions of decoder

**Expected:** ('quick-piano-fern-76', [['b64', 'compress', 'b32']],
 'Nice work decoding this warmup! To solve, submit this exact answer ... quick-piano-fern-76')

### analysis: 7. Reproduce offline

Never run the live runner (tools/run.py, even --offline) directly on a saved attempt - it rewrites files inside the folder. Work on a copy. Decode the base blob by hand (no solver), to see the three layers: Confirm the Mastery record shape (one fragment per day, concatenated): The full-solver replay (section 3) is the authoritative check: all three modes return exactly key.json with nothing unsure, base and Time Trial in ~0.007 s and the 153-set Mastery in ~0.53 s.

```bash
cd ~/huntress-ctf

# 1) Copy the saved attempt tree into a day-NN// shape under /tmp
WORK=/tmp/wu31
rm -rf "$WORK"; mkdir -p "$WORK/day-31"
cp -R challenges/day-31/warmups-day-31 "$WORK/day-31/"

# 2) Replay each mode offline against the shipped solver (no Game Master calls).
#    Each prints equals_key: true, nothing unsure, nothing missing.
.venv/bin/python tools/preflight.py --replay "$WORK/day-31/warmups-day-31" \
    --solver solvers/warmups/crib_decode.py
.venv/bin/python tools/preflight.py --replay "$WORK/day-31/warmups-day-31/time_trial" \
    --solver solvers/warmups/crib_decode.py
.venv/bin/python tools/preflight.py --replay "$WORK/day-31/warmups-day-31/mastery" \
    --solver solvers/warmups/crib_decode.py
```

**Expected:** return exactly key.

### analysis: 7. Reproduce offline (command 2)

Never run the live runner (tools/run.py, even --offline) directly on a saved attempt - it rewrites files inside the folder. Work on a copy. Decode the base blob by hand (no solver), to see the three layers: Confirm the Mastery record shape (one fragment per day, concatenated): The full-solver replay (section 3) is the authoritative check: all three modes return exactly key.json with nothing unsure, base and Time Trial in ~0.007 s and the 153-set Mastery in ~0.53 s.

```bash
.venv/bin/python -I -  gunzip -> b32
print(msg.decode())            # ...: quick-piano-fern-76  (variant-specific)
print("slug:", msg.decode().split(": ")[-1].strip())
PY
```

**Expected:** return exactly key.

### analysis: 7. Reproduce offline (command 3)

Never run the live runner (tools/run.py, even --offline) directly on a saved attempt - it rewrites files inside the folder. Work on a copy. Decode the base blob by hand (no solver), to see the three layers: Confirm the Mastery record shape (one fragment per day, concatenated): The full-solver replay (section 3) is the authoritative check: all three modes return exactly key.json with nothing unsure, base and Time Trial in ~0.007 s and the 153-set Mastery in ~0.53 s.

```bash
.venv/bin/python -I - <<'PY'
import zipfile, base64, gzip, codecs, urllib.parse, html
z = zipfile.ZipFile(
    "challenges/day-31/warmups-day-31/mastery/artifact/warmups-day-31-mastery.zip")
recs = dict(l.split("\t", 1) for l in z.read("blob-01.txt").decode().splitlines())
parts = [
    base64.b64decode(recs["01"] + "=" * (-len(recs["01"]) % 4)).decode(),  # base64
    codecs.decode(recs["02"], "rot13"),                                    # rot13
    bytes.fromhex(recs["03"]).decode(),                                    # hex
    "".join(chr(int(b, 2)) for b in recs["04"].split()),                   # binary
    "".join(chr(int(b, 10)) for b in recs["05"].split()),                  # decimal
    "".join(chr(int(b, 8)) for b in recs["06"].split()),                   # octal
    urllib.parse.unquote(recs["07"]),                                      # url %XX
    html.unescape(recs["08"]),                                             # html &#NN;
    recs["09"].strip('"').encode().decode("unicode_escape"),               # \uXXXX
]
print(repr("".join(parts)))   # 'Nice work decoding this warmup!'
PY
```

**Expected:** return exactly key.

## Lessons Learned

- The riddle is the whole trick, and it is deliberately back-to-front.
- "a little pressure" = compression. Easy to overlook as flavour text; it is
- Mastery looks like a different challenge but is not. Seeing
- What to check first next time: (1) read the prompt as an encode recipe and

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-31/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-31/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
