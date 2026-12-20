---
id: gap-stego-png-concat-palette-openssl
name: Concatenated palette PNG token-tag OpenSSL lock
description: Split concatenated indexed PNG streams, render palette-index tokens, derive a hidden low-byte tag from private numeric chunks, and decrypt the real OpenSSL Salted__ lock.
category: stego
triggers: [png, palette, indexed palette, palette index, blank image, grey rectangle, concatenated png, salted, openssl, private chunk, png chunk, token, low byte tag, empty gray image]
tools: [python3, tesseract, openssl]
artifacts: [.png]
requires: [attachment]
auto: true
trusted: true
priority: 88
network: false
sandbox: false
validation: tested
version: 1.0.0
level: technique
depends_on: [stego-category-overview, challenge-fetching-secrets-stego-4c3a24]
references: [skill:stego-category-overview, skill:challenge-fetching-secrets-stego-4c3a24]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# Concatenated palette PNG token-tag OpenSSL lock

Use this when a PNG renders as a flat grey rectangle, the file contains more
than one PNG signature, and chunks/strings show OpenSSL `Salted__` base64
(`U2FsdGVkX1...`) blobs together with unusual private numeric chunks. The payload
is in the palette **index** plane and in private-chunk metadata, not in the
rendered colors.

## 1. Split streams, render palette-index planes, and OCR tokens

Each concatenated PNG is decoded separately. Connected components smaller than
8 pixels are discarded as noise; the remaining mask is OCR'd at two scales and
the ASCII art is printed so a misread can be corrected by eye.

```python
#!/usr/bin/env python3
import json, struct, subprocess, zlib
from collections import Counter
from pathlib import Path

PNG_SIG = b"\x89PNG\r\n\x1a\n"
path = Path(r"{attachment}")
out_dir = Path(r"{workspace}")
masks_dir = out_dir / "indexed_png_masks"
out_dir.mkdir(parents=True, exist_ok=True)
masks_dir.mkdir(parents=True, exist_ok=True)
data = path.read_bytes()

starts = []
pos = 0
while True:
    j = data.find(PNG_SIG, pos)
    if j < 0:
        break
    starts.append(j)
    pos = j + 1

streams = []
cursor = 0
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
    streams.append(chunks)
    cursor = off

print("PNG signatures:", starts, "streams:", len(streams))

def decode_indices(chunks):
    ihdr = next(b for t, b in chunks if t == b"IHDR")
    w, h, bd, ct, comp, filt, inter = struct.unpack(">IIBBBBB", ihdr)
    if bd != 8:
        raise ValueError(f"expected 8-bit indexed PNG, got bit depth {bd}")
    raw = zlib.decompress(b"".join(b for t, b in chunks if t == b"IDAT"))
    stride = w
    rows = []
    prev = bytearray(stride)
    p = 0
    for _ in range(h):
        f = raw[p]; p += 1
        cur = bytearray(raw[p:p + stride]); p += stride
        if f == 1:
            for i in range(1, stride):
                cur[i] = (cur[i] + cur[i - 1]) & 0xff
        elif f == 2:
            for i in range(stride):
                cur[i] = (cur[i] + prev[i]) & 0xff
        elif f == 3:
            for i in range(stride):
                left = cur[i - 1] if i else 0
                cur[i] = (cur[i] + ((left + prev[i]) >> 1)) & 0xff
        elif f == 4:
            for i in range(stride):
                a = cur[i - 1] if i else 0
                b = prev[i]
                c = prev[i - 1] if i else 0
                p0 = a + b - c
                pa, pb, pc = abs(p0 - a), abs(p0 - b), abs(p0 - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                cur[i] = (cur[i] + pr) & 0xff
        rows.append(bytes(cur))
        prev = cur
    return w, h, rows

def write_pgm(path, pixels, w, h):
    with open(path, "wb") as f:
        f.write(f"P5\n{w} {h}\n255\n".encode())
        f.write(bytes(pixels))

def ocr_token_art(rows, w, h, stream_idx):
    counts = Counter(v for row in rows for v in row)
    bg = counts.most_common(1)[0][0]
    grid = [[1 if rows[y][x] != bg else 0 for x in range(w)] for y in range(h)]

    vis = [[False] * w for _ in range(h)]
    comps = []
    for y in range(h):
        for x in range(w):
            if not grid[y][x] or vis[y][x]:
                continue
            stack = [(y, x)]
            vis[y][x] = True
            pts = []
            while stack:
                cy, cx = stack.pop()
                pts.append((cy, cx))
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        ny, nx = cy + dy, cx + dx
                        if 0 <= ny < h and 0 <= nx < w and not vis[ny][nx] and grid[ny][nx]:
                            vis[ny][nx] = True
                            stack.append((ny, nx))
            if len(pts) >= 8:
                comps.append(pts)
    if not comps:
        return [], []

    xs = [p[1] for pts in comps for p in pts]
    ys = [p[0] for pts in comps for p in pts]
    x0, x1 = min(xs) - 2, max(xs) + 2
    y0, y1 = min(ys) - 2, max(ys) + 2
    cw, ch = x1 - x0 + 1, y1 - y0 + 1
    keep = set(p for pts in comps for p in pts)
    base = [255] * (cw * ch)
    art_rows = []
    for y in range(y0, y1 + 1):
        line = []
        for x in range(x0, x1 + 1):
            ink = (y, x) in keep
            base[(y - y0) * cw + (x - x0)] = 0 if ink else 255
            line.append("#" if ink else ".")
        art_rows.append("".join(line))

    candidates = []
    whitelist = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    for scale in (8, 12):
        up = []
        for y in range(ch):
            row = base[y * cw:(y + 1) * cw]
            expanded = []
            for v in row:
                expanded.extend([v] * scale)
            for _ in range(scale):
                up.extend(expanded)
        pgm = masks_dir / f"stream{stream_idx}_mask_{scale}.pgm"
        write_pgm(pgm, up, cw * scale, ch * scale)
        for psm in ("8", "13"):
            try:
                proc = subprocess.run(
                    ["tesseract", str(pgm), "stdout", "--psm", psm,
                     "-c", f"tessedit_char_whitelist={whitelist}"],
                    capture_output=True, text=True, timeout=20,
                )
            except (FileNotFoundError, subprocess.TimeoutExpired):
                continue
            text = "".join(c for c in proc.stdout if c.isalnum())
            if text and text not in candidates:
                candidates.append(text)
    return candidates, art_rows

tokens_by_stream = []
for idx, chunks in enumerate(streams):
    w, h, rows = decode_indices(chunks)
    candidates, art = ocr_token_art(rows, w, h, idx)
    print(f"\n--- stream {idx} ({w}x{h}) OCR candidates: {candidates}")
    for line in art:
        print(line)
    tokens_by_stream.append(candidates)

payload = {"signatures": starts, "tokens": tokens_by_stream}
(out_dir / "indexed_png_ocr.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
print("\nsaved OCR candidates:", out_dir / "indexed_png_ocr.json")
```

## 2. Derive the hidden tag and decrypt the real Salted__ lock

The numeric private chunks carry a 16-bit value plus an `a`/`b` marker in the
chunk type. Sort by the **value stored inside the chunk** (not file order), keep
the `a`-marked chunks, and hex-encode only their low bytes to get the tag.
Combine each stream token with the tag and try PBKDF2-HMAC-SHA256 x100000 +
AES-256-CBC on every Salted__ lock. Exact OCR tokens are tried first, then
one-character confusion variants; same-stream locks and `ciPh` private chunks
are tested before cross-stream locks. The winning lock and passphrase are saved
for independent CLI confirmation.

```python
#!/usr/bin/env python3
import base64, hashlib, json, struct, zlib
from collections import Counter
from pathlib import Path
from Crypto.Cipher import AES

PNG_SIG = b"\x89PNG\r\n\x1a\n"
path = Path(r"{attachment}")
ws = Path(r"{workspace}")
prefix = b"{flag_prefix}{"
MAX_ATTEMPTS = 250

data = path.read_bytes()

starts = []
pos = 0
while True:
    j = data.find(PNG_SIG, pos)
    if j < 0:
        break
    starts.append(j)
    pos = j + 1

streams = []
cursor = 0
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
    streams.append(chunks)
    cursor = off

def maybe_salted(raw):
    raw = raw.strip()
    if raw.startswith(b"Salted__"):
        return raw
    if raw.startswith(b"U2FsdGVkX1"):
        try:
            blob = base64.b64decode(raw, validate=True)
        except Exception:
            return None
        return blob if blob.startswith(b"Salted__") else None
    return None

locks = []
numeric = []
for si, chunks in enumerate(streams):
    for typ, body in chunks:
        blob = None
        if typ == b"tEXt":
            kw, _, text = body.partition(b"\x00")
            blob = maybe_salted(text)
        elif typ == b"zTXt":
            kw, _, rest = body.partition(b"\x00")
            try:
                text = zlib.decompress(rest[1:])
            except Exception:
                text = b""
            blob = maybe_salted(text)
        elif typ == b"ciPh" or body.startswith((b"Salted__", b"U2FsdGVkX1")):
            blob = maybe_salted(body)
        if blob:
            locks.append((si, typ.decode("latin1", "replace"), blob))
        if typ[:3] == b"tgC" and len(body) == 2:
            numeric.append((struct.unpack(">H", body)[0], typ[3:4], si))

numeric_sorted = sorted(numeric)
hidden_tags = []
def add_tag(tag):
    if tag and tag not in hidden_tags:
        hidden_tags.append(tag)

if numeric:
    add_tag("".join(f"{v & 0xff:02x}" for v, m, _ in numeric_sorted if m == b"a").encode())
    add_tag("".join(f"{v & 0xff:02x}" for v, m, _ in numeric_sorted if m == b"b").encode())
    add_tag("".join(f"{(v >> 8) & 0xff:02x}" for v, m, _ in numeric_sorted if m == b"a").encode())
    add_tag("".join(f"{v:04x}" for v, m, _ in numeric_sorted if m == b"a").encode())

ocr_data = json.loads((ws / "indexed_png_ocr.json").read_text(encoding="utf-8"))
ocr_tokens = ocr_data.get("tokens", [])

CONFUSE = {
    "0": ["O", "o", "D", "Q"],
    "O": ["0", "o", "D", "Q"],
    "o": ["0", "O", "D"],
    "1": ["l", "I", "i", "7"],
    "l": ["1", "I", "i"],
    "I": ["1", "l", "i"],
    "i": ["1", "l", "I"],
    "2": ["Z", "z"],
    "Z": ["7", "2", "z"],
    "7": ["Z", "T", "1"],
    "3": ["B", "8", "E"],
    "8": ["B", "3"],
    "B": ["8", "3", "R"],
    "5": ["S", "s"],
    "S": ["5", "s"],
    "s": ["5"],
    "6": ["G", "b", "0"],
    "G": ["6", "C", "O"],
    "9": ["g", "q"],
    "g": ["9", "q", "a"],
    "q": ["9", "g"],
    "b": ["6", "h", "d"],
    "d": ["4", "a", "o", "b"],
    "p": ["P", "f"],
    "P": ["p", "R", "F"],
    "f": ["t", "p"],
    "t": ["f", "r"],
    "c": ["e", "o", "C"],
    "e": ["c", "o"],
    "u": ["U", "v"],
    "U": ["u", "V"],
    "v": ["V", "y", "u"],
    "V": ["v", "Y", "U"],
    "w": ["W", "v", "m"],
    "W": ["w", "V", "M"],
    "y": ["v", "Y", "g"],
    "Y": ["y", "V"],
    "n": ["h", "r", "m"],
    "r": ["n", "t"],
    "m": ["n"],
    "h": ["n", "b"],
    "L": ["l", "1", "I"],
    "T": ["7", "I", "Y"],
    "H": ["h", "A", "M"],
    "K": ["k", "X"],
    "X": ["x", "K"],
    "k": ["K", "x"],
    "A": ["4", "R", "H"],
    "a": ["d", "o", "e"],
    "R": ["P", "B", "A"],
    "E": ["F", "3", "B"],
    "F": ["E", "P", "7"],
}

def normalize(text):
    return "".join(c for c in text if c.isalnum())

def build_candidates(raw_tokens):
    cleaned = [normalize(str(t)) for t in raw_tokens]
    cleaned = [t for t in cleaned if len(t) >= 4]
    if not cleaned:
        return [], []
    counts = Counter(map(len, cleaned))
    modal_len = counts.most_common(1)[0][0]
    indexed = list(enumerate(cleaned))
    indexed.sort(key=lambda iv: (abs(len(iv[1]) - modal_len), iv[0]))
    ordered = []
    for _, t in indexed:
        if t not in ordered:
            ordered.append(t)
    variants = []
    seen = set(ordered)
    for base in ordered:
        for i, ch in enumerate(base):
            for repl in CONFUSE.get(ch, []):
                if len(repl) != 1:
                    continue
                cand = base[:i] + repl + base[i + 1:]
                if cand not in seen:
                    seen.add(cand)
                    variants.append(cand)
    return ordered, variants

stream_groups = []
for si, group in enumerate(ocr_tokens):
    exact, variants = build_candidates(group)
    stream_groups.append({"stream": si, "exact": exact, "variants": variants})

stream_groups.sort(key=lambda g: (-sum(1 for l in locks if l[0] == g["stream"]), g["stream"]))

def private_first(items):
    return sorted(items, key=lambda item: (0 if item[1] == "ciPh" else 1, items.index(item)))

def same_stream_locks(si):
    return private_first([l for l in locks if l[0] == si])

def other_stream_locks(si):
    return private_first([l for l in locks if l[0] != si])

def try_open(blob, password):
    salt, ct = blob[8:16], blob[16:]
    if len(salt) != 8 or not ct:
        return None
    mat = hashlib.pbkdf2_hmac("sha256", password, salt, 100000, dklen=48)
    pt = AES.new(mat[:32], AES.MODE_CBC, mat[32:]).decrypt(ct)
    pad = pt[-1]
    if not (1 <= pad <= 16 and pt[-pad:] == bytes([pad]) * pad):
        return None
    body = pt[:-pad]
    if prefix in body and all(32 <= c < 127 for c in body):
        return body.decode("ascii", "replace")
    return None

attempts = 0
real = None
winning_password = None
winning_lock = None

def attempt(password, lock):
    global attempts, real, winning_password, winning_lock
    if real is not None or attempts >= MAX_ATTEMPTS:
        return
    attempts += 1
    body = try_open(lock[2], password)
    if body:
        real = body
        winning_password = password
        winning_lock = lock

for tag in hidden_tags:
    if real is not None:
        break
    # Exact OCR tokens against same-stream locks first.
    for group in stream_groups:
        for tok in group["exact"]:
            for lock in same_stream_locks(group["stream"]):
                attempt(tok.encode() + b"-" + tag, lock)
    # One-character confusion variants against same-stream locks.
    if real is None:
        for group in stream_groups:
            for tok in group["variants"]:
                for lock in same_stream_locks(group["stream"]):
                    attempt(tok.encode() + b"-" + tag, lock)
            if real is not None:
                break
    # Cross-stream exact tokens, then cross-stream variants.
    if real is None:
        for group in stream_groups:
            for tok in group["exact"]:
                for lock in other_stream_locks(group["stream"]):
                    attempt(tok.encode() + b"-" + tag, lock)
    if real is None:
        for group in stream_groups:
            for tok in group["variants"]:
                for lock in other_stream_locks(group["stream"]):
                    attempt(tok.encode() + b"-" + tag, lock)
            if real is not None:
                break

if real:
    (ws / "winning_password.txt").write_text(winning_password.decode("ascii"), encoding="utf-8")
    (ws / "winning_lock.bin").write_bytes(winning_lock[2])
    print(f"REAL FLAG: {real}")
    print(f"attempts: {attempts}")
else:
    print(f"no flag recovered after {attempts} PBKDF2 attempts; inspect OCR candidates and tag variants")
    print("streams:", len(streams), "locks:", len(locks), "numeric_chunks:", len(numeric), "hidden_tags:", len(hidden_tags))
```

## 3. Confirm with the OpenSSL CLI

```bash
if [ ! -s "{workspace}/winning_lock.bin" ] || [ ! -s "{workspace}/winning_password.txt" ]; then
  echo "No winning lock/password saved by step 2; inspect the OCR candidates and ASCII art."
  exit 0
fi
pw=$(cat "{workspace}/winning_password.txt")
openssl enc -d -aes-256-cbc -pbkdf2 -iter 100000 -pass "pass:$pw" -in "{workspace}/winning_lock.bin"
```

## Expected

Three or more indexed PNG streams, one short token per palette-index plane, a
3-byte hidden tag from the ordered `a`-marked numeric chunks, and a printable
flag-format plaintext from one Salted__ blob. The same plaintext is reproduced
by the `openssl enc` command.

## Failure modes

- **Only the first image is seen**: a viewer stops at the first `IEND`; scan for every PNG signature.
- **The palette looks uniform**: draw palette indices (background vs non-background) instead of RGB colors.
- **The tag is wrong**: sort private numeric chunks by the 16-bit value inside, not by file position.
- **A token-ticket pair opens a self-described bait message**: ignore that decoy; the real lock needs the hidden low-byte tag.
- **A 36-character token-reordering guess looks flag-shaped**: do not trust it unless a Salted__ lock decrypts to it; the ordering hint applies to the numeric chunks.
- **OCR misreads a glyph** (for example `4` as `d` or `Z` as `7`): the one-character confusion pass fixes common cases; if needed, copy the corrected token from the ASCII art.
- **No flag and `attempts` hit the cap**: inspect the printed OCR candidates and ASCII art, then rerun step 2 with corrected tokens.
