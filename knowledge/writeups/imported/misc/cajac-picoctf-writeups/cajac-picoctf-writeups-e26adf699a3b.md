# repetitions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F370B7ECF6659BF`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/General_Skills/repetitions.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/General_Skills/repetitions.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/371

## Concept

Challenge link: https://learn.cylabacademy.org/library/371

## Objective

Reproduce the documented solution for repetitions and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- CyberChef Solution
- Python Solution
- Python Solution (command 2)

## Tools

python, file, cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/371

**Expected:** Level: Easy
Points: 100
Tags: picoCTF 2023, General Skills, base64
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: THEONESTE BYAGUTANGAZA

Description:
Can you make sense of this file?

Download the file here.

Hints:
1. Multiple decoding is always good.

### exploitation: CyberChef Solution

One of the tags already gave it away. The contents of the file is base64 encoded data. Otherwise, a good indicator for base64 encoded data is a string ending with one or two equal signs ('=') and that the string contains nothing but letters and numbers (with three exceptions: '+', '/', and '='). The ('=') is padding in base64 encoding. The contents of the file is Both the challenge name and the hint suggests that we need to do a number of decoding levels to get our flag. We can manually apply a

**Expected:** VmpGU1EyRXlUWGxTYmxKVVYwZFNWbGxyV21GV1JteDBUbFpPYWxKdFVsaFpWVlUxWVZaS1ZWWnVh
RmRXZWtab1dWWmtSMk5yTlZWWApiVVpUVm10d1VWZFdVa2RpYlZaWFZtNVdVZ3BpU0VKeldWUkNk
MlZXVlhoWGJYQk9VbFJXU0ZkcVRuTldaM0JZVWpGS2VWWkdaSGRXCk1sWnpWV3hhVm1KRk5XOVVW
VkpEVGxaYVdFMVhSbFZhTTBKUFdXdGtlbVF4V2tkWGJYUllDbUY2UWpSWmEyaFRWakpHZEdWRlZs
aGkKYlRrelZERldUMkpzUWxWTlJYTkxDZz09Cg==

### exploitation: Python Solution

Alternatively, we can write a little Python script called solve.py that automatically finds the flag in any number of base64 layers. Then make the script executable and run it

```python
#!/usr/bin/python

import base64

# Read the encoded flag
with open("enc_flag", 'r') as fh:
    enc_flag = fh.read()

while ('picoCTF' not in enc_flag):
    enc_flag = base64.b64decode(enc_flag).decode('ascii')

print(enc_flag)
```

### exploitation: Python Solution (command 2)

Alternatively, we can write a little Python script called solve.py that automatically finds the flag in any number of base64 layers. Then make the script executable and run it

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/General_Skills/repetitions]
└─$ chmod +x solve.py

┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/General_Skills/repetitions]
└─$ ./solve.py
<REDACTED_FLAG>
```

### exploitation: Bash Solution

Finally, we can manually add base64 -d in Bash until we get the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2023/General_Skills/repetitions]
└─$ cat enc_flag | base64 -d
VjFSQ2EyTXlSblJUV0dSVllrWmFWRmx0TlZOalJtUlhZVVU1YVZKVVZuaFdWekZoWVZkR2NrNVVX
bUZTVmtwUVdWUkdibVZXVm5WUgpiSEJzWVRCd2VWVXhXbXBOUlRWSFdqTnNWZ3BYUjFKeVZGZHdW
MlZzVWxaVmJFNW9UVVJDTlZaWE1XRlVaM0JPWWtkemQxWkdXbXRYCmF6QjRZa2hTVjJGdGVFVlhi
bTkzVDFWT2JsQlVNRXNLCg==

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2023/General_Skills/repetitions]
└─$ cat enc_flag | base64 -d | base64 -d
V1RCa2MyRnRTWGRVYkZaVFltNVNjRmRXYUU5aVJUVnhWVzFhYVdGck5UWmFSVkpQWVRGbmVWVnVR
bHBsYTBweVUxWmpNRTVHWjNsVgpXR1JyVFdwV2VsUlZVbE5oTURCNVZXMWFUZ3BOYkdzd1ZGWmtX
azB4YkhSV2FteEVXbm93T1VOblBUMEsK

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2023/General_Skills/repetitions]
└─$ cat enc_flag | base64 -d | base64 -d | base64 -d
WTBkc2FtSXdUbFZTYm5ScFdWaE9iRTVxVW1aaWFrNTZaRVJPYTFneVVuQlpla0pyU1ZjME5GZ3lV
WGRrTWpWelRVUlNhMDB5VW1aTgpNbGswVFZkWk0xbHRWamxEWnowOUNnPT0K

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2023/General_Skills/repetitions]
└─$ cat enc_flag | base64 -d | base64 -d | base64 -d | base64 -d
Y0dsamIwTlVSbnRpWVhObE5qUmZiak56ZEROa1gyUnBZekJrSVc0NFgyUXdkMjVzTURSa00yUmZN
Mlk0TVdZM1ltVjlDZz09Cg==

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2023/General_Skills/repetitions]
└─$ cat enc_flag | base64 -d | base64 -d | base64 -d | base64 -d | base64 -d
cGljb0NURntiYXNlNjRfbjNzdDNkX2RpYzBkIW44X2Qwd25sMDRkM2RfM2Y4MWY3YmV9Cg==

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2023/General_Skills/repetitions]
└─$ cat enc_flag | base64 -d | base64 -d | base64 -d | base64 -d | base64 -d | base64 -d
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/General_Skills/repetitions.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/General_Skills/repetitions.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
