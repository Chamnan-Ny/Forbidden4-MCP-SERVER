# Dependency Surface: Day 27, Mobile Android

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D13D4170FC742F80`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-27/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-27/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (all three modes): *"Prove which generated dependency flaw is reachable from an exported mobile surface."* The question. Every mode asks the same single question, once per delivery: For case MOB-27-7540D4374B in package com.huntress.mobile.d27.v7540d4374bc6: Prove which generated dependency flaw is reachable from an exported mobile surface. Submit only the exact backend answer code returned for this case. The case reference and the package name change with each variant. The rest of the sentence stays the same. Answer format (the same for every question in every mode, normalization: exact): What is delivered. Base: one file, dependency_surface.apk (12,704 bytes, sha256 b366fd1d…48213d6df). It is an ordinary zip with six members: AndroidManifest.xml, assets/huntress_puzzle.json, classes.dex and three META-INF/ signing files (FIXTURE-.SF, FIXTURE-.RSA, MANIFEST.MF). Time Trial: one q

## Concept

Prompt (all three modes): *"Prove which generated dependency flaw is reachable from an exported mobile surface."* The question. Every mode asks the same single question, once per delivery: For case MOB-27-7540D4374B in package com.huntress.mobile.d27.v7540d4374bc6: Prove which generated dependency flaw is reachable from an exported mobile surface. Submit only the exact backend answer code returned for this case. The case reference and the package name change with each variant. The rest of the sentence stays the same. Answer format (the same for every question in every mode, normalization: exact): What is delivered. Base: one file, dependency_surface.apk (12,704 bytes, sha256 b366fd1d…48213d6df). It is an ordinary zip with six members: AndroidManifest.xml, assets/huntress_puzzle.json, classes.dex and three META-INF/ signing files (FIXTURE-.SF, FIXTURE-.RSA, MANIFEST.MF). Time Trial: one q

## Objective

Reproduce the documented solution for Dependency Surface: Day 27, Mobile Android and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The task
- 3a. The base and the Time Trial: base64
- 3b. What the rest of the APK holds, and why it is not needed
- 3c. The Mastery: eleven earlier days, one codec each

## Tools

python, strings, file

## Phases

### analysis: 2. The task

Prompt (all three modes): *"Prove which generated dependency flaw is reachable from an exported mobile surface."* The question. Every mode asks the same single question, once per delivery: For case MOB-27-7540D4374B in package com.huntress.mobile.d27.v7540d4374bc6: Prove which generated dependency flaw is reachable from an exported mobile surface. Submit only the exact backend answer code returned for this case. The case reference and the package name change with each variant. The rest of the se

**Expected:** kind: pattern
syntax: ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text

### analysis: 3a. The base and the Time Trial: base64

An APK is a zip. Open it and read the puzzle document: For our variant this prints: The document names its own codec. Decoding data with standard base64 gives a string that matches the answer pattern exactly. That string is the answer. The Time Trial APK has the same shape: codec base64, data QU5TLUE4NEY5MTdBMDU3NkIxM0M=, which decodes to ANS-A84F917A0576B13C (variant-specific).

```bash
cd ~/huntress-ctf
.venv/bin/python -I - <<'PY'
import zipfile, base64, json
z = zipfile.ZipFile("challenges/day-27/mobile-android-day-27-dependency-surface/artifact/dependency_surface.apk")
print(z.namelist())
doc = json.loads(z.read("assets/huntress_puzzle.json").decode("utf-8-sig"))
print(doc)
print(base64.b64decode(doc["data"]).decode())
PY
```

**Expected:** ['AndroidManifest.xml', 'assets/huntress_puzzle.json', 'classes.dex', 'META-INF/FIXTURE-.SF', 'META-INF/FIXTURE-.RSA', 'META-INF/MANIFEST.MF']
{'schema': 'huntress.mobile.puzzle.v1', 'day': 27, 'codec': 'base64', 'data': 'QU5TLTgwMkE5MUMxRkNDQjJGN0U='}
ANS-802A91C1FCCB2F7E

### analysis: 3b. What the rest of the APK holds, and why it is not needed

The prompt describes a mobile security story, and the package plays it out in its manifest and its dex. The manifest is binary XML (AXML), so strings shows only names. The lane's own reader, solvers/mobile-android/apk_facts.py (manifest_facts, built on apk_resources.axml_tree), decodes it with the attribute values, and its _dex_strings reads the dex string table: The output shows the scenario (the values are variant-specific): Manifest: package com.huntress.mobile.d27.v7540d4374bc6, min and targ

```bash
cd ~/huntress-ctf
.venv/bin/python -I - <<'PY'
import sys, zipfile, re
sys.path[:0] = ["solvers/mobile-android", "solvers/common"]   # the lane's own AXML reader
import apk_facts
z = zipfile.ZipFile("challenges/day-27/mobile-android-day-27-dependency-surface/artifact/dependency_surface.apk")
m = apk_facts.manifest_facts(z.read("AndroidManifest.xml"))
print(m["package"], m["min_sdk"], m["target_sdk"], m["permissions"], m["meta"], m["application"])
for c in m["components"]:
    print(c["name"], "exported=%s" % c["exported"], c["filters"])
dex = z.read("classes.dex")
print("ANS- in dex:", re.findall(rb"ANS-[0-9A-F]{16}", dex))
for s in apk_facts._dex_strings(dex):
    if re.search(r"Dependency|legacy|base64|127\.0\.0\.1|getQueryParameter|case_id|loadUrl", s):
        print(s[:100])
PY
```

**Expected:** shows only names.

### analysis: 3c. The Mastery: eleven earlier days, one codec each

Each Mastery delivery is an earlier day's package ("Day 27 Mastery — concept Day NN: " is its application label, read with manifest_facts as in 3b), with a puzzle document in that day's codec. All eleven answers come from the codecs in the table below. The days are read from each document's day field and the concept names from each manifest's label. Two of these need a word more. Caesar here is a byte shift, not a letter shift. Set 3's data is UbgAVEKHKUXYZGLLUDFK with key 20. A must become -, w

```bash
cat > /tmp/d27_hand.py <<'EOF'
import base64, io, json, re, sys, zipfile
ANS = re.compile(rb"ANS-[0-9A-F]{16}")

def decode(doc, apk):
    c, d = doc["codec"], doc.get("data", "")
    if c == "plain":   return d
    if c == "base64":  return base64.b64decode(d).decode()
    if c == "reverse": return d[::-1]
    if c == "xor":     return bytes(b ^ doc["key"] for b in base64.b64decode(d)).decode()
    if c == "caesar":  return bytes((b - doc["key"]) % 256 for b in d.encode()).decode()
    if c == "split":
        parts = list(doc["parts"])
        for n in apk.namelist():                      # fill an empty part from a sibling split
            if n.endswith(".apk"):
                sib = zipfile.ZipFile(io.BytesIO(apk.read(n)))
                for m in sib.namelist():
                    if m.startswith("assets/") and m.endswith(".json") and m != "assets/huntress_puzzle.json":
                        f = json.loads(sib.read(m))
                        parts[f["part_index"]] = f["part"]
        by = [None] * len(parts)
        for i, k in enumerate(doc["order"]):          # the judged by-order reading
            by[k] = parts[i]
        return "".join(by)
    if c == "dynamic":                                # data names a member; the code sits in it in clear
        return ANS.findall(apk.read(d))[0].decode()
    raise SystemExit("codec not handled: " + c)

for path in sys.argv[1:]:
    apk = zipfile.ZipFile(path)
    names = apk.namelist()
    if "base.apk" in names:                           # an .apks split bundle: the document is in base.apk
        holder = zipfile.ZipFile(io.BytesIO(apk.read("base.apk")))
    else:
        holder = apk
    doc = json.loads(holder.read("assets/huntress_puzzle.json").decode("utf-8-sig"))
    print(path.rsplit("/", 1)[-1], doc["day"], doc["codec"], decode(doc, apk if "base.apk" in names else holder))
EOF
D=challenges/day-27/mobile-android-day-27-dependency-surface
.venv/bin/python -I /tmp/d27_hand.py $D/artifact/*.apk $D/time_trial/artifact/*.apk $D/mastery/artifact/delivery-*/*
```

### exploitation: 4. How the solver does it

The lane's entry point is solvers/mobile-android/codec_search.py. tools/verify.py (the base) and tools/run.py (the timed modes) load it. Its solve_set(questions, files, ctx) reads the delivery's members (read_members), solves the APK (_solve), and hands the code to the one question whose format is the ANS- code. It does this per set. Nothing was written for Day 27, and there is no day_patch.py in the lane. The armed export was . The lane's solvers/mobile-android/ and tools/ are the same in the r

Documented artifact:
NOTE mobile set 0: {"answer": "ANS-802A91C1FCCB2F7E", "confidence": "high", "route": "base64",
  "key": "mobile.codec/base64", "seconds": 0.002, ...}

**Expected:** The result is a hit with route base64, confidence high, under the label key mobile.

### analysis: 8. Reproduce offline

Every command here is read-only on the saved attempts and makes no Game Master request. tools/preflight.py --replay is run on copies under /tmp, never on the saved folders. Expected for step 3: base and Time Trial answered 1, the Mastery answered 11; unsure [], missing [] and "equals_key": true for all three; solver seconds about 0.002, 0.002 and 0.014. The replay's solver_stderr field holds the per-set NOTE mobile set N triage lines quoted in section 4.

```bash
cd ~/huntress-ctf
PY=.venv/bin/python
D=challenges/day-27/mobile-android-day-27-dependency-surface

# 0) copy the three saved attempts (the base copy without its timed subfolders)
rm -rf /tmp/d27mob && mkdir -p /tmp/d27mob
cp -R $D /tmp/d27mob/base && rm -rf /tmp/d27mob/base/time_trial /tmp/d27mob/base/mastery
cp -R $D/time_trial /tmp/d27mob/tt
cp -R $D/mastery    /tmp/d27mob/mastery

# 1) check all 13 deliveries against the sha256 values in the three attempt.json files
for a in $D $D/time_trial $D/mastery; do
  $PY -I -c 'import json,sys; [print(x["sha256"], x["filename"]) for x in json.load(open(sys.argv[1]))["artifacts"]]' $a/attempt.json
done > /tmp/d27mob/want.txt
shasum -a 256 $D/artifact/*.apk $D/time_trial/artifact/*.apk $D/mastery/artifact/delivery-*/* |
  awk '{n=split($2,p,"/"); print $1, p[n]}' > /tmp/d27mob/got.txt
diff /tmp/d27mob/want.txt /tmp/d27mob/got.txt && echo "all 13 deliveries match"

# 2) the hand path (section 3c's script; write /tmp/d27_hand.py with its heredoc first):
#    prints one code per delivery, equal to each key.json
$PY -I /tmp/d27_hand.py $D/artifact/*.apk $D/time_trial/artifact/*.apk $D/mastery/artifact/delivery-*/*

# 3) replay each copy with the shipped solver; each prints equals_key true
for d in base tt mastery; do
  echo "== $d"
  $PY -I tools/preflight.py --replay /tmp/d27mob/$d \
      --solver solvers/mobile-android/codec_search.py > /tmp/d27mob/$d.out 2>&1
  grep -E '"(answered|unsure|missing|equals_key|seconds)"' /tmp/d27mob/$d.out
done
```

## Lessons Learned

- Nothing cost time in the solve. The solver's work across all three modes was under 0.05 s.
- The prompt is a story; the answer is in the document. "Dependency flaw", "exported surface",
- Recent folds pay off in the Mastery. The Mastery replays the lane's history. Mastery set 10 was
- What to check first next time: (1) the puzzle document's codec. If the seed accepts it, the

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-27/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-27/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
