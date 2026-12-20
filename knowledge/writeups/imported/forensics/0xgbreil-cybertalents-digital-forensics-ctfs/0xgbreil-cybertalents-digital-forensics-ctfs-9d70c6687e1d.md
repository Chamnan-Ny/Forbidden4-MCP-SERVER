# Images3c - Digital Forensics Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B87D65DDA7031849`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/Images3c/Images3c.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Images3c/Images3c.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

Securing an important image requires good encryption. so we added extra security layer for your photo and now is unbreakable!

## Concept

Securing an important image requires good encryption. so we added extra security layer for your photo and now is unbreakable!

## Objective

Reproduce the documented solution for Images3c - Digital Forensics Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Extracting the File
- File Identification
- Extracting Hidden Data
- Cracking the Passphrase

## Tools

file, steghide

## Phases

### exfiltration: Extracting the File

After downloading the challenge, we find a ZIP archive named cyber.zip. We extract its contents using: The archive contains an image named cyber.jpg.

```bash
unzip cyber.zip
```

### analysis: **File Identification**

Before analyzing the image, I checked its file type using the file command: The output confirms that it is a JPEG image.

```bash
file cyber.jpg
```

**Expected:** output confirms that it is a JPEG image.

### exfiltration: **Extracting Hidden Data**

I tried using steghide to extract any hidden data from the image: However, the extraction failed because the image is protected with a passphrase.

```bash
steghide extract -sf cyber.jpg
```

### analysis: **Cracking the Passphrase**

To recover the passphrase, I used StegCracker with the rockyou.txt wordlist: The passphrase was successfully recovered: StegCracker also extracted the hidden data into cyber.jpg.out.

**Expected:** stegcracker cyber.jpg /usr/share/wordlists/rockyou.txt
...
1234

### flag_recovery: **Extracting the Flag**

Finally, I read the extracted file using: The flag was revealed:

```bash
cat cyber.jpg.out
```

### flag_recovery: **Extracting the Flag** (command 2)

Finally, I read the extracted file using: The flag was revealed:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/Images3c/Images3c.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/Images3c/Images3c.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
