# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C0CB27301C0A461`
> Repository: hackthebox/business-ctf-2025
> Original path: coding/Blackwire/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/coding/Blackwire/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Blackwire ​ 30th April 2025 / Document No. DYY.102.XX ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Medium ​ Classification: Official

## Concept

Blackwire ​ 30th April 2025 / Document No. DYY.102.XX ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Medium ​ Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Binary parsing
- Basic understanding of finite state machines

## Tools

python

## Phases

### analysis: Solving the challenge

The first part is parsing our input data. Since the transition table is not in sequential order, we will initialize it with zeros and then populate the opcodes in the correct indices. We are reading in 12 bits that represent the current state, and 8 bits representing the opcode needed to advance to the next state. Each transition is stored as transitions[state] = opcode, meaning that when the state machine is in state state and encounters the opcode opcode, it can move to state state+1. Next up,

```python
import sys
T, L = map(int, input().strip().split(' '))
```

### analysis: Solving the challenge (command 2)

The first part is parsing our input data. Since the transition table is not in sequential order, we will initialize it with zeros and then populate the opcodes in the correct indices. We are reading in 12 bits that represent the current state, and 8 bits representing the opcode needed to advance to the next state. Each transition is stored as transitions[state] = opcode, meaning that when the state machine is in state state and encounters the opcode opcode, it can move to state state+1. Next up,

```python
transitions = [0x00] * T
for _ in range(T):
  state = int(sys.stdin.read(12), 2)
  opcode =int(sys.stdin.read(8), 2)
  transitions[state] = opcode
```

### analysis: Solving the challenge (command 3)

The first part is parsing our input data. Since the transition table is not in sequential order, we will initialize it with zeros and then populate the opcodes in the correct indices. We are reading in 12 bits that represent the current state, and 8 bits representing the opcode needed to advance to the next state. Each transition is stored as transitions[state] = opcode, meaning that when the state machine is in state state and encounters the opcode opcode, it can move to state state+1. Next up,

```python
opcode_exec_stream = []
for i in range(0, L, 8):
  opcode_exec_stream.append(int(sys.stdin.read(8), 2))

# length of opcode_exec_stream since we are using 8-bit opcodes
m = L // 8
```

### analysis: What is dynamic programming ?

Dynamic programming is a technique used in programming to solve problems by breaking them down into smaller overlapping subproblems, solving each of those just once, and storing their results. You can think about it like caching your work. If we have already solved step 3, and need it again for step 7, we should reuse the solution instead of redoing all the work. Now, how can it be applied to this challenge? What the problem is really asking us to do, is to count the number of unique subsequence

```python
dp_table[i][j]
```

### analysis: What is dynamic programming ? (command 2)

Dynamic programming is a technique used in programming to solve problems by breaking them down into smaller overlapping subproblems, solving each of those just once, and storing their results. You can think about it like caching your work. If we have already solved step 3, and need it again for step 7, we should reuse the solution instead of redoing all the work. Now, how can it be applied to this challenge? What the problem is really asking us to do, is to count the number of unique subsequence

```python
dp_table[i][0] = 1
```

### analysis: What is dynamic programming ? (command 3)

Dynamic programming is a technique used in programming to solve problems by breaking them down into smaller overlapping subproblems, solving each of those just once, and storing their results. You can think about it like caching your work. If we have already solved step 3, and need it again for step 7, we should reuse the solution instead of redoing all the work. Now, how can it be applied to this challenge? What the problem is really asking us to do, is to count the number of unique subsequence

```python
dp_table[i][j] = dp_table[i - 1][j - 1] + dp_table[i - 1][j]
```

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `coding/Blackwire/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/coding/Blackwire/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
