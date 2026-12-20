# No-Exit Room [32 solves / 250 points] [First blood ]

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FDBAC687D7A9DE52`
> Repository: Kaiziron/hitcon-ctf-2024-quals-writeup
> Original path: no-exit-room.md
> Source: https://github.com/Kaiziron/hitcon-ctf-2024-quals-writeup/blob/fd57ab1b2191f1b074255afb9cc66ef5b2b21c57/no-exit-room.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

To solve this challenge we have to set puzzleSolved to true. Also isSolved() need to return true in alice, bob, david which are all Room contract, while isHacked() need to return false. There is an image in the challenge files : It shows that each Room are connected to 2 other Rooms with the channels and all of them are connected to the protocol and beacon. At first looking at the contracts, this looks like a math challenge, but its not. To set puzzleSolved to true, we can just call commitPuzzle() with an int256 value that the hash of the abi encoded value equals to puzzleHash : And in the challenge description, it mentioned that in order to escape, the Rooms need to calculate the sum of their private inputs without revealing them. In the Setup contract, we can see that the private inputs of alice, bob and david is set to 2, 24 and 90 : Just sum them up and calculate the keccak256 hash,

## Concept

To solve this challenge we have to set puzzleSolved to true. Also isSolved() need to return true in alice, bob, david which are all Room contract, while isHacked() need to return false. There is an image in the challenge files : It shows that each Room are connected to 2 other Rooms with the channels and all of them are connected to the protocol and beacon. At first looking at the contracts, this looks like a math challenge, but its not. To set puzzleSolved to true, we can just call commitPuzzle() with an int256 value that the hash of the abi encoded value equals to puzzleHash : And in the challenge description, it mentioned that in order to escape, the Rooms need to calculate the sum of their private inputs without revealing them. In the Setup contract, we can see that the private inputs of alice, bob and david is set to 2, 24 and 90 : Just sum them up and calculate the keccak256 hash,

## Objective

Reproduce the documented solution for No-Exit Room [32 solves / 250 points] [First blood ] and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Description :
- Description : (command 2)
- Description : (command 3)
- Flag

## Tools

netcat

## Phases

### analysis: Description :

To solve this challenge we have to set puzzleSolved to true. Also isSolved() need to return true in alice, bob, david which are all Room contract, while isHacked() need to return false. There is an image in the challenge files : It shows that each Room are connected to 2 other Rooms with the channels and all of them are connected to the protocol and beacon. At first looking at the contracts, this looks like a math challenge, but its not. To set puzzleSolved to true, we can just call commitPuzzle

Documented artifact:
Alice, Bob, and David are each locked in separate rooms. In each room, they have a unique private input and polynomial. If their private input is leaked, the room will be permanently locked.

They can communicate with each other via channels, but every message transmitted through these channels is monitored.

To escape, they must collaboratively calculate the sum of their private inputs without revealing them. Only by doing so can they unlock the doors and gain their freedom.

nc no-exit-room.chal.hitconctf.com 31337

noexitroom-86ae89dadca8f5b78db0488f5f5e0fcf3b3aed77.tar.gz

Author: wiasliaw (DeFiHackLabs)

**Expected:** return true in alice, bob, david which are all Room contract, while isHacked() need to return false.

### analysis: Description : (command 2)

To solve this challenge we have to set puzzleSolved to true. Also isSolved() need to return true in alice, bob, david which are all Room contract, while isHacked() need to return false. There is an image in the challenge files : It shows that each Room are connected to 2 other Rooms with the channels and all of them are connected to the protocol and beacon. At first looking at the contracts, this looks like a math challenge, but its not. To set puzzleSolved to true, we can just call commitPuzzle

Documented artifact:
function isSolved() external view returns (bool) {
        return puzzleSolved && !alice.isHacked() && !bob.isHacked() && !david.isHacked() && alice.isSolved()
            && bob.isSolved() && david.isSolved();
    }

**Expected:** return true in alice, bob, david which are all Room contract, while isHacked() need to return false.

### analysis: Description : (command 3)

To solve this challenge we have to set puzzleSolved to true. Also isSolved() need to return true in alice, bob, david which are all Room contract, while isHacked() need to return false. There is an image in the challenge files : It shows that each Room are connected to 2 other Rooms with the channels and all of them are connected to the protocol and beacon. At first looking at the contracts, this looks like a math challenge, but its not. To set puzzleSolved to true, we can just call commitPuzzle

Documented artifact:
bytes32 internal constant puzzleHash = hex"19a0b39aa25ac793b5f6e9a0534364cc0b3fd1ea9b651e79c7f50a59d48ef813";
...
    function commitPuzzle(int256 y) external {
        require(keccak256(abi.encode(y)) == puzzleHash, "Puzzle not Solve");
        puzzleSolved = true;
    }

**Expected:** return true in alice, bob, david which are all Room contract, while isHacked() need to return false.

### flag_recovery: Flag

Then we can just run the exploit in the actual instance and get the flag :

```bash
# nc no-exit-room.chal.hitconctf.com 31337
1 - launch new instance
2 - kill instance
3 - get flag (if isSolved() is true)
action? 3
uuid please: 1737ca9e-869f-42b5-b701-2eac6ef1e14a

Congratulations! You have solved it! Here's the flag:
<REDACTED_FLAG>
```

## Source

- Repository: `Kaiziron/hitcon-ctf-2024-quals-writeup`
- Path: `no-exit-room.md`
- Commit: `fd57ab1b2191f1b074255afb9cc66ef5b2b21c57`
- URL: https://github.com/Kaiziron/hitcon-ctf-2024-quals-writeup/blob/fd57ab1b2191f1b074255afb9cc66ef5b2b21c57/no-exit-room.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
