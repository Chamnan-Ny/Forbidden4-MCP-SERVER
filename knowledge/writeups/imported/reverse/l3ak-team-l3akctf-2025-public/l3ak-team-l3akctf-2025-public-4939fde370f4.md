# ideal version solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D5539D77E0685B6C`
> Repository: L3AK-TEAM/L3akCTF-2025-public
> Original path: rev/i-did-a-thing/solution/ideal-version-solution/solve.py
> Source: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/rev/i-did-a-thing/solution/ideal-version-solution/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** L 3 AkCTF 2025 Public
**Difficulty:** 

## Description

!/usr/bin/env python3 # emulate JS ToInt32 # mask to unsigned 32-bit # Gotta parse this from the disassembly

## Concept

!/usr/bin/env python3 # emulate JS ToInt32 # mask to unsigned 32-bit # Gotta parse this from the disassembly

## Objective

Use the documented ideal version solution script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- ideal version solution
- reverse_engineering
- Python

## Tools

python, file

## Phases

### analysis: Review the documented script

!/usr/bin/env python3 # emulate JS ToInt32 # mask to unsigned 32-bit # Gotta parse this from the disassembly

**Expected:** The script's inputs and assumptions match the target.

### exploitation: ideal version solution

Run the documented ideal version solution script with challenge-specific values.

```python
#!/usr/bin/env python3
import sys, struct, hashlib, hmac, math
import zipfile
import datetime

rc4_src= """function DqrCliVh(keyBuf,dataBuf){const S=Array(256);for(let i=0;icIZnxtqG.push(CUQwdEwo);const jUWHUTgH=()=>cIZnxtqG.length?cIZnxtqG.pop():(()=>{throw new Error("ball");})();let fTSQKSon=[];gofMsmuD["BUoTPppz"]=RfiFWflN=>{cIZnxtqG.push(RfiFWflN.ObHgNCDb);CmgUggJR++;};gofMsmuD["FaWrxNGB"]=RfiFWflN=>{const fzrRHcqE=jUWHUTgH(),cZatCGmk=jUWHUTgH(),oKzEZdlD=jUWHUTgH();const hJdArIDD=DqrCliVh(Buffer.from(cZatCGmk,"base64"),Buffer.from(fzrRHcqE,"base64")).toString();gofMsmuD[oKzEZdlD]=VrWCeJvh('('+hJdArIDD+')');CmgUggJR++;};const VrWCeJvh=function(code){const dvQoJHHu=function(...args){let rpQwhWLt=code;for(let BjoIPeFT=AbJlesml.length-1;BjoIPeFT>=0;BjoIPeFT--){rpQwhWLt='with (AbJlesml['+BjoIPeFT+']) { '+rpQwhWLt+' }';}return eval(rpQwhWLt)(...args);};return dvQoJHHu;};while(CmgUggJR>>8&0xff,ouKONRej>>>16&0xff,ouKONRej>>>24&0xff];for(let BjoIPeFT=0;BjoIPeFT>>0;ouKONRej=(YMwsWyKK^NNLwEgRm)>>>0;const HBZGOgkf=gofMsmuD[CrerjGQe];if(!HBZGOgkf)throw new Error("ball");HBZGOgkf({ObHgNCDb,tJODDkVw});}return cIZnxtqG.length?jUWHUTgH():undefined;}"""

def to_int32(x):
    # emulate JS ToInt32
    x &= 0xFFFFFFFF
    return x if x > 16))

    # final avalanche:
    h = to_uint32(to_int32(h) ^ to_int32(h >> 13))
    h = to_uint32(int(float(h) * float(0xC2B2AE35)))
    h = to_uint32(to_int32(h) ^ to_int32(h >> 16))

    return h
# or you can bypass the tamper check and dump the correct value
hashed = (str(murmur(rc4_src))+str(murmur(interp_src))).encode()
print("Hashed value:", hashed)

# === GF(2^8) arithmetic ===
def gf_add(a, b): return a ^ b
def gf_mul(a, b):
    res = 0
    for _ in range(8):
        if b & 1: res ^= a
        hi = a & 0x80
        a = (a >= 1
    return res

def gf_matmul(mat, vec):
    out = [0]*4
    for i in range(4):
        s = 0
        for j in range(4):
            s ^= gf_mul(mat[i][j], vec[j])
        out[i] = s
    return bytes(out)

def invert_matrix_4(mat):
    # Gauss–Jordan inversion over GF(2^8)
    A = [[mat[i][j] for j in range(4)] + [1 if i==j else 0 for j in range(4)] for i in range(4)]
    for col in range(4):
        pivot = next((r for r in range(col,4) if A[r][col]!=0), None)
        if pivot is None: return None
        A[col], A[pivot] = A[pivot], A[col]
        inv_p = next(x for x in range(256) if gf_mul(A[col][col], x)==1)
        A[col] = [gf_mul(inv_p, v) for v in A[col]]
        for r in range(4):
            if r!=col and A[r][col]!=0:
                f = A[r][col]
                A[r] = [gf_add(A[r][c], gf_mul(f, A[col][c])) for c in range(8)]
    return [[A[i][j+4] for j in range(4)] for i in range(4)]

# === HKDF (SHA-256) ===
def hkdf_extract(salt, ikm):
    return hmac.new(salt, ikm, hashlib.sha256).digest()

def hkdf_expand(prk, info, L):
    n = math.ceil(L/32)
    okm, t = b"", b""
    for i in range(1, n+1):
        t = hmac.new(prk, t + info + bytes([i]), hashlib.sha256).digest()
        okm += t
    return okm[:L]

def derive_parameters(timestamp, salt, R=10):
    t_bytes = struct.pack(">Q", timestamp)
    prk = hkdf_extract(salt, t_bytes)
    okm = hkdf_expand(prk, hashed, 256 + 16 + 4*R)

    # 1) Dynamic S-box
    perm = list(okm[:256])
    pool = list(range(256))
    sbox = []
    for b in perm:
        idx = b % len(pool)
        sbox.append(pool.pop(idx))
    inv_sbox = [0]*256
    for i, v in enumerate(sbox):
        inv_sbox[v] = i

    # 2) 4×4 MDS matrix
    mb = okm[256:256+16]
    mds = [[mb[4*i+j] for j in range(4)] for i in range(4)]
    inv_mds = invert_matrix_4(mds)
    if inv_mds is None:
        raise RuntimeError("Derived MDS matrix not invertible")

    # 3) Round keys
    rk_bytes = okm[256+16:]
    round_keys = [rk_bytes[4*i:4*(i+1)] for i in range(R)]

    return {
        'sbox': sbox, 'inv_sbox': inv_sbox,
        'mds': mds, 'inv_mds': inv_mds,
        'round_keys': round_keys,
        'timestamp_bytes': t_bytes
    }

# SPN decrypt on 4-byte block
def spn_decrypt_block(b, P):
    st = bytes(b)
    for rk in reversed(P['round_keys']):
        st = bytes(st[i] ^ rk[i] for i in range(4))
        st = gf_matmul(P['inv_mds'], st)
        st = bytes(P['inv_sbox'][x] for x in st)
    return st
notTheFlag = "<REDACTED_FLAG>"
SALT = notTheFlag[:16].encode('utf-8')

def attempt_decrypt(cipherhex, salt, ts_start, ts_end):
    data = bytes.fromhex(cipherhex)
    bs = 4
    for ts in range(ts_start, ts_end+1):
        try:
            P = derive_parameters(ts, salt)
        except:
            continue

        # Unmask the embedded timestamp-tag
        tag = hmac.new(P['timestamp_bytes'], notTheFlag[16:].encode('utf-8'), hashlib.sha256).digest()[:8]
        sm = sum(sum(row) for row in P['mds']) + sum(sum(k) for k in P['round_keys'])
        pos = sm % len(data)
        buf = bytearray(data)
        for j in range(8):
            buf[(pos+j) % len(buf)] ^= tag[j]

        # CBC-SPN decrypt
        iv = bytes(buf[:bs])
        blocks = [bytes(buf[i:i+bs]) for i in range(bs, len(buf), bs)]
        prev = iv
        pts = []
        for cb in blocks:
            x = spn_decrypt_block(cb, P)
            pt_blk = bytes(x[i] ^ prev[i] for i in range(bs))
            prev = cb
            pts.append(pt_blk)
        padded = b"".join(pts)

        # PKCS#7 check & strip
        pad = padded[-1]
        if not (1 <= pad <= bs): 
            continue
        if padded[-pad:] != bytes([pad]) * pad:
            continue
        payload = padded[:-pad]

        # skip if not valid UTF-8
        try:
            payload.decode('utf-8')
        except UnicodeDecodeError:
            print(f"Timestamp {ts} produced invalid UTF-8", file=sys.stderr)
            print(f"Payload: {payload}", file=sys.stderr)
            continue

        return ts, payload.decode('utf-8')

    return None, None

def main():
    with zipfile.ZipFile("./chal.zip", "r") as zf:
        info = zf.getinfo("cipher.txt")
        dt = datetime.datetime(*info.date_time)
        ts = int(dt.timestamp())

        with zf.open("cipher.txt") as f:
            cipher_hex = f.read().decode().strip()

    # +- 2mins
    ts0 = ts - 120
    ts1 = ts + 120
    ts_found, msg = attempt_decrypt(cipher_hex, SALT, ts0, ts1)
    if msg is None:
        print(f"Failed to decrypt in range {ts0}-{ts1}", file=sys.stderr)
        sys.exit(1)

    print("Timestamp:", ts_found)
    print("Plaintext:", msg)

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `L3AK-TEAM/L3akCTF-2025-public`
- Path: `rev/i-did-a-thing/solution/ideal-version-solution/solve.py`
- Commit: `74f9e7c5868af009e76839ef874aa7746c4d145d`
- URL: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/rev/i-did-a-thing/solution/ideal-version-solution/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
