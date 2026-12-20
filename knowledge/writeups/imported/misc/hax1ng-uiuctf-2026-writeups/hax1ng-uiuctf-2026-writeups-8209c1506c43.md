# Proof (misc, challenge 25) — solve notes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE2A69D08FEB5911`
> Repository: hax1ng/uiuctf-2026-writeups
> Original path: misc/proof/notes.md
> Source: https://github.com/hax1ng/uiuctf-2026-writeups/blob/b3ee08da5a04db5828617505e4af432a7508dd9d/misc/proof/notes.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Solved. The repaired remote service executed solve.lean and returned: The response is preserved in remote-solve.out; it also contains entry returned: 0 and the normal acceptance message. The flag was validated against the configured regex and written to flag.txt. The Lean sandbox/compiler exploit is validated against the exact leanprover/lean4:v4.26.0-rc2 release used by the handout. solve.lean: 1. passes the Python FORBIDDEN regex; 2. compiles to .olean and C; 3. passes the provided Check.lean; and 4. when linked with the provided Main.lean, reads the configured flag file and writes its contents to stdout, then lets entry return 0 normally. The first published instance could not return resu

## Concept

Reproduce the documented solution for Proof (misc, challenge 25) — solve notes and recover the flag.

## Objective

Reproduce the documented solution for Proof (misc, challenge 25) — solve notes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Result
- Vulnerability
- Exact local verification
- Historical remote transport reproduction

## Tools

curl, socat, python, file, openssl

## Phases

### analysis: Result

Solved. The repaired remote service executed solve.lean and returned: The response is preserved in remote-solve.out; it also contains entry returned: 0 and the normal acceptance message. The flag was validated against the configured regex and written to flag.txt. The Lean sandbox/compiler exploit is validated against the exact leanprover/lean4:v4.26.0-rc2 release used by the handout. solve.lean: 1. passes the Python FORBIDDEN regex; 2. compiles to .olean and C; 3. passes the provided Check.lean;

```bash
(base64 -w0 solve.lean; echo) \
  | ncat --ssl --no-shutdown proof.chal.uiuc.tf 1337
```

### analysis: Vulnerability

Check.lean rejects direct references to unsafeCast, but permits arbitrary axioms. The axiom makes cast badEq a logically "safe" replacement for unsafeCast. @[noinline] is necessary to keep the compiler from reducing the forged function value to unreachable code. Lean closures begin with: A structure with two UInt64 fields has scalar fields at offsets +0x08 and +0x10. Casting a real Nat.add 1 closure to ClosureLayout leaks the ASLR-adjusted address of l_Nat_add_boxed. Casting ClosureLayout.mk tar

Documented artifact:
axiom badEq {a b : Type} : a = b

**Expected:** +0x00 object header
+0x08 native code pointer
+0x10 uint16 arity, uint16 fixed-argument count
...
l_IO_getStdout___boxed       - l_Nat_add___boxed = 0x192400
l_IO_FS_Handle_mk___boxed    - l_Nat_add___boxed = 0x1927c0
l_IO_FS_Handle_getLine___boxed - l_Nat_add___boxed = 0x192a60

### analysis: Exact local verification

Using an extracted copy of the official v4.26.0-rc2 Linux release as $LEAN_ROOT: For a full local test, substitute a readable challenge-local file path for /flag.txt, generate the provided Main.lean, link both C artifacts with $LEAN_ROOT/bin/leanc -O2, and pipe many C lines to the executable (as jail.py does for Lean runtime assertion prompts). This produced the local handout placeholder on stdout and exited successfully with entry returned: 0.

```bash
mkdir -p local-test
cp solve.lean local-test/Submission.lean
cp extracted-files/server/Check.lean local-test/Check.lean

$LEAN_ROOT/bin/lean --root=local-test \
  -o local-test/Submission.olean \
  --c=local-test/Submission.c local-test/Submission.lean

LEAN_PATH="local-test:$LEAN_ROOT/lib/lean" \
  $LEAN_ROOT/bin/lean local-test/Check.lean
```

**Expected:** returned: 0.

### analysis: Historical remote transport reproduction

The assigned endpoint is exactly the README endpoint: send.py solve.lean implements a real TLS write-half-close with gnutls_bye(..., GNUTLS_SHUT_WR). The endpoint returns its welcome banner, accepts the encoded source, and then immediately returns TLS EOF without the backend result. Raw TCP SHUT_WR beneath TLS instead produces a fatal TLS alert. ncat --ssl, OpenSSL, socat, Python ssl.MemoryBIO, and GnuTLS all reproduced the loss of the server response. A repaired transport is now run as requeste

```bash
./solve_remote.sh
```

**Expected:** proof.chal.uiuc.tf:1337 (TLS)

## Source

- Repository: `hax1ng/uiuctf-2026-writeups`
- Path: `misc/proof/notes.md`
- Commit: `b3ee08da5a04db5828617505e4af432a7508dd9d`
- URL: https://github.com/hax1ng/uiuctf-2026-writeups/blob/b3ee08da5a04db5828617505e4af432a7508dd9d/misc/proof/notes.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
