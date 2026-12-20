# CTF 2019 oob-v8

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6B2B4F22E3294B43`
> Repository: ir0nstone/cybersec-notes
> Original path: binexp/browser-exploitation/ctf-2019-oob-v8/README.md
> Source: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/browser-exploitation/ctf-2019-oob-v8/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for CTF 2019 oob-v8.

## Concept

Reproduce the documented solution for CTF 2019 oob-v8 and recover the flag.

## Objective

Reproduce the documented solution for CTF 2019 oob-v8 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

curl, python, gdb, file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
sudo apt update
sudo apt install git vim
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
git clone https://chromium.googlesource.com/chromium/tools/depot_tools.git
echo "export PATH=/tools/depot_tools:$PATH" >> ~/.bashrc
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
v8$ git checkout 6dc88c191f5ecc5389dc26efa3ca0907faef3598
v8$ gclient sync
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
7z x Chrome.tar.gz
tar -xvf Chrome.tar
cp Chrome/oob.diff .
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
v8$ git apply ../oob.diff
v8$ ./tools/dev/v8gen.py x64.release
v8$ ninja -C ./out.gn/x64.release
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
Traceback (most recent call last):
  File "/tools/depot_tools/ninja.py", line 14, in 
    import gclient_paths
  File "/tools/depot_tools/gclient_paths.py", line 24, in 
    def FindGclientRoot(from_dir, filename='.gclient'):
  File "/usr/lib/python3.6/functools.py", line 477, in lru_cache
    raise TypeError('Expected maxsize to be an integer or None')
TypeError: Expected maxsize to be an integer or None
```

## Source

- Repository: `ir0nstone/cybersec-notes`
- Path: `binexp/browser-exploitation/ctf-2019-oob-v8/README.md`
- Commit: `9606cbb4d8cbef2cc7f33cc85e3391d218e576fa`
- URL: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/browser-exploitation/ctf-2019-oob-v8/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
