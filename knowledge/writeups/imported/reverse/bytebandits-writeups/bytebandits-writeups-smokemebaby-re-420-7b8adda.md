# smokemebaby (re-420)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1542BF66E4CB6348`
> Repository: ByteBandits/writeups
> Original path: blaze-ctf-2018/re/smokemebaby/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/blaze-ctf-2018/re/smokemebaby/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Blaze CTF 2018
**Difficulty:** 

## Description

Public blaze ctf 2018 write-up for smokemebaby (re-420).

## Concept

Reproduce the documented solution for smokemebaby (re-420) and recover the flag.

## Objective

Reproduce the documented solution for smokemebaby (re-420) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

netcat, python, gdb, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
get this files

solve at: smokeme.420blaze.in tcp 12345

author: vito

solves: ~30

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import subprocess
import string

prev = ["A" for i in xrange(42)]

#flag = "on anntada ona? Somebnefbbeafd roia me a"
flag = ""
for i, j in enumerate(flag):
    prev[i] = j

for i in xrange(len(flag),42):
    cnt = []
    for j in string.lowercase+string.digits+string.uppercase+" <>,.?/\"\':;{}[]\\~`!@#$%^&*()_+=-":
        prev[i] = j 
        open("input", "w+").write("".join(prev)) 
        d = subprocess.Popen("gdb -q -x ./plz.py ", shell=True, stdout=subprocess.PIPE).stdout.read().strip()
        try:
            c = int(d.split(":::::")[1])
            # print c,
        except:
            c = -1
        cnt.append((c,j))
    print cnt
    best = sorted(cnt ,key=lambda x: x[0], reverse=True)[0]
    prev[i] = best[1]
    print "".join(prev)

"""
echo -ne "on anntada ona? Somebnefbbeafd roia me a"| base64 |nc smokeme.420blaze.in 12345
send your solution as base64, followed by a newline
96667aaad70646abc06a8b44b1016e94e3897dd5a95dff21b6e7a9628a823d06
The flag is: 
"""
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
import gdb

gdb.execute('file ../96667aaad70646abc06a8b44b1016e94e3897dd5a95dff21b6e7a9628a823d06')
gdb.execute("set verbose off")
gdb.execute("run  output")
gdb.execute("set confirm off")
exit = int(gdb.parse_and_eval("$_exitcode").cast(gdb.lookup_type('uint32_t')))
print(":::::%d:::::" % exit)
gdb.execute('quit')
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `blaze-ctf-2018/re/smokemebaby/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/blaze-ctf-2018/re/smokemebaby/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
