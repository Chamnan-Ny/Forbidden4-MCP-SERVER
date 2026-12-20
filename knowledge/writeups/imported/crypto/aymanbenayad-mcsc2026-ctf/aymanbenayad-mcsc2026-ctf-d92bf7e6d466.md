# poem

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-60153ABBD616C3B8`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: crypto/poem/solve/README.md
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/crypto/poem/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

Description: "An intruder hacked my pc and xored my precious poem :(" The file poem.enc was provided.

## Concept

Description: "An intruder hacked my pc and xored my precious poem :(" The file poem.enc was provided.

## Objective

Reproduce the documented solution for poem and recover the flag.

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

We are provided with the Base64-encoded content of a XORed poem. With no other hints, the first logical attempt is to assume a single-byte key and brute-force it until we recover printable ASCII text: An attempt that doesn't give a result. This indicates that the XOR key is multi-byte. While we could try brute-forcing a 2-byte key, or even 3 to 4 bytes, the complexity grows exponentially, making it inefficient. Since the ciphertext is large enough, the most reliable method is a Hamming Distance

```python
import base64

with open("poem.enc", "rb") as f:
    ciphertext = base64.b64decode(f.read())
solved = 0
for key in range(256):
    decrypted = bytes([b ^ key for b in ciphertext])
    try:
        decoded = decrypted.decode('ascii')
        if decoded.isprintable():
            solved = 1
            print(f"Key: {key}\n{decoded}")
    except UnicodeDecodeError:
        continue

if not solved:
    print("flop")
```

**Expected:** Here's the flag d0KxQzl36Sq8QUZcP7BZF0mIEIVMOm1TlTJOVcY=
And don't you know it's xored with an eleven byte key? Hey!
Two-seven-six, seven-six-one, two-seven-two... the C-RC32-hecksum’s high!

### analysis: Writeup (command 2)

We are provided with the Base64-encoded content of a XORed poem. With no other hints, the first logical attempt is to assume a single-byte key and brute-force it until we recover printable ASCII text: An attempt that doesn't give a result. This indicates that the XOR key is multi-byte. While we could try brute-forcing a 2-byte key, or even 3 to 4 bytes, the complexity grows exponentially, making it inefficient. Since the ciphertext is large enough, the most reliable method is a Hamming Distance

```python
import base64
from itertools import combinations

ENGLISH_FREQ_SCORE = {
    b'a': 8, b'b': 1, b'c': 3, b'd': 4, b'e': 12, b'f': 2,
    b'g': 2, b'h': 6, b'i': 7, b'j': 1, b'k': 1, b'l': 4,
    b'm': 2, b'n': 7, b'o': 8, b'p': 2, b'q': 1, b'r': 6,
    b's': 6, b't': 9, b'u': 3, b'v': 1, b'w': 2, b'x': 1,
    b'y': 2, b'z': 1, b' ': 13
}

def hamming_distance(b1, b2):
    return sum(bin(x ^ y).count('1') for x, y in zip(b1, b2))

def score_text(data):
    score = 0
    for b_val in data:
        b = bytes([b_val])
        
        if b.lower() in ENGLISH_FREQ_SCORE:
            score += ENGLISH_FREQ_SCORE[b.lower()]
        elif 32  best_score:
            best_score = current_score
            best_key = k
    return best_key

def find_key_length(ciphertext, min_len, max_len):
    min_normalized_dist = float('inf')
    best_key_len = 0

    max_len = min(max_len, len(ciphertext) // 2)

    for key_len in range(min_len, max_len + 1):
        
        num_blocks = len(ciphertext) // key_len
        if num_blocks < 2:
            continue
            
        blocks = [ciphertext[i*key_len : (i+1)*key_len] for i in range(num_blocks)]
        
        total_dist = 0
        pair_count = 0
        
        for b1, b2 in combinations(blocks, 2):
            total_dist += hamming_distance(b1, b2)
            pair_count += 1
            
        if pair_count == 0:
            continue
            
        normalized_dist = (total_dist / pair_count) / key_len
        
        if normalized_dist < min_normalized_dist:
            min_normalized_dist = normalized_dist
            best_key_len = key_len
            
    return best_key_len

def xor_decrypt(data, key):
    decrypted_data = bytearray()
    for i in range(len(data)):
        decrypted_data.append(data[i] ^ key[i % len(key)])
    return decrypted_data

try:
    with open('poem.enc', 'rb') as f:
        enc_data = f.read()

    ciphertext = base64.b64decode(enc_data)
    
    key_len = find_key_length(ciphertext, 1, 40)
    print("Hamming distance attack found key lenght:", key_len)
    print("\n==========RECOVERD POEM==========\n")
    if key_len == 0:
        print("Impossible de determiner la longueur de la cle.")
    else:
        key = bytearray()
        transposed_blocks = [b''] * key_len
        
        for i, byte in enumerate(ciphertext):
            transposed_blocks[i % key_len] += bytes([byte])
            
        for block in transposed_blocks:
            key_byte = solve_single_byte_xor(block)
            key.append(key_byte)
            
        plaintext = xor_decrypt(ciphertext, key)
        
        try:
            print(plaintext.decode('utf-8'))
        except UnicodeDecodeError:
            print(plaintext)

except FileNotFoundError:
    print("Erreur: poem.enc n'a pas ete trouve.")
except Exception as e:
    print(f"Une erreur est survenue: {e}")
```

**Expected:** Here's the flag d0KxQzl36Sq8QUZcP7BZF0mIEIVMOm1TlTJOVcY=
And don't you know it's xored with an eleven byte key? Hey!
Two-seven-six, seven-six-one, two-seven-two... the C-RC32-hecksum’s high!

### analysis: Writeup (command 3)

We are provided with the Base64-encoded content of a XORed poem. With no other hints, the first logical attempt is to assume a single-byte key and brute-force it until we recover printable ASCII text: An attempt that doesn't give a result. This indicates that the XOR key is multi-byte. While we could try brute-forcing a 2-byte key, or even 3 to 4 bytes, the complexity grows exponentially, making it inefficient. Since the ciphertext is large enough, the most reliable method is a Hamming Distance

```c
/* gcc -O3 -march=native -ffast-math solve2.c -o solve2 -lpthread */

#include 
#include 
#include 
#include 
#include 

#define NUM_THREADS 4
#define KEY_SIZE 11

uint32_t target_crc = 276761272;
uint8_t enc[64];
int len;
uint32_t crc_table[256];

void gen_crc_table() {
    for (uint32_t i = 0; i > 1)) : (c >> 1);
        crc_table[i] = c;
    }
}

inline uint32_t fast_crc32(const uint8_t *s, size_t n) {
    uint32_t crc = 0xFFFFFFFF;
    for (size_t i = 0; i > 8) ^ crc_table[(crc ^ s[i]) & 0xFF];
    return ~crc;
}

int b64_decode(const char* in, uint8_t* out) {
    const char* b = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
    int T[256] = {0};
    for (int i = 0; i > 16) & 0xFF;
        if (in[i+2] != '=') out[j++] = (v >> 8) & 0xFF;
        if (in[i+3] != '=') out[j++] = v & 0xFF;
    }
    return j;
}

void* solve(void* arg) {
    int thread_id = *(int*)arg;
    uint8_t key[KEY_SIZE];
    uint8_t dec[64];
    int known[KEY_SIZE] = {0};
    int map[4], mc = 0;
    const char* pre = "INSEC{";

    for (int i = 0; i  126) {
                            valid = 0;
                            break;
                        }
                    }
                    
                    if (valid && fast_crc32(dec, len) == target_crc) {
                        dec[len] = '\0';
                        printf("\n[Thread %d] Found: %s\n", thread_id, dec);
                        exit(0);
                    }
                }
            }
        }
    }
    return NULL;
}

int main() {
    gen_crc_table();
    const char* b64 = "d0KxQzl36Sq8QUZcP7BZF0mIEIVMOm1TlTJOVcY=";
    len = b64_decode(b64, enc);

    pthread_t t[NUM_THREADS];
    int ids[NUM_THREADS];

    for (int i = 0; i < NUM_THREADS; i++) {
        ids[i] = i;
        pthread_create(&t[i], NULL, solve, &ids[i]);
    }
    for (int i = 0; i < NUM_THREADS; i++) pthread_join(t[i], NULL);
    return 0;
}
```

**Expected:** Here's the flag d0KxQzl36Sq8QUZcP7BZF0mIEIVMOm1TlTJOVcY=
And don't you know it's xored with an eleven byte key? Hey!
Two-seven-six, seven-six-one, two-seven-two... the C-RC32-hecksum’s high!

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `crypto/poem/solve/README.md`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/crypto/poem/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
