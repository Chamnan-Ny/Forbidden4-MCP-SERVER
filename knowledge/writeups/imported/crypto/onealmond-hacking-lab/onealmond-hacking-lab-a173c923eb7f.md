# ctrime

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3CEEBA943BA2A88`
> Repository: onealmond/hacking-lab
> Original path: cryptohack/ctrime/writeup.md
> Source: https://github.com/onealmond/hacking-lab/blob/631e615944add02db3c2afef47bf1de7171eb065/cryptohack/ctrime/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The function *encrypt* append the flag to user input, uses *zlib* to compress the concatenated string. Since *zlib* eleminates duplicate string, it leaks the actual length of plain text. If adding one character to plain text doesn't increase the length of encrypted cipher text, it's likely to be a correct guess. Check throught alphabet for each position to find out the flag. The flag starts with *"crypto{"*, encrypted it the server output a cipher text of length 68, by adding a character is unlikely to exists in the flag the cipher text length became 70. With the following script I can get *"crypto{CRIM"*, but it didn't figure out the next character, well, it's not hard to make a guess, by adding *E* behind *M* the script kept going until the end and output the flag *<REDACTED_FLAG>*. The full code is here.

## Concept

The function *encrypt* append the flag to user input, uses *zlib* to compress the concatenated string. Since *zlib* eleminates duplicate string, it leaks the actual length of plain text. If adding one character to plain text doesn't increase the length of encrypted cipher text, it's likely to be a correct guess. Check throught alphabet for each position to find out the flag. The flag starts with *"crypto{"*, encrypted it the server output a cipher text of length 68, by adding a character is unlikely to exists in the flag the cipher text length became 70. With the following script I can get *"crypto{CRIM"*, but it didn't figure out the next character, well, it's not hard to make a guess, by adding *E* behind *M* the script kept going until the end and output the flag *<REDACTED_FLAG>*. The full code is here.

## Objective

Reproduce the documented solution for ctrime and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
def encrypt(plaintext):
    plaintext = bytes.fromhex(plaintext)

    iv = int.from_bytes(os.urandom(16), 'big')
    cipher = AES.new(KEY, AES.MODE_CTR, counter=Counter.new(128, initial_value=iv))
    encrypted = cipher.encrypt(zlib.compress(plaintext + FLAG.encode()))

    return {"ciphertext": encrypted.hex()}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
>>> b'crypto{'.hex()
'63727970746f7b'
>>> len('cdb32bf7901f3e434d6f53a7049b9171a85a11a5dd5272a7d723c508d8219fc9d1ec')
68
>>> b'crypto{>'.hex()
'63727970746f7b3e'
>>> len('921b4d1e22174bc99878f251e5c6a8a3c83d373abf8ad91dc9c48d53e2913ddab3729b')
70
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
alphabet = '}'+'!'+'_'+'@'+'?'+string.ascii_uppercase+string.digits+string.ascii_lowercase

def bruteforce():
    
    flag = b'crypto{'
    cipher = encrypt(flag.hex())
    mi = len(cipher)

    while True:
        for c in alphabet:
            cipher = encrypt((flag+c.encode()).hex())
            print(c, len(cipher))
            if mi == len(cipher):
                flag += c.encode()
                mi = len(cipher)
                print(mi, flag)
                break
            if c == alphabet[-1]:
                mi += 2
                break
            time.sleep(1)

        if flag.endswith(b'}'): 
            print(flag)
            break
```

## Source

- Repository: `onealmond/hacking-lab`
- Path: `cryptohack/ctrime/writeup.md`
- Commit: `631e615944add02db3c2afef47bf1de7171eb065`
- URL: https://github.com/onealmond/hacking-lab/blob/631e615944add02db3c2afef47bf1de7171eb065/cryptohack/ctrime/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
