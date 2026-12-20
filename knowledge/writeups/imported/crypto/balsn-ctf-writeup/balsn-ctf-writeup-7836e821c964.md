# CTF 2019

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-566F9BDF6E1227CD`
> Repository: balsn/ctf_writeup
> Original path: 20190427-*ctf/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190427-*ctf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 20190427 *ctf
**Difficulty:** 

## Description

It a service which gives us 50 ciphertext of our chosen plaintext, then it gives us the encrypted flag. It's a typical setting of chosen plaintext attack. We found an attack on FEAL in this link. It is well written and easy to understand, so I won't repeat the algorithm and analysis here. However, the cipher in this challenge is slightly different from FEAL. The output of round function fbox is reversed, and the direction of round function is left to right (i.e. l, r = r, fbox(l ^ ks[i]) ^ l) Fortunately, since the difference of fbox is only about the position of bytes, the differential characteristic is still perserved in this modified FEAL. Use the following input differential: The output

## Concept

It a service which gives us 50 ciphertext of our chosen plaintext, then it gives us the encrypted flag. It's a typical setting of chosen plaintext attack. We found an attack on FEAL in this link. It is well written and easy to understand, so I won't repeat the algorithm and analysis here. However, the cipher in this challenge is slightly different from FEAL. The output of round function fbox is reversed, and the direction of round function is left to right (i.e. l, r = r, fbox(l ^ ks[i]) ^ l) Fortunately, since the difference of fbox is only about the position of bytes, the differential characteristic is still perserved in this modified FEAL. Use the following input differential: The output

## Objective

Reproduce the documented solution for CTF 2019 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- notfeal
- notcurves
- notcurves (command 2)
- babyprng1

## Tools

python, pwntools, checksec, file, audacity, pycryptodome

## Phases

### analysis: notfeal

It a service which gives us 50 ciphertext of our chosen plaintext, then it gives us the encrypted flag. It's a typical setting of chosen plaintext attack. We found an attack on FEAL in this link. It is well written and easy to understand, so I won't repeat the algorithm and analysis here. However, the cipher in this challenge is slightly different from FEAL. The output of round function fbox is reversed, and the direction of round function is left to right (i.e. l, r = r, fbox(l ^ ks[i]) ^ l) Fo

Documented artifact:
Round4: 00000000  80800000
Round3: 80800000  80800000
Round2: 00000002  00000002
Round1:  random  (00000002 ^ random)

**Expected:** gives us 50 ciphertext of our chosen plaintext, then it gives us the encrypted flag.

### analysis: notcurves

The challenge is broken :< Our goal is: where the input function recvpoint is:

Documented artifact:
R = self.recvpoint(30)
(u,v) = R
print R
if (u*v)%p == 0:
    self.dosend("%s\n" % FLAG)

### analysis: notcurves (command 2)

The challenge is broken :< Our goal is: where the input function recvpoint is:

```text
def recvpoint(self, sz):
    try:
        ...
    except:
        res = ''
        x = 0
        y = 0
    return (x,y)
```

### analysis: babyprng1

This is an coding chal. There are several useful command. pc : program counter stack : initialized with random bits out : output 1. \x00: out.append(stack[-1]) 2. \x01: if stack[-1] == 1 then pc++ 3. \x02: delete stack[-1] 4. \x03, \x04, \x05: stack[-1] (&=, |=, ^=) stack[-2] 5. \x10 ~ \x30: jmp to pc + command - 0x10 6. \x30 ~ \x50: jmp to pc - command + 0x30 There are many possible solutions. I decided to make a guess. final payload : '\x02'*8 + '\x00\x05'*2 + '\x35' import string with open('y

Documented artifact:
flag : `*<REDACTED_FLAG>`

### babyprng2

1. `\x00`: out.append(pop())
2. `\x01`: if stack[-1] == 1 then pc++
3. `\x02`: stack[-1] &= stack[-2]
4. `\x03`: stack[-1] |= stack[-2]
5. `\x04`: stack[-1] ^= stack[-2]
6. `\x06`: pop()
7. `\x30` ~ `\x50`: jmp to pc - command + 0x30

First loop (Ensure last two bits are [01 or 11] )

**Expected:** Second loop (transfer the last 2 bits [01 or 11] into [01 or 10] then pop out)
...
There are a lot of segments looks like this:
...
Replace those alias segment can reduce the size a lot.

Next, some segment looks like:
...
Connect those segment to merge them. Now we have some segments looks like:
...
The jump target can be determinated now, it's `loc_TAG020` in the example above.

After merge all those segments, we have the following pseudo code:
...
The only difference is in `GameServer.js`.
...
So let's take look at the source code of `http://{target_ip}:10081/js/server/GameServer.js`:
...
In order to trigger the `eval()`, we have to make the `findOne` throw an error. However, since the id is first converted to `ObjectID`, it's not as simple as it seems. Note the error here is thrown by `ObjectId` rather than `findOne()`.
...
The argument has to be a String of 12 or 24 bytes. However, I wonder if we can bypass the validation function in ObjectId.
Let's check ObjectId's [source code](https://github.com/mongodb/js-bson/blob/master/lib/objectid.js#L339-L342) first. In the `isValid(id)` function, it uses so-called [Duck-Typing](https://en.wikipedia.org/wiki/Duck_typing) to determine

### analysis: babyprng1 (command 2)

This is an coding chal. There are several useful command. pc : program counter stack : initialized with random bits out : output 1. \x00: out.append(stack[-1]) 2. \x01: if stack[-1] == 1 then pc++ 3. \x02: delete stack[-1] 4. \x03, \x04, \x05: stack[-1] (&=, |=, ^=) stack[-2] 5. \x10 ~ \x30: jmp to pc + command - 0x10 6. \x30 ~ \x50: jmp to pc - command + 0x30 There are many possible solutions. I decided to make a guess. final payload : '\x02'*8 + '\x00\x05'*2 + '\x35' import string with open('y

Documented artifact:
payload : `03010601340304000039`

flag : `*<REDACTED_FLAG>`

## Reverse
### yy
The parser behave as following:
1. Splits the string inside `*<REDACTED_FLAG>
2. Substitude each character using a table called `box`
3. Encrypt each segment with AES CBC
4. Compare with a precomputed ciphertext.

**Expected:** Second loop (transfer the last 2 bits [01 or 11] into [01 or 10] then pop out)
...
There are a lot of segments looks like this:
...
Replace those alias segment can reduce the size a lot.

Next, some segment looks like:
...
Connect those segment to merge them. Now we have some segments looks like:
...
The jump target can be determinated now, it's `loc_TAG020` in the example above.

After merge all those segments, we have the following pseudo code:
...
The only difference is in `GameServer.js`.
...
So let's take look at the source code of `http://{target_ip}:10081/js/server/GameServer.js`:
...
In order to trigger the `eval()`, we have to make the `findOne` throw an error. However, since the id is first converted to `ObjectID`, it's not as simple as it seems. Note the error here is thrown by `ObjectId` rather than `findOne()`.
...
The argument has to be a String of 12 or 24 bytes. However, I wonder if we can bypass the validation function in ObjectId.
Let's check ObjectId's [source code](https://github.com/mongodb/js-bson/blob/master/lib/objectid.js#L339-L342) first. In the `isValid(id)` function, it uses so-called [Duck-Typing](https://en.wikipedia.org/wiki/Duck_typing) to determine

### analysis: babyprng1 (command 3)

This is an coding chal. There are several useful command. pc : program counter stack : initialized with random bits out : output 1. \x00: out.append(stack[-1]) 2. \x01: if stack[-1] == 1 then pc++ 3. \x02: delete stack[-1] 4. \x03, \x04, \x05: stack[-1] (&=, |=, ^=) stack[-2] 5. \x10 ~ \x30: jmp to pc + command - 0x10 6. \x30 ~ \x50: jmp to pc - command + 0x30 There are many possible solutions. I decided to make a guess. final payload : '\x02'*8 + '\x00\x05'*2 + '\x35' import string with open('y

Documented artifact:
Decrypt them and remove the padding of each chunk manually.

### fanoGo
Behavior:
1. Decode our input using fano encoding.
2. Compare the result with `If you cannot read ... your acquaintances.`

We found a function for encoding in the program, and the signature is same as the decoding one.

**Expected:** Second loop (transfer the last 2 bits [01 or 11] into [01 or 10] then pop out)
...
There are a lot of segments looks like this:
...
Replace those alias segment can reduce the size a lot.

Next, some segment looks like:
...
Connect those segment to merge them. Now we have some segments looks like:
...
The jump target can be determinated now, it's `loc_TAG020` in the example above.

After merge all those segments, we have the following pseudo code:
...
The only difference is in `GameServer.js`.
...
So let's take look at the source code of `http://{target_ip}:10081/js/server/GameServer.js`:
...
In order to trigger the `eval()`, we have to make the `findOne` throw an error. However, since the id is first converted to `ObjectID`, it's not as simple as it seems. Note the error here is thrown by `ObjectId` rather than `findOne()`.
...
The argument has to be a String of 12 or 24 bytes. However, I wonder if we can bypass the validation function in ObjectId.
Let's check ObjectId's [source code](https://github.com/mongodb/js-bson/blob/master/lib/objectid.js#L339-L342) first. In the `isValid(id)` function, it uses so-called [Duck-Typing](https://en.wikipedia.org/wiki/Duck_typing) to determine

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20190427-*ctf/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190427-*ctf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
