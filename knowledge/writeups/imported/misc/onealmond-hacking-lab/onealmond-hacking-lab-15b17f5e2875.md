# flipping cookie

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9F947021550A3A43`
> Repository: onealmond/hacking-lab
> Original path: cryptohack/flipping-cookie/writeup.md
> Source: https://github.com/onealmond/hacking-lab/blob/631e615944add02db3c2afef47bf1de7171eb065/cryptohack/flipping-cookie/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

get_cookie* returns a cipher text of plain text containing *"admin=False"*, notice that the IV is returned along with the cipher text, the first 16 bytes of the cipher text are IV used for encryption. In *check_admin* the input cipher text is decrypted with giving IV, it returns the flag if the decrypted text include string *"admin=True"*. The encryption and decryption were both based on AES-CBC, decryption process is as follow, pn is the nth block of plain text, cn is the nth block of cipher text, d() is the decryption function. To make the server believe admin is requesting, needed to flip cipher text and IV so that the decrypted text contains *"admin=True"*. In the equation shown below, pn' is the plain text server should read, replaced d() according to equation above, . For fake IV, follow the equations below, iv' is the fake IV, iv is the original IV, fake is the message server shou

## Concept

get_cookie* returns a cipher text of plain text containing *"admin=False"*, notice that the IV is returned along with the cipher text, the first 16 bytes of the cipher text are IV used for encryption. In *check_admin* the input cipher text is decrypted with giving IV, it returns the flag if the decrypted text include string *"admin=True"*. The encryption and decryption were both based on AES-CBC, decryption process is as follow, pn is the nth block of plain text, cn is the nth block of cipher text, d() is the decryption function. To make the server believe admin is requesting, needed to flip cipher text and IV so that the decrypted text contains *"admin=True"*. In the equation shown below, pn' is the plain text server should read, replaced d() according to equation above, . For fake IV, follow the equations below, iv' is the fake IV, iv is the original IV, fake is the message server shou

## Objective

Reproduce the documented solution for flipping cookie and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
def check_admin(cookie, iv):
    cookie = bytes.fromhex(cookie)
    iv = bytes.fromhex(iv)

    try:
        cipher = AES.new(KEY, AES.MODE_CBC, iv)
        decrypted = cipher.decrypt(cookie)
        unpadded = unpad(decrypted, 16)
    except ValueError as e:
        return {"error": str(e)}

    if b"admin=True" in unpadded.split(b";"):
        return {"flag": FLAG}
    else:
        return {"error": "Only admin can read the flag"}

def get_cookie():
    expires_at = (datetime.today() + timedelta(days=1)).strftime("%s")
    cookie = f"admin=False;expiry={expires_at}".encode()

    iv = os.urandom(16)
    padded = pad(cookie, 16)
    cipher = AES.new(KEY, AES.MODE_CBC, iv)
    encrypted = cipher.encrypt(padded)
    ciphertext = iv.hex() + encrypted.hex()

    return {"cookie": ciphertext}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
p1  = c0 ^ d(c1)
=> d(c1) = p1 ^ c0
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
p1' = c0' ^ d(c1)
    = c0' ^ p1 ^ c0
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
cipher ^ iv = plain
cipher = plain ^ iv
fake = cipher ^ iv'
=> iv' = fake ^ cipher = fake ^ plain ^ iv
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
def flip(cookie, plain):
    start = plain.find(b'admin=False')
    cookie = bytes.fromhex(cookie)
    iv = [0xff]*16
    cipher_fake = list(cookie)
    fake = b';admin=True;'
    for i in range(len(fake)):
       cipher_fake[16+i] = plain[16+i] ^ cookie[16+i] ^ fake[i]
       iv[start+i] = plain[start+i] ^ cookie[start+i] ^ fake[i]

    cipher_fake = bytes(cipher_fake).hex()
    iv = bytes(iv).hex()
    return cipher_fake, iv
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
expires_at = (datetime.today() + timedelta(days=1)).strftime("%s")
plain = f"admin=False;expiry={expires_at}".encode()
cookie = request_cookie()
cookie, iv = flip(cookie, plain)
print(request_check_admin(cookie, iv))
```

## Source

- Repository: `onealmond/hacking-lab`
- Path: `cryptohack/flipping-cookie/writeup.md`
- Commit: `631e615944add02db3c2afef47bf1de7171eb065`
- URL: https://github.com/onealmond/hacking-lab/blob/631e615944add02db3c2afef47bf1de7171eb065/cryptohack/flipping-cookie/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
