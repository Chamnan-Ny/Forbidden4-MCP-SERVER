# hijacking picoCTF 2023 Solution - picoctf 2023 hijacking

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5284F20ABA01D10B`
> Repository: url/picoctfsolutions-com-f620fbe988
> Original path: https://picoctfsolutions.com/picoctf-2023-hijacking
> Source: https://picoctfsolutions.com/picoctf-2023-hijacking
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

SSH into the server and discover a hidden Python script you can run with sudo. The script imports base64, and you have write permission on base64.py in the Python library. Edit that file to inject a system call, then run the script with sudo to read the flag.

## Concept

SSH into the server and discover a hidden Python script you can run with sudo. The script imports base64, and you have write permission on base64.py in the Python library. Edit that file to inject a system call, then run the script with sudo to read the flag.

## Objective

Apply the documented picoctf 2023 hijacking technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- SSH into the server and discover a hidden Python script you can run with sudo. The script imports base64, and you have write permission on base64.py in the Python library. Edit tha
- picoctf 2023 hijacking

## Tools

python, file

## Phases

### analysis: Recognize picoctf 2023 hijacking

SSH into the server and discover a hidden Python script you can run with sudo. The script imports base64, and you have write permission on base64.py in the Python library. Edit that file to inject a system call, then run the script with sudo to read the flag.

### exploitation: picoctf 2023 hijacking

Apply the documented picoctf 2023 hijacking technique with challenge-specific parameters and inspect the result.

```bash
ssh
 
@

 -p
```

### analysis: picoctf 2023 hijacking (implementation 2)

Apply the documented picoctf 2023 hijacking technique with challenge-specific parameters and inspect the result.

```bash
ls
 -la
```

### analysis: picoctf 2023 hijacking (implementation 3)

Apply the documented picoctf 2023 hijacking technique with challenge-specific parameters and inspect the result.

```bash
sudo
 -l
```

## Source

- Repository: `url/picoctfsolutions-com-f620fbe988`
- Path: `https://picoctfsolutions.com/picoctf-2023-hijacking`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-hijacking

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
