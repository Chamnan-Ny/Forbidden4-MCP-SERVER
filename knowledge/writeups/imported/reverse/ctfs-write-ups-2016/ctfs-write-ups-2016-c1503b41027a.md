# Cyber Security Challenge 2016: Even the best make mistakes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-779D02B05465D66B`
> Repository: ctfs/write-ups-2016
> Original path: cyber-security-challenge-belgium-2016-qualifiers/Reverse Engineering/Even-the-best-make-mistakes/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Reverse%20Engineering/Even-the-best-make-mistakes/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Cyber Security Challenge Belgium 2016 Qualifiers
**Difficulty:** 

## Description

Category: Reverse Engineering Points: 40 Challenge designer: Didier Stevens Description: We suspect this document is trying to drop malware on our network, can you find the url of the malware? The password of the zip file is 'infected'. Remember to never run untrusted files on a non-disposable system!

## Concept

Category: Reverse Engineering Points: 40 Challenge designer: Didier Stevens Description: We suspect this document is trying to drop malware on our network, can you find the url of the malware? The password of the zip file is 'infected'. Remember to never run untrusted files on a non-disposable system!

## Objective

Reproduce the documented solution for Cyber Security Challenge 2016: Even the best make mistakes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python, file

## Phases

### analysis: Write-up

For this challenge we need to use the tool oledump which is made by the creator of the challenge. oledump.py is a program to analyze OLE files (Compound File Binary Format). These files contain streams of data. oledump allows you to analyze these streams. Using the plugin_linear.py we can solve the challenge in a one liner.

```bash
python oledump.py -p plugin_linear Doc1.doc.zip                             ~/Downloads
  1:       114 '\x01CompObj'
  2:      4096 '\x05DocumentSummaryInformation'
  3:      4096 '\x05SummaryInformation'
  4:      7045 '1Table'
  5:       441 'Macros/PROJECT'
  6:        41 'Macros/PROJECTwm'
  7: M    2504 'Macros/VBA/ThisDocument'
               Plugin: Linear cryptanalysis
                 http://example.com/iejdinfe/oap98dczk.exe
  8:      2599 'Macros/VBA/_VBA_PROJECT'
  9:       522 'Macros/VBA/dir'
 10:      4096 'WordDocument'
```

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `cyber-security-challenge-belgium-2016-qualifiers/Reverse Engineering/Even-the-best-make-mistakes/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Reverse%20Engineering/Even-the-best-make-mistakes/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
