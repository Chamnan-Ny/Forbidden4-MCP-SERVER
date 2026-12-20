# scan surprise

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-79BC86EC8A89603F`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Forensics/scan_surprise.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/scan_surprise.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF 2024
**Difficulty:** 

## Description

Challenge Name: Scan Surprise Category: Forensics Difficulty: Easy Platform: picoCTF 2024 Author: JEFFERY JOHN Date: 25-02-26

## Concept

Reproduce the documented solution for scan surprise and recover the flag.

## Objective

Reproduce the documented solution for scan surprise and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- 3.1 Download the Challenge Files (Optional)
- 3.2 SSH Into the Instance
- 3.3 List Available Files
- 3.4 Decode the QR Code with zbarimg

## Tools

wget, python, strings, file, john

## Phases

### analysis: 3.1 Download the Challenge Files (Optional)

Output:

```bash
wget https://artifacts.picoctf.net/c_atlas/14/challenge.zip
```

**Expected:** challenge.zip saved [742/742]

### analysis: 3.2 SSH Into the Instance

Upon login, the terminal renders the QR code visually in ASCII art — but it cannot be scanned from a terminal directly.

```bash
ssh -p 60379 ctf-player@atlas.picoctf.net
# Accept the fingerprint with: yes
# Password: <REDACTED_SECRET>
```

### analysis: 3.3 List Available Files

Output: There is a single file: flag.png — a QR code image containing the flag.

```bash
ls
```

**Expected:** flag.png

### exploitation: 3.4 Decode the QR Code with zbarimg

Output: ⚠️ The Connection Error regarding dbus is a harmless system warning and does not affect the result. zbarimg still successfully decodes the QR code.

```bash
zbarimg flag.png
```

**Expected:** Output: ⚠️ The Connection Error regarding dbus is a harmless system warning and does not affect the result.

### exploitation: 3.4 Decode the QR Code with zbarimg (command 2)

Output: ⚠️ The Connection Error regarding dbus is a harmless system warning and does not affect the result. zbarimg still successfully decodes the QR code.

Documented artifact:
Connection Error (Failed to connect to socket /var/run/dbus/system_bus_socket: No such file or directory)
Connection Null
QR-Code:<REDACTED_FLAG>
scanned 1 barcode symbols from 1 images in 0 seconds

**Expected:** Output: ⚠️ The Connection Error regarding dbus is a harmless system warning and does not affect the result.

### flag_recovery: 🧩 4. Final Flag

Perform the documented 🧩 4. Final Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Forensics/scan_surprise.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/scan_surprise.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
