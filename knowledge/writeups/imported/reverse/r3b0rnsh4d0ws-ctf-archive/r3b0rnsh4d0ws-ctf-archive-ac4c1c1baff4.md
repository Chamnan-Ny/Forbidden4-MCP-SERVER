# BushBash — ⟨⟩⟨⟩⟨⟩⟨⟩⟨⟩⟨⟩ (Template Cipher)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8A2F6C2AD28FFC79`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/BushBash/Reverse/bushbash_template_cipher.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/BushBash/Reverse/bushbash_template_cipher.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** CTF Archive
**Difficulty:** 

## Description

Agent sent a coded message: key [10,21,99,4,534,24,63,57,102,38,0,123,53,674,12,57], ciphertext [221,75,97,125,30,124,51,122,15,186,39,46,74,175,120,83,219,165]. Attached: main.cpp + <><><><><><>.hpp — a "horribly obfuscated encryption implementation with lots of templates... nearly nothing in the compiled program."

## Concept

Agent sent a coded message: key [10,21,99,4,534,24,63,57,102,38,0,123,53,674,12,57], ciphertext [221,75,97,125,30,124,51,122,15,186,39,46,74,175,120,83,219,165]. Attached: main.cpp + <><><><><><>.hpp — a "horribly obfuscated encryption implementation with lots of templates... nearly nothing in the compiled program."

## Objective

Reproduce the documented solution for BushBash — ⟨⟩⟨⟩⟨⟩⟨⟩⟨⟩⟨⟩ (Template Cipher) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Technique: C++ template metaprogramming as a compile-time interpreter
- Key insight

## Phases

### analysis: Technique: C++ template metaprogramming as a compile-time interpreter

The header is a full compile-time VM in templates: IDXV int literal · OWRC/YVDD cons-list/nil · RCYK env binding TWDL nth element · BJDC var lookup · XBGW evaluator Ops: EPMS=+, KZRJ=*, RCOB=%, QVTC=^, CFDD=list index CWCE state threading: JLLV=assign, JWTR=prepend, ITFH=save/restore, HPFP=repeat N, KJAT=sequence Program: 9 outer iterations; per flag-byte pair (f[2i], f[2i+1]) run 16 rounds:

Documented artifact:
s = WVTF * (key[j]+1);  z = ((FNHJ + s) * 17) % 135
(RLGL, FNHJ) = (FNHJ, RLGL ^ z)

### analysis: Key insight

WVTF only accumulates ciphertext bytes → each pair decrypts backwards independently, no brute force:

Documented artifact:
for j in 15..0: s = WVTF*(key[j]+1); z = ((RLGL+s)*17)%135; (RLGL,FNHJ)=(FNHJ^z,RLGL)

## Lessons Learned

- TMP "encryptors" = compile-time interpreters → translate to a small DSL, don't fight types.
- Feistel-style ciphers invert per-block when round keys derive only from known output.
- Authoring: meaningless struct names + using aliases + decoy comments are cheap obfuscation; the design weakness (state = function of ciphertext) is what kills it.

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/BushBash/Reverse/bushbash_template_cipher.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/BushBash/Reverse/bushbash_template_cipher.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
