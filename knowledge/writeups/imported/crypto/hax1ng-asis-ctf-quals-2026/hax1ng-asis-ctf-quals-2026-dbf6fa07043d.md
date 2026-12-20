# Hackel

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3935C8F7A04A4381`
> Repository: hax1ng/ASIS-CTF-Quals-2026
> Original path: crypto/hackel/README.md
> Source: https://github.com/hax1ng/ASIS-CTF-Quals-2026/blob/6fbef758995349449251592772d5605ed40b7da5/crypto/hackel/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

A remote service (nc 3771) themed around permutation groups and algebraic presentations. It advertises a search space of more than 1.6 quadrillion possible states and challenges you to recover an "equivalent key" or beat an interactive speed challenge. The menu:

## Concept

Reproduce the documented solution for Hackel and recover the flag.

## Objective

Reproduce the documented solution for Hackel and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Vulnerability / Core Concept
- Exploitation
- Exploitation (command 2)

## Tools

netcat, python

## Phases

### analysis: Initial Analysis

Option 1 shows a group presentation with generators A–E / a–e and relations such as AB = C, AD = BC, CD = E. The "intended" hard problem is to recover how these abstract moves act as permutations of 11 objects, giving an apparent search space of which is where the "over 1.6 quadrillion states" theme comes from. Option 2 provides 16 known-zero words and 16 known-one words. The number of a characters varies, so the list looks random, but the underlying structure is trivial:

**Expected:** (11!)^2 = 1,593,350,922,240,000
...
Known zero: a^k        (only the letter a)
Known one:  a^k b       (an a-run followed by exactly one b)

### analysis: Vulnerability / Core Concept

The training data leaks its own labels. Every one-word contains a b; no zero-word does. The "classifier" the whole group-theory construction is supposed to hide reduces to a single test: No permutation recovery, no quadrillion-state search — the spelling of each word gives away the bit. This is the classic "expensive lock with a red sticker on every key" trap: before attempting cryptanalysis, compare the labelled examples and look for a structural difference. The encrypted flag (option 2) is 496

**Expected:** word contains b  ->  1
word has no b    ->  0

### exploitation: Exploitation

Option 5 sends 16 fresh words and asks for a classification within a 5-second window. For each word we send 1 if it contains b, else 0. See solve.py: The same rule applied to the 496 flag words also decodes it offline: Running the solver:

```python
challenge = recv_until(sock, b"Your Classification Bits: ")
words = re.search(rb"Challenge Words: (.+)\n", challenge).group(1).split()

# Every zero training sample is a^k, and every one sample is a^k*b.
bits = b"".join(b"1" if b"b" in word else b"0" for word in words)
sock.sendall(bits + b"\n")
```

**Expected:** [+] CHALLENGE PASSED!
[+] FLAG:

### exploitation: Exploitation (command 2)

Option 5 sends 16 fresh words and asks for a classification within a 5-second window. For each word we send 1 if it contains b, else 0. See solve.py: The same rule applied to the 496 flag words also decodes it offline: Running the solver:

```python
bits = "".join("1" if "b" in word else "0" for word in flag_words)
flag = bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits), 8))
```

**Expected:** [+] CHALLENGE PASSED!
[+] FLAG:

## Lessons Learned

- Fancy mathematics cannot rescue data that leaks its label directly.
- Always compare the known/labelled examples for a simple structural difference before

## Source

- Repository: `hax1ng/ASIS-CTF-Quals-2026`
- Path: `crypto/hackel/README.md`
- Commit: `6fbef758995349449251592772d5605ed40b7da5`
- URL: https://github.com/hax1ng/ASIS-CTF-Quals-2026/blob/6fbef758995349449251592772d5605ed40b7da5/crypto/hackel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
