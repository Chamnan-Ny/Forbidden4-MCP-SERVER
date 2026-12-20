# What a great 2013 was...

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-107407185694F914`
> Repository: AnouarVision/ctf-writeups
> Original path: ITSCyberGame/Girone_2026/1a_Giornata/Misc/MaCheBelloEraIl2013/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/1a_Giornata/Misc/MaCheBelloEraIl2013/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

The summer of 2013 was awesome; I saved everything in that secret folder, if only I could remember the password... The provided file is a password-protected zip segreti.zip. Inside is a single hidden file: .flag.txt.

## Concept

The summer of 2013 was awesome; I saved everything in that secret folder, if only I could remember the password... The provided file is a password-protected zip segreti.zip. Inside is a single hidden file: .flag.txt.

## Objective

Reproduce the documented solution for What a great 2013 was... and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Inspect the archive
- 1. Inspect the archive (command 2)
- 3. Crack the zip password with John the Ripper
- 3. Crack the zip password with John the Ripper (command 2)

## Tools

python, file, john

## Phases

### analysis: 1. Inspect the archive

List the archive contents: The archive contains a single hidden file, .flag.txt, protected by a password.

```bash
unzip -l segreti.zip
```

### analysis: 1. Inspect the archive (command 2)

List the archive contents: The archive contains a single hidden file, .flag.txt, protected by a password.

Documented artifact:
Archive:  segreti.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
        69  2026-02-02 15:12   .flag.txt
---------                     -------
        69                     1 file

### analysis: 3. Crack the zip password with John the Ripper

Extract the hash from the zip: If needed, decompress the rockyou.txt wordlist: Run John with the wordlist: Example output (password found quickly): Verify cracked password: <REDACTED_SECRET> found: monkey.

```bash
zip2john segreti.zip > hash.txt
```

**Expected:** Loaded 1 password hash (PKZIP [32/64])
monkey           (segreti.zip/.flag.txt)
1g 0:00:00:00 DONE

### analysis: 3. Crack the zip password with John the Ripper (command 2)

Extract the hash from the zip: If needed, decompress the rockyou.txt wordlist: Run John with the wordlist: Example output (password found quickly): Verify cracked password: <REDACTED_SECRET> found: monkey.

```bash
sudo gunzip /usr/share/wordlists/rockyou.txt.gz
```

**Expected:** Loaded 1 password hash (PKZIP [32/64])
monkey           (segreti.zip/.flag.txt)
1g 0:00:00:00 DONE

### analysis: 3. Crack the zip password with John the Ripper (command 3)

Extract the hash from the zip: If needed, decompress the rockyou.txt wordlist: Run John with the wordlist: Example output (password found quickly): Verify cracked password: <REDACTED_SECRET> found: monkey.

```bash
john --wordlist=/usr/share/wordlists/rockyou.txt hash.txt
```

**Expected:** Loaded 1 password hash (PKZIP [32/64])
monkey           (segreti.zip/.flag.txt)
1g 0:00:00:00 DONE

### flag_recovery: 4. Decode the flag

The .flag.txt contents are a hexadecimal string: You can decode it with Python:

```python
bytes.fromhex("666c61677b546831735f5a31705f5734735f5072307433637433645f4234646c797d").decode()
```

**Expected:** 666c61677b546831735f5a31705f5734735f5072307433637433645f4234646c797d

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `ITSCyberGame/Girone_2026/1a_Giornata/Misc/MaCheBelloEraIl2013/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/1a_Giornata/Misc/MaCheBelloEraIl2013/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
