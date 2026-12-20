# Just Bun It

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-52591957DA1179E9`
> Repository: L3AK-TEAM/L3akCTF-2025-public
> Original path: rev/JustBunIt/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/rev/JustBunIt/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2025 Public
**Difficulty:** 

## Description

The Buniverse is in trouble, and only the cleverest bunnies can crack the code! The secret flag is hidden, and you'll need to nibble your way through some tricky numbers to find it. Don't let this challenge carrot away from you—put on your thinking ears and get ready to bun-leash your skills! Contestants are provided with a mysterious binary named runme and a file called input.txt containing pairs of numbers. This binary takes in two numbers as command-line arguments. For example: To find the whole flag, feed each pair of numbers from input.txt to the binary (one pair at a time) and collect all the characters! Can you out-hop the rest and claim the flag? Good luck, and may your paws be swift and your guesses un-fur-gettable!

## Concept

The Buniverse is in trouble, and only the cleverest bunnies can crack the code! The secret flag is hidden, and you'll need to nibble your way through some tricky numbers to find it. Don't let this challenge carrot away from you—put on your thinking ears and get ready to bun-leash your skills! Contestants are provided with a mysterious binary named runme and a file called input.txt containing pairs of numbers. This binary takes in two numbers as command-line arguments. For example: To find the whole flag, feed each pair of numbers from input.txt to the binary (one pair at a time) and collect all the characters! Can you out-hop the rest and claim the flag? Good luck, and may your paws be swift and your guesses un-fur-gettable!

## Objective

Reproduce the documented solution for Just Bun It and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
./runme 4843 0.362
```

## Source

- Repository: `L3AK-TEAM/L3akCTF-2025-public`
- Path: `rev/JustBunIt/README.md`
- Commit: `74f9e7c5868af009e76839ef874aa7746c4d145d`
- URL: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/rev/JustBunIt/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
