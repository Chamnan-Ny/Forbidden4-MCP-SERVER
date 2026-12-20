# VULN#001 — libexif APP1 length underflow to OOB read

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D6B2839E35FC909`
> Repository: tinhatinh/Africa-battleCTF-2026-Qualifier
> Original path: VULN001.md
> Source: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/VULN001.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Africa BattleCTF 2026 Qualifier
**Difficulty:** 

## Description

The card reads VULN#001, 144 points, description metadata service, hint The exact source, service at {target_ip} 7027, flag format <REDACTED_FLAG>"exact source" hint means the library version on the remote matches the tarball exactly, so the bug to exploit lives in this snapshot rather than in some other release.

## Concept

The card reads VULN#001, 144 points, description metadata service, hint The exact source, service at {target_ip} 7027, flag format <REDACTED_FLAG>"exact source" hint means the library version on the remote matches the tarball exactly, so the bug to exploit lives in this snapshot rather than in some other release.

## Objective

Reproduce the documented solution for VULN#001 — libexif APP1 length underflow to OOB read and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Service protocol
- Provided source and the bug
- Step 3 - Build the OOB payload
- Result

## Tools

python, file

## Phases

### analysis: Service protocol

The service reads 4-byte big-endian length + image data and answers with a single status: ... line, then closes the connection. Observed replies: canon_makernote_variant_1.jpg (a JPEG opening directly with APP1), a bare APP1 Exif blob and a bare TIFF all return status: not valid; only a JPEG with a JFIF header (FF D8 FF E0 ...) followed by an APP1 Exif segment is processed (status: no effect, protocol.txt). In other words the libexif EXIF path is reachable, while not valid is a shape check perfo

**Expected:** status: bad length         - length 0 or too large
status: not valid          - input not accepted
status: no effect          - valid image, ordinary parse
status: insufficient       - bug triggered but the harness target was not reached
status: confirmed          - triggered correctly, prints FLAG: ...
status: rate limited, try again later   - requests sent too fast

### exploitation: Provided source and the bug

Extracting the tarball and comparing it with upstream libexif: after normalising CRLF to LF, 61/61 .c/.h files match byte for byte with commit a918830 (2021-11-01, fixed offset for EXIF Header in App1 Header, {target_ip}-dev). This snapshot lacks two later oss-fuzz fixes (source-check.txt): Both patches add validation to the same code in libexif/exif-data.c (exif_data_load_data). When the buffer does not start with Exif\0\0 (i.e. it is a JPEG), the function scans markers and, on reaching APP1, read

```c
d++;
ds--;
len = (((unsigned int)d[0]) << 8) | d[1];
...
d += 2;
ds = len - 2;   /* we do not want the full rest size, but only the size of the tag */
```

**Expected:** 54461dd  check for len < 2 to avoid it becoming negative.
4bd5cd6  actually check the length read from the data against the data size (oss-fuzz)

### analysis: Step 3 - Build the OOB payload

base-exif.jpg is a Motorola JPEG (MM) with the APP1 Exif segment at offset 20. The APP0/JFIF header is already in front of APP1, so only the APP1 length field and the IFD0 offset need patching: The full script is exploit.py. The generated payload has sha256 bb362e31eeec05523da535ce06bee08164657a04d162755b097fc13a00c18ed1, exactly the payload used for the successful run (payload-confirmed.jpg). With len = 0, ds becomes 0xFFFFFFFE and is capped at 0xfffe; offset = 0x0800 passes the offset > ds che

```python
img = bytearray(base)                       # JFIF + APP1 Exif JPEG, 725 B
img[22:24] = struct.pack(">H", 0x0000)      # APP1 length = 0  -> ds = len - 2 underflows
img[34:38] = struct.pack(">I", 0x0800)      # IFD0 offset     -> OOB landing point
```

### analysis: Result

This flag was printed by the service (exploit-output.txt), not built from an artifact.

```bash
python exploit.py
```

**Expected:** host {target_ip}:7027  payload 725 byte
RAW RESPONSE b'status: confirmed\nFLAG: <REDACTED_FLAG>\n'
<REDACTED_FLAG>
...
<REDACTED_FLAG>

### analysis: Reproduce

Requires: the service at {target_ip}:7027 still running, Python 3 (no external libraries). The base image base-exif.jpg and exploit.py are sufficient; the script builds the payload, sends it and extracts the flag. Because the service rate-limits, the script backs off on status: rate limited and retries. The payload has no random component, so results are stable across sends:

```bash
cd vuln001
python exploit.py
```

### analysis: Reproduce (command 2)

Requires: the service at {target_ip}:7027 still running, Python 3 (no external libraries). The base image base-exif.jpg and exploit.py are sufficient; the script builds the payload, sends it and extracts the flag. Because the service rate-limits, the script backs off on status: rate limited and retries. The payload has no random component, so results are stable across sends:

```bash
python -c "import hashlib, exploit; print(hashlib.sha256(exploit.build_payload()).hexdigest())"
# bb362e31eeec05523da535ce06bee08164657a04d162755b097fc13a00c18ed1
```

## Source

- Repository: `tinhatinh/Africa-battleCTF-2026-Qualifier`
- Path: `VULN001.md`
- Commit: `aaf323c4d1b8c20fee00776090db5c59ca3c59aa`
- URL: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/VULN001.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
