# CTF Crypto - Modern Cipher Attacks (Continued) - OFB Mode with Invertible RNG Backward Decryption (BSidesSF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-906C45AE8FC8144B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#ofb-mode-with-invertible-rng-backward-decryption-bsidessf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(randcrypt): A custom block cipher uses OFB (Output Feedback) mode with a homemade RNG as the keystream generator. The last plaintext block is known (zero padding), leaking one RNG state. If the RNG's state transition function is invertible (bijective), all previous states can be recovered by running the RNG backwards, decrypting the entire ciphertext from the end to the beginning.

## Concept

Apply the documented OFB Mode with Invertible RNG Backward Decryption (BSidesSF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented OFB Mode with Invertible RNG Backward Decryption (BSidesSF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (randcrypt): A custom block cipher uses OFB (Output Feedback) mode with a homemade RNG as the keystream generator. The last plaintext block is known (zero padding), leaking one RNG
- OFB Mode with Invertible RNG Backward Decryption (BSidesSF 2026)

## Tools

python, strings

## Phases

### analysis: Recognize OFB Mode with Invertible RNG Backward Decryption (BSidesSF 2026)

(randcrypt): A custom block cipher uses OFB (Output Feedback) mode with a homemade RNG as the keystream generator. The last plaintext block is known (zero padding), leaking one RNG state. If the RNG's state transition function is invertible (bijective), all previous states can be recovered by running the RNG backwards, decrypting the entire ciphertext from the end to the beginning.

### exploitation: OFB Mode with Invertible RNG Backward Decryption (BSidesSF 2026)

Apply the documented ofb mode with invertible rng backward decryption (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

```python
def rng_forward(state):
    """Custom RNG state transition (from challenge)."""
    # Example: linear congruential or reversible mixing
    return (state * A + B) % M

def rng_inverse(state):
    """Inverted RNG — recover previous state."""
    return ((state - B) * pow(A, -1, M)) % M

def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

# block_size: the challenge's block size (16 for AES, whatever the cipher uses)

# Last block is zero-padded → ciphertext XOR 0 = keystream = RNG state.
# Keystream is KS_0 = seed, KS_{i+1} = rng_forward(KS_i), and C_i = P_i ^ KS_i,
# so the LAST ciphertext block carries the LAST keystream block:
leaked_state = int.from_bytes(ciphertext_blocks[-1], 'big')

# Decrypt backwards: undo the RNG once to get KS_{n-2}, then KS_{n-3}, ... KS_0
state = leaked_state
plaintext_blocks = [xor_bytes(ciphertext_blocks[-1], state.to_bytes(block_size, 'big'))]
for i in range(len(ciphertext_blocks) - 2, -1, -1):
    state = rng_inverse(state)
    plaintext_blocks.insert(0, xor_bytes(ciphertext_blocks[i], state.to_bytes(block_size, 'big')))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#ofb-mode-with-invertible-rng-backward-decryption-bsidessf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
