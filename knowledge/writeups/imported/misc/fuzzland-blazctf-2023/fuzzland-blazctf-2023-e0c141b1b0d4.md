# tornado crash

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-58214EDF5BA0FECB`
> Repository: fuzzland/blazctf-2023
> Original path: solutions/tornado-crash.md
> Source: https://github.com/fuzzland/blazctf-2023/blob/935b686081e771aaf56e1a09c2b8bc4b425f4696/solutions/tornado-crash.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Blazctf 2023
**Difficulty:** 

## Description

The core of the issue in the 'Tornado Crash' challenge was that the smart contract responsible for verifying the uniqueness of nullifiers did not check whether the nullifier was within the bounds of the SNARK scalar field. This oversight meant that if a user submitted a nullifier x greater than or equal to p, it could effectively be used twice: once as x and once as x % p. Both forms would be valid within the circuit and generate successful proofs. This vulnerability allowed users to exploit the system by claiming the same transaction or action twice with two different yet technically valid nullifiers. When a user submitted a withdrawal with a nullifier x, since x had not been seen before, i

## Concept

The core of the issue in the 'Tornado Crash' challenge was that the smart contract responsible for verifying the uniqueness of nullifiers did not check whether the nullifier was within the bounds of the SNARK scalar field. This oversight meant that if a user submitted a nullifier x greater than or equal to p, it could effectively be used twice: once as x and once as x % p. Both forms would be valid within the circuit and generate successful proofs. This vulnerability allowed users to exploit the system by claiming the same transaction or action twice with two different yet technically valid nullifiers. When a user submitted a withdrawal with a nullifier x, since x had not been seen before, i

## Objective

Reproduce the documented solution for tornado crash and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Witness Generation
- Witness Generation (command 2)

## Tools

python

## Phases

### analysis: Witness Generation

After making a deposit, participants could generate a witness using the following command: In this command, NUMBER_OF_DEPOSIT represents the global position of your deposit transaction. The result of running this command would produce an output similar to:

```python
pk = genWitness(miximus, nullifier, sk, NUMBER_OF_DEPOSIT, tree_depth, fee, "../zksnark_element/pk.raw")
```

### analysis: Witness Generation (command 2)

After making a deposit, participants could generate a witness using the following command: In this command, NUMBER_OF_DEPOSIT represents the global position of your deposit transaction. The result of running this command would produce an output similar to:

Documented artifact:
"pk": {
  "a": [...],
  "a_p": [...],
  "b": [...],
  "b_p": [...],
  "c": [...],
  "c_p": [...],
  "h": [...],
  "k": [...],
  "input": [
    ..., 
    ..., 
    45826975940739001712875990737140574885322668875248592052086356330207943334071, 
    ..., 
    ...
  ]
}

## Source

- Repository: `fuzzland/blazctf-2023`
- Path: `solutions/tornado-crash.md`
- Commit: `935b686081e771aaf56e1a09c2b8bc4b425f4696`
- URL: https://github.com/fuzzland/blazctf-2023/blob/935b686081e771aaf56e1a09c2b8bc4b425f4696/solutions/tornado-crash.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
