# Internetwache CTF 2016 : Brute with Force

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AC278801CB2DD158`
> Repository: ctfs/write-ups-2016
> Original path: internetwache-ctf-2016/code/brute-with-force-80/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/internetwache-ctf-2016/code/brute-with-force-80/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Internetwache CTF 2016
**Difficulty:** 

## Description

by LosFuzzys After telnet'ing to the given host, we received the following challenge from the server: It was rather obvious that our task was to find a character (CHAR) and the time of hashing (TIME), such that the SHA1 digest of both (TIME:CHAR) was equal to the one given. The annoying part were the format of the TIME and the timezone (the second hint was only added after we solved the challenge). Usualy such challenges consist of multiple levels, so we again automated the solving using the beloved pwntools/binjitsu. Except for the guessing of format (Unix-Timestamp), timezone (CET) and some parsing, the main bruteforcing looked like this: After 31 rounds, we owned the flag: The whole pytho

## Concept

by LosFuzzys After telnet'ing to the given host, we received the following challenge from the server: It was rather obvious that our task was to find a character (CHAR) and the time of hashing (TIME), such that the SHA1 digest of both (TIME:CHAR) was equal to the one given. The annoying part were the format of the TIME and the timezone (the second hint was only added after we solved the challenge). Usualy such challenges consist of multiple levels, so we again automated the solving using the beloved pwntools/binjitsu. Except for the guessing of format (Unix-Timestamp), timezone (CET) and some parsing, the main bruteforcing looked like this: After 31 rounds, we owned the flag: The whole pytho

## Objective

Reproduce the documented solution for Internetwache CTF 2016 : Brute with Force and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, pwntools

## Phases

### analysis: Write-up

by LosFuzzys After telnet'ing to the given host, we received the following challenge from the server: It was rather obvious that our task was to find a character (CHAR) and the time of hashing (TIME), such that the SHA1 digest of both (TIME:CHAR) was equal to the one given. The annoying part were the format of the TIME and the timezone (the second hint was only added after we solved the challenge). Usualy such challenges consist of multiple levels, so we again automated the solving using the bel

Documented artifact:
Trying {target_ip}...
Connected to {target_ip}.
Escape character is '^]'.
People say, you're good at brute forcing...
Hint: Format is TIME:CHAR
Char 0: Time is 19:53:40, 052th day of 2016 +- 30 seconds and the hash is: f7417f29f9760d97724c6f5c575a26b3dcaf39ef
1264373473:I
Nope, that's not the right solution. Try again later!
Connection closed by foreign host.

### analysis: Write-up (command 2)

by LosFuzzys After telnet'ing to the given host, we received the following challenge from the server: It was rather obvious that our task was to find a character (CHAR) and the time of hashing (TIME), such that the SHA1 digest of both (TIME:CHAR) was equal to the one given. The annoying part were the format of the TIME and the timezone (the second hint was only added after we solved the challenge). Usualy such challenges consist of multiple levels, so we again automated the solving using the bel

```python
for offset in range(0, 62):
            for CHAR in string.printable:
                TIME = str(timestamp + offset)
                text = TIME + ':' + CHAR
                if digest == get_SHA(text):
                    log.info('Solution: ' + text)
                    r.sendline(text)
                    flag += CHAR
```

### analysis: Write-up (command 3)

by LosFuzzys After telnet'ing to the given host, we received the following challenge from the server: It was rather obvious that our task was to find a character (CHAR) and the time of hashing (TIME), such that the SHA1 digest of both (TIME:CHAR) was equal to the one given. The annoying part were the format of the TIME and the timezone (the second hint was only added after we solved the challenge). Usualy such challenges consist of multiple levels, so we again automated the solving using the bel

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `internetwache-ctf-2016/code/brute-with-force-80/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/internetwache-ctf-2016/code/brute-with-force-80/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
