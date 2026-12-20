# TUM CTF Teaser 2015: turbo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D83784018B39C7F9`
> Repository: ctfs/write-ups-2015
> Original path: tum-ctf-teaser-2015/crypto/turbo/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/tum-ctf-teaser-2015/crypto/turbo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Tum CTF Teaser 2015
**Difficulty:** 

## Description

by f0rki This was a fun challenge. Again the service is written in python. This services seems to involve two secrets we don't know. We can send a password and a command, if the password is correct it will be executed. The flag and the output are then encrypted with AES-CBC and an unkown key. The password is at least 32 bytes long, so too long to guess. But if we take a closer look at the code, we see that the data is compressed before it is encrypted. Furthermore we control parts of the output, because the password is added to the encrypted data. We can use the service as an oracle, by abusing the compression. Remember CRIME and BREACH? So the way this attack works is that we will guess the

## Concept

by f0rki This was a fun challenge. Again the service is written in python. This services seems to involve two secrets we don't know. We can send a password and a command, if the password is correct it will be executed. The flag and the output are then encrypted with AES-CBC and an unkown key. The password is at least 32 bytes long, so too long to guess. But if we take a closer look at the code, we see that the data is compressed before it is encrypted. Furthermore we control parts of the output, because the password is added to the encrypted data. We can use the service as an oracle, by abusing the compression. Remember CRIME and BREACH? So the way this attack works is that we will guess the

## Objective

Reproduce the documented solution for TUM CTF Teaser 2015: turbo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

netcat, python, pwntools, strings, pycryptodome

## Phases

### analysis: Write-up

by f0rki This was a fun challenge. Again the service is written in python. This services seems to involve two secrets we don't know. We can send a password and a command, if the password is correct it will be executed. The flag and the output are then encrypted with AES-CBC and an unkown key. The password is at least 32 bytes long, so too long to guess. But if we take a closer look at the code, we see that the data is compressed before it is encrypted. Furthermore we control parts of the output,

```python
#!/usr/bin/env python3
from Crypto.Cipher import AES
import binascii, gzip, subprocess

try:
    pw, cmd = input().split(' ', 1)
except ValueError:
    exit(1)

goodpw = open('password.txt', 'r').read().strip()
assert len(goodpw) >= 32

key = open('key.bin', 'rb').read()
assert len(key) in AES.key_size
iv = open('/dev/urandom', 'rb').read(AES.block_size)
assert len(iv) == AES.block_size
aes = AES.new(key, AES.MODE_CBC, iv)

flag = open('flag.txt', 'r').read().strip()

r = b''
r += 'Today\'s special: {}.\n'.format(flag).encode()
if pw == goodpw:
    r += subprocess.check_output(cmd, shell = True)
else:
    r += 'Wrong password: <REDACTED_SECRET>'.format(pw).encode()

padded = gzip.compress(r)
padded += bytes([AES.block_size - len(padded) % AES.block_size or AES.block_size])
padded += b'\0' * (AES.block_size - len(padded) % AES.block_size)

print(binascii.hexlify(iv + aes.encrypt(padded)).decode())
```

**Expected:** output are then encrypted with AES-CBC and an unkown key.

### analysis: Write-up (command 2)

by f0rki This was a fun challenge. Again the service is written in python. This services seems to involve two secrets we don't know. We can send a password and a command, if the password is correct it will be executed. The flag and the output are then encrypted with AES-CBC and an unkown key. The password is at least 32 bytes long, so too long to guess. But if we take a closer look at the code, we see that the data is compressed before it is encrypted. Furthermore we control parts of the output,

```python
import sys
from pwn import remote, log, context, process
import string
import zlib

#context.log_level = 'debug'
BLKSIZE = 16
#doremote = True
doremote = False

def get_length(inp):
    rem = None
    inp = inp + " a"
    if doremote:
        rem = remote("1.ctf.link", 1033)
        rem.sendline(inp)
        rem.shutdown("write")
        ret = rem.recvline().strip()
        rem.shutdown("read")
    else:
        rem = process("./turbo.py")
        out, err = rem.communicate(inp + "\n")
        ret = out.strip()
        log.info("\n".join(ret.split("\n")[:-1]))
        ret = ret.split("\n")[-1].strip()
        if err:
            log.info(err)
    rem.close()
    del rem
    if not ret:
        raise Exception("Received empty response!")
    return len(ret) / 2 / BLKSIZE

printables = string.digits + "_" + string.ascii_letters
printables = printables[::-1]

# We can find out how long the flag is by gradually increasing the length of
# the password we supply. If we get another block of encrypted data, we know we
# filled up the padding. Therefore we know how much padding there is given an
# empty password. We can then calculate the length of the flag by subtracting
# the length of the padding and the other known plaintext. The only thing
# that's left must be the length of the flag. At least that's the idea. For
# some reason (I guess gzip) this isn't working so well...
flaglen = 0
minlen = get_length("")
datalen = len(zlib.compress('Today\'s special: .\nWrong password: .\n', 9))
padlen = 0
pl = minlen
for i in range(1, BLKSIZE):
    log.info("trying {} chars".format(i))
    l = get_length(printables[:i])
    log.info("got length {}".format(l))
    if l != pl:
        padlen = i + 1
        break
log.info("deduced padding length {}".format(padlen))
flaglen = ((minlen - 1) * 16) - datalen - padlen
flaglen -= 2  # to account for padding bug
log.info("flag must be {} bytes long".format(flaglen))

#sys.exit(0)

#### some testing

# the password will be the guessed flag.
# "<REDACTED_FLAG>" + guess
log.info("Trying <REDACTED_FLAG>")
s = printables[:(padlen - 2)]
log.info(s)
pl = get_length(s)
assert pl == minlen
s = printables[:(padlen - 4)] + ""
x = s + "<REDACTED_FLAG>"
log.info(x)
l = get_length(x)
assert l == minlen

if not doremote:
    testflag = open("./flag.txt").read().strip()
    # these strings will be compressed and replaced by a ref to lz dictionary
    for teststr in ("<REDACTED_FLAG>", "<REDACTED_FLAG>", testflag):
        x = s + teststr
        log.info(x)
        l = get_length(x)
        assert l == minlen, "teststr not compressed: " + repr(teststr)

    x = s + "<REDACTED_FLAG>"
    log.info(x)
    l = get_length(x)
    assert l > minlen

#### The actual flag bruteforcing,
# byte by byte using the compression oracle

# block boundary, # bytes that can be added before next block
# the padding length from above - some guesssed value (because of gzip? I don't
# know)
BB = padlen - 4
# the guess results
previous = []
pl = 0
for i in range(len(previous), flaglen):
    log.info("guessing character number {}".format(i))
    test = "<REDACTED_FLAG>" + "".join(previous)
    test = printables[:BB] + test
    log.info("trying prefix: " + test)
    pl = get_length(test)
    log.info("got length = {}".format(pl))
    foundit = False
    for c in printables + "}":
        test = "<REDACTED_FLAG>" + "".join(previous)
        test = printables[:BB] + test + c
        log.info("trying prefix: " + test)
        l = get_length(test)
        log.info("l = {}, pl = {}".format(l, pl))
        if l == pl:
            log.info("deduced next char: " + c)
            previous.append(c)
            foundit = True
            break
        else:
            log.info("guess was wrong")
    if foundit:
        log.info("Current flag prefix guess is <REDACTED_FLAG>"
                 .format("".join(previous)))
    else:
        log.error("Couldn't guess char {}".format(i))
    if previous[-1] == "}":
        break

flag = "<REDACTED_FLAG>":
    flag += "}"
log.info("final flag should be " + flag)

with open("./real_flag.txt", "w") as f:
    f.write(flag)
```

**Expected:** output are then encrypted with AES-CBC and an unkown key.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `tum-ctf-teaser-2015/crypto/turbo/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/tum-ctf-teaser-2015/crypto/turbo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
