# Chrono I

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93C944CC29C9BB85`
> Repository: hax1ng/css-ctf-2026-return-of-nexus
> Original path: crypto/chrono-i/README.md
> Source: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/crypto/chrono-i/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Unknown
**Difficulty:** 

## Description

We are handed an intercepted message with a timestamp and a ciphertext, and told the flag is hidden inside: The flavour text ("The time is always the key") and the title (Chrono) both point at the same thing: the timestamp *is* the key.

## Concept

Reproduce the documented solution for Chrono I and recover the flag.

## Objective

Reproduce the documented solution for Chrono I and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Vulnerability / core concept
- Exploitation
- Exploitation (command 2)
- Flag

## Tools

python

## Phases

### analysis: Vulnerability / core concept

This is a periodic Caesar cipher keyed by the timestamp digits. The key string is the timestamp stripped of all non-digits: For each alphabetic character of the ciphertext, subtract the next key digit modulo 26 (preserving case). Non-letters — braces and underscores — are copied straight through and, crucially, do not consume a key digit. The key index only advances on letters, and the 14-digit key simply repeats.

**Expected:** 20260921143507

### exploitation: Exploitation

The full recovery is in solve.py. The core is a dozen lines: Running it: The prefix resolves to CSSCTF and the body to the grammatical phrase every_second_hides_a_secret, confirming the key choice. (Advancing the key on punctuation as well produces garbage, which rules out that variant.)

```python
ciphertext = ""
key = "20260921143507"

def decrypt(text, digits):
    output, digit_index = [], 0
    for char in text:
        if char.isascii() and char.isalpha():
            base = ord("A" if char.isupper() else "a")
            shift = int(digits[digit_index % len(digits)])
            output.append(chr(base + (ord(char) - base - shift) % 26))
            digit_index += 1
        else:
            output.append(char)   # punctuation: copied, key not advanced
    return "".join(output)
```

### exploitation: Exploitation (command 2)

The full recovery is in solve.py. The core is a dozen lines: Running it: The prefix resolves to CSSCTF and the body to the grammatical phrase every_second_hides_a_secret, confirming the key choice. (Advancing the key on punctuation as well produces garbage, which rules out that variant.)

```bash
python3 solve.py
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- When the prompt says the *time* is the key, treat the timestamp digits literally as a repeating numeric shift key.
- A known flag prefix (CSSCTF) is a free six-character known-plaintext crib — align it with the ciphertext to read the shifts straight off.
- Preserving braces/underscores and only advancing the key on letters is the detail that makes the plaintext fall out cleanly.

## Source

- Repository: `hax1ng/css-ctf-2026-return-of-nexus`
- Path: `crypto/chrono-i/README.md`
- Commit: `7cbcbb44022c3743af5d20968d431f7a55caf583`
- URL: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/crypto/chrono-i/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
