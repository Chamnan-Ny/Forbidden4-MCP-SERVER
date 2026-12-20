# Broken

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ED9A677BA9F0238D`
> Repository: AnouarVision/ctf-writeups
> Original path: ITSCyberGame/InPresenza_2026_Padova/Semifinale/Misc/Broken/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/InPresenza_2026_Padova/Semifinale/Misc/Broken/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You are given a ZIP containing a challenge/ folder with an apparently corrupted qr.png and a hidden .git/ directory. The hint reads: "I think the AI broke the QR, damn agent!" The goal is to recover a readable QR code and decode it to obtain the flag.

## Concept

The dev branch contains the original commit that added the QR: Branch main contains 300 subsequent commits, each flipping exactly one pixel (black↔white) in qr.png, progressively degrading the QR until it's unreadable. Example analysis (pixel diffs between consecutive commits):

## Objective

Reproduce the documented solution for Broken and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Recon
- 2. Finding the trick — renamed HEAD + repo history
- 3. Repo analysis
- 4. Recover the original QR

## Tools

python, file, git

## Phases

### recon: 1. Recon

List the archive contents: Contents include: challenge/qr.png: 37×37 px QR (version 5), not readable challenge/.git/: a Git repository with objects, logs and refs One notable anomaly: .git/HEAD has been renamed to .git/TESTA.

```bash
unzip -l data.zip
```

### analysis: 2. Finding the trick — renamed HEAD + repo history

This challenge uses a classic trick: critical Git files are renamed to hide history from standard tools. Here HEAD → TESTA. Fix it locally: Now git log shows the history:

```bash
cp .git/TESTA .git/HEAD
```

**Expected:** 301 commits on branch main (all: "update: commit N")
2 commits on branch dev ("add qr code")

### analysis: 3. Repo analysis

The dev branch contains the original commit that added the QR: Branch main contains 300 subsequent commits, each flipping exactly one pixel (black↔white) in qr.png, progressively degrading the QR until it's unreadable. Example analysis (pixel diffs between consecutive commits):

**Expected:** e9941cf add qr code  ← QR created here
...
Commit 1 (c4664b9): 1 pixel changed @ [[28, 9]]
Commit 2 (8656dca): 1 pixel changed @ [[16, 21]]
... (300 flips total)

### exploitation: 4. Recover the original QR

The untouched QR is available on dev before the destructive commits: Decode by upscaling (37px is too small for many decoders): Output:

```bash
git show dev:qr.png > qr_original.png
```

### exploitation: 4. Recover the original QR (command 2)

The untouched QR is available on dev before the destructive commits: Decode by upscaling (37px is too small for many decoders): Output:

```python
from PIL import Image
import zxingcpp

img = Image.open('qr_original.png')
img_big = img.resize((370, 370), Image.NEAREST)
results = zxingcpp.read_barcodes(img_big)
print(results[0].text)
```

### exploitation: 4. Recover the original QR (command 3)

The untouched QR is available on dev before the destructive commits: Decode by upscaling (37px is too small for many decoders): Output:

Documented artifact:
flag{...}

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `ITSCyberGame/InPresenza_2026_Padova/Semifinale/Misc/Broken/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/InPresenza_2026_Padova/Semifinale/Misc/Broken/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
