# Metadata Forensics, Day 16: "Return to Sender" (lane: metadata-forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EA99D5993006B262`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-16/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-16/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (the same in all three modes): "A mailbox export contains replies, forwards, duplicates, and reconstructed messages. Use stable message identities to rebuild which mail actually belongs together." The prompt describes a mailbox with threads and duplicates. The delivery holds no such mailbox: every delivery (base, Time Trial and all five Mastery sets) contains one message, message-001.eml, 783 bytes, and the only mail question asks for its Message-ID. Nothing about threading was asked.

## Concept

Prompt (the same in all three modes): "A mailbox export contains replies, forwards, duplicates, and reconstructed messages. Use stable message identities to rebuild which mail actually belongs together." The prompt describes a mailbox with threads and duplicates. The delivery holds no such mailbox: every delivery (base, Time Trial and all five Mastery sets) contains one message, message-001.eml, 783 bytes, and the only mail question asks for its Message-ID. Nothing about threading was asked.

## Objective

Reproduce the documented solution for Metadata Forensics, Day 16: "Return to Sender" (lane: metadata-forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3a. The new field: `email.message_id
- 3a. The new field: `email.message_id` (command 2)
- 3b. The synthesis task: filenames in ascending SHA-256 order (timed only)

## Tools

python, strings, file

## Phases

### exploitation: 3. The solve path by hand

Work on a copy of the delivery. None of the Day 16 zips is encrypted, so plain unzip opens them all. These commands copy and extract the base, the Time Trial and the five Mastery sets under /tmp/d16meta:

```bash
S=~/huntress-ctf/challenges/day-16/metadata-forensics-day-16-return-to-sender
D=/tmp/d16meta; mkdir -p $D/base $D/tt $D/m
cp $S/artifact/metadata-day-16-evidence.zip $D/base/ && (cd $D/base && unzip -o -q metadata-day-16-evidence.zip)
cp $S/time_trial/artifact/evidence.zip $D/tt/    && (cd $D/tt && unzip -o -q evidence.zip)
cp $S/mastery/artifact/*.zip $D/m/ && (cd $D/m && unzip -o -q metadata-forensics-day-16-return-to-sender-mastery.zip \
  && for i in 1 2 3 4 5; do mkdir -p s$i && (cd s$i && unzip -o -q ../evidence-0$i.zip); done)
```

### analysis: 3a. The new field: `email.message_id`

An .eml file is a raw RFC 5322 message: header lines, then a blank line, then the body. Here the body is MIME multipart/mixed with a text part and one attachment, evidence-note.txt, sent with Content-Transfer-Encoding: base64. The question wants the value of the Message-ID: header. The answer is the header's value exactly as stored, angle brackets included: (variant-specific, although the same .eml was delivered in every mode; see section 5). What to look for: Keep the angle brackets. RFC 5322 m

```bash
cd /tmp/d16meta/base
grep -i '^message-id:' message-001.eml | tr -d '\r'
# Message-ID:
```

### analysis: 3a. The new field: `email.message_id` (command 2)

An .eml file is a raw RFC 5322 message: header lines, then a blank line, then the body. Here the body is MIME multipart/mixed with a text part and one attachment, evidence-note.txt, sent with Content-Transfer-Encoding: base64. The question wants the value of the Message-ID: header. The answer is the header's value exactly as stored, angle brackets included: (variant-specific, although the same .eml was delivered in every mode; see section 5). What to look for: Keep the angle brackets. RFC 5322 m

```bash
python3 -I -c "import email; m=email.message_from_binary_file(open('message-001.eml','rb')); print(m['Message-ID'])"
```

### analysis: 3b. The synthesis task: filenames in ascending SHA-256 order (timed only)

Take the SHA-256 of each named file, sort by the hex digest, and print the filenames as a compact JSON array with no spaces. Lowercase hex sorts the same way as the digests' numeric order. That is the Time Trial's accepted answer. Every Mastery set names the same four files, but the order changes from set to set, because evidence-note.txt and panel-001.png differ between variants while managed-001.dll and message-001.eml stay the same (section 5). For example, set 2's key is ["message-001.eml","

```bash
cd /tmp/d16meta/tt      # the Time Trial's evidence.zip, extracted; /tmp/d16meta/m/sN for Mastery set N
shasum -a 256 evidence-note.txt panel-001.png managed-001.dll message-001.eml | sort \
  | awk '{print $2}' \
  | python3 -I -c 'import json,sys; print(json.dumps(sys.stdin.read().split(), separators=(",",":")))'
# ["message-001.eml","evidence-note.txt","managed-001.dll","panel-001.png"]
```

### analysis: 3c. The cumulative battery (Days 1 to 15)

Earlier write-ups cover these in full (writeups/day-12/ to writeups/day-15/metadata-forensics.md and older). Quick checks that reproduce the Time Trial's key, run in /tmp/d16meta/tt: Time Trial values these gave (variant-specific): roster 29 bytes, PNG 536x839, JPEG SOF 588x573, zip 2 entries ["room-01/item-1.txt","room-02/item-1.txt"], PE machine 0x014c, entry RVA 0x00065bd0, OriginalFilename pe-base-386.exe, MVID 21e410f3-c977-465c-80eb-6890ddd3085c. The two external relationship targets of th

```bash
cd /tmp/d16meta/tt
ls roster.csv; wc -c  pdf.header_version 1.4
unzip -p document-15-001.docx word/_rels/document.xml.rels | tr '<' '\n' | grep -i 'TargetMode="External"'
strings -a installer-001.msi | grep -o 'ProductCode{[^}]*}'   # a shortcut; see the Day 13 write-up
strings -a shortcut-001.lnk | grep -i 'cmd.exe'               # a shortcut; see the Day 14 write-up
```

### analysis: 3c. The cumulative battery (Days 1 to 15) (command 2)

Earlier write-ups cover these in full (writeups/day-12/ to writeups/day-15/metadata-forensics.md and older). Quick checks that reproduce the Time Trial's key, run in /tmp/d16meta/tt: Time Trial values these gave (variant-specific): roster 29 bytes, PNG 536x839, JPEG SOF 588x573, zip 2 entries ["room-01/item-1.txt","room-02/item-1.txt"], PE machine 0x014c, entry RVA 0x00065bd0, OriginalFilename pe-base-386.exe, MVID 21e410f3-c977-465c-80eb-6890ddd3085c. The two external relationship targets of th

```python
# save as a file outside the extracted folder and run with .venv/bin/python -I, from /tmp/d16meta/tt
import struct, zipfile, pefile, dnfile
d = open('panel-001.png','rb').read(); print('%dx%d' % struct.unpack('>II', d[16:24]))   # IHDR width x height
d = open('camera-001.jpg','rb').read(); i = 2                                             # walk JPEG segments to SOF0/1/2
while d[i] == 0xFF and d[i+1] not in (0xC0, 0xC1, 0xC2):
    i += 2 + struct.unpack('>H', d[i+2:i+4])[0]
h, w = struct.unpack('>HH', d[i+5:i+9]); print('%dx%d' % (w, h))
z = zipfile.ZipFile('evidence-drop-001.zip'); print(len(z.infolist()), [i.filename for i in z.infolist()])
pe = pefile.PE('telemetry-agent-001.exe')
print('0x%04x' % pe.FILE_HEADER.Machine, '0x%08x' % pe.OPTIONAL_HEADER.AddressOfEntryPoint)
for fi in pe.FileInfo[0]:
    if fi.Key == b'StringFileInfo':
        for st in fi.StringTable: print(st.entries.get(b'OriginalFilename'))
print(dnfile.dnPE('managed-001.dll').net.mdtables.Module.rows[0].Mvid)                  # lowercase 8-4-4-4-12
```

### analysis: 8. Reproduce offline

Never run a tool in place on a saved attempt: copy the folders first. tools/run.py --offline DIR reads the attempt under DIR and makes no Game Master call. With --no-save it writes nothing, and without it the replay leaves answers.dry-run.json in the copy. Expected: answered=1, answered=21 and answered=105, each RUN result=offline … unsure=0 missing=0, and differ: [] for all three (checked on 2026-10-16: 1, 21 and 105 answers equal to key.json). The replay is plain only because the ledger now ho

```bash
cd ~/huntress-ctf
S=challenges/day-16/metadata-forensics-day-16-return-to-sender
R=/tmp/wu16meta/replay
rm -rf $R && mkdir -p $R
cp -R $S $R/base && rm -rf $R/base/time_trial $R/base/mastery
cp -R $S/time_trial $R/tt
cp -R $S/mastery $R/mastery

P=solvers/metadata-forensics/properties_strict.py
.venv/bin/python tools/run.py metadata-forensics-day-16-return-to-sender            $P --offline $R/base    --quiet
.venv/bin/python tools/run.py metadata-forensics-day-16-return-to-sender/time_trial $P --offline $R/tt      --quiet
.venv/bin/python tools/run.py metadata-forensics-day-16-return-to-sender/mastery    $P --offline $R/mastery --quiet

# compare each replay with the judge's key (expect "differ: []")
for d in base tt mastery; do .venv/bin/python -I -c "
import json; d='$R/$d'
k=json.load(open(d+'/key.json'))['answers']; a=json.load(open(d+'/answers.dry-run.json'))
print('$d', len(k), 'differ:', [i for i in k if str(a.get(i)) != str(k[i])])"; done
```

### analysis: 8. Reproduce offline (command 2)

Never run a tool in place on a saved attempt: copy the folders first. tools/run.py --offline DIR reads the attempt under DIR and makes no Game Master call. With --no-save it writes nothing, and without it the replay leaves answers.dry-run.json in the copy. Expected: answered=1, answered=21 and answered=105, each RUN result=offline … unsure=0 missing=0, and differ: [] for all three (checked on 2026-10-16: 1, 21 and 105 answers equal to key.json). The replay is plain only because the ledger now ho

```bash
mkdir -p /tmp/wu16meta/emptych/_ledger
HUNTRESS_CHALLENGES=/tmp/wu16meta/emptych .venv/bin/python tools/run.py metadata-forensics-day-16-return-to-sender \
  $P --offline $R/base --no-save --quiet 2>&1 | grep -E '^(NEAREST|RUN)'
# NEAREST READER email_message_id ... tried as eml.message_id (by namespace); unsure, one probe on the base settles it
# RUN result=offline remaining=- unsure=1 missing=0 infra=false
```

## Lessons Learned

- The row-311 build paid off on its first chance. On Day 15 the synthesis question showed up only inside
- A reader that already existed and an alias namespace were enough for a new file type. email.* was
- The prompt over-promised. It talks about replies, forwards, duplicates and threading, and the
- Two misleading log lines that should not be read as faults next time:
- CONTRACT d15-ooxml-001-…: the format of ooxml.external_relationship_targets is not yet accepted was
- CONTRACT …-synthesis-sha256-order: property (none named) is not registered was printed too, because
- What to check first next time a new file type shows up: the UNKNOWN PROPERTY facts page in

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-16/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-16/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
