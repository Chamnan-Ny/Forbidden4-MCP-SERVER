# Password Hunter — Strings

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-34B2E5615F4AC67F`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/EACAS/reverse/Password Hunter — Strings.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/reverse/Password%20Hunter%20—%20Strings.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** EACAS
**Difficulty:** 

## Description

In the depths of a forgotten corporate server, a rogue AI guards its secrets with nothing more than a simple password check. The password is hidden somewhere inside the binary like a digital Easter egg. Your mission: hunt it down using basic terminal sorcery and claim your first victory. Files: easy1.zip → easy1 (ELF 64-bit LSB executable, x86-64, statically linked, not stripped)

## Concept

In the depths of a forgotten corporate server, a rogue AI guards its secrets with nothing more than a simple password check. The password is hidden somewhere inside the binary like a digital Easter egg. Your mission: hunt it down using basic terminal sorcery and claim your first victory. Files: easy1.zip → easy1 (ELF 64-bit LSB executable, x86-64, statically linked, not stripped)

## Objective

Reproduce the documented solution for Password Hunter — Strings and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings

## Phases

### exploitation: Solution

A single strings command reveals everything: The password was stored as a plaintext string in the .rodata section — fully visible, with no obfuscation at all.

```bash
strings easy1 | grep -iE 'flag|password|enter|EACAS'
Enter the password:
<REDACTED_SECRET>
Correct! The flag is [REDACTED]
Wrong!
```

**Expected:** reveals everything: The password was stored as a plaintext string in the .

## Lessons Learned

- Always start with strings — plaintext secrets in .rodata are the lowest-hanging fruit in reverse engineering.
- Grep beats eyeballing — piping strings through a targeted grep -iE pattern (flag|password|enter|EACAS) turns a wall of output into the answer instantly.
- Static linking doesn't hide anything — this binary was statically linked, yet the secret sat in plain sight; linking style is irrelevant when the developer never obfuscated the data.
- Verify the flag by running it — feeding the recovered value back into the binary confirms the finding end-to-end.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/EACAS/reverse/Password Hunter — Strings.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/reverse/Password%20Hunter%20—%20Strings.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
