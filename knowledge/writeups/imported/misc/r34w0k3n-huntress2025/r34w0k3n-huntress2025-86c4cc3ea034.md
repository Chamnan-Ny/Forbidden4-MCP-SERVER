# 01 Angler

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4F0570B758B3C7C9`
> Repository: r34w0k3n/huntress2025
> Original path: Challenges/Day 12/01 - Angler.md
> Source: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2012/01%20-%20Angler.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Huntress 2025
**Difficulty:** 

## Description

Category: Miscellaneous Author: Tim Sword Attached is a file named scribbles.dat. The beginning of this challenge was really annoying. Overall it was decent and I learned things, but the first part was basically, "Just guess, bro!" You see, if you decode the above bytes you'll get the word Blowfish. If you then *simply* guess that this is the key AND the IV for the Blowfish cipher, well then you're a whopping 1/5th of the way there! Now that you've decrypted the data with Blowfish, you'll be left with a bunch of bits in nice, little byte sized groups. Convert them to their decimal values and then to ASCII characters! You now have what looks like hexadecimal, and it is! Except it's not! It's *backwards*! And if you would but simply be intelligent enough to guess that you should reverse it, you would now be able to decode it and receive a base64 string to decode! Anyway, this was the Cyber

## Concept

Category: Miscellaneous Author: Tim Sword Attached is a file named scribbles.dat. The beginning of this challenge was really annoying. Overall it was decent and I learned things, but the first part was basically, "Just guess, bro!" You see, if you decode the above bytes you'll get the word Blowfish. If you then *simply* guess that this is the key AND the IV for the Blowfish cipher, well then you're a whopping 1/5th of the way there! Now that you've decrypted the data with Blowfish, you'll be left with a bunch of bits in nice, little byte sized groups. Convert them to their decimal values and then to ASCII characters! You now have what looks like hexadecimal, and it is! Except it's not! It's *backwards*! And if you would but simply be intelligent enough to guess that you should reverse it, you would now be able to decode it and receive a base64 string to decode! Anyway, this was the Cyber

## Objective

Reproduce the documented solution for 01 Angler and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, cyberchef

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Blowfish_Decrypt({'option':'Hex','string':'42 6c 6f 77 66 69 73 68'},{'option':'Hex','string':'42 6c 6f 77 66 69 73 68'},'CBC','Hex','Raw')
From_Binary('Space',8)
Reverse('Character')
From_Hex('Auto')
From_Base64('A-Za-z0-9+/=',true,false)

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
phisher@4rhdc6.onmicrosoft.com:PhishingAllTheTime19273!!

My sea is made of data, my shore a glowing screen, I cast my line with careful code, in a vast and global scene.
My lure is not a worm or fly, but a name you trust, a prize, My hook is hid within a link, disguised before your eyes.
I do not fish for flesh or fin, but for a private key, reeling in the secrets you mistakenly give to me.
Send to that which is found within the above, to the destination you have yet to reveal, and the secret you seek will reveal.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
PS D:\> Install-Module EntraExporter
PS D:\> Connect-MgGraph -nowelcome -Scopes 'Directory.Read.All' , 'User.Read.All'
PS D:\> Export-Entra -Path '.' -All
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
find . -name *.json -type f | xargs iconv -f UTF-16 -t UTF-8 $1 | grep '<REDACTED_FLAG>'
    "displayName":  "<REDACTED_FLAG>",
    "usernameHintText":  "<REDACTED_FLAG>",
    "notes":  "<REDACTED_FLAG>",
    "notes":  "<REDACTED_FLAG>",
    "companyName":  "<REDACTED_FLAG>",
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** What is the FINAL flag? This flag is unlike the others and ends with a `?` character.

## Source

- Repository: `r34w0k3n/huntress2025`
- Path: `Challenges/Day 12/01 - Angler.md`
- Commit: `e8395f3ac8eff608ab82671ec61d68ab1e0e9867`
- URL: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2012/01%20-%20Angler.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
