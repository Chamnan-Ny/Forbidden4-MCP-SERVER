# 200 FromUserToAdmin

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AB7C71C0871A20A1`
> Repository: jesusgavancho/CTF-Challenges
> Original path: Pwnable/200-FromUserToAdmin/SOLUTION.md
> Source: https://github.com/jesusgavancho/CTF-Challenges/blob/9fb708d1b7a64ebc8309e3559b80d96915c6ada6/Pwnable/200-FromUserToAdmin/SOLUTION.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Challenges
**Difficulty:** 

## Description

Solution ======== This challenge is a pratical example showing that subtly broken cryptography can result in "catastrophic" failure. In this particular example, transforming a 'user' token into an 'admin' token. The first step is to find out that there is a .git folder on the root of the service. Use DVCS-Pillage to extract the repository. This git repository will have the service source code: The authentication.py file documents the basic token structure. The crypto.py file provides a Toolbox class with encryption and decryption methods. Inspecting this file will show that the encrypt method has some interesting comments: The XXX: and TODO: comments provide strong hints that the iv should be in fact part of the MAC. Failing to do so, specially in CBC mode, will result in some very nasty problems. If we google "crypto.stackexchange authenticate iv", a cryptographic stack exchange page wi

## Concept

Solution ======== This challenge is a pratical example showing that subtly broken cryptography can result in "catastrophic" failure. In this particular example, transforming a 'user' token into an 'admin' token. The first step is to find out that there is a .git folder on the root of the service. Use DVCS-Pillage to extract the repository. This git repository will have the service source code: The authentication.py file documents the basic token structure. The crypto.py file provides a Toolbox class with encryption and decryption methods. Inspecting this file will show that the encrypt method has some interesting comments: The XXX: and TODO: comments provide strong hints that the iv should be in fact part of the MAC. Failing to do so, specially in CBC mode, will result in some very nasty problems. If we google "crypto.stackexchange authenticate iv", a cryptographic stack exchange page wi

## Objective

Reproduce the documented solution for 200 FromUserToAdmin and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
app.py
authentication.py
crypto.py
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
# A token is a base64-encoded, encrypted, binary structure as follows:
    # [padded username (12 bytes)][time to live (4 byte big-endian integer)]
    #
    # Example for username "user":
    # 'user\x00\x00\x00\x00\x00\x00\x00\x00W\xea\xae\xd9'
    # Example for username "admin":
    # 'admin\x00\x00\x00\x00\x00\x00\x00W\xea\xae\xd9'

    (...)

    ciphertext = BOX.encrypt(plaintext)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def encrypt(self, plaintext):
        plaintext = bytes(plaintext)
        # Fetch an iv from /dev/urandom, as recommended by best practices
        iv = os.urandom(self.blocksize)
        # Encrypt the plaintext
        ciphertext = self._encrypt(self.enc_key, plaintext, iv)
        # MAC the ciphertext to make sure nobody messes with it
        authenticator = self._authenticate(ciphertext)

        # XXX: should we also authenticate the iv? I think it should be ok
        # TODO: check crypto.stackexchange to see if this is so
        return iv + authenticator + ciphertext
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
'user\x00\x00\x00\x00\x00\x00\x00\x00[TTTT]'
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
'admin\x00\x00\x00\x00\x00\x00\x00[TTTT]'
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
# Start by decoding the token
token = <REDACTED_SECRET>
# The iv is in the first 16 bytes
iv = token[:16]

# We only wish to change the beggining of the token (user->admin). Focus on that:

# Remove the original iv bytes after decryption
new_iv = iv[:5]
# Remove the original 'user' value
new_iv = xor(new_iv, 'user')
# Add the 'admin' value
new_iv = xor(new_iv, 'admin')
# Build the final iv. The first 5 bytes are manipulated to make sure that the token
# will be an 'admin' token. The remaining bytes stay unchanged.
new_iv = new_iv + iv[5:]

new_token = new_iv + token[16:]
new_b64_token = base64.urlsafe_b64encode(new_token)
```

## Source

- Repository: `jesusgavancho/CTF-Challenges`
- Path: `Pwnable/200-FromUserToAdmin/SOLUTION.md`
- Commit: `9fb708d1b7a64ebc8309e3559b80d96915c6ada6`
- URL: https://github.com/jesusgavancho/CTF-Challenges/blob/9fb708d1b7a64ebc8309e3559b80d96915c6ada6/Pwnable/200-FromUserToAdmin/SOLUTION.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
