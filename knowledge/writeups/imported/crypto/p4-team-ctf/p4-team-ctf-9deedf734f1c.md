# Federation Workflow System (crypto, 40 solved, 119p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3CA981140FC60BAC`
> Repository: p4-team/ctf
> Original path: 2018-07-21-ctfzone-quals/crypto_federation/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-21-ctfzone-quals/crypto_federation/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2018 07 21 Ctfzone Quals
**Difficulty:** 

## Description

Public 2018 07 21 ctfzone quals write-up for Federation Workflow System (crypto, 40 solved, 119p).

## Concept

Public 2018 07 21 ctfzone quals write-up for Federation Workflow System (crypto, 40 solved, 119p).

## Objective

Reproduce the documented solution for Federation Workflow System (crypto, 40 solved, 119p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** The source code for the Federation Workflow System has been leaked online this night. 
Our goal is to inspect it and gain access to their Top Secret documents.
nc crypto-04.v7frkwrfyhsjtbpfcppnu.ctfz.one 7331

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
content = self.read_file(file)
response = '{0}: {1}'.format(file, content)
encrypted_response = self.encrypt(response)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def sanitize(self, file):
    try:
        if file.find('\x00') == -1:
            file_name = file
        else:
            file_name = file[:file.find('\x00')]

        file_path = os.path.realpath('files/{0}'.format(file_name))

        if file_path.startswith(os.getcwd()):
            return file_path
        else:
            return None
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
self.log_path = '../top_secret/server.log'
self.real_flag = '../top_secret/real.flag'
self.aes_key = '../top_secret/aes.key'
self.totp_key = 'totp.secret'

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```text
def totp(self, secret):
    counter = pack('>Q', int(time()) // 30)
    totp_hmac = hmac.new(secret.encode('UTF-8'), counter, sha1).digest()
    offset = ord(totp_hmac[19]) & 15
    totp_pin = str((unpack('>I', totp_hmac[offset:offset + 4])[0] & 0x7fffffff) % 1000000)
    return totp_pin.zfill(6)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
def brute_ecb_suffix(encrypt_function, block_size=16, expected_suffix_len=32, pad_char='A'):
    suffix = ""
    recovery_block = expected_suffix_len / block_size - 1
    for i in range(expected_suffix_len - len(suffix) - 1, -1, -1):
        data = pad_char * i
        correct = chunk(encrypt_function(data), block_size)[recovery_block]
        for character in range(256):
            c = chr(character)
            test = data + suffix + c
            try:
                encrypted = chunk(encrypt_function(test), block_size)[recovery_block]
                if correct == encrypted:
                    suffix += c
                    print('FOUND', expected_suffix_len - i, c)
                    break
            except:
                pass
    return suffix
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-07-21-ctfzone-quals/crypto_federation/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-21-ctfzone-quals/crypto_federation/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
