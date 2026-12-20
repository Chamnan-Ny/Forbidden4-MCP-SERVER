# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B40D7FB97D187E77`
> Repository: pwning/plaidctf2014
> Original path: crypto/parlor/hash_extender/README.html
> Source: https://github.com/pwning/plaidctf2014/blob/1bf225f52a6501dac74044b176df39538de34c43/crypto/parlor/hash_extender/README.html
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** PlaidCTF 2014
**Difficulty:** 

## Description

This will be a blog post on http://www.skullsecurity.org/. For now, it's a README file.

## Concept

This will be a blog post on http://www.skullsecurity.org/. For now, it's a README file.

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Padding
- The attack
- Server's calculation
- Client's calculation

## Tools

file, openssl

## Phases

### analysis: Padding

Before we look at the actual attack, we have to talk a little about padding. When calculating *H*(*secret* + *data*), the string (*secret* + *data*) is padded with a '1' bit and some number of '0' bits, followed by the length of the string. That is, in hex, the padding is a 0x80 byte followed by some number of 0x00 bytes and then the length. The number of 0x00 bytes, the number of bytes reserved for the length, and the way the length is encoded, depends on the particular algorithm and blocksize.

**Expected:** 0000  73 65 63 72 65 74 64 61 74 61 80 00 00 00 00 00  secretdata......
  0010  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
  0020  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
  0030  00 00 00 00 00 00 00 00 50 00 00 00 00 00 00 00  ........P.......

### exploitation: The attack

Now that we have the data that *H* hashes, let's look at how to perform the actual attack. First, let's just append *append* to the string. Easy enough! Here's what it looks like: The hash of that block is what we ultimately want to a) calculate, and b) get the server to calculate. The value of that block of data can be calculated in two ways: By sticking it in a buffer and performing *H(buffer)* By starting at the end of the first block, using the state we already know from *signature*, and has

**Expected:** 0000  73 65 63 72 65 74 64 61 74 61 80 00 00 00 00 00  secretdata......
  0010  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
  0020  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
  0030  00 00 00 00 00 00 00 00 50 00 00 00 00 00 00 00  ........P.......
  0040  61 70 70 65 6e 64                                append

### analysis: Server's calculation

We know the server will prepend *secret* to the string, so we send it the string minus the *secret* value: Don't be fooled by this being exactly 64 bytes (the blocksize) — that's only happening because *secret* and *append* are the same length. Perhaps I shouldn't have chosen that as an example, but I'm not gonna start over! The server will prepend *secret* to that string, creating: And hashes it to the following value: For those of you playing along at home, you can prove this works by copying

```c
echo '
  #include 
  #include 

  int main(int argc, const char *argv[])
  {
    MD5_CTX c;
    unsigned char buffer[MD5_DIGEST_LENGTH];
    int i;

    MD5_Init(&c);
    MD5_Update(&c, "secret", 6);
    MD5_Update(&c, "data"
                   "\x80\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
                   "\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
                   "\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
                   "\x00\x00\x00\x00"
                   "\x50\x00\x00\x00\x00\x00\x00\x00"
                   "append", 64);
    MD5_Final(buffer, &c);

    for (i = 0; i  hash_extension_1.c

  gcc -o hash_extension_1 hash_extension_1.c -lssl -lcrypto

  ./hash_extension_1
```

**Expected:** 0000  64 61 74 61 80 00 00 00 00 00 00 00 00 00 00 00  data............
  0010  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
  0020  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
  0030  00 00 50 00 00 00 00 00 00 00 61 70 70 65 6e 64  ..P.......append
...
0000  73 65 63 72 65 74 64 61 74 61 80 00 00 00 00 00  secretdata......
  0010  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
  0020  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
  0030  00 00 00 00 00 00 00 00 50 00 00 00 00 00 00 00  ........P.......
  0040  61 70 70 65 6e 64                                append
...
6ee582a1669ce442f3719c47430dadee

### analysis: Client's calculation

So, how do we calculate the hash of the data shown above without actually having access to *secret*? Well, first, we need to look at what we have to work with: *data*, *append*, *H*, and *H(secret || data)*. We need to define a new function, *H′*, which uses the same hashing algorithm as *H*, but whose starting state is the final state of *H(secret || data)*, i.e., *signature*. Once we have that, we simply calculate *H′(append)* and the output of that function is our hash. It sounds easy (and is

```c
echo '
  #include 
  #include 

  int main(int argc, const char *argv[])
  {
    int i;
    unsigned char buffer[MD5_DIGEST_LENGTH];
    MD5_CTX c;

    MD5_Init(&c);
    MD5_Update(&c, "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA", 64);

    c.A = htonl(0x6036708e); /*  hash_extension_2.c

  gcc -o hash_extension_2 hash_extension_2.c -lssl -lcrypto

  ./hash_extension_2
```

**Expected:** 6ee582a1669ce442f3719c47430dadee

### analysis: Result

So, now we have this string: And this signature for *H(secret || data || append)*: And we can generate the signature without ever knowing what the secret was! So, we send the string to the server along with our new signature. The server will prepend the signature, hash it, and come up with the exact same hash we did (victory!).

**Expected:** 0000  64 61 74 61 80 00 00 00 00 00 00 00 00 00 00 00  data............
  0010  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
  0020  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
  0030  00 00 50 00 00 00 00 00 00 00 61 70 70 65 6e 64  ..P.......append
...
6ee582a1669ce442f3719c47430dadee

### analysis: The tool

You can grab the hash_extender tool on Github! This example took me hours to write. Why? Because I made about a thousand mistakes writing the code. Too many NUL bytes, not enough NUL bytes, wrong endianness, wrong algorithm, used bytes instead of bits for the length, and all sorts of other stupid problems. The first time I worked on this type of attack, I spent from 2300h till 0700h trying to get it working, and didn't figure it out till after sleeping (and with Mak's help). And don't even get m

**Expected:** $ ./hash_extender --data data --secret 6 --append append --signature 6036708eba0d11f6ef52ad44e8b74d5b --format md5
  Type: md5
  Secret length: 6
  New signature: 6ee582a1669ce442f3719c47430dadee
  New string: 64617461800000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005000000000000000617070656e64
...
$ ./hash_extender --data data --secret 6 --append append --signature 6036708eba0d11f6ef52ad44e8b74d5b --out-data-format html --table
  md4       89df68618821cd4c50dfccd57c79815b data80000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000P00000000000000append
  md5       6ee582a1669ce442f3719c47430dadee data80000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000P00000000000000append
...
--------------------------------------------------------------------------------
HASH EXTENDER
--------------------------------------------------------------------------------

By Ron Bowes 

See LICENSE.txt for license information.

Usage: ./hash_extender  --signature=
 --format=
 [options]

INPUT OPTIONS
-d --data=

      The original string that we're going to extend.
-

## Source

- Repository: `pwning/plaidctf2014`
- Path: `crypto/parlor/hash_extender/README.html`
- Commit: `1bf225f52a6501dac74044b176df39538de34c43`
- URL: https://github.com/pwning/plaidctf2014/blob/1bf225f52a6501dac74044b176df39538de34c43/crypto/parlor/hash_extender/README.html

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
