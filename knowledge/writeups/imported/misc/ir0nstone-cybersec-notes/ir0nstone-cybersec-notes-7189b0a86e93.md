# De Bruijn Sequences

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6F7EE58055931FEF`
> Repository: ir0nstone/cybersec-notes
> Original path: binexp/stack/de-bruijn-sequences.md
> Source: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/stack/de-bruijn-sequences.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Again, radare2 comes with a nice command-line tool \(called ragg2\) that can generate it for us. Let's create a sequence of length 100. The -P specifies the length while -r tells it to show ascii bytes rather than hex pairs.

## Concept

Again, radare2 comes with a nice command-line tool \(called ragg2\) that can generate it for us. Let's create a sequence of length 100. The -P specifies the length while -r tells it to show ascii bytes rather than hex pairs.

## Objective

Reproduce the documented solution for De Bruijn Sequences and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Generating the Pattern
- Using the Pattern

## Tools

radare2

## Phases

### analysis: Generating the Pattern

Again, radare2 comes with a nice command-line tool \(called ragg2\) that can generate it for us. Let's create a sequence of length 100. The -P specifies the length while -r tells it to show ascii bytes rather than hex pairs.

**Expected:** $ ragg2 -P 100 -r
AAABAACAADAAEAAFAAGAAHAAIAAJAAKAALAAMAANAAOAAPAAQAARAASAATAAUAAVAAWAAXAAYAAZAAaAAbAAcAAdAAeAAfAAgAAh

### analysis: Using the Pattern

Now we have the pattern, let's just input it in radare2 when prompted for input, make it crash and then calculate how far along the sequence the EIP is. Simples. The address it crashes on is 0x41534141; we can use radare2's in-built wopO command to work out the offset. Awesome - we get the correct value! We can also be lazy and not copy the value. The backticks means the dr eip is calculated first, before the wopO is run on the result of it.

**Expected:** $ r2 -d -A vuln

[0xf7ede0b0]> dc
Overflow me
AAABAACAADAAEAAFAAGAAHAAIAAJAAKAALAAMAANAAOAAPAAQAARAASAATAAUAAVAAWAAXAAYAAZAAaAAbAAcAAdAAeAAfAAgAAh
child stopped with signal 11
[+] SIGNAL 11 errno=0 addr=0x41534141 code=1 ret=0
...
[0x41534141]> wopO 0x41534141
52
...
[0x41534141]> wopO `dr eip`
52

## Source

- Repository: `ir0nstone/cybersec-notes`
- Path: `binexp/stack/de-bruijn-sequences.md`
- Commit: `9606cbb4d8cbef2cc7f33cc85e3391d218e576fa`
- URL: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/stack/de-bruijn-sequences.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
