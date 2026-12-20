# Flag of Yore

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DA55982B1FA73C35`
> Repository: hax1ng/DefCamp-CTF-2026
> Original path: misc/flag-of-yore/README.md
> Source: https://github.com/hax1ng/DefCamp-CTF-2026/blob/e869771548e364c54f3876143b34763f25339cdf/misc/flag-of-yore/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** DefCamp CTF 2026
**Difficulty:** 

## Description

The prompt described becoming a “true historian.” The game’s production assets supplied an older development screenshot, pointing toward release archaeology rather than gameplay.

## Concept

Reproduce the documented solution for Flag of Yore and recover the flag.

## Objective

Reproduce the documented solution for Flag of Yore and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 8/8 snippets parsed; none executed.

## Indicators

- TL;DR
- Step 1: Finding the current release information
- Step 1: Finding the current release information (command 2)
- Step 1: Finding the current release information (command 3)

## Tools

curl, python, strings, file

## Phases

### analysis: TL;DR

The live game included a tutorial screenshot from an older development build. The screenshot displayed the old release's full version ID. Using the same URL layout as the current release, I downloaded that historical build's asset index. It listed a forgotten dev.pak containing flag.txt. The flag reads: “Maybe clean your S3 buckets from time to time.”

**Expected:** <REDACTED_FLAG>

### analysis: Step 1: Finding the current release information

The page source contains a JavaScript object called pin. This tells the browser exactly which game build it should load: This is basically a shipping label for the current game. It gives us: the version number; the exact release ID; the build date; whether it is a production or development build; and the location of its release manifest. We can download that manifest with curl: The important part of release.json is its file list: The interesting file for this question is assets.idx. It is the ga

```javascript
const pin = Object.freeze({
    "builtAt": "2026-09-15T11:08:11Z",
    "hash": "cb5550c729d98d1371d074c0ba6397079ae5c107dfe6009c6dcffb71ff8c2aa7",
    "id": "v0.1.1-cb5550c729d9-20260915T110811Z",
    "manifestUrl": "https://sot-chall-test-versions.abcjr.dev/releases/prod/v0.1.1-cb5550c729d9-20260915T110811Z/release.json",
    "variant": "prod",
    "version": "0.1.1"
});
```

**Expected:** gives us: the version number; the exact release ID; the build date; whether it is a production or development build; and the location of its release manifest.

### analysis: Step 1: Finding the current release information (command 2)

The page source contains a JavaScript object called pin. This tells the browser exactly which game build it should load: This is basically a shipping label for the current game. It gives us: the version number; the exact release ID; the build date; whether it is a production or development build; and the location of its release manifest. We can download that manifest with curl: The important part of release.json is its file list: The interesting file for this question is assets.idx. It is the ga

```bash
curl -sS \
  https://sot-chall-test-versions.abcjr.dev/releases/prod/v0.1.1-cb5550c729d9-20260915T110811Z/release.json \
  -o release.json
```

**Expected:** gives us: the version number; the exact release ID; the build date; whether it is a production or development build; and the location of its release manifest.

### analysis: Step 1: Finding the current release information (command 3)

The page source contains a JavaScript object called pin. This tells the browser exactly which game build it should load: This is basically a shipping label for the current game. It gives us: the version number; the exact release ID; the build date; whether it is a production or development build; and the location of its release manifest. We can download that manifest with curl: The important part of release.json is its file list: The interesting file for this question is assets.idx. It is the ga

Documented artifact:
{
  "files": {
    "assetIndex": {
      "path": "assets.idx"
    },
    "datapack": {
      "path": "pipworld2.dat"
    },
    "entry": {
      "path": "pipworld2-client-490b8d797804be51.js"
    },
    "wasm": {
      "path": "pipworld2-client-490b8d797804be51_bg.wasm"
    }
  }
}

**Expected:** gives us: the version number; the exact release ID; the build date; whether it is a production or development build; and the location of its release manifest.

### analysis: Step 2: Looking through the current assets

I downloaded the index and used strings to pull readable words from it: The output included names such as: dev_tutorial stood out. Why would a production release still contain a development tutorial image? The matching pack was still downloadable: The pack starts with a small 24-byte header. After that, it contains five raw 720 × 640 RGBA images. RGBA means four bytes per pixel: one each for red, green, blue, and transparency. Therefore, each image occupies: This short Python script extracts the

```bash
BASE='https://sot-chall-test-versions.abcjr.dev/releases/prod/v0.1.1-cb5550c729d9-20260915T110811Z'

curl -sS "$BASE/assets.idx" -o assets.idx
strings -a assets.idx
```

**Expected:** pickups
tutorial
doubloon
bottle
keg
tutorial_sail
tutorial_fire
tutorial_boost
tutorial_plunder
dev_tutorial
...
720 × 640 × 4 = 1,843,200 bytes

### analysis: Step 2: Looking through the current assets (command 2)

I downloaded the index and used strings to pull readable words from it: The output included names such as: dev_tutorial stood out. Why would a production release still contain a development tutorial image? The matching pack was still downloadable: The pack starts with a small 24-byte header. After that, it contains five raw 720 × 640 RGBA images. RGBA means four bytes per pixel: one each for red, green, blue, and transparency. Therefore, each image occupies: This short Python script extracts the

```bash
curl -sS "$BASE/tutorial.pak" -o tutorial.pak
```

**Expected:** pickups
tutorial
doubloon
bottle
keg
tutorial_sail
tutorial_fire
tutorial_boost
tutorial_plunder
dev_tutorial
...
720 × 640 × 4 = 1,843,200 bytes

### analysis: Step 2: Looking through the current assets (command 3)

I downloaded the index and used strings to pull readable words from it: The output included names such as: dev_tutorial stood out. Why would a production release still contain a development tutorial image? The matching pack was still downloadable: The pack starts with a small 24-byte header. After that, it contains five raw 720 × 640 RGBA images. RGBA means four bytes per pixel: one each for red, green, blue, and transparency. Therefore, each image occupies: This short Python script extracts the

```python
from PIL import Image

names = [
    "tutorial_sail",
    "tutorial_fire",
    "tutorial_boost",
    "tutorial_plunder",
    "dev_tutorial",
]

data = open("tutorial.pak", "rb").read()
width, height = 720, 640
image_size = width * height * 4
header_size = 24

for i, name in enumerate(names):
    start = header_size + i * image_size
    pixels = data[start:start + image_size]
    Image.frombytes("RGBA", (width, height), pixels).save(f"{name}.png")
```

**Expected:** pickups
tutorial
doubloon
bottle
keg
tutorial_sail
tutorial_fire
tutorial_boost
tutorial_plunder
dev_tutorial
...
720 × 640 × 4 = 1,843,200 bytes

### analysis: Step 3: Reading the leaked historical release ID

The top-left corner of dev_tutorial.png contains a developer status panel. Among the frame rate and network statistics is this line: This is an older version than the live v0.1.1 release, and the screenshot literally says dev mode. That gives us everything needed to try reconstructing the old URL: replace the current prod release directory with dev; replace the current release ID with the leaked v0.0.9 ID. The resulting historical manifest URL is: Testing it gives a real manifest: The response c

```bash
OLD_BASE='https://sot-chall-test-versions.abcjr.dev/releases/dev/v0.0.9-d2bad05a4314-20260914T130501Z'

curl -sS "$OLD_BASE/release.json" -o old-release.json
cat old-release.json
```

**Expected:** release: v0.0.9-d2bad05a4314-20260914T130501Z
...
https://sot-chall-test-versions.abcjr.dev/releases/dev/v0.0.9-d2bad05a4314-20260914T130501Z/release.json

### analysis: Step 3: Reading the leaked historical release ID (command 2)

The top-left corner of dev_tutorial.png contains a developer status panel. Among the frame rate and network statistics is this line: This is an older version than the live v0.1.1 release, and the screenshot literally says dev mode. That gives us everything needed to try reconstructing the old URL: replace the current prod release directory with dev; replace the current release ID with the leaked v0.0.9 ID. The resulting historical manifest URL is: Testing it gives a real manifest: The response c

Documented artifact:
{
  "release": {
    "builtAt": "2026-09-14T13:05:01Z",
    "id": "v0.0.9-d2bad05a4314-20260914T130501Z",
    "variant": "dev",
    "version": "0.0.9"
  }
}

**Expected:** release: v0.0.9-d2bad05a4314-20260914T130501Z
...
https://sot-chall-test-versions.abcjr.dev/releases/dev/v0.0.9-d2bad05a4314-20260914T130501Z/release.json

### analysis: Step 4: Inspecting the old asset index

Next, I downloaded the historical release's asset index: The old index contains two entries that the current production index does not: The names are packed together in the binary string table, so a hex dump also makes the ending easy to spot: Near the end, the ASCII column shows: This tells us that the old release had a pack named dev, and that pack included an asset named flag.txt.

```bash
curl -sS "$OLD_BASE/assets.idx" -o old-assets.idx
strings -a old-assets.idx
```

**Expected:** dev
flag.txt
...
...dev_tutorialflag.txt

### analysis: Step 4: Inspecting the old asset index (command 2)

Next, I downloaded the historical release's asset index: The old index contains two entries that the current production index does not: The names are packed together in the binary string table, so a hex dump also makes the ending easy to spot: Near the end, the ASCII column shows: This tells us that the old release had a pack named dev, and that pack included an asset named flag.txt.

```bash
xxd -g1 old-assets.idx | tail
```

**Expected:** dev
flag.txt
...
...dev_tutorialflag.txt

### analysis: Step 5: Downloading the forgotten development pack

Release files are stored beside their manifest, so the likely pack name is simply dev.pak: It is only 76 bytes long: Running strings is enough to recover its contents: Output: For completeness, the first 24 bytes are the pack header and the remaining 52 bytes are the flag plus a newline. We can extract the payload directly as well: Output:

```bash
curl -sS "$OLD_BASE/dev.pak" -o dev.pak
wc -c dev.pak
```

**Expected:** 76 dev.pak
...
PPAK
<REDACTED_FLAG>
...
<REDACTED_FLAG>

## Lessons Learned

- Old deployments can remain accessible even after the main application has moved on.
- Build metadata, debug overlays, screenshots, and source maps can reveal valuable internal information.
- A binary file is not automatically mysterious; strings, xxd, and basic size calculations often reveal plenty.
- Asset indexes deserve just as much attention as JavaScript and HTML.
- If release URLs include unguessable IDs, leaking one old ID can still completely defeat that protection.
- Most importantly: clean obsolete development files out of public storage from time to time.

## Source

- Repository: `hax1ng/DefCamp-CTF-2026`
- Path: `misc/flag-of-yore/README.md`
- Commit: `e869771548e364c54f3876143b34763f25339cdf`
- URL: https://github.com/hax1ng/DefCamp-CTF-2026/blob/e869771548e364c54f3876143b34763f25339cdf/misc/flag-of-yore/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
