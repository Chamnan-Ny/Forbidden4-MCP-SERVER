# Packet Loss Prevention: Day 27, Metadata Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EDDD6C52A52452B9`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-27/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-27/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (all three modes). "Packet captures, exports, and host artifacts describe the same incident from different angles. Count traffic, reject malformed captures, and find the host narrative missing network evidence." The prompt promises more than was asked. Only "count traffic" became a question. No question in any mode asked us to reject a malformed capture or to compare a host narrative with network evidence. All 13 captures delivered today (the base, the Time Trial and 11 Mastery sets) parse cleanly, with the last record ending exactly at the end of the file. Delivery. Each attempt delivers one ZIP. None was encrypted. Base: metadata-day-27-evidence.zip (277 bytes) with one member, capture-001.pcap (119 bytes). Time Trial: evidence.zip (702,913 bytes) with 24 members. This is the cumulative bundle: three text/CSV "evidence notes" (evidence-note-.txt, evidence-note-copy-.txt, roster-

## Concept

Prompt (all three modes). "Packet captures, exports, and host artifacts describe the same incident from different angles. Count traffic, reject malformed captures, and find the host narrative missing network evidence." The prompt promises more than was asked. Only "count traffic" became a question. No question in any mode asked us to reject a malformed capture or to compare a host narrative with network evidence. All 13 captures delivered today (the base, the Time Trial and 11 Mastery sets) parse cleanly, with the last record ending exactly at the end of the file. Delivery. Each attempt delivers one ZIP. None was encrypted. Base: metadata-day-27-evidence.zip (277 bytes) with one member, capture-001.pcap (119 bytes). Time Trial: evidence.zip (702,913 bytes) with 24 members. This is the cumulative bundle: three text/CSV "evidence notes" (evidence-note-.txt, evidence-note-copy-.txt, roster-

## Objective

Reproduce the documented solution for Packet Loss Prevention: Day 27, Metadata Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The new field: `pcap.packet_count
- The new field: `pcap.packet_count` (command 2)
- The new field: `pcap.packet_count` (command 3)
- The cumulative battery

## Tools

python, file, tshark

## Phases

### analysis: The new field: `pcap.packet_count`

A classic pcap file starts with a 24-byte global header. Each packet follows as a 16-byte record header and then the captured bytes: The record header holds ts_sec, ts_frac, incl_len (the bytes stored in the file) and orig_len (the packet's length on the wire). The next record starts 16 + incl_len bytes later. The packet count is the number of records you step through before reaching the end of the file. Step 1: read the magic. The four bytes tell you how to read every later integer: d4 c3 b2 a1

Documented artifact:
00000000: d4c3 b2a1 0200 0400 0000 0000 0000 0000  ................
00000010: ffff 0000 9300 0000 1021 be6a 40e2 0100  .........!.j@...
00000020: 1000 0000 1000 0000 0011 2233 4455 6677  .........."3DUfw
...
00000060: 6a4e 4605 000a 0000 0040 0000 0050 4341  jNF......@...PCA
00000070: 502d 5052 4f4f 46                        P-PROOF

### analysis: The new field: `pcap.packet_count` (command 2)

A classic pcap file starts with a 24-byte global header. Each packet follows as a 16-byte record header and then the captured bytes: The record header holds ts_sec, ts_frac, incl_len (the bytes stored in the file) and orig_len (the packet's length on the wire). The next record starts 16 + incl_len bytes later. The packet count is the number of records you step through before reaching the end of the file. Step 1: read the magic. The four bytes tell you how to read every later integer: d4 c3 b2 a1

Documented artifact:
record 1: incl_len=16 orig_len=16
record 2: incl_len=21 orig_len=21
record 3: incl_len=10 orig_len=64     <- snapped: only 10 of 64 bytes stored

### analysis: The new field: `pcap.packet_count` (command 3)

A classic pcap file starts with a 24-byte global header. Each packet follows as a 16-byte record header and then the captured bytes: The record header holds ts_sec, ts_frac, incl_len (the bytes stored in the file) and orig_len (the packet's length on the wire). The next record starts 16 + incl_len bytes later. The packet count is the number of records you step through before reaching the end of the file. Step 1: read the magic. The four bytes tell you how to read every later integer: d4 c3 b2 a1

```bash
.venv/bin/python -I -c '
import zipfile, struct
d = zipfile.ZipFile("/tmp/d27-meta/artifact/metadata-day-27-evidence.zip").read("capture-001.pcap")
ENDIAN = {b"\xd4\xc3\xb2\xa1": "", b"\xa1\xb2\x3c\x4d": ">"}
e = ENDIAN[d[:4]]
major, minor, _, _, snaplen, link = struct.unpack_from(e + "HHiIII", d, 4)
off, n = 24, 0
while off  ... version 2.4 snaplen 65535 linktype 147 packets 3
```

### analysis: The cumulative battery

Every other question in the timed modes is an earlier day's property, and each one already had a judge-accepted convention from its own day. writeups/day-26/metadata-forensics.md, section 2, walks through each reader. In short: Identity. Hash, size, first 16 bytes or BOM of the named note's exact bytes. "What is the exact filename of the roster?" names no file. The answer is the one delivered file whose stem matches the id (roster-5d75d1.csv in the Time Trial, variant-specific; the opener logged

```bash
.venv/bin/python -I -c '
import zipfile, hashlib, json, re
a = json.load(open("/tmp/d27-meta/time_trial/attempt.json"))
q = next(q for q in a["questions"] if q["id"].endswith("synthesis-sha256-order"))
files = json.loads(re.search(r"Files: (\[.*\])", q["question"]).group(1))
z = zipfile.ZipFile("/tmp/d27-meta/time_trial/artifact/evidence.zip")
print(json.dumps(sorted(files, key=lambda f: hashlib.sha256(z.read(f)).hexdigest()), separators=(",", ":")))
'
# -> ["application-001.jar","installer-001.msi","capture-001.pcap","audio-001.wav","panel-001.png","evidence-note-ad9c37.txt"]
#    (variant-specific; matches time_trial/key.json)
```

### exploitation: 3. How the solver does it

Everything runs through solvers/metadata-forensics/properties_strict.py (solve_set(questions, files, ctx), line 6281). It is a strict registry: it reads the property name from the answer id's item pattern (d27-pcap-001-), or else from the question text (DETERMINE, r"Determine\s+([A-Za-z0-9_.\-]+)\s+for\s+(.+?)\.?\s*$"). It reads the file named in the artifact chain. A plain value is returned only for a registered property under a judge-accepted format. Everything else comes back as labels.pick('

```bash
mkdir -p /tmp/d27-pcap
.venv/bin/python -I -c 'import zipfile; open("/tmp/d27-pcap/capture-001.pcap","wb").write(zipfile.ZipFile("/tmp/d27-meta/artifact/metadata-day-27-evidence.zip").read("capture-001.pcap"))'
.venv/bin/python solvers/metadata-forensics/properties_strict.py /tmp/d27-pcap/capture-001.pcap
# one line per property, among them (base capture, variant-specific):
#   pcap.header_linktype = 147
#   pcap.header_magic = 0xa1b2c3d4        (the magic read as a number in the file's byte order)
#   pcap.header_version = 2.4
#   pcap.packet_count = 3
#   pcap.total_captured_bytes = 47
#   pcap.truncated_packet_count = 1
```

**Expected:** returned only for a registered property under a judge-accepted format.

### analysis: 7. Reproduce offline

Work on a copy. tools/run.py and tools/verify.py rewrite files inside an attempt folder. These commands make no Game Master request. The base replay now shows unsure: [] because the ledger holds the accepted integer name. To see what the solver gave before the probe, replay against a copy of the ledger without that row (line 42, the last one). HUNTRESS_CHALLENGES points the labels module at another challenges folder: To count packets in every capture of the day by hand (base, Time Trial and the

```bash
cd ~/huntress-ctf

# 1) Copy the saved attempt tree (remove an older copy first, or cp nests it).
rm -rf /tmp/d27-meta
cp -r challenges/day-27/metadata-forensics-day-27-packet-loss-prevention /tmp/d27-meta

# 2) Replay each mode against its saved key. Each prints a JSON report with equals_key: true.
.venv/bin/python tools/preflight.py --replay /tmp/d27-meta \
    --solver solvers/metadata-forensics/properties_strict.py     # base: 1/1, ~0.002 s
.venv/bin/python tools/preflight.py --replay /tmp/d27-meta/time_trial \
    --solver solvers/metadata-forensics/properties_strict.py     # TT: 32/32, ~0.10 s
.venv/bin/python tools/preflight.py --replay /tmp/d27-meta/mastery \
    --solver solvers/metadata-forensics/properties_strict.py     # Mastery: 352/352, ~1.1 s
```

**Expected:** shows unsure: [] because the ledger holds the accepted integer name.

### analysis: 7. Reproduce offline (command 2)

Work on a copy. tools/run.py and tools/verify.py rewrite files inside an attempt folder. These commands make no Game Master request. The base replay now shows unsure: [] because the ledger holds the accepted integer name. To see what the solver gave before the probe, replay against a copy of the ledger without that row (line 42, the last one). HUNTRESS_CHALLENGES points the labels module at another challenges folder: To count packets in every capture of the day by hand (base, Time Trial and the

```bash
mkdir -p /tmp/d27-ch/_ledger
head -41 challenges/_ledger/metadata.jsonl > /tmp/d27-ch/_ledger/metadata.jsonl
HUNTRESS_CHALLENGES=/tmp/d27-ch .venv/bin/python tools/preflight.py --replay /tmp/d27-meta \
    --solver solvers/metadata-forensics/properties_strict.py
# -> "unsure": ["d27-pcap-001-pcap-packet-count"], "equals_key": false,
#    got "??{\"k\":\"metadata.format/pcap.packet_count\",\"o\":[[\"integer\",\"3\"]]}", want "3"
```

**Expected:** shows unsure: [] because the ledger holds the accepted integer name.

### analysis: 7. Reproduce offline (command 3)

Work on a copy. tools/run.py and tools/verify.py rewrite files inside an attempt folder. These commands make no Game Master request. The base replay now shows unsure: [] because the ledger holds the accepted integer name. To see what the solver gave before the probe, replay against a copy of the ledger without that row (line 42, the last one). HUNTRESS_CHALLENGES points the labels module at another challenges folder: To count packets in every capture of the day by hand (base, Time Trial and the

```bash
.venv/bin/python -I -c '
import zipfile, io, struct
E = {b"\xd4\xc3\xb2\xa1": "", b"\xa1\xb2\x3c\x4d": ">"}
def count(d):
    e, off, n = E[d[:4]], 24, 0
    while off  (magic, linktype, packets): base (d4c3b2a1, 147, 3), tt (d4c3b2a1, 1, 1),
#    evidence-01.zip ... evidence-11.zip: 11, 38, 29, 37, 6, 13, 8, 21, 36, 27, 34
```

**Expected:** shows unsure: [] because the ledger holds the accepted integer name.

## Lessons Learned

- Nothing cost time on this lane. No answer was wrong, no retry was needed and no agent took
- A reader written three weeks early paid off. The pcap pack (row 48, 2026-10-07) was built
- Traps the solver avoided. Stepping by orig_len instead of incl_len: tried on today's
- The prompt over-promises. "Reject malformed captures" and "host narrative missing network
- Check first next time: read the magic (pcap or pcapng, byte order), walk the records by

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-27/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-27/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
