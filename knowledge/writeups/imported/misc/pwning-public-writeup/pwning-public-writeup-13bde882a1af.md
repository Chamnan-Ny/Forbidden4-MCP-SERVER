# comms major tom

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0BE23C95CA73A81D`
> Repository: pwning/public-writeup
> Original path: hackasat2020/comms-major_tom/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2020/comms-major_tom/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Hackasat 2020
**Difficulty:** 

## Description

You killed that last one. Ready to take it to the next level? We're given a single WAV file, with a sampling rate of 32000 Hz, two channels, 83456 samples long.

## Concept

You killed that last one. Ready to take it to the next level? We're given a single WAV file, with a sampling rate of 32000 Hz, two channels, 83456 samples long.

## Objective

Reproduce the documented solution for comms major tom and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

After having done Phasors to Kill, this setup looked extremely similar. Like the previous problem, this signal has two channels, and what looks like phase-shift keying (PSK) encoding in the middle. On both sides of the signal, there's a constant tone - a mix of 1000 and 1500 Hz frequencies (with 500 and 2500 Hz components too). Since this tone seems to be constant and not modulated, I ignored it completely. It might have been helpful for figuring out whether this was a real radio protocol. Like

Documented artifact:
Ground Control to Major Tom
Ground Control to Major Tom
Take your protein pills and put your helmet on
Ground Control to Major Tom (ten, nine, eight, seven, six)
Commencing countdown, engines on (five, four, three)
Check ignition and may God's love be with you (two, one, liftoff)
This is Ground Control to Major Tom
You've really made the grade
And the papers want to know whose shirts you wear
Now it's time to leave the capsule if you dare
"This is Major Tom to Ground Control
I'm stepping through the door
And I'm floating in a most peculiar way
And the <REDACTED_FLAG>UU0P>92s look very different today
For here
Am I sitting in a tin can
Far above the world
Planet Earth is blue
And there's nothing I can do
Though I'm past one hundred thousand miles
I'm feeling very still
And I think my spaceship knows which way to go
Tell my wife I love her very much she knows
Ground Control to Major Tom
Your circuit's dead, there's something wrong
Can you hear me, Major Tom?
Can you

**Expected:** shows four hotspots, suggesting QPSK.

## Source

- Repository: `pwning/public-writeup`
- Path: `hackasat2020/comms-major_tom/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2020/comms-major_tom/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
