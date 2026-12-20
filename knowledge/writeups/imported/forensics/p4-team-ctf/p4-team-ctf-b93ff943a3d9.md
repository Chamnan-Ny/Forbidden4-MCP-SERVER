# for 150 strange pdf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E2686C8254085A77`
> Repository: p4-team/ctf
> Original path: 2016-12-16-sharifctf7/for_150_strange_pdf/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-12-16-sharifctf7/for_150_strange_pdf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2016 12 16 Sharifctf 7
**Difficulty:** 

## Description

Dumping the contains of the pdf results in a set of strange streams: It turns out to that it's a list of starting and ending points of lines, if we'd want to save that as postscript: That way each stream is printed on a new page, we get: Which decodes to: <REDACTED_FLAG>

## Concept

Dumping the contains of the pdf results in a set of strange streams: It turns out to that it's a list of starting and ending points of lines, if we'd want to save that as postscript: That way each stream is printed on a new page, we get: Which decodes to: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for for 150 strange pdf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Strange PDF(forensics, 150 points, 61 solves)
- Strange PDF(forensics, 150 points, 61 solves) (command 2)

## Phases

### exploitation: Strange PDF(forensics, 150 points, 61 solves)

Dumping the contains of the pdf results in a set of strange streams: It turns out to that it's a list of starting and ending points of lines, if we'd want to save that as postscript: That way each stream is printed on a new page, we get: Which decodes to: <REDACTED_FLAG>

Documented artifact:
7 0 obj
>
stream
2 w 

120 650 m 140 650 l 
140 645 m 140 625 l 
120 620 m 140 620 l 
120 615 m 120 595 l 
120 590 m 140 590 l 

S
endstream
endobj

### exploitation: Strange PDF(forensics, 150 points, 61 solves) (command 2)

Dumping the contains of the pdf results in a set of strange streams: It turns out to that it's a list of starting and ending points of lines, if we'd want to save that as postscript: That way each stream is printed on a new page, we get: Which decodes to: <REDACTED_FLAG>

Documented artifact:
%%Page: 1 1
newpath

120 650 moveto
140 650 lineto 
140 645 moveto
140 625 lineto 
120 620 moveto
140 620 lineto 
120 615 moveto
120 595 lineto 
120 590 moveto
140 590 lineto 

2 setlinewidth
stroke
fill

showpage

## Source

- Repository: `p4-team/ctf`
- Path: `2016-12-16-sharifctf7/for_150_strange_pdf/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-12-16-sharifctf7/for_150_strange_pdf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
