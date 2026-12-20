# Ophelia's Truth 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-453818A81EB84CFA`
> Repository: Cryptonite-MIT/niteCTF-2025
> Original path: forensics/ophelias_truth_2/README.md
> Source: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/forensics/ophelias_truth_2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** NiteCTF 2025
**Difficulty:** 

## Description

Public nitectf 2025 write-up for Ophelia's Truth 2.

## Concept

Public nitectf 2025 write-up for Ophelia's Truth 2.

## Objective

Reproduce the documented solution for Ophelia's Truth 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, file, volatility

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
python vol.py -f ophelia.raw windows.dumpfiles.DumpFiles --virtaddr=0xc201a7024e20
Volatility 3 Framework 2.26.2
Progress:  100.00               PDB scanning finished
Cache   FileObject      FileName        Result

ImageSectionObject      0xc201a7024e20  RuntimeBroker.exe       file.0xc201a7024e20.0xc2019fddaa20.ImageSectionObject.RuntimeBroker.exe.img
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python vol.py -f ophelia.raw windows.filescan.FileScan | grep wct

0xc201a5c8ba40.0\Users\Igor\AppData\Local\Temp\wct8774.tmp
0xc201a702fd20  \Users\Igor\AppData\Local\Temp\wct3550.tmp
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
python vol.py -f ophelia.raw windows.registry.printkey --key "Software\\Skype" > skype.txt
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
ciphertext: 1668096 bytes, keys: 1253
FOUND AES‑256 KEY: 90b2cca7c0631aeda7ab1221c98fb1803a6dce2808efdd99e94f5e7cad3a4e78
```

## Source

- Repository: `Cryptonite-MIT/niteCTF-2025`
- Path: `forensics/ophelias_truth_2/README.md`
- Commit: `4843a9002bdabb7897a5a3d6ec8e225999dabf55`
- URL: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/forensics/ophelias_truth_2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
