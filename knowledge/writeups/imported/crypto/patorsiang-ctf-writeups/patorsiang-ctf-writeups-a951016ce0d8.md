# Too Loud To Yap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CE6BFB5FDE59B361`
> Repository: patorsiang/ctf-writeups
> Original path: events/2025/la-ctf/crypto/too-loud-to-yap/README.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/events/2025/la-ctf/crypto/too-loud-to-yap/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** LA CTF 2025
**Difficulty:** 

## Description

One file, ct.txt: five paragraphs of English-looking prose where most words are garbled, a few are readable, and ten words are ALL CAPS. The flag is sitting in the text already, enciphered, on line 9: Braces and underscores survive untouched, so only the letters are enciphered and the flag body is 14 letters. The author's description is the specification, once you can read it: i love AAAAA telling and posting stories! [...] when i AAAAA tried telling this story about "autos", some guy kept YELLING "AAAAA" in the background which AAAAA kept messing up my new take on the vigenere cipher! he actually started yelling right AAAAA when i started my story "autos" → autokey. The yelling is the leak.

## Concept

One file, ct.txt: five paragraphs of English-looking prose where most words are garbled, a few are readable, and ten words are ALL CAPS. The flag is sitting in the text already, enciphered, on line 9: Braces and underscores survive untouched, so only the letters are enciphered and the flag body is 14 letters. The author's description is the specification, once you can read it: i love AAAAA telling and posting stories! [...] when i AAAAA tried telling this story about "autos", some guy kept YELLING "AAAAA" in the background which AAAAA kept messing up my new take on the vigenere cipher! he actually started yelling right AAAAA when i started my story "autos" → autokey. The yelling is the leak.

## Objective

Reproduce the documented solution for Too Loud To Yap and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Problem Summary
- Key Idea
- Solution Walkthrough

## Tools

python, file

## Phases

### analysis: Problem Summary

One file, ct.txt: five paragraphs of English-looking prose where most words are garbled, a few are readable, and ten words are ALL CAPS. The flag is sitting in the text already, enciphered, on line 9: Braces and underscores survive untouched, so only the letters are enciphered and the flag body is 14 letters. The author's description is the specification, once you can read it: i love AAAAA telling and posting stories! [...] when i AAAAA tried telling this story about "autos", some guy kept YELLI

Documented artifact:
N sjsmbwk "OUTED <REDACTED_FLAG>!"

### analysis: Key Idea

Vigenère autokey with a five-letter primer. The key is the primer followed by the plaintext itself: Each plaintext letter becomes the key letter five positions later. There is no repeating key, which is why every classical periodicity attack fails — but an autokey needs only the primer to unravel completely, because each letter you recover immediately keys the next one. The primer is LACTF, printed on line 1 of the ciphertext. The plaintext opens with a yelled AAAAA, and A contributes a zero shi

Documented artifact:
key   = PRIMER + plaintext
ct[i] = pt[i] + pt[i-5]        (pt[i-5] replaced by PRIMER[i] while i < 5)

### exploitation: Solution Walkthrough

Strip everything but letters, run it, and the story falls out: The aaaaa runs are the yells. The flag region decrypts to downwithcisbus, which the ciphertext's own underscores split as 4_4_3_3. Proof the model is right, rather than merely plausible: re-encrypting the recovered plaintext reproduces ct.txt byte for byte (test_model_reproduces_the_ciphertext_exactly).

```python
PRIMER = "lactf"

def decrypt(ct, primer=PRIMER):
    pt = []
    for i, c in enumerate(ct):
        k = primer[i] if i < len(primer) else pt[i - len(primer)]
        pt.append(chr((ord(c) - ord(k)) % 26 + ord("a")))
    return "".join(pt)
```

**Expected:** aaaaaheresaaaaaathingaaaaathathappenedtooneofmyfriendsiwastherea...

## Lessons Learned

- Read the challenge description as a specification. "a story about *autos*"
- An autokey is a running key whose key text is the message itself. The IC
- A flat index of coincidence is information. It means the key does not
- Autokey ciphers unravel from the primer alone, since every recovered
- Watch for confirmation bias when scoring "English". Mid-investigation,
- Verify by reconstruction. "The plaintext reads sensibly" is weak evidence.
- Test the verifier before trusting it. The candidate-key oracle used

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `events/2025/la-ctf/crypto/too-loud-to-yap/README.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/events/2025/la-ctf/crypto/too-loud-to-yap/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
