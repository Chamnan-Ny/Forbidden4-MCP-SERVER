# 13. visual-echo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-925C3AA3185D44A8`
> Repository: Cryptonite-MIT/LabyrinthCTF-2026
> Original path: 13_visual-echo/README.md
> Source: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/13_visual-echo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** LabyrinthCTF 2026
**Difficulty:** 

## Description

As you proceed forward, you see a drawing etched into the walls. A scroll that seems to echo something. You inscribe it onto a clean background. Will you be able to interpret what its trying to say to find the next key?

## Concept

As you proceed forward, you see a drawing etched into the walls. A scroll that seems to echo something. You inscribe it onto a clean background. Will you be able to interpret what its trying to say to find the next key?

## Objective

Reproduce the documented solution for 13. visual-echo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)

## Tools

file

## Phases

### exploitation: Solve

The image we got is generated using phonopaper that we can find out via google search so now we just use phonopaper-rs to decode it That generates a wav file in which we can hear letters being spoken in order which form When we go to that bit.ly link we see a audio file which sounds like SSTV Doing sstv decode on that gives us an image which contains the flag flag

```bash
•  phonopaper decode ./drawing.png drawing.wav
```

**Expected:** bit.ly/4jJBVwM

### exploitation: Solve (command 2)

The image we got is generated using phonopaper that we can find out via google search so now we just use phonopaper-rs to decode it That generates a wav file in which we can hear letters being spoken in order which form When we go to that bit.ly link we see a audio file which sounds like SSTV Doing sstv decode on that gives us an image which contains the flag flag

Documented artifact:
<REDACTED_FLAG>

**Expected:** bit.ly/4jJBVwM

## Source

- Repository: `Cryptonite-MIT/LabyrinthCTF-2026`
- Path: `13_visual-echo/README.md`
- Commit: `0eb9e29e23806224cfb92a1fe439726b29a17ce6`
- URL: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/13_visual-echo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
