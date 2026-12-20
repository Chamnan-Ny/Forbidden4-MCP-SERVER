# Important Videos

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3BC53C3613F19B2C`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/uiuctf-2018/important-videos-200/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/uiuctf-2018/important-videos-200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** 2018
**Difficulty:** 

## Description

Public 2018 write-up for Important Videos.

## Concept

Public 2018 write-up for Important Videos.

## Objective

Reproduce the documented solution for Important Videos and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

netcat, strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
void initialize() {
    int seed;
    srand(seed);    
    for (int counter = 0; counter < 20; counter++) {
        if(rand() % 5 <= 0) {
            continue;
        } else {
            numbers[counter][0] = 'a' + rand() % 26;
        }
    }
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
gcc --std=c11 fuck.c -fno-stack-protector -Wall

./a.out | nc {target_ip} 4815
Welcome to Numberwang!
The maths quiz that simply everyone.
Today our contestant will be: I'm sure that's not right, but welcome to the show, SomebodyOnceToldMeTheWorldWasGonnaRollMeIAin'tTheSharpestToolInTheShed..haha!
Hang on for a moment, while I fetch the Numberwang rulebook...
There, all done.
Alright. Today, we'll be playing Imaginary Numbers.
Let's begin!
> > > > > > > > > And that's Wangernumb!
Thanks for playing, and see you tomorrow for less Numberwang!
<REDACTED_FLAG>
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/uiuctf-2018/important-videos-200/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/uiuctf-2018/important-videos-200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
