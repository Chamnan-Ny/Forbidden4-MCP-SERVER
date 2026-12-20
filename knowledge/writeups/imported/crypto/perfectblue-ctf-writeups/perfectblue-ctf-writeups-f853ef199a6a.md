# Gocrygo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6820DC25A9968F9A`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/hitcon-2022/gocrygo/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/hitcon-2022/gocrygo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2022
**Difficulty:** 

## Description

Public 2022 write-up for Gocrygo.

## Concept

Reproduce the documented solution for Gocrygo and recover the flag.

## Objective

Reproduce the documented solution for Gocrygo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file, cyberchef, strace, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
read(4, "y\275\375\211\373'i\227\254\23\324\335\374]\20\37\364\255,\344\226\362\374U", 24) = 24
openat(AT_FDCWD, "/ctf/work/gocrygo_victim_directory/test.txt", O_RDONLY) = 5
fstat(5, {st_mode=S_IFREG|0777, st_size=16, ...}) = 0
read(5, "AAAAAAAAAAAAAAAA", 512)        = 16
read(5, "", 496)                        = 0
close(5)                                = 0
unlinkat(AT_FDCWD, "/ctf/work/gocrygo_victim_directory/test.txt", 0) = 0
read(4, "b\213\220.\200H\271\322", 8)   = 8
openat(AT_FDCWD, "/ctf/work/gocrygo_victim_directory/test.txt.qq", O_WRONLY|O_CREAT|O_TRUNC, 0644) = 5
write(5, "b\213\220.\200H\271\322=\337\353\312W\241\222\t\203\300.\232\263\f\320\250", 24) = 24
close(5)                                = 0

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
from Crypto.Cipher import DES3
from tqdm import tqdm
import pickle

core = open("core","rb").read()
chunks24 = set(core[i:i+24] for i in range(len(core)-24))

data = open("cute_kitten.mkv.qq","rb").read()
iv = data[:8]
enc = data[8:50]

lookfor = bytes.fromhex("1A 45 DF A3")

for chunk in tqdm(chunks24):
    try:
        dec = DES3.new(chunk, DES3.MODE_CFB, iv=iv).decrypt(enc)
        if lookfor in dec:
            print(1,chunk.hex())
    except ValueError:
        pass
...
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Cyrillic letters are fun right?
First part: `<REDACTED_FLAG>
Hint: The second part is at `Pictures/rickroll.jpg`
 _    _.--.____.--._
( )=.-":;:;:;;':;:;:;"-._
 \\\:;:;:;:;:;;:;::;:;:;:\
  \\\:;:;:;:;:;;:;:;:;:;:;\
   \\\:;::;:;:;:;:;::;:;:;:\
    \\\:;:;:;:;:;;:;::;:;:;:\
     \\\:;::;:;:;:;:;::;:;:;:\
      \\\;;:;:_:--:_:_:--:_;:;\
       \\\_.-"             "-._\
        \\
         \\
          \\
           \\
            \\
             \\

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/hitcon-2022/gocrygo/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/hitcon-2022/gocrygo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
