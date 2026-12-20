# Fiftiweb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-53A23C4F3A4D2E9C`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/pwn/Fiftiweb/ekho/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/pwn/Fiftiweb/ekho/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

Author: nordbo* Points: 996* Solves: 5* Try our new enterprise grade cookie authentication!

## Concept

Looking through the library in ghidra we can see several functions which look important. The ones that stood out to me the most were cookieval_unwrap and cu_protected_handler. I also briefly looked at the remaining files in the handout, which revealed the existence of the endpoints /login and /protected, as well as the users 'user' and 'admin'. From here i wanted to dive deeper into the authentication and authorization processes for the /protected endpoint.

## Objective

Reproduce the documented solution for Fiftiweb and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Grave mistakes

## Tools

python, ghidra

## Phases

### analysis: Grave mistakes

Revisiting the challenge a few days later with a clear head, I once again attempted to implement a padding oracle attack as this seemed to be the most likely solution. This is when i noticed the silly mistakes i had made during the ctf. Take a look at the following oracle function, which I passed to the padding oracle module: Apart from this, I also had to run the script from the EPTbox instead of own machine to prevent what i believe was rate-limiting. Running the updated script on the EPTbox a

```py
def attempt(payload):
        cookie = f"Era=0&Payload={base64.b64encode(payload)}&AuthHash=%0A"
        res = requests.get(endpoint, cookies={"enterprise_grade_cookie":cookie})
        return "no valid session" not in res.text
```

**Expected:** ┌──(kali㉿kali)-[~/kriz]
└─$ python solve.py
[progress] block 1/2 encrypted 1/8 bytes
[progress] block 1/2 encrypted 2/8 bytes
[progress] block 1/2 encrypted 3/8 bytes
[progress] block 1/2 encrypted 4/8 bytes
[progress] block 1/2 encrypted 5/8 bytes
[progress] block 1/2 encrypted 6/8 bytes
[progress] block 1/2 encrypted 7/8 bytes
[progress] block 1/2 encrypted 8/8 bytes
[progress] block 2/2 encrypted 1/8 bytes
[progress] block 2/2 encrypted 2/8 bytes
[progress] block 2/2 encrypted 3/8 bytes
[progress] block 2/2 encrypted 4/8 bytes
[progress] block 2/2 encrypted 5/8 bytes
[progress] block 2/2 encrypted 6/8 bytes
[progress] block 2/2 encrypted 7/8 bytes
[progress] block 2/2 encrypted 8/8 bytes
b'83ZVeiuTfzFkc2HoN+BISWuBYKYoomY1'
b'\xf3vUz+\x93\x7f1dsa\xe87\xe0HIk\x81`\xa6(\xa2f5'
Era=0&Payload=83ZVeiuTfzFkc2HoN+BISWuBYKYoomY1&AuthHash=%0A
{"success": true, "data": "<REDACTED_FLAG>"}

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/pwn/Fiftiweb/ekho/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/pwn/Fiftiweb/ekho/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
