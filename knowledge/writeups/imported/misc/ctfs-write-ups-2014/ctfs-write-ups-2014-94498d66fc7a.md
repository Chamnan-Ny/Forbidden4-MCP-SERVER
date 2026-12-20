# Olympic CTF 2014: Make similar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B1A89B0D47B9E00`
> Repository: ctfs/write-ups-2014
> Original path: olympic-ctf-2014/make-similar/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/olympic-ctf-2014/make-similar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Olympic CTF 2014
**Difficulty:** 

## Description

The “120 LPM” hint refers to weather fax, an analog mode for transmitting monochrome images. There’s an OS X application called Multimode which can be used to convert the audio back into the original fax images. It only accepts WAV files as input though, so first I converted similar.ogg to similar.wav using Audacity. The result looks something like this: The text is the following: This looks like xxencoded text. Let’s decode it using an online xxdecoder. This results in a file named rfax_man. What could it be? It’s gzip-compressed data! Let’s find out what it is: It seems rfax_man_unzipped is a Python script: That third line looks interesting. The key is <REDACTED_FLAG>

## Concept

The “120 LPM” hint refers to weather fax, an analog mode for transmitting monochrome images. There’s an OS X application called Multimode which can be used to convert the audio back into the original fax images. It only accepts WAV files as input though, so first I converted similar.ogg to similar.wav using Audacity. The result looks something like this: The text is the following: This looks like xxencoded text. Let’s decode it using an online xxdecoder. This results in a file named rfax_man. What could it be? It’s gzip-compressed data! Let’s find out what it is: It seems rfax_man_unzipped is a Python script: That third line looks interesting. The key is <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Olympic CTF 2014: Make similar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file, audacity

## Phases

### analysis: Write-up

The “120 LPM” hint refers to weather fax, an analog mode for transmitting monochrome images. There’s an OS X application called Multimode which can be used to convert the audio back into the original fax images. It only accepts WAV files as input though, so first I converted similar.ogg to similar.wav using Audacity. The result looks something like this: The text is the following: This looks like xxencoded text. Let’s decode it using an online xxdecoder. This results in a file named rfax_man. Wh

Documented artifact:
section 1 of 1 of file rfax_man
begin 644 rfax_man
h5sg60BSxwp62+57aMLVTPK3i9b-t+5pGLKyPA-FxxuysvFs+BT8+o0dVsM24
hcZHRaWYEHRBGFGtqk-cMV7oqqQRzbobGRB9Kwc-pTHzCDSSMJorR8d-pxdqd
hLWpvQWRv-N33mFwEicqz+UFkDYsbDvrfOC7tko5g1JrrSX0swhn64neLsohr
h26K1mSxnS+TF1Cta8GHHQ-t1Cfp7nh-oZeFuVi5MEynqyzX8kMtXcAynSLQx
hg4o56Pu4YUZHMqDGtczKeCwXU8PZEc4lY0FbDfFfgZpJFC-a-sHGLtGJgCMZ
hksr6XNTedEUdVJqxOO5VaReoH68eEPJ2m6d9mKhlhVE7zw4Yru4DUWRCJH28
hyeth+l2I0gPnEfrTLwAc+-TPS0YKYY3K0np58gVPgdAN8RY7+rQfRDin9JSa
hPG32WG7-rTl3uthvrnDO-wD09GDIRCniuoefs8UsfiWZOLq+0awOrQxAPM+C
hxLwOJ9VUKwdn7dJduLn1KhBucvL1pr5lGiBFfUbL79cFFex+G27kT+fsQ7X5
h87mgPivWhDSQHKPXqpKGniDkYsIYpg66ZWbHp4PfcgtPukElDWENlQPSuNAQ
hnboE4Bd8kyyokt67GgfGvBVS45sMFPtlgKRlG-QPFSgbMHujA3qYemxnuqGx
hp97aXpdKpvAE8zx-oUzazoVFz32X3OxAuiWJhKEjaYKpM7f95yv1S62v+k++
+
end
sum —r/size 7468/769 section (from "begin" to "end")
sum —r/size 36513/540 entire input file

### analysis: Write-up (command 2)

The “120 LPM” hint refers to weather fax, an analog mode for transmitting monochrome images. There’s an OS X application called Multimode which can be used to convert the audio back into the original fax images. It only accepts WAV files as input though, so first I converted similar.ogg to similar.wav using Audacity. The result looks something like this: The text is the following: This looks like xxencoded text. Let’s decode it using an online xxdecoder. This results in a file named rfax_man. Wh

```bash
file rfax_man
rfax_man: gzip compressed data, was "rfax_man.py", from FAT filesystem (MS-DOS, OS/2, NT), last modified: Thu Feb  6 17:52:39 2014, max speed
```

### analysis: Write-up (command 3)

The “120 LPM” hint refers to weather fax, an analog mode for transmitting monochrome images. There’s an OS X application called Multimode which can be used to convert the audio back into the original fax images. It only accepts WAV files as input though, so first I converted similar.ogg to similar.wav using Audacity. The result looks something like this: The text is the following: This looks like xxencoded text. Let’s decode it using an online xxdecoder. This results in a file named rfax_man. Wh

```bash
gunzip  rfax_man_unzipped
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `olympic-ctf-2014/make-similar/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/olympic-ctf-2014/make-similar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
