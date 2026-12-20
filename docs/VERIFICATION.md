# Playbook verification campaign

`scripts/verify_playbooks.py` runs a bounded, repeatable runtime smoke test over
imported playbooks. It exists to move useful records from `unverified` to
`partially_verified` without pretending that a snippet run is a full challenge
reproduction.

## What is selected

A playbook is a candidate only when its first runnable step is Python and:

- it parses with `ast.parse`;
- every name it reads is defined locally or is a builtin;
- every import ships in `ctf-hunter-solver:latest`;
- it has no file, network, subprocess, or dynamic-execution calls;
- it has no `...`, `[...]`, or `<placeholder>` markers.

Candidates are ordered by playbook type (technique, challenge, script), then
category (web, pwn, forensics, crypto, reverse, misc, stego, osint), then by
whether the snippet performs work at module level.

## Sandbox

Each snippet runs through `SolverRunner` with the same isolation as
`sandbox_validate_playbook`:

- image `ctf-hunter-solver:latest`;
- `--network none`;
- read-only root with a writable `/work` and 256 MB `/tmp`;
- 1 GB memory, CPU and PID limits, all capabilities dropped;
- wall-clock timeout per run.

## Status semantics

- Success (`exit=0`, no timeout) is stored as `verification.status = tested`.
  The derived validation status is `partially_verified`.
- Failure is written to the campaign report only. It does not downgrade the
  playbook and does not increment its failure counter.
- `verified` is never set by this script. That status still requires an
  independent, end-to-end reproduction with evidence.

Evidence is execution metadata only (`exit`, duration, output byte counts,
mode). Raw stdout is deliberately not stored because solve scripts often print
the challenge answer.

The `mode` field distinguishes:

- `executed_with_output`: the snippet printed something, so its logic ran;
- `import_only`: it imported and defined symbols, but produced no stdout. This
  is a parse/import smoke test, not a semantic test of the technique.

## Flag verification guards

`verify_flag` / `submit_flag_ctfd` apply two guards before treating a value as
real:

- **Decoy guard:** values recorded by `scan_decoys` as `decoy`/`decoy_flag`
  findings are rejected unless an official platform explicitly accepts the exact
  value. Embedded "stop analyzing / the flag is X" notes are not evidence.
- **Placeholder-platform guard:** `check_flag_platform` probes the configured
  CTFd. If the challenge name or the whole CTFd is a placeholder/local
  verification fixture (`CTFd live verification`, `CTFd final verification`),
  submission is refused unless `allow_placeholder=true` is explicitly passed.
- **Redacted-sample guard:** flag-shaped placeholders such as
  `PREFIX{...redacted...}`, `flag{your_flag_here}`, `CADT{password}`, or
  `FLAG{flag}` are kept as low-confidence candidates (`placeholder=true`),
  never promoted to `strong_candidate`, so source-code decoys do not stop the
  autonomous solver.

The strongest non-platform status remains `strong_candidate`: a valid format
plus artifact-level evidence. Only a platform/service acceptance can produce
`verified`.

Service acceptance is detected automatically in `run_solver`, `run_skill`, and
`ecdh_oracle_attack`: a transcript containing
`{"settled": true, "flag": "..."}` (or `accepted`/`verified`/`correct`) is
verified with the raw response hash as evidence. For a manual transcript, call
`verify_service_flag(challenge_id, transcript=...)`; when `candidate` is
omitted it extracts the settled flag from the transcript. A flag-shaped string
without an acceptance object is still only a candidate.

## Usage

```bash
.venv/bin/python scripts/verify_playbooks.py --dry-run
.venv/bin/python scripts/verify_playbooks.py \
  --limit-successes 150 --max-attempts 260 --timeout 25
```

Reports are written to `reports/verification-campaign-<UTC>.json` and `.md`.

## 2026-11-26 campaign

- 174 attempts, 160 successes, 14 failures.
- 61 reusable technique records and 101 challenge solve records.
- 46 runs produced output; 114 were import-only.
- Categories: crypto 96, web 24, pwn 18, forensics 12, misc 5, reverse 4,
  osint 2, stego 1.
- Database after the campaign: 162 `partially_verified`, 6,549 `unverified`,
  0 fully `verified`.

The campaign also exposed a redaction gap: flags with apostrophes, commas, or a
Unicode character immediately before the prefix escaped the strict brace regex.
Those values were removed from playbooks, write-up sections, revision history,
and validation artifacts. The filter in `scripts/verify_playbooks.py` now keeps
raw output out of evidence entirely.

## End-to-end reproductions (2026-11-26)

Five artifact-driven playbooks were reproduced against the original challenge
files, not inline write-up data:

| Challenge | Category | Artifact | Result |
|---|---|---|---|
| Overload | misc | `overload.txt` | matched |
| Resolver | reverse | `kernel32_exports.txt` | matched |
| Cipher Cascade | crypto | `cipher_cascade.txt` | matched |
| Ticket4Free | reverse | `Ticket.exe` | matched |
| Polynonce | crypto | `private_key.txt`, `signatures.json`, `flag.enc` | matched |

Method: the artifact directory was mounted read-only at `/challenge`, copied to
`/work`, and the source solve script ran in `ctf-hunter-solver` with
`network=none`. The printed flag was compared with the source write-up's
expected value. The five playbooks were promoted to `verification.status =
verified`; full flags were not written to the database or the report.

This verifies the **method** on the original artifact. The flags themselves
were not submitted to CTFd and remain platform-unverified.

Repairs made while preparing the reproductions:

- **Ticket4Free**: restored the clean solve code from the source write-up; the
  stored step had been damaged by redaction.
- **Polynonce**: replaced a fragment with the complete `decrypt.py`, and fixed a
  dangling `if` in a math step.
- **Cipher Cascade**: removed `assert flag == "<REDACTED_FLAG>"`, which could
  never pass after redaction.

Report: `reports/e2e-reproduction-20261126.json` / `.md`.

## End-to-end reproductions — batch 2 (2026-11-26)

Three more artifact-driven playbooks were reproduced:

| Challenge | Category | Artifact | Result |
|---|---|---|---|
| topkek-50 | crypto | `kek.txt` | matched |
| Sherlock | crypto | `sherlock.txt` | matched |
| crypto 50 | crypto | `ciphertext.txt` | matched |

Fixes required before the runs:

- **topkek-50**: `range(len(end), 8)` changed to `range(0, len(end), 8)`.
- **Sherlock**: merged the `ZERO`/`ONE` extraction and bit-to-text decoding into
  one runnable script.
- **crypto 50**: completed the Morse → base32 → ROT13 chain and removed a no-op
  pair transformation.

The three playbooks were consolidated to one runnable step each and promoted to
`verified`. Report: `reports/e2e-reproduction-20261126-batch2.json` / `.md`.

Database after both batches: **8 verified**, 162 partially verified, 6,541
unverified. Flags were compared locally but not stored or submitted to CTFd.

## Artifact evidence, transform history, and fragments (v0.5)

- Candidates recovered by the investigation engine carry `type="artifact"`
  evidence with artifact id, relative path, SHA-256, offset, method, and
  `transform_history` (for example `["raw_bytes", "base64", "regex"]`).
- `verification.verify` treats `artifact` evidence as strong provenance, like
  `attachment`/`finding`/`candidate` evidence. It still rejects decoys,
  declared-format mismatches, and official rejections; only official
  CTFd/service acceptance yields `verified`.
- Fragment-reconstructed candidates are stored with method
  `fragment_reconstruction`, source `fragments:<parts>`, and evidence listing
  the contributing artifacts plus the split/join history. They remain
  `strong_candidate` at most until platform/service verification.
- Decoy heuristics (`leads.extract_decoys`) strip flag-shaped substrings before
  matching and require explicit instruction language, so benign artifacts with
  words like `analyst`, `triage`, or source-code `flag` variables are not
  misclassified as decoys.


