# TCM Security: CTF @ DEF CON 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6F6F02E6E00B9DD1`
> Repository: krnlbash/tcm-noob-village-ctf-2026
> Original path: Malware-Analysis/macro-aggression-docx-deobfuscation/writeup.md
> Source: https://github.com/krnlbash/tcm-noob-village-ctf-2026/blob/b7718516d5d0adc13db897dfa88b201300f90c8d/Malware-Analysis/macro-aggression-docx-deobfuscation/writeup.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** Tcm Noob Village CTF 2026
**Difficulty:** 

## Description

Category: Malware Analysis / Document Forensics Files provided: Macro_Aggression.docx

## Concept

Category: Malware Analysis / Document Forensics Files provided: Macro_Aggression.docx

## Objective

Download and inspect the attached Word document. Deobfuscate the embedded macro logic and identify: 1. The string decoding/obfuscation method 2. The intended persistence path

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Initial Triage
- 1. Initial Triage (command 2)
- 2. Manual Package Inspection
- 3. Recovering the Macro Logic

## Tools

python, strings, file

## Phases

### analysis: 1. Initial Triage

Confirmed the file type before doing anything else: Standard practice for a suspected malicious Office document is to check for embedded VBA macros with oletools: No VBA project was present — so the "macro" wasn't sitting in the usual vbaProject.bin OLE stream. This meant the payload had to be hiding somewhere else in the OOXML package.

```bash
file Macro_Aggression.docx
Macro_Aggression.docx: Microsoft OOXML
```

### analysis: 1. Initial Triage (command 2)

Confirmed the file type before doing anything else: Standard practice for a suspected malicious Office document is to check for embedded VBA macros with oletools: No VBA project was present — so the "macro" wasn't sitting in the usual vbaProject.bin OLE stream. This meant the payload had to be hiding somewhere else in the OOXML package.

Documented artifact:
$ olevba Macro_Aggression.docx
olevba 0.60.2 on Python 3.12.3
FILE: Macro_Aggression.docx
Type: OpenXML
No VBA or XLM macros found.

### analysis: 2. Manual Package Inspection

A .docx is just a ZIP archive, so it was unzipped and every part enumerated: The file customXml/macro_source.xml stood out immediately — it's not a part that Word generates by default, and the name is a strong hint.

```bash
unzip -o Macro_Aggression.docx -d extracted/
find extracted -type f
./[Content_Types].xml
./_rels/.rels
./customXml/_rels/item1.xml.rels
./customXml/item1.xml
./customXml/itemProps1.xml
./customXml/macro_source.xml   <-- non-standard part
./docProps/app.xml
...
```

### exploitation: 3. Recovering the Macro Logic

Two things to note in the code: AutoOpen as the sub name — this is the classic VBA auto-execution trigger that fires when the document is opened (no user interaction beyond enabling content), which is why an AutoOpen sub is always a red flag during triage. The flag string f is never written as a literal — it's built one character at a time via the Chr() function, which converts a decimal ASCII code into its character. This is a common technique used to defeat static string-matching (e.g. AV sign

Documented artifact:

### exploitation: 4. Decoding the Chr() Sequence

Extracted the decimal values and converted them to ASCII with Python: Output:

```python
codes = [78,79,79,66,123,109,97,99,114,111,115,95,110,101,101,100,95,
         100,101,111,98,102,117,115,99,97,116,105,111,110,125]
print(''.join(chr(c) for c in codes))
```

### exploitation: 4. Decoding the Chr() Sequence (command 2)

Extracted the decimal values and converted them to ASCII with Python: Output:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `krnlbash/tcm-noob-village-ctf-2026`
- Path: `Malware-Analysis/macro-aggression-docx-deobfuscation/writeup.md`
- Commit: `b7718516d5d0adc13db897dfa88b201300f90c8d`
- URL: https://github.com/krnlbash/tcm-noob-village-ctf-2026/blob/b7718516d5d0adc13db897dfa88b201300f90c8d/Malware-Analysis/macro-aggression-docx-deobfuscation/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
