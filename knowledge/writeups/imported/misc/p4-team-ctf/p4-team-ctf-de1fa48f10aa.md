# ppc 80

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD1E8F879A26F705`
> Repository: p4-team/ctf
> Original path: 2016-02-20-internetwache/ppc_80/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/ppc_80/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2016 02 20 Internetwache
**Difficulty:** 

## Description

Description: People say, you're good at brute forcing... Have fun! Hint: You don't need to crack the 31. character (newline). Try to think of different (common) time representations. Hint2: Time is CET ENG PL Server sends input as: Hint: Format is TIME:CHAR Char 0: Time is 22:02:54, 052th day of 2016 +- 30 seconds and the hash is: ae3c4c0487d14dd3314facdc2d4408a845da947f And our task is to find the right timestamp and the right character which will hash to given value. Each character we find is part of the flag. We had some problems with getting the right epoch value (timezones etc) so we hardcoded the current epoch and were looking from that point. The hash has 160 bits so we assume it's SH

## Concept

Description: People say, you're good at brute forcing... Have fun! Hint: You don't need to crack the 31. character (newline). Try to think of different (common) time representations. Hint2: Time is CET ENG PL Server sends input as: Hint: Format is TIME:CHAR Char 0: Time is 22:02:54, 052th day of 2016 +- 30 seconds and the hash is: ae3c4c0487d14dd3314facdc2d4408a845da947f And our task is to find the right timestamp and the right character which will hash to given value. Each character we find is part of the flag. We had some problems with getting the right epoch value (timezones etc) so we hardcoded the current epoch and were looking from that point. The hash has 160 bits so we assume it's SH

## Objective

Reproduce the documented solution for ppc 80 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Brute with Force (PPC, 80p)
- Brute with Force (PPC, 80p) (command 2)

## Tools

python

## Phases

### exploitation: Brute with Force (PPC, 80p)

Description: People say, you're good at brute forcing... Have fun! Hint: You don't need to crack the 31. character (newline). Try to think of different (common) time representations. Hint2: Time is CET ENG PL Server sends input as: Hint: Format is TIME:CHAR Char 0: Time is 22:02:54, 052th day of 2016 +- 30 seconds and the hash is: ae3c4c0487d14dd3314facdc2d4408a845da947f And our task is to find the right timestamp and the right character which will hash to given value. Each character we find is

```python
import hashlib
import re
import socket
import string

def brute_result(hashval):
    timestamp = 1455987261
    i = 0
    while True:
        for c in string.printable:
            brute = str(timestamp + i) + ":" + c
            h = hashlib.sha1(brute).digest().encode("hex")
            if hashval == h:
                return str(timestamp + i)+":"+c
        i += 1
    print ":("

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("{target_ip}", 11117))
    regex = "Char \d+: Time is (\d+):(\d+):(\d+), .* hash is: (.+)"
    chars = []
    initial_data = str(s.recv(4096))
    print(initial_data)
    try:
        while True:
            task = str(s.recv(4096))
            print(task)
            m = re.match(regex, task)
            hour = m.group(1)
            minute = m.group(2)
            sec = m.group(3)
            hashval = m.group(4)
            print(hour, minute, sec, hashval)
            result = brute_result(hashval)
            print(result)
            s.sendall(result + "\n")
            chars.append(result.split(":")[1])
            s.recv(4096)
    except:
        print "".join(chars)

main()
```

### exploitation: Brute with Force (PPC, 80p) (command 2)

Description: People say, you're good at brute forcing... Have fun! Hint: You don't need to crack the 31. character (newline). Try to think of different (common) time representations. Hint2: Time is CET ENG PL Server sends input as: Hint: Format is TIME:CHAR Char 0: Time is 22:02:54, 052th day of 2016 +- 30 seconds and the hash is: ae3c4c0487d14dd3314facdc2d4408a845da947f And our task is to find the right timestamp and the right character which will hash to given value. Each character we find is

```python
import hashlib
import re
import socket
import string

def brute_result(hashval):
    timestamp = 1455987261
    i = 0
    while True:
        for c in string.printable:
            brute = str(timestamp + i) + ":" + c
            h = hashlib.sha1(brute).digest().encode("hex")
            if hashval == h:
                return str(timestamp + i)+":"+c
        i += 1
    print ":("

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("{target_ip}", 11117))
    regex = "Char \d+: Time is (\d+):(\d+):(\d+), .* hash is: (.+)"
    chars = []
    initial_data = str(s.recv(4096))
    print(initial_data)
    try:
        while True:
            task = str(s.recv(4096))
            print(task)
            m = re.match(regex, task)
            hour = m.group(1)
            minute = m.group(2)
            sec = m.group(3)
            hashval = m.group(4)
            print(hour, minute, sec, hashval)
            result = brute_result(hashval)
            print(result)
            s.sendall(result + "\n")
            chars.append(result.split(":")[1])
            s.recv(4096)
    except:
        print "".join(chars)

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-20-internetwache/ppc_80/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/ppc_80/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
