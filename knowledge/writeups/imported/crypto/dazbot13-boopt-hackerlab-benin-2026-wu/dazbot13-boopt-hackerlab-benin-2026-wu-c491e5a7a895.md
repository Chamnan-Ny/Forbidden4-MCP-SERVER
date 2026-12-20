# The Fall of JANUS : Q1 · Ransomless (100 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6AB5A4DF15C423F7`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: janus/01-ransomless.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/janus/01-ransomless.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

Le ransomware BURNOUT (déposé sous le nom calc.exe) est une simple implémentation XTEA en mode CTR compilée en MinGW. La clé AES est dérivée d'une string obfusquée qu'on peut récupérer statiquement. Un openssl à la main sur le .enc cible redonne le PDF en clair. Flag : <REDACTED_FLAG>

## Concept

Le ransomware BURNOUT (déposé sous le nom calc.exe) est une simple implémentation XTEA en mode CTR compilée en MinGW. La clé AES est dérivée d'une string obfusquée qu'on peut récupérer statiquement. Un openssl à la main sur le .enc cible redonne le PDF en clair. Flag : <REDACTED_FLAG>

## Objective

Reproduce the documented solution for The Fall of JANUS : Q1 · Ransomless (100 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- 1. OBFUSCATED_KEY
- 1. OBFUSCATED_KEY (command 2)
- 2. derive_key

## Tools

python, strings, openssl

## Phases

### recon: Reconnaissance

L'archive KAPE (1,9 Gio, Mega) contient une collection forensique d'un XAMPP compromis. Le binaire malveillant est à : C'est un PE64 MinGW avec des symboles parlants : Les strings révèlent aussi : Le format d'un fichier chiffré est trivialement lisible depuis encrypt_directory : Les 4 premiers octets du « salt » sont en réalité le counter_low utilisé par le CTR.

Documented artifact:
=== BURNOUT ===
Tous vos fichiers ont été chiffrés.
Les archives du tribunal nous appartiennent.
Les opérations LYNX se poursuivent.
-- Division Cyber FNS
BURNOUT_README.txt
Software\Microsoft\Windows\CurrentVersion\Run
WindowsCalculatorService

**Expected:** C:\Users\backup\AppData\calc.exe
...
encrypt_directory  derive_key   xorshift32   ctr_crypt
xtea_encrypt_block  OBFUSCATED_KEY  derived_key.0
...
[4B "ASH2"]  [8B salt]  [ciphertext]

### analysis: 1. OBFUSCATED_KEY

Au démarrage, WinMain prépare la clé maître : 28 octets obfusqués XOR avec le flux de xorshift32(seed = 0x4153484E) :

```asm
mov    $0x4153484e, %esi  ; seed xorshift32
lea    OBFUSCATED_KEY(%rip), %rsi
loop:
  call  xorshift32
  xor   -0x1(%rsi), %al    ; XOR avec octet obfusqué
  mov   %al, -0x1(%rbx)    ; store clear text
```

### analysis: 1. OBFUSCATED_KEY (command 2)

Au démarrage, WinMain prépare la clé maître : 28 octets obfusqués XOR avec le flux de xorshift32(seed = 0x4153484E) :

```python
def xs32(x):
    x = ((x > 17
    x = ((x << 5) ^ x) & 0xFFFFFFFF
    return x

obf = bytes.fromhex("4f3e7c026b93338834a4d3dc6b0eabf3c21e036b560fae3d9e4a6d40")
state = 0x4153484E
out = bytearray()
for b in obf:
    state = xs32(state)
    out.append(b ^ (state & 0xff))
print(out)   # b'LYNX_FNS_ASHEN_TRIBUNAL_2026'
```

### analysis: 2. derive_key

Ensuite derive_key("LYNX_FNS_ASHEN_TRIBUNAL_2026", &master_key) fabrique 16 octets. C'est une boucle « xorshift + byte input + rotation sur 4 u32 », transcrite tel quel depuis l'asm : Résultat : f5d5ea867ed402236e78e156ddf1468d.

```python
MASK = 0xFFFFFFFF
def derive_key(s):
    state = [0x2650a83f, 0xfa34e6cb, 0x7037bd2a, 0xe41cbd74]
    r9  = 0x4153484e
    r11 = 0x2650a83f
    for i, b in enumerate(s):
        r9 = xs32(r9)
        sb = b if b > 3)) & MASK
        r11 = state[nxt]
    # 64 rondes de mixage final (unrolled)
    ...
    return struct.pack("<IIII", *state)
```

### exploitation: Exploitation

Le fichier cible : expertise_technique_JANUS.pdf.enc (699 octets). Le PDF révèle :

```python
import struct
MASK, DELTA, TERM = 0xFFFFFFFF, 0x4C594E58, 0x8B29CB00

def xtea_block(v0, v1, key):
    s, k0 = 0, key[0]
    while True:
        t = ((((v1 > 5)) + v1) & MASK
        t ^= (k0 + s) & MASK
        v0 = (v0 + t) & MASK
        s = (s + DELTA) & MASK
        t = ((((v0 > 5)) + v0) & MASK
        t ^= (key[(s >> 11) & 3] + s) & MASK
        v1 = (v1 + t) & MASK
        if s == TERM: return v0, v1

key = list(struct.unpack("<IIII", bytes.fromhex("f5d5ea867ed402236e78e156ddf1468d")))
data = open("expertise_technique_JANUS.pdf.enc","rb").read()
salt, ct = data[4:12], data[12:]
counter_low = struct.unpack("<I", salt[:4])[0]

pt = bytearray()
for b in range((len(ct)+7)//8):
    e0, e1 = xtea_block(counter_low, b, key)
    ks = struct.pack("<II", e0, e1)
    pt.extend(bytes(a^b for a,b in zip(ct[b*8:(b+1)*8], ks)))

open("janus.pdf","wb").write(pt)
```

**Expected:** RAPPORT D'EXPERTISE TECHNIQUE
Analyse des communications interceptees
Reference : EXP-2026-JANUS-04

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `janus/01-ransomless.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/janus/01-ransomless.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
