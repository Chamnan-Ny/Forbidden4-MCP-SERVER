# Guess It" CTF Challenge Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CE59E975D664DBE6`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/misc/Guess it/telenor/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/misc/Guess%20it/telenor/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

The "Guess It" challenge presents a multi-level guessing game where players must correctly guess: Level 1: A number between 0-9 Level 2: A letter between A-Z Level 3: An emoji from a list of 20 options Level 4: Another emoji from a different list of 20 options Level 5: A character from the set 0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ! The catch? You must guess all 5 levels correctly in sequence to win, and the answers change periodically.

## Concept

Upon examining the server.py file, we identified several key characteristics: 1. Answer Rotation: Answers for all levels rotate randomly every 60 seconds 2. Sequential Validation: Each level must be passed before progressing to the next 3. Sleep Delay: The eval_guess() function on the server includes a 0.5-second sleep before checking each answer 4. Connection Handling: The server accepts up to 25 concurrent connections

## Objective

Reproduce the documented solution for Guess It" CTF Challenge Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Key Implementation Details
- Key Implementation Details (command 2)

## Tools

python, file

## Phases

### analysis: Key Implementation Details

First, we define all possible answers for each level in a single list: Then we use a clean loop to brute-force each level sequentially: This approach: 1. Iterates through each level's answer set 2. For each level, tries all possible answers in parallel with the previously discovered answers prepended 3. Filters out failed attempts (which return None) and adds successful guesses to known_answers The make_guess() function: Establishes a connection to the server Sends guesses for each level in the

```python
level_answers = [
    map(str.encode, string.digits),  # Level 1: 0-9
    map(str.encode, string.ascii_uppercase),  # Level 2: A-Z
    map(str.encode, "😊❤️⭐🔥🌈..."),  # Level 3: emoji set 1
    map(str.encode, "😄💖🌊🍉..."),  # Level 4: emoji set 2
    map(str.encode, "0123456789abc...XYZ!")  # Level 5: alphanumeric + !
]
```

**Fallback:** if successful, or None if any guess fails Extracts and prints the flag when found By using a pool of 25 workers (matching the server's connection limit), we can effectively brute-force each level within the 60-second rotation window, gradually building up our sequence of correct answers until we com

### analysis: Key Implementation Details (command 2)

First, we define all possible answers for each level in a single list: Then we use a clean loop to brute-force each level sequentially: This approach: 1. Iterates through each level's answer set 2. For each level, tries all possible answers in parallel with the previously discovered answers prepended 3. Filters out failed attempts (which return None) and adds successful guesses to known_answers The make_guess() function: Establishes a connection to the server Sends guesses for each level in the

```python
known_answers: list[bytes] = []

    with multiprocessing.Pool(25) as p:
        for answers in level_answers:
            known_answers.extend(
                filter(
                    lambda x: x is not None,
                    p.map(make_guess, [(*known_answers, c) for c in answers]))
                )
```

**Fallback:** if successful, or None if any guess fails Extracts and prints the flag when found By using a pool of 25 workers (matching the server's connection limit), we can effectively brute-force each level within the 60-second rotation window, gradually building up our sequence of correct answers until we com

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/misc/Guess it/telenor/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/misc/Guess%20it/telenor/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
