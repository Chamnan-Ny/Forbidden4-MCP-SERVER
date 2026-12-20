# PDF-Xfiltration

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-19E0C21B3F441B30`
> Repository: p4-team/ctf
> Original path: 2022-01-29-insomnihack/pdf-xfiltration/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2022-01-29-insomnihack/pdf-xfiltration/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** 2022 01 29 Insomnihack
**Difficulty:** 

## Description

Public 2022 01 29 insomnihack write-up for PDF-Xfiltration.

## Concept

Public 2022 01 29 insomnihack write-up for PDF-Xfiltration.

## Objective

Reproduce the documented solution for PDF-Xfiltration and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Error on upload: XXE attack attempt detected. This is not the right path.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
%PDF-1.7
%����
1 0 obj
>
endobj
2 0 obj
 /Producer  >>
endobj
3 0 obj
>
endobj

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
5 0 obj
>
stream
�1@������l��W���X�&]L=
~/� ... binary data ... ��}}8��a�7���O� 4
�<��8� �q��9�
endstream
endobj

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
9 0 obj
> >> /Filter /Standard /Length 256 /O  /OE  /P -1028 /Perms  /R 6 /StmF /StdCF /StrF /StdCF /U  /UE  /V 5 >>
endobj
xref
0 10
0000000000 65535 f 
0000000015 00000 n 
0000000087 00000 n 
0000000362 00000 n 
0000000458 00000 n 
0000000517 00000 n 
0000000861 00000 n 
0000000898 00000 n 
0000001004 00000 n 
0000001101 00000 n 
trailer ] /Encrypt 9 0 R >>
startxref
1651
%%EOF

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
9 0 obj
> >> /Filter /Standard /Length 256 /O  /OE  /P -1028 /Perms  /R 6 /StmF /StdCF /StrF /StdCF /U  /UE  /V 5 >>
endobj

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
10 0 obj
    >]
       /Length 25
    >>
stream
console.println("hello");
endstream
endobj

## Source

- Repository: `p4-team/ctf`
- Path: `2022-01-29-insomnihack/pdf-xfiltration/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2022-01-29-insomnihack/pdf-xfiltration/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
