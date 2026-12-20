# CTF Forensics - Advanced Steganography - Byte-Reversed .docx ZIP Bidirectional Archive (Security Fest CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0B75F9C33BD7530F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced.md#byte-reversed-docx-zip-bidirectional-archive-security-fest-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `image_steganography`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Zion): Distributed file is a valid .docx (ZIP archive). Extract it normally and you see only a decoy document. Reverse the entire file byte-for-byte and the result is *also* a valid ZIP archive — containing a second word/media/*.png whose contents are the flag.

## Concept

Apply the documented Byte-Reversed .docx ZIP Bidirectional Archive (Security Fest CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Byte-Reversed .docx ZIP Bidirectional Archive (Security Fest CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Zion): Distributed file is a valid .docx (ZIP archive). Extract it normally and you see only a decoy document. Reverse the entire file byte-for-byte and the result is *also* a val
- Byte-Reversed .docx ZIP Bidirectional Archive (Security Fest CTF 2018)

## Tools

python, file, binwalk

## Phases

### analysis: Recognize Byte-Reversed .docx ZIP Bidirectional Archive (Security Fest CTF 2018)

(Zion): Distributed file is a valid .docx (ZIP archive). Extract it normally and you see only a decoy document. Reverse the entire file byte-for-byte and the result is *also* a valid ZIP archive — containing a second word/media/*.png whose contents are the flag.

### exploitation: Byte-Reversed .docx ZIP Bidirectional Archive (Security Fest CTF 2018)

Apply the documented byte-reversed .docx zip bidirectional archive (security fest ctf 2018) technique with challenge-specific parameters and inspect the result.

```bash
# Verify the forward archive
unzip -l doc.docx

# Reverse the byte stream and unpack the mirror archive
python3 -c "import sys;sys.stdout.buffer.write(open('doc.docx','rb').read()[::-1])" > mirror.zip
unzip -l mirror.zip
unzip mirror.zip 'word/media/*' -d mirror/
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced.md#byte-reversed-docx-zip-bidirectional-archive-security-fest-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
