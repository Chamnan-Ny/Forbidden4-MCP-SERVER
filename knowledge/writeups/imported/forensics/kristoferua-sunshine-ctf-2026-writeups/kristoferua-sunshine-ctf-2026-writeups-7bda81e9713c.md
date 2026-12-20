# Ghost in the Thread 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EFFA1FFE187D69CE`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: ghost-in-the-thread-1-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/ghost-in-the-thread-1-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The OVA is a tar archive containing a stream-optimized sparse VMDK. solve.py expands its compressed grains into a sparse raw disk, reads the GPT, and locates the ext4 partition. It then walks the filesystem without mounting or executing anything from the image.

## Concept

The OVA is a tar archive containing a stream-optimized sparse VMDK. solve.py expands its compressed grains into a sparse raw disk, reads the GPT, and locates the ext4 partition. It then walks the filesystem without mounting or executing anything from the image.

## Objective

Reproduce the documented solution for Ghost in the Thread 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Follow the suspicious upload
- 3. Decode the payload
- Reproducing the result
- Reproducing the result (command 2)

## Tools

python, file

## Phases

### exploitation: 2. Follow the suspicious upload

The upload /srv/sunchan/uploads/po_184726.pdf is not a PDF: its content starts with a PostScript header. Its comments preserve the stage-two download destination and a SHA-256 digest: The corresponding file in the VM is an ELF executable. The solver checks the payload against the digest from the upload before decoding it.

**Expected:** %%Document-ID: po-184726
%%Stage2-Destination: /var/tmp/sunchan-downloads/gs-resource.bin
%%Stage2-SHA256: 3cf1f62fe43202b9d0fc1ded2776fe7d40001d3fd6c8d23b53550d8edf0f3500

### exploitation: 3. Decode the payload

The ELF stores 30 encrypted bytes at file offset 0x2000. The decoding key passes the payload's FNV-1a check (0xDAC3D58D); each byte is then decoded as: The result is the SunshineCTF flag. The decoding key in the solver belongs to this payload layer; this writeup does not claim an answer to the separate planted-password prompt.

**Expected:** plaintext[i] = ciphertext[i] XOR key[i mod key_length] XOR 0x5a

### analysis: Reproducing the result

Python 3.8 or newer is sufficient, and the solver uses only the standard library. The OVA is about 121 MiB and is stored separately. Download the original challenge image or this copy, then place it at challenge/GhostInTheThread.ova: To use an OVA at another path:

```bash
python solve.py
```

### analysis: Reproducing the result (command 2)

Python 3.8 or newer is sufficient, and the solver uses only the standard library. The OVA is about 121 MiB and is stored separately. Download the original challenge image or this copy, then place it at challenge/GhostInTheThread.ova: To use an OVA at another path:

```bash
python solve.py path/to/GhostInTheThread.ova
```

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `ghost-in-the-thread-1-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/ghost-in-the-thread-1-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
