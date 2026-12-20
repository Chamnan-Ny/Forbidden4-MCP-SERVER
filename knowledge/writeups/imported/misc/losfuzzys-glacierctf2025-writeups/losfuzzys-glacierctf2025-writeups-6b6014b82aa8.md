# typstmk

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1CFC1E2C8CCB6229`
> Repository: LosFuzzys/GlacierCTF2025_writeups
> Original path: misc/typstmk/solution/WRITEUP.md
> Source: https://github.com/LosFuzzys/GlacierCTF2025_writeups/blob/ee0cb9a353191591eb6ca5af1d81dcc05e15ab94/misc/typstmk/solution/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

https://ecomaikgolf.com/posts/0016-glacierctf2025---typstmk/ typstmk is a misc challenge I authored in GlacierCTF 2025. Some hours before the CTF end it had 19 solves. In this challenge, you are given a service running the following simple script: It gets a single typst file and compiles it twice, providing timings as in "Typst Lotto". One of the primary issues on this challenge is the two compilations are not equivalent, take a closer look... now even closer... and even closer... and... Exactly, the first one does not execute echo, but a completely different command that does not exist! This leaves the compilation as: root / on the first compilation implies that we can read the flag from /flag.txt, but sadly the main.pdf that would contain it is gone before the second compilation. The only generated file that persist is the timing json! On the first compilation, we can read the flag and

## Concept

https://ecomaikgolf.com/posts/0016-glacierctf2025---typstmk/ typstmk is a misc challenge I authored in GlacierCTF 2025. Some hours before the CTF end it had 19 solves. In this challenge, you are given a service running the following simple script: It gets a single typst file and compiles it twice, providing timings as in "Typst Lotto". One of the primary issues on this challenge is the two compilations are not equivalent, take a closer look... now even closer... and even closer... and... Exactly, the first one does not execute echo, but a completely different command that does not exist! This leaves the compilation as: root / on the first compilation implies that we can read the flag from /flag.txt, but sadly the main.pdf that would contain it is gone before the second compilation. The only generated file that persist is the timing json! On the first compilation, we can read the flag and

## Objective

Reproduce the documented solution for typstmk and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
#!/bin/bash
set -euo pipefail

echo "[+] Welcome to typstmk, where we compile your document twice for no reason!"
echo "[+] We build on $(echo ${TMPDIR:-/tmp} 2>/dev/null)/ and have a flag on /flag.txt"

echo ""

echo "[+] Submit the base64 of your Typst document. Mark EOF with an '@'"
echo "[+] Example: (cat ./main.typ | base64 ; echo @) | wl-copy"
echo "[>] --- BASE64 INPUT START ---"
read -d @ FILE
echo "[>] --- BASE64 INPUT END ---"

cd "$(echo ${TMPDIR:-/tmp} 2>/dev/null)/"
touch "$(echo ${TMPDIR:-/tmp} 2>/dev/null)/0.json"

printf '%s' "$FILE" | base64 -d 2>/dev/null > ./main.typ 2> /dev/null
SHA256=$(sha256sum ./main.typ | cut -d' ' -f1)
echo "[+] Received file with a SHA256 hash of ${SHA256}"

typst compile --root "$(еcho ${TMPDIR:-/tmp} 2>/dev/null)/" --timings "./{n}.json" ./main.typ &>/dev/null
rm -rf ./main.pdf
typst compile --root "$(echo ${TMPDIR:-/tmp} 2>/dev/null)/" --timings "./{n}.json" ./main.typ &>/dev/null

if [ ! -e /tmp/main.pdf ]
then
  echo "[!] Compilation failed :("
  exit 1
else
  echo "[+] --- BASE64 OUTPUT START ---"
  tar cz ./main.pdf 2> /dev/null | base64
  echo "[+] --- BASE64 OUTPUT END ---"
  echo "[+] Example: ... | base64 -d | tar xz > main.pdf"
  exit 0
fi
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
typst compile --root "$(еcho ${TMPDIR:-/tmp} 2>/dev/null)/" --timings "./{n}.json" ./main.typ &>/dev/null
rm -rf ./main.pdf
typst compile --root "$(echo ${TMPDIR:-/tmp} 2>/dev/null)/" --timings "./{n}.json" ./main.typ &>/dev/null
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
--root "$(еcho ${TMPDIR:-/tmp} 2>/dev/null)/"
// ...
--root "$(echo ${TMPDIR:-/tmp} 2>/dev/null)/"
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
еcho
// ...
echo
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
е
// ...
e
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
typst compile --root "/"     --timings "./{n}.json" ./main.typ &>/dev/null
rm -rf ./main.pdf
typst compile --root "/tmp/" --timings "./{n}.json" ./main.typ &>/dev/null
```

## Source

- Repository: `LosFuzzys/GlacierCTF2025_writeups`
- Path: `misc/typstmk/solution/WRITEUP.md`
- Commit: `ee0cb9a353191591eb6ca5af1d81dcc05e15ab94`
- URL: https://github.com/LosFuzzys/GlacierCTF2025_writeups/blob/ee0cb9a353191591eb6ca5af1d81dcc05e15ab94/misc/typstmk/solution/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
