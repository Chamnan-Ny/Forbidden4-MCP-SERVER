# TeamItaly CTF 2022

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B16772F49A7CAC4E`
> Repository: TeamItaly/TeamItalyCTF-2022
> Original path: SpaghettiVM/README.md
> Source: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/SpaghettiVM/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** TeamItalyCTF 2022
**Difficulty:** 

## Description

Spaghetti VM is a custom Javascript VM that runs very simple instructions with only a stack available (no registers). The input comes from the first command line argument (sys.argv[2]) and is checked 4 characters at a time (after checking the length). It is possible to bruteforce the flag one char at a time and for this reason some counter-measures against dynamic analysis have been added: the program will check itself by running another VM for some instructions searching for newline characters.

## Concept

Spaghetti VM is a custom Javascript VM that runs very simple instructions with only a stack available (no registers). The input comes from the first command line argument (sys.argv[2]) and is checked 4 characters at a time (after checking the length). It is possible to bruteforce the flag one char at a time and for this reason some counter-measures against dynamic analysis have been added: the program will check itself by running another VM for some instructions searching for newline characters.

## Objective

Reproduce the documented solution for TeamItaly CTF 2022 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

file

## Phases

### exploitation: Solution

Both dynamic and static analysis are feasible. _Dynamic analysis_ can be achieved by disabling the self check removing the VMs inside the instructions, this can be achieved by simply deleting the for loop that is the core of the VM. At this point the program can be run nicely formatted allowing to dump all instructions being called and the stack. Note that the same is possible by editing the formatted file and then uglifying it again. As the flag check is done char by char one can identify === i

Documented artifact:
const makeKey = (
  length: number,
  magic1: number,
  magic2: number
): { key: number[]; magics1: number[]; magics2: number[] } => {
  const key = [],
    magics1 = [],
    magics2 = [];
  for (let i = 0; i > 8) & 255);
    key.push((base >> 16) & 255);
    key.push((base >> 24) & 255);

    magic1 = magic2 ^ magic1 ^ ((magic1 > 6)) ^ ((magic2 ^ magic1) > 19);
  }

  return { key, magics1, magics2 };
};

### exploitation: Solution (command 2)

Both dynamic and static analysis are feasible. _Dynamic analysis_ can be achieved by disabling the self check removing the VMs inside the instructions, this can be achieved by simply deleting the for loop that is the core of the VM. At this point the program can be run nicely formatted allowing to dump all instructions being called and the stack. Note that the same is possible by editing the formatted file and then uglifying it again. As the flag check is done char by char one can identify === i

Documented artifact:
const encryptFlag = (flag: string): { enc: number[]; magics1: number[]; magics2: number[] } => {
  const { key, magics1, magics2 } = makeKey(
    flag.length,
    randomInt(0xffffffff),
    randomInt(0xffffffff)
  );
  return {
    enc: key.map((x, i) => x ^ flag.charCodeAt(i)),
    magics1,
    magics2
  };
};

// Encrypt flag and compute all magics
const { enc, magics1, magics2 } = encryptFlag(flag);

// Compute order of checks
const shuffleList = (() => {
  const list = [];
  for (let i = 0; i  0.5 - Math.random());
  return list;
})();

const builder = new ChallengeBuilder();

// Get first argument
builder.loadFlag();

// Check we have the first argument
builder.dup().printNoIfFalse();

// Check the flag has the correct length
builder.len().load(flag.length).eeq().printNoIfFalse();

// Check flag 4 chars at a time
for (let i = 0; i < Math.ceil(flag.length / 4); i++) {
  builder.loadMagic(magics1[i]).loadMagic(magics2[i]).add();

  // Check 4 chars in pre-comp

## Source

- Repository: `TeamItaly/TeamItalyCTF-2022`
- Path: `SpaghettiVM/README.md`
- Commit: `56f6d1c2a951132080269782c451692150518d44`
- URL: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/SpaghettiVM/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
