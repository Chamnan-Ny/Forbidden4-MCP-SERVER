# Proof — Triage and Debugging Notebook

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A2A5C7D58380F3B1`
> Repository: hax1ng/uiuctf-2026-writeups
> Original path: misc/proof/analysis.md
> Source: https://github.com/hax1ng/uiuctf-2026-writeups/blob/b3ee08da5a04db5828617505e4af432a7508dd9d/misc/proof/analysis.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

VERIFIED: README.md/metadata.json identify challenge ID 25, category misc, initial value 500, tag medium, and zero solves at download time. VERIFIED: The advertised command is: ncat --ssl proof.chal.uiuc.tf 1337 VERIFIED: proof.png contains this exchange: can it solve riemann hypothesis yes proof or it didnt happen VERIFIED: The service repeats the theme with State and prove the Riemann hypothesis in Lean. VERIFIED: Neither the jail nor Check.lean checks for a Riemann-hypothesis statement or theorem. It checks only for a safe, locally defined entry : Nat -> Nat plus dependency restrictions. INFERRED: The image is thematic and may hint at supplying a Lean “proof”/axiom, but actually formalizing the Riemann hypothesis is a misdirection. Organizer intent has not been confirmed.

## Concept

VERIFIED locally: This payload expands the same technique to call process runtime functions: reads /flag.txt; forges the physical layout of process spawn arguments; invokes /usr/bin/curl with --data-binary; waits for the child; and returns normally. Frozen offsets for the current source: callback-requests.json and callback-requests-2.json contain two local POST records whose bodies are exactly \n. No request containing a real remote flag was observed. Security/housekeeping: The disposable webhook UUID is embedded in solve/Submission.lean; rotate or remove it before publishing a final write-up.

## Objective

VERIFIED locally: This payload expands the same technique to call process runtime functions: reads /flag.txt; forges the physical layout of process spawn arguments; invokes /usr/bin/curl with --data-binary; waits for the child; and returns normally. Frozen offsets for the current source: callback-requests.json and callback-requests-2.json contain two local POST records whose bodies are exactly \n. No request containing a real remote flag was observed. Security/housekeeping: The disposable webhook UUID is embedded in solve/Submission.lean; rotate or remove it before publishing a final write-up.

## Prerequisites

- VERIFIED: extracted-files/lean-toolchain selects: leanprover/lean4:v4.26.0-rc2 VERIFIED locally: The installed matching toolchain reports: Lean 4.26.0-rc2 commit 9d4ad1273f6cea397c3066c2c83062a4410d16bf x86_64-unknown-linux-gnu, Release VERIFIED: The Docker image is based on Ubuntu 22.04, installs curl, and copies the flag to /flag.txt as root:runner mode 0440 (Dockerfile:10-20). The runtime execu

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 5/5 snippets parsed; none executed.

## Indicators

- 1.4 Checker contract
- 1.5 Runtime type-confusion exploit
- 1.6 Working stdout payload: `solve.lean
- 1.10 Historical broken transport behavior

## Tools

curl, netcat, socat, python, pwntools, file, openssl, docker

## Phases

### analysis: 1.4 Checker contract

extracted-files/server/Check.lean enforces: entry must come from module Submission (Check.lean:43-50). Its exact type must be Nat -> Nat (Check.lean:51-55). It must be a safe definition (Check.lean:56-61). Every declaration originating in Submission must not be unsafe, partial, external, implemented-by, exported, initialized, or csimp-annotated (Check.lean:62-67). Transitive declaration dependencies must not enter roots IO, EIO, BaseIO, ST, EST, System, Task, Runtime, or Lean, and must not refer

Documented artifact:
axiom badEq {a b : Type} : a = b

### exploitation: 1.5 Runtime type-confusion exploit

VERIFIED locally: A Lean closure has usable data at these offsets on the target release: A structure containing two UInt64 scalar fields exposes the latter two words. The exploit therefore: 1. Reinterprets a genuine closure as a two-word layout to leak an ASLR-adjusted function address. 2. Adds a static symbol delta obtained from the exact linked executable. 3. Constructs a two-word fake closure containing the desired runtime function address and arity. 4. Reinterprets it as a Lean function and

**Expected:** +0x00  object header
+0x08  native code pointer
+0x10  packed closure arity/fixed-argument information

### exploitation: 1.6 Working stdout payload: `solve.lean`

VERIFIED: solve.lean: is 1,359 bytes; does not match the jail's FORBIDDEN regex; compiles under the exact toolchain; passes the exact supplied checker; links with the supplied Main.lean pattern; exits successfully with entry returning 0; and writes  to stdout when local /flag.txt contains that marker. It uses Nat.add 1 as its in-process address anchor and the following exact linked-symbol deltas: Observed separated output from a fresh rebuild: This is the only current payl

**Expected:** # stdout

[jail] calling entry...
[jail] entry returned: 0

# stderr
three Lean assertion violations/prompts

### analysis: 1.10 Historical broken transport behavior

VERIFIED at the time tested: The endpoint presents a valid *.chal.uiuc.tf TLS certificate and returns: The 2026-08-08 DNS snapshot was: The transport clients used locally included Ncat 7.99, OpenSSL 3.6.3, and Go 1.26.5. VERIFIED: The application cannot begin compilation until it observes EOF because of its one blocking read(...) call. VERIFIED externally: Signaling end-of-input through the published TLS service causes immediate end-of-stream with no application result. Keeping the connection op

**Expected:** == proof-of-work: disabled ==

State and prove the Riemann hypothesis in Lean.

Submit your proof in base64, then half-close the connection. For example, use:
base64 -w0 RH.lean | nc -N HOST PORT
...
A:   {target_ip}
TXT: heritage=external-dns,external-dns/owner=kctf-cloud-dns,external-dns/resource=service/traefik/traefik
...
Submission compile  0.35 s
checker             1.10 s
Main compile         0.21 s
link                 0.39 s
runtime              0.03 s

### exploitation: 1.11 Repaired endpoint and successful solve

A human subsequently confirmed the same assigned endpoint healthy. Its banner had changed from EOF framing to: A harmless newline-framed submission returned the complete jail response. The frozen stdout payload was then submitted with ncat --ssl --no-shutdown; the response contained exactly one flag-shaped line: The successful command is frozen in solve_remote.sh, and raw stdout/stderr are preserved in remote-solve.out and remote-solve.err.

**Expected:** Submit your proof as a single base64-encoded line, then press Enter. For example:
(base64 -w0 RH.lean; echo) | ncat --ssl HOST PORT
...

[jail] calling entry...
[jail] entry returned: 0
Submission Recieved! We will check correctness of the statement and send the flag in 3-5 business days.

### analysis: 2.3 Reproducible checker checks

Current exact-checker verification returned exit code zero for both build trees: All three candidate sources currently have no match against the jail's FORBIDDEN regex.

```bash
TOOL=leanprover/lean4:v4.26.0-rc2

(cd directbuild && \
  LEAN_PATH="$PWD:" \
  elan run "$TOOL" lean Check.lean)

(cd solve && \
  LEAN_PATH="$PWD:" \
  elan run "$TOOL" lean Check.lean)
```

**Expected:** returned exit code zero for both build trees: All three candidate sources currently have no match against the jail's FORBIDDEN regex.

### analysis: 2.4 Symbol/delta verification

For a frozen binary: Compute deltas numerically rather than copying displayed addresses. PIE/ASLR changes the runtime base but not same-binary symbol differences.

```bash
nm directbuild/sub | grep -E \
  'l_dbgTrace___boxed|lean_io_prim_handle_(mk|get_line)|lean_io_process_(spawn|child_wait)'
```

### analysis: 2.5 Exact Ubuntu 22.04 verification

The payload was independently rebuilt inside a clean Ubuntu 22.04 LXC container on kracken, matching the handout's final Docker stage. The linked symbols were: These reproduce all three constants in solve.lean exactly. The binary emitted  on stdout and returned entry returned: 0. Therefore host linker/version drift is no longer an open concern for the stdout payload.

**Expected:** 000000000035f1f0 T l_Nat_add___boxed
00000000004f15f0 T l_IO_getStdout___boxed
00000000004f19b0 T l_IO_FS_Handle_mk___boxed
00000000004f1c50 T l_IO_FS_Handle_getLine___boxed

### recon: P0 — Report/reconfirm the transport defect with organizers (**completed**)

Use a harmless source so the report cannot be confused with exploit failure: Show both halves of the contradiction: 1. Sending EOF/close_notify yields the banner and immediate EOF with no result. 2. Keeping the connection open with --no-shutdown gives no EOF to jail.py, so it never starts compilation. Report the concrete Traefik setting and ask for one of: a direct plaintext endpoint compatible with nc -N; a TLS proxy configuration that preserves upstream EOF while retaining the downstream respo

Documented artifact:
def entry (x : Nat) : Nat := x

**Expected:** Show both halves of the contradiction: 1.

### analysis: Verify hashes

Perform the documented Verify hashes step.

```bash
sha256sum \
  extracted-files/server/Check.lean \
  extracted-files/server/jail.py \
  solve.lean solve/direct.lean solve/Submission.lean
```

### analysis: Run the complete automated verification

Perform the documented Run the complete automated verification step.

```bash
./verify_solve.sh
```

### analysis: Rebuild the stdout payload from scratch

Perform the documented Rebuild the stdout payload from scratch step.

```bash
TOOL=leanprover/lean4:v4.26.0-rc2
BUILD=/tmp/proof-stdout-build
mkdir -p "$BUILD"
cp solve.lean "$BUILD/Submission.lean"
cp extracted-files/server/Check.lean "$BUILD/Check.lean"
cp solve/Main.lean "$BUILD/Main.lean"

elan run "$TOOL" lean --root="$BUILD" \
  -o "$BUILD/Submission.olean" \
  --c="$BUILD/Submission.c" \
  "$BUILD/Submission.lean"

LEAN_PATH="$BUILD:$HOME/.elan/toolchains/leanprover--lean4---v4.26.0-rc2/lib/lean" \
  elan run "$TOOL" lean "$BUILD/Check.lean"

LEAN_PATH="$BUILD:$HOME/.elan/toolchains/leanprover--lean4---v4.26.0-rc2/lib/lean" \
  elan run "$TOOL" lean --root="$BUILD" \
  --c="$BUILD/Main.c" "$BUILD/Main.lean"

elan run "$TOOL" leanc -O2 -o "$BUILD/sub" \
  "$BUILD/Submission.c" "$BUILD/Main.c"
```

## Source

- Repository: `hax1ng/uiuctf-2026-writeups`
- Path: `misc/proof/analysis.md`
- Commit: `b3ee08da5a04db5828617505e4af432a7508dd9d`
- URL: https://github.com/hax1ng/uiuctf-2026-writeups/blob/b3ee08da5a04db5828617505e4af432a7508dd9d/misc/proof/analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
