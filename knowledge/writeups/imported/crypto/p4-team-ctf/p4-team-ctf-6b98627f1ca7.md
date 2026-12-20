# A2S [355 points] (10 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-89C2288ECAF38878`
> Repository: p4-team/ctf
> Original path: 2021-05-28-pwn2win/a2s/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2021-05-28-pwn2win/a2s/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2021 05 28 Pwn 2 Win
**Difficulty:** 

## Description

Public 2021 05 28 pwn 2 win write-up for A2S [355 points] (10 solves).

## Concept

Public 2021 05 28 pwn 2 win write-up for A2S [355 points] (10 solves).

## Objective

Reproduce the documented solution for A2S [355 points] (10 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
add_round_key(plain_state, self._key_matrices[0])
sub_bytes(plain_state)    # nonlinearity only here...
shift_rows(plain_state)
mix_columns(plain_state)
add_round_key(plain_state, self._key_matrices[1])
sub_bytes(plain_state)    # ...and here
shift_rows(plain_state)
mix_columns(plain_state)
add_round_key(plain_state, self._key_matrices[2])
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
add_round_key(plain_state, self._key_matrices[0])
shift_rows(plain_state)   # now before the sub_bytes
sub_bytes(plain_state)
mix_columns(plain_state)
add_round_key(plain_state, self._key_matrices[1])
sub_bytes(plain_state)
shift_rows(plain_state)
mix_columns(plain_state)
add_round_key(plain_state, self._key_matrices[2])
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
mix_columns(x) = f(x) ^ c         where f linear

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
mix_columns(S ^ K) = f(S ^ K) ^ c = f(S) ^ f(K) ^ c = mix_columns(S) ^ f(K)

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
add_round_key(plain_state, self._key_matrices[0])
shift_rows(plain_state)
sub_bytes(plain_state)
mix_columns(plain_state)
add_round_key(plain_state, self._key_matrices[1])
sub_bytes(plain_state)
shift_rows(plain_state)
add_round_key(plain_state, f(self._key_matrices[2]))
mix_columns(plain_state)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
sub_bytes(plain_state)
mix_columns(plain_state)
add_round_key(plain_state, self._key_matrices[1])
sub_bytes(plain_state)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2021-05-28-pwn2win/a2s/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2021-05-28-pwn2win/a2s/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
