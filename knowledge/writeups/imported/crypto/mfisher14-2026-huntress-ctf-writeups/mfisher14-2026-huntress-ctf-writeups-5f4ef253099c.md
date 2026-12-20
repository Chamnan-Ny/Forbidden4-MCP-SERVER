# Protocol Reconstruction — Day 28, Mobile Android

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7BE03A55FC19F00B`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-28/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-28/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Mobile Android always asks one question, answer, whose format is fixed: The base question (from attempt.json): For case MOB-28-3EBDABD670 in package com.huntress.mobile.d28.v3ebdabd670ad: Reconstruct the app-to-backend protocol and preserve nonce and ordering semantics. Submit only the exact backend answer code returned for this case. The delivery is a small, signed APK (protocol_reconstruction.apk, SHA-256 1146daec…). Its six members are the lane's usual fixture shape: The answer always lives behind assets/huntress_puzzle.json, a one-line document whose codec field names how the 20-character ANS- code is hidden. The three modes carried two different codecs: base — {"schema":"huntress.mobile.puzzle.v1","day":28,"codec":"packet","data":"4841…4311"} — the new "protocol" codec, where data is a hex-encoded framed packet. Time Trial and every Mastery set — {"schema":"huntress.mobile.puzzle.v2

## Concept

The Time Trial and Mastery documents have no data field. The code is produced by the app's own code: classes.dex contains the string literal ANS- but not the finished 16-hex code. A method in the dex references that literal and assembles the 16 hex digits from a constant seed run through a chain of static long/int transforms; the dex also carries many identically-shaped *decoy* methods that the real chain never calls. To get the code by hand you have to actually execute the one method that touches the ANS- literal — you cannot read it out. That is the whole point of the analysis codec (it debuted on Day 23 as "Hook, Line, and Signal"): the "real instrumentation signal" is the chain that runs

## Objective

Reproduce the documented solution for Protocol Reconstruction — Day 28, Mobile Android and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- 2. The base, by hand: the `packet` codec
- 2. The base, by hand: the `packet` codec (command 2)
- 3. The timed modes, by hand: the `analysis` codec

## Tools

python

## Phases

### analysis: 1. The task

Mobile Android always asks one question, answer, whose format is fixed: The base question (from attempt.json): For case MOB-28-3EBDABD670 in package com.huntress.mobile.d28.v3ebdabd670ad: Reconstruct the app-to-backend protocol and preserve nonce and ordering semantics. Submit only the exact backend answer code returned for this case. The delivery is a small, signed APK (protocol_reconstruction.apk, SHA-256 1146daec…). Its six members are the lane's usual fixture shape: The answer always lives b

```text
AndroidManifest.xml            3512
assets/huntress_puzzle.json     122
classes.dex                    2596
META-INF/FIXTURE-.SF            422
META-INF/FIXTURE-.RSA          1367
META-INF/MANIFEST.MF            298
```

**Expected:** kind:   pattern
syntax: ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text

### analysis: 2. The base, by hand: the `packet` codec

Pull the puzzle document and decode data from hex: The decoded bytes are a little framed protocol message, not a bare code — which is exactly what the prompt ("reconstruct the app-to-backend protocol") is hinting at: So the framing is a 2-byte magic HA, a 1-byte length (0x14 = 20, the length of an ANS- code), the 20-byte payload, and a 1-byte trailer 0x11. The answer is the payload with the header and trailer stripped: ANS-601D3906BB5885AC (variant-specific). A person who did not spot the framin

```bash
python3 - <<'PY'
import zipfile, json
z = zipfile.ZipFile("artifact/protocol_reconstruction.apk")
d = json.loads(z.read("assets/huntress_puzzle.json"))
print(d["codec"])                 # packet
b = bytes.fromhex(d["data"])
print(b)                          # b'HA\x14ANS-601D3906BB5885AC\x11'
print("len byte:", b[2])          # 20 (0x14)
print("payload :", b[3:3+b[2]])   # b'ANS-601D3906BB5885AC'
print("trailer :", b[3+b[2]:])    # b'\x11'
PY
```

### analysis: 2. The base, by hand: the `packet` codec (command 2)

Pull the puzzle document and decode data from hex: The decoded bytes are a little framed protocol message, not a bare code — which is exactly what the prompt ("reconstruct the app-to-backend protocol") is hinting at: So the framing is a 2-byte magic HA, a 1-byte length (0x14 = 20, the length of an ANS- code), the 20-byte payload, and a 1-byte trailer 0x11. The answer is the payload with the header and trailer stripped: ANS-601D3906BB5885AC (variant-specific). A person who did not spot the framin

Documented artifact:
48 41 | 14 | 41 4e 53 2d … 43 | 11
 H  A |len=20|   payload (20)   | trailer

### analysis: 3. The timed modes, by hand: the `analysis` codec

The Time Trial and Mastery documents have no data field. The code is produced by the app's own code: classes.dex contains the string literal ANS- but not the finished 16-hex code. A method in the dex references that literal and assembles the 16 hex digits from a constant seed run through a chain of static long/int transforms; the dex also carries many identically-shaped *decoy* methods that the real chain never calls. To get the code by hand you have to actually execute the one method that touch

```bash
python3 - <<'PY'
import zipfile, re
z = zipfile.ZipFile("time_trial/artifact/protocol_reconstruction_time_trial.apk")
dex = z.read("classes.dex")
print(b"ANS-" in dex)                               # True  (the literal prefix is present)
print(re.findall(rb"ANS-[0-9A-F]{16}", dex))        # []    (the full code is NOT in clear)
PY
```

### analysis: 3. The timed modes, by hand: the `analysis` codec (command 2)

The Time Trial and Mastery documents have no data field. The code is produced by the app's own code: classes.dex contains the string literal ANS- but not the finished 16-hex code. A method in the dex references that literal and assembles the 16 hex digits from a constant seed run through a chain of static long/int transforms; the dex also carries many identically-shaped *decoy* methods that the real chain never calls. To get the code by hand you have to actually execute the one method that touch

```bash
.venv/bin/python -I -c '
import sys, zipfile; sys.path.insert(0,"solvers/mobile-android")
import dex_chain_codec as dcc
z = zipfile.ZipFile("time_trial/artifact/protocol_reconstruction_time_trial.apk")
files = {"assets/huntress_puzzle.json": z.read("assets/huntress_puzzle.json"),
         "classes.dex": z.read("classes.dex")}
print(dcc.is_analysis(files))      # True
print(dcc.recover(files))          # ANS-195095C38146A010  (variant-specific)
'
```

### exploitation: 4. How the solver does it

The lane solver is solvers/mobile-android/codec_search.py, exposing solve_set(questions, files, ctx). It is seven-plus modules; two paths mattered on Day 28. The base (packet). codec_search.py does not know a codec named packet — it has never been judged — so it falls through to its bounded, fails-closed reversible-transform search. On this document the search tries hex-decoding data, finds the ANS-[0-9A-F]{16} shape embedded in a larger blob, and *unwraps* (strips) the surrounding framing bytes

Documented artifact:
NOTE mobile set 0: {"answer": "ANS-601D3906BB5885AC", "confidence": "medium",
  "route": "search:hex>unwrapped", "key": "mobile.codec/packet", "seconds": 0.033, ...}

**Expected:** returns the code unsure under key mobile.

### analysis: 8. Reproduce offline

Work on a copy — tools/run.py (even --offline) and probes rewrite files inside an attempt folder. Note: replaying the base today returns the code plain (not unsure) because the morning's accepted mobile.codec/packet probe is already in challenges/_ledger/mobile.jsonl. To see the original unsure behaviour you would have to remove that ledger row.

```bash
cd ~/huntress-ctf
BASE=challenges/day-28/mobile-android-day-28-protocol-reconstruction
cp -R "$BASE" /tmp/d28-mobile

# Base: decode the packet frame by hand
.venv/bin/python -I -c '
import zipfile, json
z = zipfile.ZipFile("/tmp/d28-mobile/artifact/protocol_reconstruction.apk")
d = json.loads(z.read("assets/huntress_puzzle.json")); b = bytes.fromhex(d["data"])
print(d["codec"], b, "->", b[3:3+b[2]].decode())
'

# Time Trial: run the analysis dex chain
.venv/bin/python -I -c '
import sys, zipfile; sys.path.insert(0,"solvers/mobile-android")
import dex_chain_codec as dcc
z = zipfile.ZipFile("/tmp/d28-mobile/time_trial/artifact/protocol_reconstruction_time_trial.apk")
print(dcc.recover({"assets/huntress_puzzle.json": z.read("assets/huntress_puzzle.json"),
                   "classes.dex": z.read("classes.dex")}))
'

# Any mode: replay the shipped solver against the saved key (no Game Master call)
.venv/bin/python -I tools/preflight.py --replay /tmp/d28-mobile \
    --solver solvers/mobile-android/codec_search.py        # equals_key: true, unsure: []
.venv/bin/python -I tools/preflight.py --replay /tmp/d28-mobile/time_trial \
    --solver solvers/mobile-android/codec_search.py
.venv/bin/python -I tools/preflight.py --replay /tmp/d28-mobile/mastery \
    --solver solvers/mobile-android/codec_search.py        # answered: 12, equals_key: true
```

**Expected:** returns the code plain (not unsure) because the morning's accepted mobile.

## Lessons Learned

- Nothing actually went wrong on the wire. Base +5.5 s, Time Trial +9.4 s, Mastery +14.0 s, one probe
- The one real recognition task was the base. data hex-decodes to a *framed packet*, not a bare code
- Do not assume the base codec carries into the timed modes. The saved notes.md recorded the Time Trial
- The Mastery being all-analysis is why it cost nothing. Had the Day 23 dex-chain VM and the Day 26
- One cheap follow-up (from the solver's own recommendation): teach codec_search.py to apply packet by

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-28/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-28/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
