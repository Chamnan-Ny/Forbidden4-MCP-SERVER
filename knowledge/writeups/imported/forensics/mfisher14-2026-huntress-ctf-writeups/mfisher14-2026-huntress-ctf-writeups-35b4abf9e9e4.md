# Day 29 - Metadata Forensics: "Trust Issues" (x509.sha256 fingerprint)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD0D195D5A9E47AE`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-29/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-29/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (identical across modes): Certificates appear in binaries, packages, mail, captures, and disk images. Fingerprint each one, collapse duplicates, and identify the trust claim unsupported by evidence. The prompt is flavour. The actual work is one property per question. Delivered bytes (base): a single ZIP, metadata-day-29-evidence.zip (672 bytes), containing one member, certificate-001.pem (709 bytes) - a PEM-encoded X.509 certificate, un-encrypted. The question (base): id d29-x509-001-x509-sha256-fingerprint "Determine x509.sha256_fingerprint for certificate-001.pem." answer format: {"kind": "pattern", "syntax": "exact 64-character hexadecimal SHA-256 value; use no prefix, spaces, or explanatory text"} normalization: case_insensitive artifact chain: metadata-day-29-evidence.zip -> certificate-001.pem So: one certificate, one answer, a bare 64-hex SHA-256. The format line forbids a

## Concept

Prompt (identical across modes): Certificates appear in binaries, packages, mail, captures, and disk images. Fingerprint each one, collapse duplicates, and identify the trust claim unsupported by evidence. The prompt is flavour. The actual work is one property per question. Delivered bytes (base): a single ZIP, metadata-day-29-evidence.zip (672 bytes), containing one member, certificate-001.pem (709 bytes) - a PEM-encoded X.509 certificate, un-encrypted. The question (base): id d29-x509-001-x509-sha256-fingerprint "Determine x509.sha256_fingerprint for certificate-001.pem." answer format: {"kind": "pattern", "syntax": "exact 64-character hexadecimal SHA-256 value; use no prefix, spaces, or explanatory text"} normalization: case_insensitive artifact chain: metadata-day-29-evidence.zip -> certificate-001.pem So: one certificate, one answer, a bare 64-hex SHA-256. The format line forbids a

## Objective

Reproduce the documented solution for Day 29 - Metadata Forensics: "Trust Issues" (x509.sha256 fingerprint) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- 2. The solve path by hand
- 2. The solve path by hand (command 2)
- 2. The solve path by hand (command 3)

## Tools

python, file, openssl

## Phases

### analysis: 1. The task

Prompt (identical across modes): Certificates appear in binaries, packages, mail, captures, and disk images. Fingerprint each one, collapse duplicates, and identify the trust claim unsupported by evidence. The prompt is flavour. The actual work is one property per question. Delivered bytes (base): a single ZIP, metadata-day-29-evidence.zip (672 bytes), containing one member, certificate-001.pem (709 bytes) - a PEM-encoded X.509 certificate, un-encrypted. The question (base): id d29-x509-001-x509

Documented artifact:
subject  CN=arena-.example.test, O=Huntress CTF, C=US   (CN is variant-specific)
issuer   = subject         (self-signed: subject == issuer)
sig_alg  ed25519
basicConstraints  CA = FALSE

### exploitation: 2. The solve path by hand

A certificate's "SHA-256 fingerprint" (or thumbprint) is, by universal convention, the SHA-256 of the certificate's DER encoding - the raw binary cert - *not* the SHA-256 of the ASCII PEM file. This is the one thing to get right. Pull the member out of the ZIP and look at it: Compute the fingerprint the standard way - decode PEM base64 between the armor lines to DER, then SHA-256 the DER: Or do the decode explicitly, which makes the DER-vs-PEM point concrete: The two digests differ. The whole le

```bash
cd /tmp && mkdir d29x && cd d29x
unzip -o /path/to/metadata-day-29-evidence.zip        # -> certificate-001.pem
head -1 certificate-001.pem                           # -----BEGIN CERTIFICATE-----
grep -c 'BEGIN CERTIFICATE' certificate-001.pem        # 1  (exactly one cert; no ambiguity)
```

### exploitation: 2. The solve path by hand (command 2)

A certificate's "SHA-256 fingerprint" (or thumbprint) is, by universal convention, the SHA-256 of the certificate's DER encoding - the raw binary cert - *not* the SHA-256 of the ASCII PEM file. This is the one thing to get right. Pull the member out of the ZIP and look at it: Compute the fingerprint the standard way - decode PEM base64 between the armor lines to DER, then SHA-256 the DER: Or do the decode explicitly, which makes the DER-vs-PEM point concrete: The two digests differ. The whole le

```bash
# openssl prints it with colons and uppercase; the judge wants bare lowercase hex:
openssl x509 -in certificate-001.pem -noout -fingerprint -sha256
#   sha256 Fingerprint=B4:66:FD:BF:...:81        <- NOT the submittable form

# strip the label/colons and lowercase it:
openssl x509 -in certificate-001.pem -noout -fingerprint -sha256 \
  | sed 's/.*=//; s/://g' | tr 'A-F' 'a-f'
#   b466fdbf8b8b8cb2d0b632bd24eb875576b44edb85f18f90f53dcdea1a0ec781   (variant-specific)
```

### exploitation: 2. The solve path by hand (command 3)

A certificate's "SHA-256 fingerprint" (or thumbprint) is, by universal convention, the SHA-256 of the certificate's DER encoding - the raw binary cert - *not* the SHA-256 of the ASCII PEM file. This is the one thing to get right. Pull the member out of the ZIP and look at it: Compute the fingerprint the standard way - decode PEM base64 between the armor lines to DER, then SHA-256 the DER: Or do the decode explicitly, which makes the DER-vs-PEM point concrete: The two digests differ. The whole le

```bash
openssl x509 -in certificate-001.pem -outform DER -out cert.der
sha256sum cert.der        # b466fdbf...ec781   <- the answer (variant-specific)
sha256sum certificate-001.pem   # a98a8ba8...   <- WRONG: this is the text file's hash
```

### exploitation: 3. How the solver does it

Entry point: solvers/metadata-forensics/properties_strict.py - the strict wrapper the lane ships. It reads the asked property out of the question text / answer_id (never off a fixed id), finds the delivered member named after the last ->, and dispatches to a registered reader. The X.509 reader: solvers/metadata-forensics/readers_docs.py. It registers the x509 namespace (recognised by -----BEGIN CERTIFICATE----- in the first 256 bytes) and a family of fingerprint names: _cert(d) loads the PEM, ex

```python
# readers_docs.py (registration)
for algo in (...):
    reg("x509", (f"<REDACTED_FLAG>", f"{algo}_fingerprint",
                 f"<REDACTED_FLAG>", f"{algo}_thumbprint", f"<REDACTED_FLAG>"),
        "forms",
        of(_cert, lambda c, algo=algo: _fingerprint(hashlib.new(algo, c[1]).digest())))
```

**Expected:** returns (cert, der_bytes).

### exploitation: 3. How the solver does it (command 2)

Entry point: solvers/metadata-forensics/properties_strict.py - the strict wrapper the lane ships. It reads the asked property out of the question text / answer_id (never off a fixed id), finds the delivered member named after the last ->, and dispatches to a registered reader. The X.509 reader: solvers/metadata-forensics/readers_docs.py. It registers the x509 namespace (recognised by -----BEGIN CERTIFICATE----- in the first 256 bytes) and a family of fingerprint names: _cert(d) loads the PEM, ex

```python
def _fingerprint(digest):
    h = digest.hex()
    pairs = ":".join(h[i:i+2] for i in range(0, len(h), 2))
    return [("hex_lower", h), ("colon_hex_upper", pairs.upper()),
            ("hex_upper", h.upper()), ("colon_hex_lower", pairs)]
```

**Expected:** returns (cert, der_bytes).

### analysis: 4. Time Trial and Mastery

What the timed modes carry. The base is just the one new x509 question. The timed variants are the lane's full cumulative contract: the Day-1 identity set (roster-filename, evidence-note-copy-size-bytes, roster-md5, evidence-note-copy-sha1, evidence-note-sha256, disguised-report-magic-prefix-hex-16, evidence-note-text-utf8-bom-present), one representative question per past component d04..d28 (JPEG/PNG dimensions, PDF version, ZIP EOCD + member names, PE COFF machine + entry RVA + version string,

**Expected:** Compute the full-file SHA-256 of each named file, then submit a compact JSON array of their
filenames in ascending digest order. Files: ["evidence-note-...txt","panel-001.png", ...]

### analysis: 5. What the judge taught us

Only one thing on Day 29 could not be read straight from the bytes: the spelling of the SHA-256 fingerprint under the key metadata.format/x509.sha256_fingerprint. The bytes give the digest unambiguously; what was unknown was whether the author wanted it bare lowercase hex, uppercase, or colon-grouped (AA:BB:...). The reader offered, in order: hex_lower, colon_hex_upper, hex_upper, colon_hex_lower. verify.py probed the first option, hex_lower, and the judge accepted it on the first try (verdicts.

Documented artifact:
"metadata.format/x509.sha256_fingerprint": {
  "accepted": "hex_lower", "rejected": [], "split": false,
  "evidence": ["2026-10-29T13:09:55Z accepted hex_lower scope=key ..."]
}

**Expected:** output instead of re-deriving the bare 64-hex.

### analysis: 7. Reproduce offline

All of the following read only saved bytes and make no Game Master request. Work on a copy so no tool rewrites the saved attempt. Use the repo venv. To replay a Time Trial or Mastery variant instead, copy its folder the same way (.../time_trial or .../mastery) and point --replay at the copy; each prints equals_key: true. Do not run tools/run.py --offline in place - it rewrites files inside the attempt folder; always replay on the /tmp copy.

```bash
cd ~/huntress-ctf

# 1. Copy the saved base attempt out of the repo before touching it.
rm -rf /tmp/d29meta
cp -R challenges/day-29/metadata-forensics-day-29-trust-issues /tmp/d29meta

# 2. Replay the shipped solver against the saved attempt and compare to key.json.
.venv/bin/python tools/preflight.py --replay /tmp/d29meta \
    --solver solvers/metadata-forensics/properties_strict.py
#   -> equals_key: true, answered 1, missing [], unsure [], ~0.013 s

# 3. Derive the fingerprint from the raw bytes by hand (the DER-vs-PEM check).
.venv/bin/python - <<'PY'
import ssl, hashlib, zipfile
Z = "challenges/day-29/metadata-forensics-day-29-trust-issues/artifact/metadata-day-29-evidence.zip"
pem = zipfile.ZipFile(Z).read("certificate-001.pem")
der = ssl.PEM_cert_to_DER_cert(pem.decode())
print("DER sha256 (answer):", hashlib.sha256(der).hexdigest())
print("PEM-file sha256 (wrong):", hashlib.sha256(pem).hexdigest())
PY

# 4. Same thing with openssl, in the submittable (bare lowercase) form.
mkdir -p /tmp/d29x && cd /tmp/d29x
unzip -o ~/huntress-ctf/challenges/day-29/metadata-forensics-day-29-trust-issues/artifact/metadata-day-29-evidence.zip
openssl x509 -in certificate-001.pem -noout -fingerprint -sha256 \
  | sed 's/.*=//; s/://g' | tr 'A-F' 'a-f'
```

## Lessons Learned

- The one real trap: DER vs PEM. The fingerprint is sha256(DER), never sha256(PEM file). On our
- Colon-grouped tool output. openssl -fingerprint, keytool, and certutil all emit the
- Nothing was actually hard. Metadata finished first of all our lanes (base +9:54.7, the day's
- Check first next time: for any *.fingerprint / *.thumbprint property, hash the structure's

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-29/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-29/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
