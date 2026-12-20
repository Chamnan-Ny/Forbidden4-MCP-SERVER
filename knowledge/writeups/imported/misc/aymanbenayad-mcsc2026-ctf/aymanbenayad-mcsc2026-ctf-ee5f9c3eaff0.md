# Bitcoin Is Unbreakable

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E801E583C3EA5D22`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: Blockchain/Bitcoin_Is_Unbreakable/solve/README.md
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/Blockchain/Bitcoin_Is_Unbreakable/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

Description: "UTXOs are synthetic. Flag format: INSEC{0x}, for example: <REDACTED_FLAG>" The file tx.hex was provided.

## Concept

Description: "UTXOs are synthetic. Flag format: INSEC{0x}, for example: <REDACTED_FLAG>" The file tx.hex was provided.

## Objective

Reproduce the documented solution for Bitcoin Is Unbreakable and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup
- Writeup (command 2)
- Writeup (command 3)

## Tools

python, file

## Phases

### analysis: Writeup

We have a large set of transactions, the goal is to find a vulnerable transaction, since our goal is to find the private key it must be a mathematic/cryptographic vulnerability. I use a python scanner to possible vulnerabilities in this context: The script detects a nonce reuse in the 7167th transaction. However, recovering the private key still requires computing the sighashes z1 and z2 using the following elements: Transaction Version: 4 bytes. Input Count: Number of inputs in the transaction.

```python
import re

HALF_N = 0x7FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF5D576E7357A4501DDFE92F46681B20A0

def extract_rs(tx_hex):
    pairs = []
    for m in re.finditer(r'30([a-fA-F0-9]{2})02([a-fA-F0-9]{2})', tx_hex):
        try:
            r_len = int(m.group(2), 16) * 2
            r_start = m.start() + 8
            r = tx_hex[r_start : r_start + r_len]
            s_ptr = r_start + r_len
            if tx_hex[s_ptr:s_ptr+2] == '02':
                s_len = int(tx_hex[s_ptr+2:s_ptr+4], 16) * 2
                s = tx_hex[s_ptr+4 : s_ptr+4+s_len]
                pairs.append((r, s))
        except:
            continue
    return pairs

def scan(filepath):
    r_seen = {}
    with open(filepath, 'r') as f:
        for idx, line in enumerate(f):
            tx = line.strip()
            if not tx:
                continue
            
            for r, s in extract_rs(tx):
                if r in r_seen:
                    print(f"[!] NONCE REUSE DETECTED")
                    print(f"Lignes: {r_seen[r]} & {idx}")
                    print(f"R: {r}")
                    return
                
                try:
                    r_int = int(r, 16)
                    s_int = int(s, 16)
                except ValueError:
                    continue

                if r_int == 0 or s_int == 0:
                    print(f"[!] ZERO VALUE DETECTED (RNG FAILURE)")
                    print(f"Ligne: {idx} | R: {r} | S: {s}")
                    return
                
                if s_int > HALF_N:
                    print(f"[!] HIGH-S MALLEABILITY DETECTED")
                    print(f"Ligne: {idx} | S: {s}")
                    return
                
                if (r.startswith('00') and int(r[2:4], 16) < 128) or (s.startswith('00') and int(s[2:4], 16) < 128):
                    print(f"[!] DER ENCODING PADDING VIOLATION")
                    print(f"Ligne: {idx} | R: {r} | S: {s}")
                    return

                if r.startswith('0000') or len(r) < 60:
                    print(f"[!] WEAK NONCE DETECTED")
                    print(f"Ligne: {idx} | R: {r}")
                    return
                
                r_seen[r] = idx

if __name__ == "__main__":
    scan("../transactions.hex")
```

**Expected:** output index being spent.

### analysis: Writeup (command 2)

We have a large set of transactions, the goal is to find a vulnerable transaction, since our goal is to find the private key it must be a mathematic/cryptographic vulnerability. I use a python scanner to possible vulnerabilities in this context: The script detects a nonce reuse in the 7167th transaction. However, recovering the private key still requires computing the sighashes z1 and z2 using the following elements: Transaction Version: 4 bytes. Input Count: Number of inputs in the transaction.

```python
import hashlib

def read_varint(b, i):
    v = b[i]
    if v < 0xfd:
        return v, i + 1
    if v == 0xfd:
        return int.from_bytes(b[i+1:i+3], "little"), i + 3
    if v == 0xfe:
        return int.from_bytes(b[i+1:i+5], "little"), i + 5
    return int.from_bytes(b[i+1:i+9], "little"), i + 9

def hash160(x):
    return hashlib.new("ripemd160", hashlib.sha256(x).digest()).digest()

def double_sha256(x):
    return hashlib.sha256(hashlib.sha256(x).digest()).digest()

def compute_z(tx_hex):
    tx = bytes.fromhex(tx_hex)
    pos = 0

    version = tx[pos:pos+4]
    pos += 4

    vin_cnt, pos = read_varint(tx, pos)
    vin = []

    for _ in range(vin_cnt):
        prev_hash = tx[pos:pos+32]; pos += 32
        prev_index = tx[pos:pos+4]; pos += 4
        slen, pos = read_varint(tx, pos)
        script_sig = tx[pos:pos+slen]; pos += slen
        sequence = tx[pos:pos+4]; pos += 4
        vin.append((prev_hash, prev_index, script_sig, sequence))

    vout_start = pos
    vout_cnt, pos = read_varint(tx, pos)
    for _ in range(vout_cnt):
        pos += 8
        l, pos = read_varint(tx, pos)
        pos += l
    vout = tx[vout_start:pos]

    locktime = tx[pos:pos+4]

    pubkeys = []
    for _, _, script_sig, _ in vin:
        l = script_sig[0]
        pubkeys.append(script_sig[1+l+1:])

    zs = []
    for i in range(len(vin)):
        pre = version
        pre += bytes([vin_cnt])
        for j in range(len(vin)):
            prev_hash, prev_index, _, sequence = vin[j]
            pre += prev_hash + prev_index
            if i == j:
                h = hash160(pubkeys[j])
                spk = b"\x76\xa9\x14" + h + b"\x88\xac"
                pre += bytes([len(spk)]) + spk
            else:
                pre += b"\x00"
            pre += sequence
        pre += vout
        pre += locktime
        pre += b"\x01\x00\x00\x00"
        zs.append(double_sha256(pre).hex())

    return zs

with open("tx.hex", "r") as f:
    tx_hex = f.read().strip()

z1, z2 = compute_z(tx_hex)
print("z1:", z1)
print("z2:", z2)
```

**Expected:** output index being spent.

### analysis: Writeup (command 3)

We have a large set of transactions, the goal is to find a vulnerable transaction, since our goal is to find the private key it must be a mathematic/cryptographic vulnerability. I use a python scanner to possible vulnerabilities in this context: The script detects a nonce reuse in the 7167th transaction. However, recovering the private key still requires computing the sighashes z1 and z2 using the following elements: Transaction Version: 4 bytes. Input Count: Number of inputs in the transaction.

```python
import hashlib
import binascii
from ecdsa import SigningKey, SECP256k1

Z1 = int("ebeba18c398802448a39bb2b98508a12d03bf42a73ca3a423917e4887cd7df5f", 16)
Z2 = int("9d589d58ebe9f374e5353aa4f92ad46d94548e0435f2894ab35693e7b37620d7", 16)
DER_SIG1 = "304402207f28dcb1cd18f46656f4c579ac16821e0a18c8984b6c2f0c41ddd1dc4d7eb4ae02204c9fff54770be90bb8e2f7366f25201913ceb4fcff48725bfb8b3f79209f2d6b"
DER_SIG2 = "304402207f28dcb1cd18f46656f4c579ac16821e0a18c8984b6c2f0c41ddd1dc4d7eb4ae022072b9c7126347194eeae28c1d5bc905910d16710df6bc23ba102971e8af595ff6"
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
TARGET_PUB = "0481ad1f655376bb3e8de5edf44f44218aa9f474f1f7efe73d32eb18b08373fa1988ad5bf30ae6fd3fab79f52bcf5933b689fbe56579e88e6e2170a95a4f631b96"

PARAMS = {'n': N, 'sig1': DER_SIG1, 'sig2': DER_SIG2, 'z1': Z1, 'z2': Z2}

def unhexify(s):
    return binascii.unhexlify(s)

def inttohexstr(i):
    return hex(i).replace('0x', '').zfill(64)

def get_der_field(i, binary):
    if binary[i] == 2:
        length = binary[i+1]
        return binary[i+2:i+2+length]
    return None

def der_decode(hexstring):
    binary = unhexify(hexstring)
    r = get_der_field(2, binary)
    s = get_der_field(len(r) + 4, binary)
    return r, s

def show_results(privkeys):
    for privkey in privkeys:
        sk = SigningKey.from_secret_exponent(privkey, curve=SECP256k1)
        vk = sk.get_verifying_key()
        pubkey = binascii.hexlify(vk.to_string("uncompressed")).decode()
        if pubkey == TARGET_PUB:
            print("<REDACTED_FLAG>" % inttohexstr(privkey))

def inverse_mult(a, b, n):
    return (a * pow(b, -1, n)) % n

def derivate_privkey(n, r, s1, s2, z1, z2):
    privkeys = []
    combinations = [
        ((z1*s2 - z2*s1), (r*(s1-s2))),
        ((z1*s2 - z2*s1), (r*(s1+s2))),
        ((z1*s2 + z2*s1), (r*(s1-s2))),
        ((z1*s2 + z2*s1), (r*(s1+s2)))
    ]
    for num, den in combinations:
        res = inverse_mult(num, den, n)
        privkeys.append(res)
        privkeys.append(n - res)
    return list(set(privkeys))

def process_signatures(params):
    n, sig1, sig2, z1, z2 = params['n'], params['sig1'], params['sig2'], params['z1'], params['z2']
    tmp_r1, tmp_s1 = der_decode(sig1)
    tmp_r2, tmp_s2 = der_decode(sig2)
    r1 = int(binascii.hexlify(tmp_r1), 16)
    s1 = int(binascii.hexlify(tmp_s1), 16)
    s2 = int(binascii.hexlify(tmp_s2), 16)
    return derivate_privkey(n, r1, s1, s2, z1, z2)

def main():
    try:
        privkeys = process_signatures(PARAMS)
        if privkeys:
            show_results(privkeys)
    except Exception as e:
        pass

if __name__ == "__main__":
    main()
```

**Expected:** output index being spent.

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `Blockchain/Bitcoin_Is_Unbreakable/solve/README.md`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/Blockchain/Bitcoin_Is_Unbreakable/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
