---
title: "Index_Absence"
ctf: "HackCTF (practice lab)"
date: 2026-12-08
category: forensics
difficulty: unknown
points: unknown
flag_format: "HackCTF{...}"
author: "prap (challenge author); writeup author unknown"
redaction: "tokens, tag, passphrase, ticket and artifact hash replaced with placeholders"
---

# Index_Absence

## Summary

A single PNG that renders as a blank gray rectangle is actually three concatenated palette PNGs. The palette indices encode three 12-character tokens, a private chunk family encodes a hidden low-byte tag, and those two halves unlock the one real OpenSSL AES-CBC lock among six (the visible ticket tag is a bait key).

## Solution

### Step 1: Split the concatenated PNG streams and read the palette-index tokens

A viewer stops at the first `IEND`, but the 1869-byte file contains three complete PNG streams (signatures at offsets 0, 724, and 1408). Each is a 124x23/24 palette image whose two palette colors are near-identical grays (200/201, 120/120 plus alpha, 90/91), so it looks blank.

The actual data is the palette **index** byte of each pixel, not the color: decompressing each `IDAT` and rendering indices 0/1 as ink gives one 12-character token per stream (token values redacted here; read them from the rendering).

### Step 2: Derive the hidden tag from the private chunks and open the real lock

The text tags are a tEXt `Ticket` (value redacted) and a zTXt `Description`; five private `ciPh` chunks complete six `Salted__` OpenSSL blobs. The obvious token-ticket pairing only opens the Description lock to a self-described bait message, so it is not the answer.

Stream 0 also carries eight private `tgC` chunks, each a 2-byte number plus an `a`/`b` marker. Sorting them by the number stored *inside* the chunk (not by file position) and hex-encoding the low bytes of the `a`-marked chunks gives the hidden tag (redacted; 3 bytes / 6 hex chars). The password is `token_1` + `-` + `tag`, with PBKDF2-HMAC-SHA256 x100000 and AES-256-CBC, and it decrypts the stream-1 `ciPh` lock to the flag.

```python
#!/usr/bin/env python3
"""Index_Absence solver: concatenated palette PNG -> pixel-index tokens -> hidden low-byte tag -> OpenSSL locks."""
import base64, hashlib, struct, sys, zlib
from Crypto.Cipher import AES

PNG_SIG = b"\x89PNG\r\n\x1a\n"

def streams(path):
    data = open(path, "rb").read()
    starts, i = [], 0
    while True:
        j = data.find(PNG_SIG, i)
        if j < 0:
            break
        starts.append(j)
        i = j + 1
    out, cursor = [], 0
    for start in starts:
        if start < cursor:
            continue
        off = start + 8
        chunks = []
        while off + 8 <= len(data):
            ln = struct.unpack(">I", data[off:off + 4])[0]
            typ = data[off + 4:off + 8]
            body = data[off + 8:off + 8 + ln]
            chunks.append((typ, body))
            off += 12 + ln
            if typ == b"IEND":
                break
        out.append(chunks)
        cursor = off
    return out

def pixels(chunks):
    w, h = struct.unpack(">II", [c[1] for c in chunks if c[0] == b"IHDR"][0][:8])
    raw = zlib.decompress(b"".join(c[1] for c in chunks if c[0] == b"IDAT"))
    stride = w + 1
    rows = []
    for y in range(h):
        row = raw[y * stride:(y + 1) * stride]
        assert row[0] == 0, "this challenge uses filter 0 scanlines"
        rows.append(row[1:])
    return rows

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "blank.png"
    ss = streams(path)

    # 1) Recover the three pixel-index tokens (render the index plane as ink).
    for idx, chunks in enumerate(ss):
        print(f"--- stream {idx} palette-index rendering ---")
        for row in pixels(chunks):
            print("".join("#" if b else "." for b in row))
    # Tokens are read from the three rendered planes above (values redacted).
    tokens = [b"TOKEN_STREAM_0", b"TOKEN_STREAM_1", b"TOKEN_STREAM_2"]

    # 2) Collect OpenSSL salted locks from zTXt text tags and private ciPh chunks,
    #    and the private tgC numeric chunks (value + a/b marker).
    locks, tgc = [], []
    for chunks in ss:
        for typ, body in chunks:
            if typ == b"zTXt":
                text = zlib.decompress(body.split(b"\x00", 1)[1][1:])
                if text.startswith(b"U2FsdGVkX1"):
                    locks.append(base64.b64decode(text))
            elif typ == b"ciPh" and body.startswith(b"U2FsdGVkX1"):
                locks.append(base64.b64decode(body))
            elif typ in (b"tgCa", b"tgCb"):
                tgc.append((struct.unpack(">H", body)[0], typ[3:4]))

    # 3) Hidden tag: order private chunks by the number stored inside,
    #    then hex-encode the low bytes of the a-marked chunks.
    tag = "".join(f"{v & 0xff:02x}" for v, mark in sorted(tgc) if mark == b"a").encode()
    print("hidden tag:", tag.decode())

    # 4) Try token-tag passwords against every lock; print the flag-format plaintext.
    for blob in locks:
        salt, ct = blob[8:16], blob[16:]
        for token in tokens:
            pw = token + b"-" + tag
            mat = hashlib.pbkdf2_hmac("sha256", pw, salt, 100000, dklen=48)
            pt = AES.new(mat[:32], AES.MODE_CBC, mat[32:]).decrypt(ct)
            pad = pt[-1]
            if 1 <= pad <= 16 and pt[-pad:] == bytes([pad]) * pad:
                body = pt[:-pad]
                if b"HackCTF{" in body and all(32 <= c < 127 for c in body):
                    print("flag:", body.decode())
                    sys.exit(0)
    sys.exit("no flag recovered")
```

Verified equivalent one-liner against the extracted lock:

```bash
openssl enc -d -aes-256-cbc -pbkdf2 -iter 100000 \
  -pass 'pass:<TOKEN_STREAM_1>-<TAG>' -in lock3_s1_ciPh.bin
```

## Verification

Local verification: the solve script and the OpenSSL CLI independently decrypted the stream-1 `ciPh` lock into a complete `HackCTF{...}` plaintext. The recovered flag value is omitted from this writeup per the writeup redaction policy; running the script prints it. The token-ticket pairing decrypts only the separate bait lock (a decoy value, not stored), and the remaining locks did not open under the tested tag families, so only one real flag-format message was recoverable.

Environment: Python 3.14 with PyCryptodome, OpenSSL 3.5. Artifact: `blank.png`, 1869 bytes (SHA-256 redacted).

## Key Techniques

- Multiple PNG streams concatenated after the first `IEND`; a viewer shows only the first.
- Palette-index bytes as the payload channel (colors are only a lookup).
- Private chunks as carriers of OpenSSL `Salted__` blobs.
- Hidden tag from the low bytes of marked private numeric chunks, ordered by the number stored inside each.
- Token-tag passphrase, PBKDF2-HMAC-SHA256 x100000 + AES-256-CBC; bait vs real lock discrimination.
