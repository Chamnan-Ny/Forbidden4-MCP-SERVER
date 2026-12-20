# Madness

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-904CA65CB2447AD2`
> Repository: Aymwvn/CTF-Writeups
> Original path: steganography/thm_madness/README.md
> Source: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/steganography/thm_madness/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `image_steganography`
**Platform:** TryHackMe
**Difficulty:** medium

## Description

A single image file on a web server is the entry point. The room explicitly states brute forcing isn't required for initial access — but a numeric guessing puzzle (0–99) on a hidden web page is fair game to automate. From there it's a full chain: file-type spoofing → hidden directory discovery → steganography extraction → cipher decoding → SSH login → SUID binary enumeration → a public local privilege escalation exploit for root.

## Concept

A single image file on a web server is the entry point. The room explicitly states brute forcing isn't required for initial access — but a numeric guessing puzzle (0–99) on a hidden web page is fair game to automate. From there it's a full chain: file-type spoofing → hidden directory discovery → steganography extraction → cipher decoding → SSH login → SUID binary enumeration → a public local privilege escalation exploit for root.

## Objective

A single image file on a web server is the entry point. The room explicitly states brute forcing isn't required for initial access — but a numeric guessing puzzle (0–99) on a hidden web page is fair game to automate. From there it's a full chain: file-type spoofing → hidden directory discovery → steganography extraction → cipher decoding → SSH login → SUID binary enumeration → a public local privilege escalation exploit for root.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 5/6 snippets parsed; none executed.

## Indicators

- File Signature / Magic Byte Analysis Steganography (steghide) Python Scripting & HTTP Automation ROT13 / Cipher Decoding SSH Access SUID Binary Enumeration Public Exploit Research

## Tools

wget, python, strings, file, steghide, cyberchef

## Phases

### analysis: 1. Fetching the Starting File

The room points to a single file hosted on the target's web server.

```bash
wget http://{target_ip}/thm.jpg
```

### analysis: 2. File-Type Mismatch — It's Not Actually a JPEG

Before trying to open it, a quick head on the raw bytes shows something off immediately: The file starts with PNG in plaintext — not a valid JPEG header at all. Confirming with a proper hex view: Why this works: head/hex-editing is a two-second sanity check that should happen before any deeper analysis on a suspicious image file. Trusting the extension alone would've wasted time trying steghide against a format it can't parse correctly (mid-JPEG structures), or missed the visible hint entirely.

**Expected:** 00000000  89 50 4E 47  0D 0A 1A 0A  00 00 00 01 ...
...
00000000  FF D8 FF E0  00 10 4A 46  49 46 00 01 ...

### analysis: 4. Finding a Guessing Game on the Hidden Directory

Browsing to that path on the web server (and checking view-source first) shows a small challenge page: A hidden HTML comment gives away the range: the "secret" is a number 0–99, passed as a GET parameter. Testing manually first confirms the mechanism:

Documented artifact:
To obtain my identity you need to guess my secret!

**Expected:** shows a small challenge page: A hidden HTML comment gives away the range: the "secret" is a number 0–99, passed as a GET parameter.

### analysis: 4. Finding a Guessing Game on the Hidden Directory (command 2)

Browsing to that path on the web server (and checking view-source first) shows a small challenge page: A hidden HTML comment gives away the range: the "secret" is a number 0–99, passed as a GET parameter. Testing manually first confirms the mechanism:

Documented artifact:
http://{target_ip}/th1s_1s_h1dd3n/?secret=0
→ "That is wrong! Get outta here!"

**Expected:** shows a small challenge page: A hidden HTML comment gives away the range: the "secret" is a number 0–99, passed as a GET parameter.

### analysis: 5. Scripting the Guess (100 Values, Not "Brute Forcing" the Box)

With only 100 possible values and a clear range given by the page itself, this is a small scripted loop rather than a credential/service brute force — the room's "no brute forcing required" note refers to things like SSH login, not this deliberately-provided guessing game. Running it finds the correct value and reveals a passphrase in the page response: That trailing string (y2RPJ4QaPF!B) reads like a steganography passphrase — which is exactly what it turns out to be.

```python
import requests

base = "http://{target_ip}/th1s_1s_h1dd3n/?secret="

for i in range(100):
    url = base + str(i)
    try:
        response = requests.get(url, timeout=5)
        if "That is wrong!" not in response.text:
            print(f"[+] Possible secret: {i}")
            print(response.text)
    except requests.RequestException as e:
        print(f"[-] Request failed: {e}")
```

**Expected:** [+] Possible secret: 73
...
Secret Entered: 73
Urgh, you got it right! But I won't tell you who I am! y2RPJ4QaPF!B

### exfiltration: 6. Extracting the Hidden Data with `steghide`

Feeding that passphrase into steghide against the original image (once correctly identified as a PNG earlier, worth noting steghide here still targeted the original thm.jpg file content) pulls out an embedded file:

```bash
steghide extract -sf thm.jpg
Enter passphrase: y2RPJ4QaPF!B
wrote extracted data to "hidden.txt".
```

### exfiltration: 7. Reading the Extracted Data — A ROT13'd Username

wbxre doesn't look like a real username — a quick eyeball test (or just trying ROT13, the classic CTF default) confirms it's ciphered.

```bash
cat hidden.txt
```

### exfiltration: 7. Reading the Extracted Data — A ROT13'd Username (command 2)

wbxre doesn't look like a real username — a quick eyeball test (or just trying ROT13, the classic CTF default) confirms it's ciphered.

Documented artifact:
Fine you found the password!

Here's a username

wbxre

I didn't say I would make it easy for you!

### exploitation: 8. Decoding the Username with ROT13 (CyberChef)

Username confirmed: joker

**Expected:** Input:  wbxre
ROT13 → joker

### exfiltration: 9. A Second Hidden Image — Extracting the Password with `steghide`

The room references a second image asset (5iW7kC8.jpg, the "We're all mad here" Cheshire-cat artwork hosted on TryHackMe's asset CDN): With that image downloaded locally, running steghide against it — using the same passphrase recovered earlier (y2RPJ4QaPF!B) — extracts a second hidden file: Why this works: the same passphrase that unlocked thm.jpg earlier was reused across a second stego'd image — a reminder that once you've cracked a passphrase in a chain like this, it's worth trying it again

```bash
steghide extract -sf 5iW7kC8.jpg
Enter passphrase: y2RPJ4QaPF!B
the file "password.txt" does already exist. overwrite ? (y/n) y
wrote extracted data to "password.txt".
```

### analysis: 10. Reading the Password and Logging In via SSH

Login succeeds — shell access as joker on Ubuntu 16.04.6 LTS.

```bash
cat password.txt
```

### analysis: 10. Reading the Password and Logging In via SSH (command 2)

Login succeeds — shell access as joker on Ubuntu 16.04.6 LTS.

Documented artifact:
I didn't think you'd find me! Congratulations!

Here take my password

*axA&GF8dP

## Lessons Learned

- This room chains four genuinely distinct skill areas, and each one gated the next — skipping any step meant the rest of the chain was unreachable: 1.
- The very first move on any suspicious file should be checking its actual magic bytes.
- A renamed PNG masquerading as a .jpg would have silently broken steghide (which expects real JPEG/BMP structure) if the mismatch hadn't been caught and corrected first.
- The hidden-directory hint for the secret guessing game () was sitting in plain HTML source, visible to anyone who checked view-source instead of just eyeballing the rendered page.
- Steganography passphrases can hide in plain UI text.
- The y2RPJ4QaPF!B passphrase wasn't disguised at all once you got the right secret value — it just required the earlier steps to be completed correctly to even see it.

## Source

- Repository: `Aymwvn/CTF-Writeups`
- Path: `steganography/thm_madness/README.md`
- Commit: `ab5c7caad986ebdfcc99c1677aea89f82f12d053`
- URL: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/steganography/thm_madness/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
