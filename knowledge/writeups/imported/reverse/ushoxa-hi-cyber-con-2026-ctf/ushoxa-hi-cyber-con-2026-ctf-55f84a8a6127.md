# Signal Lock

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3DC00025EF258060`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Reverse Engineering/Signal Lock/Signal Lock.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Reverse%20Engineering/Signal%20Lock/Signal%20Lock.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The .beam starts with 1f 8b. It's gzip-compressed, which the BEAM loader accepts transparently. Decompressed, it's a normal FOR1 … BEAM IFF container with the chunks Line Type AtU8 Code StrT ImpT ExpT LitT Meta. Even stripped, the atom table gives away the algorithm's shape: verify, ensure_exactly, transform, bxor, *, band, +, rotl, bsl, bsr, bor, unlock, keystream, sha256, crypto, hash, cipher. The literal table (LitT, zlib-compressed) holds {error,locked}, {error,bad_token} and a 48-byte binary, which is the encrypted flag.

## Concept

The .beam starts with 1f 8b. It's gzip-compressed, which the BEAM loader accepts transparently. Decompressed, it's a normal FOR1 … BEAM IFF container with the chunks Line Type AtU8 Code StrT ImpT ExpT LitT Meta. Even stripped, the atom table gives away the algorithm's shape: verify, ensure_exactly, transform, bxor, *, band, +, rotl, bsl, bsr, bor, unlock, keystream, sha256, crypto, hash, cipher. The literal table (LitT, zlib-compressed) holds {error,locked}, {error,bad_token} and a 48-byte binary, which is the encrypted flag.

## Objective

Reproduce the documented solution for Signal Lock and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Disassemble
- 3. Invert `transform
- 4. Unlock

## Tools

python, file

## Phases

### analysis: 2. Disassemble

There was no Erlang on the box and no root, so I ran apt-get download on erlang-base + erlang-crypto, unpacked them with dpkg-deb -x into a local prefix, and called erlexec through a small launcher. beam_disasm:file/1 then gave the full symbolic disassembly:

Documented artifact:
verify(>) ->                        % exactly 8 bytes, else {error,bad_token}
    case transform(N) of
        12675316763487955908 -> {ok, unlock(N)};
        _                    -> {error, locked}
    end.

transform(X) ->                                % all 64-bit, all bijective
    X1 = X bxor 16#A5A5…  (C1 = 11936128517019425370)
    X2 = X1 * 16#9E3779B97F4A7C15 mod 2^64     (golden-ratio constant, odd ⇒ invertible)
    X3 = rotl(X2, 29)
    X4 = X3 + 16#0123456789ABCDEF mod 2^64

### analysis: 3. Invert `transform`

Every step is a bijection on 64-bit words, so the target can be inverted directly with no brute force:

Documented artifact:
N = ((rotr(T − C3, 29)) · C2⁻¹ mod 2^64) ⊕ C1 = 0x67346d3330763372 = "g4m30v3r"

### analysis: 4. Unlock

unlock(N) XORs the 48-byte literal with a keystream made of SHA-256 blocks: During the CTF I confirmed it with the real module: signal_lock:verify(>) → {ok,>}. Any other input returns {error,locked}. solve/solve.py reproduces it in pure Python.

Documented artifact:
keystream = SHA256(> ‖ >) ‖ SHA256(> ‖ >)
flag      = cipher ⊕ keystream[0:48]

**Expected:** returns {error,locked}.

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Reverse Engineering/Signal Lock/Signal Lock.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Reverse%20Engineering/Signal%20Lock/Signal%20Lock.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
