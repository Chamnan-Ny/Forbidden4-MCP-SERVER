# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2E75D6E8DBFBCF2C`
> Repository: hackthebox/university-ctf-2025
> Original path: crypto/Optimistic/README.md
> Source: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/crypto/Optimistic/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** University CTF 2025
**Difficulty:** 

## Description

Optimistic ​ 4th November 2025 ​ Prepared By: rasti ​ Challenge Author: rasti ​ Difficulty: Very Easy ​ Classification: Official

## Concept

The vulnerability lies on the following observations: 1. The key is short and it repeats every $36$ characters. 2. The plaintext is most likely English text and based on the ciphertext length, it is quite large. 3. English texts are susceptible to frequency analysis techniques as some letters appear significantly more often than others. In fact, the solution idea is similar to how the Vigenere cipher with known key length is broken. Since the key length is known, we know that the same key character is used to encrypt every 36th character. Thus: $$K_1 &\rightarrow& P_{1,37,73,109,\ \dots}\\K_2 &\rightarrow& P_{2,38,74,110,\ \dots}\\ &\vdots& \\ K_{36} &\rightarrow& P_{36,72,108,144,\ \dots}$$

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic knowledge of the Polybius Square cipher
- Familiar with frequency analysis techniques

## Tools

python, file, pycryptodome

## Phases

### exploitation: Analyzing the source code

Let us take a look at the source script. Starting from the end of the script, we can see that our goal is to decrypt the flag: Decrypting WRAPPED_STARSHARD is equivalent to recovering the AES key COCOA_AES_KEY which is equivalent to recovering FESTIVE_WHISPER_CLEAN. FESTIVE_WHISPER_CLEAN is the plaintext encrypted with STARSTREAM_KEY that produced PEPPERMINT_CIPHERTEXT: Therefore, we can obtain FESTIVE_WHISPER_CLEAN by recovering the encryption key STARSTREAM_KEY and then decrypting PEPPERMINT_C

```python
from secret import STARSHARD_SCROLL, FESTIVE_WHISPER_CLEAN, PEPPERMINT_KEYWORD
# REDACTED
COCOA_AES_KEY = hashlib.sha256(FESTIVE_WHISPER_CLEAN.encode()).digest()
WRAPPED_STARSHARD = AES.new(COCOA_AES_KEY, AES.MODE_ECB).encrypt(pad(STARSHARD_SCROLL, 16)).hex()
open('output.txt', 'w').write(f'{PEPPERMINT_KEYWORD = }\n{PEPPERMINT_CIPHERTEXT = }\n{WRAPPED_STARSHARD = }')
```

**Expected:** {'A': '11', 'M': '21', 'E': '31', 'L': '41', 'U': '51', '2': '61', 'R': '12', 'K': '22', 'F': '32', 'O': '42', 'V': '52', '5': '62', '4': '13', '3': '23', 'G': '33', 'P': '43', 'W': '53', '6': '63', 'N': '14', 'Y': '24', 'H': '34', 'Q': '44', 'X': '54', '7': '64', 'D': '15', 'B': '25', 'I': '35', 'S': '45', 'Z': '55', '8': '65', '0': '16', 'C': '26', 'J': '36', 'T': '46', '1': '56', '9': '66'}

### exploitation: Analyzing the source code (command 2)

Let us take a look at the source script. Starting from the end of the script, we can see that our goal is to decrypt the flag: Decrypting WRAPPED_STARSHARD is equivalent to recovering the AES key COCOA_AES_KEY which is equivalent to recovering FESTIVE_WHISPER_CLEAN. FESTIVE_WHISPER_CLEAN is the plaintext encrypted with STARSTREAM_KEY that produced PEPPERMINT_CIPHERTEXT: Therefore, we can obtain FESTIVE_WHISPER_CLEAN by recovering the encryption key STARSTREAM_KEY and then decrypting PEPPERMINT_C

```python
CANDYCANE_ALPHABET = string.ascii_uppercase + string.digits
SZ = 6
L = SZ**2
STARSTREAM_KEY = ''.join(random.sample(CANDYCANE_ALPHABET, k=L))
PEPPERMINT_CIPHERTEXT = swirl_encrypt(STARSTREAM_KEY, FESTIVE_WHISPER_CLEAN)
```

**Expected:** {'A': '11', 'M': '21', 'E': '31', 'L': '41', 'U': '51', '2': '61', 'R': '12', 'K': '22', 'F': '32', 'O': '42', 'V': '52', '5': '62', '4': '13', '3': '23', 'G': '33', 'P': '43', 'W': '53', '6': '63', 'N': '14', 'Y': '24', 'H': '34', 'Q': '44', 'X': '54', '7': '64', 'D': '15', 'B': '25', 'I': '35', 'S': '45', 'Z': '55', '8': '65', '0': '16', 'C': '26', 'J': '36', 'T': '46', '1': '56', '9': '66'}

### exploitation: Analyzing the source code (command 3)

Let us take a look at the source script. Starting from the end of the script, we can see that our goal is to decrypt the flag: Decrypting WRAPPED_STARSHARD is equivalent to recovering the AES key COCOA_AES_KEY which is equivalent to recovering FESTIVE_WHISPER_CLEAN. FESTIVE_WHISPER_CLEAN is the plaintext encrypted with STARSTREAM_KEY that produced PEPPERMINT_CIPHERTEXT: Therefore, we can obtain FESTIVE_WHISPER_CLEAN by recovering the encryption key STARSTREAM_KEY and then decrypting PEPPERMINT_C

```python
def weave_peppermint_square():
    peppermint_square_flat = CANDYCANE_ALPHABET
    for c in PEPPERMINT_KEYWORD:
        peppermint_square_flat = peppermint_square_flat.replace(c, '')
    peppermint_square_flat = PEPPERMINT_KEYWORD + peppermint_square_flat
    return [list(peppermint_square_flat[i:i+SZ]) for i in range(0, len(peppermint_square_flat), SZ)]

peppermint_square = weave_peppermint_square()

BAUBLE_COORDS = {
    peppermint_square[i][j]: f'{i+1}{j+1}'
    for j in range(SZ)
    for i in range(SZ)
}
```

**Expected:** {'A': '11', 'M': '21', 'E': '31', 'L': '41', 'U': '51', '2': '61', 'R': '12', 'K': '22', 'F': '32', 'O': '42', 'V': '52', '5': '62', '4': '13', '3': '23', 'G': '33', 'P': '43', 'W': '53', '6': '63', 'N': '14', 'Y': '24', 'H': '34', 'Q': '44', 'X': '54', '7': '64', 'D': '15', 'B': '25', 'I': '35', 'S': '45', 'Z': '55', '8': '65', '0': '16', 'C': '26', 'J': '36', 'T': '46', '1': '56', '9': '66'}

### analysis: Finding the vulnerability

The vulnerability lies on the following observations: 1. The key is short and it repeats every $36$ characters. 2. The plaintext is most likely English text and based on the ciphertext length, it is quite large. 3. English texts are susceptible to frequency analysis techniques as some letters appear significantly more often than others. In fact, the solution idea is similar to how the Vigenere cipher with known key length is broken. Since the key length is known, we know that the same key charac

```python
OFFSETS = BAUBLE_COORDS
REV_OFFSETS = {int(v): k for k, v in OFFSETS.items()}
```

### analysis: Finding the vulnerability (command 2)

The vulnerability lies on the following observations: 1. The key is short and it repeats every $36$ characters. 2. The plaintext is most likely English text and based on the ciphertext length, it is quite large. 3. English texts are susceptible to frequency analysis techniques as some letters appear significantly more often than others. In fact, the solution idea is similar to how the Vigenere cipher with known key length is broken. Since the key length is known, we know that the same key charac

```python
for k in ALPH:
		key_off = OFFSETS[k]
		p = PEPPERMINT_CIPHERTEXT[0] - int(key_off)
		if p in REV_OFFSETS:
				print(REV_OFFSETS[p])
```

### analysis: Finding the vulnerability (command 3)

The vulnerability lies on the following observations: 1. The key is short and it repeats every $36$ characters. 2. The plaintext is most likely English text and based on the ciphertext length, it is quite large. 3. English texts are susceptible to frequency analysis techniques as some letters appear significantly more often than others. In fact, the solution idea is similar to how the Vigenere cipher with known key length is broken. Since the key length is known, we know that the same key charac

```python
def score(text):
    return sum(text.count(ch) for ch in 'ETAOINSHRDLU')

def obtain_key_character(g):
    encrypted_group = PEPPERMINT_CIPHERTEXT[g::L]
    results = {}
    for k in ALPH:
        key_candidate = OFFSETS[k]
        candidate_plaintext = []
        for c in encrypted_group:
            p = c - key_candidate
            if p in REV_OFFSETS:
                candidate_plaintext.append(REV_OFFSETS[p])
        results[k] = score(''.join(candidate_plaintext))
    # sort the dictionary in descending order so that the first element is the letter with the biggest score
    results = {k: v for k, v in sorted(results.items(), key=lambda item: item[1], reverse=True)}
    return list(results.keys())[0]
```

## Source

- Repository: `hackthebox/university-ctf-2025`
- Path: `crypto/Optimistic/README.md`
- Commit: `9b92e41b064dcb366cb530282f6cd6bcb5e95522`
- URL: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/crypto/Optimistic/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
