# Enhance!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-60D336DA10EF623C`
> Repository: patorsiang/ctf-writeups
> Original path: practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/enhance/README.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/enhance/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CyLab Academy / picoCTF
**Difficulty:** 

## Description

The challenge provides an SVG image and asks for the flag hidden inside it. The title is a hint: the image looks simple when rendered, but the useful details are in the source text that describes the image.

## Concept

The challenge provides an SVG image and asks for the flag hidden inside it. The title is a hint: the image looks simple when rendered, but the useful details are in the source text that describes the image.

## Objective

Reproduce the documented solution for Enhance! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- First Observations
- Key Idea
- Solution Walkthrough
- Solution Walkthrough (command 2)

## Tools

file

## Phases

### analysis: First Observations

An SVG is different from a PNG or JPEG. It is an XML document: shapes, styles, positions, and text are all stored as readable markup.

```bash
file drawing.flag.svg
```

**Expected:** drawing.flag.svg: SVG Scalable Vector Graphics image

### analysis: Key Idea

Open SVG files as text. If the image hides tiny, white, off-canvas, or overlapped text, the rendered view may hide it, but the XML source still has to describe it. In this file, the flag is stored inside a element split across several elements. The style makes it almost invisible: That means the text is extremely small and white. Visually it blends into the image, but the markup gives it away.

Documented artifact:
font-size:0.00352781px;
fill:#ffffff;

### exploitation: Solution Walkthrough

Inspect the file type first: Then read the SVG source: This exact command is not magic. It is just one way to read part of a text file without opening an editor: sed is a stream editor that can print selected lines. n means "do not print every line automatically." '1,220p' means "print lines 1 through 220." drawing.flag.svg is the file being inspected. Other commands would also work: The important reasoning is: 1. file drawing.flag.svg says it is an SVG. 2. SVG is XML text, not a normal binary i

```bash
file drawing.flag.svg
```

**Expected:** p
i
c
o
C
T
F { 3 n h 4 n
c 3 d _ d 0 a 7 5 7 b f }
...
<REDACTED_FLAG>

### exploitation: Solution Walkthrough (command 2)

Inspect the file type first: Then read the SVG source: This exact command is not magic. It is just one way to read part of a text file without opening an editor: sed is a stream editor that can print selected lines. n means "do not print every line automatically." '1,220p' means "print lines 1 through 220." drawing.flag.svg is the file being inspected. Other commands would also work: The important reasoning is: 1. file drawing.flag.svg says it is an SVG. 2. SVG is XML text, not a normal binary i

```bash
sed -n '1,220p' drawing.flag.svg
```

**Expected:** p
i
c
o
C
T
F { 3 n h 4 n
c 3 d _ d 0 a 7 5 7 b f }
...
<REDACTED_FLAG>

### exploitation: Solution Walkthrough (command 3)

Inspect the file type first: Then read the SVG source: This exact command is not magic. It is just one way to read part of a text file without opening an editor: sed is a stream editor that can print selected lines. n means "do not print every line automatically." '1,220p' means "print lines 1 through 220." drawing.flag.svg is the file being inspected. Other commands would also work: The important reasoning is: 1. file drawing.flag.svg says it is an SVG. 2. SVG is XML text, not a normal binary i

```bash
cat drawing.flag.svg
less drawing.flag.svg
head drawing.flag.svg
```

**Expected:** p
i
c
o
C
T
F { 3 n h 4 n
c 3 d _ d 0 a 7 5 7 b f }
...
<REDACTED_FLAG>

### analysis: Commands Or Script

No script needed. The shortest useful command sequence is: If the flag is not obvious at first, search for SVG text nodes: rg is ripgrep, a fast search tool like a modern grep. rg means search through text. n shows line numbers. "text|tspan|picoCTF" means search for text, tspan, or picoCTF. drawing.flag.svg is the file to search. The same idea with grep would be:

```bash
file drawing.flag.svg
sed -n '1,220p' drawing.flag.svg
```

**Expected:** shows line numbers.

### analysis: Commands Or Script (command 2)

No script needed. The shortest useful command sequence is: If the flag is not obvious at first, search for SVG text nodes: rg is ripgrep, a fast search tool like a modern grep. rg means search through text. n shows line numbers. "text|tspan|picoCTF" means search for text, tspan, or picoCTF. drawing.flag.svg is the file to search. The same idea with grep would be:

```bash
rg -n "text|tspan|picoCTF" drawing.flag.svg
```

**Expected:** shows line numbers.

### analysis: Commands Or Script (command 3)

No script needed. The shortest useful command sequence is: If the flag is not obvious at first, search for SVG text nodes: rg is ripgrep, a fast search tool like a modern grep. rg means search through text. n shows line numbers. "text|tspan|picoCTF" means search for text, tspan, or picoCTF. drawing.flag.svg is the file to search. The same idea with grep would be:

```bash
grep -nE "text|tspan|picoCTF" drawing.flag.svg
```

**Expected:** shows line numbers.

### flag_recovery: Flag

Perform the documented Flag step.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- SVG is text-based XML, so source inspection is often more useful than
- Hidden visual text still leaves evidence in markup: check ,
- If a search pattern contains { or }, escape them or use a simpler

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/enhance/README.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/enhance/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
