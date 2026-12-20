# Part 1: Obtaining Jessica's password hash

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7B12DE5C87954EAA`
> Repository: WolvSec/WolvCTF-2025-Challenges-Public
> Original path: forens/Active 3/Solve/Solve.md
> Source: https://github.com/WolvSec/WolvCTF-2025-Challenges-Public/blob/3dcf56bfae15d1f8abc73174dbcade8e4ad0361b/forens/Active%203/Solve/Solve.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** WolvCTF 2025 Challenges Public
**Difficulty:** 

## Description

If you want to view the raw bloodhound data, it will show the description for the Domain Admins Group that Jessica is a part of Take a word list that has a lot of cities, as such: https://github.com/kkrypt0nn/wordlists/blob/main/wordlists/security_question_answers/cities.txt Lets modify the wordlist And crack using a hashcat masking rule to append 3 digits to the end of it Flag:

## Concept

If you want to view the raw bloodhound data, it will show the description for the Domain Admins Group that Jessica is a part of Take a word list that has a lot of cities, as such: https://github.com/kkrypt0nn/wordlists/blob/main/wordlists/security_question_answers/cities.txt Lets modify the wordlist And crack using a hashcat masking rule to append 3 digits to the end of it Flag:

## Objective

Reproduce the documented solution for Part 1: Obtaining Jessica's password hash and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Cracking Jessica's password hash
- Cracking Jessica's password hash (command 2)
- Cracking Jessica's password hash (command 3)

## Tools

python, file, hashcat, john, impacket, bloodhound

## Phases

### analysis: Cracking Jessica's password hash

If you want to view the raw bloodhound data, it will show the description for the Domain Admins Group that Jessica is a part of Take a word list that has a lot of cities, as such: https://github.com/kkrypt0nn/wordlists/blob/main/wordlists/security_question_answers/cities.txt Lets modify the wordlist And crack using a hashcat masking rule to append 3 digits to the end of it Flag:

```python
with open("cities.txt", "r") as file:
    cities = file.readlines()

formatted_cities = []
for city in cities:
    city = "<REDACTED_FLAG>" + city.strip().lower()
    formatted_cities.append(city)

with open("cities_wordlist.txt", "w") as file:
    for formatted_city in formatted_cities:
        file.write(formatted_city + "\n")

print("Formatted cities have been written to cities_wordlist.txt")
```

**Expected:** Members who are part of this group have passwords w then a c then a t and an f, curly bracket left, 'bloodhound_is_cool_' (but all the 'o's are '0's), then a city in all lowercase appended by 3 numbers (secret only you know),  right curly bracket

### analysis: Cracking Jessica's password hash (command 2)

If you want to view the raw bloodhound data, it will show the description for the Domain Admins Group that Jessica is a part of Take a word list that has a lot of cities, as such: https://github.com/kkrypt0nn/wordlists/blob/main/wordlists/security_question_answers/cities.txt Lets modify the wordlist And crack using a hashcat masking rule to append 3 digits to the end of it Flag:

```bash
hashcat -a 6 -m 1000 jessica.hash cities_wordlist.txt "?d?d?d}"
```

**Expected:** Members who are part of this group have passwords w then a c then a t and an f, curly bracket left, 'bloodhound_is_cool_' (but all the 'o's are '0's), then a city in all lowercase appended by 3 numbers (secret only you know),  right curly bracket

### analysis: Cracking Jessica's password hash (command 3)

If you want to view the raw bloodhound data, it will show the description for the Domain Admins Group that Jessica is a part of Take a word list that has a lot of cities, as such: https://github.com/kkrypt0nn/wordlists/blob/main/wordlists/security_question_answers/cities.txt Lets modify the wordlist And crack using a hashcat masking rule to append 3 digits to the end of it Flag:

Documented artifact:
┌──(kali㉿kali)-[~/ctf/Active]
└─$ hashcat -a 6 -m 1000 jessica.hash cities_wordlist.txt "?d?d?d}" 
hashcat (v6.2.6) starting

OpenCL API (OpenCL 3.0 PoCL 6.0+debian  Linux, None+Asserts, RELOC, LLVM 17.0.6, SLEEF, DISTRO, POCL_DEBUG) - Platform #1 [The pocl project]
============================================================================================================================================
* Device #1: cpu-haswell-12th Gen Intel(R) Core(TM) i7-1280P, 1424/2913 MB (512 MB allocatable), 4MCU

Minimum password length supported by kernel: 0
Maximum password length supported by kernel: 256

INFO: All hashes found as potfile and/or empty entries! Use --show to display them.

Started: Wed Mar 19 01:41:52 2025
Stopped: Wed Mar 19 01:41:53 2025
                                                                                                                                                                                             
┌──(kali㉿kali)-[~/ctf/Active]
└─$ hashcat -a 6 -m 1000 jessica.hash cities_wordlist.txt "?d?d?d}" --show
8fcdcffba18f392df7aa291527290aff:<REDACT

**Expected:** Members who are part of this group have passwords w then a c then a t and an f, curly bracket left, 'bloodhound_is_cool_' (but all the 'o's are '0's), then a city in all lowercase appended by 3 numbers (secret only you know),  right curly bracket

## Source

- Repository: `WolvSec/WolvCTF-2025-Challenges-Public`
- Path: `forens/Active 3/Solve/Solve.md`
- Commit: `3dcf56bfae15d1f8abc73174dbcade8e4ad0361b`
- URL: https://github.com/WolvSec/WolvCTF-2025-Challenges-Public/blob/3dcf56bfae15d1f8abc73174dbcade8e4ad0361b/forens/Active%203/Solve/Solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
