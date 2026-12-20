# ElfConnect

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C075D4071D081081`
> Repository: silly-lily/CTF-Writeups
> Original path: 2024_SANS_Holiday_Hack/Prologue/ElfConnect/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2024_SANS_Holiday_Hack/Prologue/ElfConnect/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2024 SANS Holiday Hack
**Difficulty:** 

## Description

Help Angel Candysalt connect the dots in a game of connections Solved: Silver, Gold Angel Candysalt* Welcome back, island adventurer! I'm Angel Candysalt — so happy to finally meet you! I'm thrilled you're here because I could really use a hand with something. Have you ever heard of a game called Connections? It’s simple! All you need to do is find groups of four related words. I've been stuck on it all day, and I'm sure someone as sharp as you will breeze through it.

## Concept

Reproduce the documented solution for ElfConnect and recover the flag.

## Objective

Reproduce the documented solution for ElfConnect and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Gold Solution
- Gold Solution (command 2)

## Tools

nmap, nikto, burpsuite, netcat, wireshark, frida

## Phases

### exploitation: Gold Solution

Looking at the source code, we see that the high score is 50000. We use the Javascript console to change our score to 50001 and then solve a row:

```javascript
// index.html checkSelectedSet(scene)
if (score > 50000) {
    highScoreText.setText('High Score: ' + score);
    emitter.explode(20);
    submitAction(2);
    displaySuccessMessage('Great Job Hacker! Elf Connect Complete and Hacked!', function () {

    });
}
```

**Expected:** we see that the high score is 50000.

### exploitation: Gold Solution (command 2)

Looking at the source code, we see that the high score is 50000. We use the Javascript console to change our score to 50001 and then solve a row:

```javascript
> score = 50001;
> selectedBoxes = correctSets[0].map(i => wordBoxes.find(box => box.index === i));
> checkSelectedSet(mainScene);
```

**Expected:** we see that the high score is 50000.

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2024_SANS_Holiday_Hack/Prologue/ElfConnect/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2024_SANS_Holiday_Hack/Prologue/ElfConnect/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
