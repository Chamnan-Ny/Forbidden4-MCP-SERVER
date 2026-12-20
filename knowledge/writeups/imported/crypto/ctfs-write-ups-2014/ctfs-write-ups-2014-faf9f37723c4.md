# 31C3 CTF 2014: sso

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-696A640D70058B0A`
> Repository: ctfs/write-ups-2014
> Original path: 31c3-ctf-2014/crypto/sso/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/31c3-ctf-2014/crypto/sso/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 31 C 3 CTF 2014
**Difficulty:** 

## Description

_By HoLyVieR_ The encryption used was done character by character, and we could decrypt any token of our choice with the info.php page. With this in mind, we could bruteforce each character individually until we get the character of our choice once decrypted. This would then let us craft a token with the value of our choice. Here’s an example of a decrypted token that worked: Code: Then we had to visit http://{target_ip}:5144/admin.php?token=<REDACTED_SECRET>

## Concept

_By HoLyVieR_ The encryption used was done character by character, and we could decrypt any token of our choice with the info.php page. With this in mind, we could bruteforce each character individually until we get the character of our choice once decrypted. This would then let us craft a token with the value of our choice. Here’s an example of a decrypted token that worked: Code: Then we had to visit http://{target_ip}:5144/admin.php?token=<REDACTED_SECRET>

## Objective

Reproduce the documented solution for 31C3 CTF 2014: sso and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python

## Phases

### analysis: Write-up

_By HoLyVieR_ The encryption used was done character by character, and we could decrypt any token of our choice with the info.php page. With this in mind, we could bruteforce each character individually until we get the character of our choice once decrypted. This would then let us craft a token with the value of our choice. Here’s an example of a decrypted token that worked: Code: Then we had to visit http://{target_ip}:5144/admin.php?token=<REDACTED_SECRET>

```python
import httplib

target = '{"User":"admin","Admin":1}'
conn = httplib.HTTPConnection('{target_ip}:5144')

def getvalue(token):
	conn.request('GET', 'http://{target_ip}:5144/info.php?token=%s' % (token), '')
	return conn.getresponse().read()

# We get this part of the token by simply using a token generated for any user
token = <REDACTED_SECRET>'

for j in range(len(token) / 2, len(target)):
	for i in range(256):
		h = hex(i)[2:]
		if len(h) == 1:
			h = '0' + h

		r = getvalue(token + h)

		if r == target[:len(r)]:
			token += h
			break

	print(token)
```

**Expected:** {"User":"admin","Admin":1}

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `31c3-ctf-2014/crypto/sso/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/31c3-ctf-2014/crypto/sso/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
