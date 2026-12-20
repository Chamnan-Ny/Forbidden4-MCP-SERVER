# Aletheia

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-214E2B58844534C3`
> Repository: hax1ng/Watchlist-ctf-2026
> Original path: osint/aletheia/README.md
> Source: https://github.com/hax1ng/Watchlist-ctf-2026/blob/37cbd696819a13a81ebac968a0a1ea2337e83f11/osint/aletheia/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

[ FILE REF: "ALETHEIA" // SUBJECT: ALETHEIA RESEARCH - RECORD SANITIZED ] Aletheia Research published, for a while, more than they meant to. Then they cleaned house... But the page was edited. The past was not. Find what they took down. It points to a file they tried to make unreadable wrapped, and wrapped, and wrapped again, in every format they could find, including some you'll have to go and build yourself. The truth has a floor. Dig until you reach it. Start: https://aletheia-research.github.io/

## Concept

Reproduce the documented solution for Aletheia and recover the flag.

## Objective

Reproduce the documented solution for Aletheia and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Initial analysis — the past lives in git history
- The core concept — 42 stacked compression/encoding layers
- Solving it
- Solving it (command 2)

## Tools

curl, python, file, git, dig

## Phases

### analysis: Initial analysis — the past lives in git history

The live GitHub Pages site is "spotless": the nav links /about.html, /research.html, /contact.html all 404. But GitHub Pages is served from a public repo, and "the past was not" edited — it's all in git history: Deleted-but-recoverable files: press.html (deleted in e9ad951) — a press release naming a disclosure PDF. reports/AR-2024-NL-disclosure.pdf (deleted in e9c0d7f) — recover with git show c361cea:reports/AR-2024-NL-disclosure.pdf > AR-2024-NL-disclosure.pdf. data/artifact (5,347 bytes, stil

```bash
curl https://api.github.com/orgs/aletheia-research/repos
git clone https://github.com/aletheia-research/aletheia-research.github.io.git repo
cd repo && git log --stat --all
```

**Expected:** show c361cea:reports/AR-2024-NL-disclosure.

### analysis: The core concept — 42 stacked compression/encoding layers

data/artifact is a file wrapped 42 times in a rotating stack of compression, encoding and archive formats. Each layer is identified purely by its magic bytes, peeled, and the result fed back in. The layer order (outer → inner): Most archive layers store a single member named ledger; the one tar layer holds a flag.txt decoy ("nice try, the floor is deeper than this"), a README, and a server.log that is actually the next layer.

Documented artifact:
gzip → xz → bzip2 → base64 → zstd → 7z → lzma(alone) → lz4 → tar → .Z(LZW) → zip → xz →
bzip2 → zstd → gzip → lzop → lzip → lrzip → arj → ascii85 → rzip → cab → lzop → lzip →
lrzip → arj → rzip → cab → lzip → lzop → zpaq → lzfse → snappy → zpaq → lzfse → snappy →
zpaq → lzfse → snappy → ASCII text (FLOOR)

### analysis: Solving it

peel/auto.py auto-detects each layer by magic bytes and recurses until it hits non-compressible ASCII (the floor): The number{...} and flag.txt decoys along the way don't match the real floor — the script prints every layer and stops at the floor. Tools needed ("some you'll have to go and build yourself"): Standard: gzip xz bzip2 base64 zstd lz4 7z tar uncompress(.Z) lzip lzop cabextract ascii85 Fetched without root via apt-get download + dpkg-deb -x: lrzip, rzip, zpaq, lzfse (run with LD_LIBRAR

```bash
python3 peel/auto.py layer_00
```

**Expected:** [ ALETHEIA // FLOOR ]
You unwrapped me forty-two times. Most stop at ten.
Concealment has a floor, and you are standing on it.

decode:
bnVtYmVye2ZvcnR5X3R3b19sYXllcnNfb2ZfYWxldGhlaWF9

Project: Contingency

### analysis: Solving it (command 2)

peel/auto.py auto-detects each layer by magic bytes and recurses until it hits non-compressible ASCII (the floor): The number{...} and flag.txt decoys along the way don't match the real floor — the script prints every layer and stops at the floor. Tools needed ("some you'll have to go and build yourself"): Standard: gzip xz bzip2 base64 zstd lz4 7z tar uncompress(.Z) lzip lzop cabextract ascii85 Fetched without root via apt-get download + dpkg-deb -x: lrzip, rzip, zpaq, lzfse (run with LD_LIBRAR

```bash
echo bnVtYmVye2ZvcnR5X3R3b19sYXllcnNfb2ZfYWxldGhlaWF9 | base64 -d
# ->
```

**Expected:** [ ALETHEIA // FLOOR ]
You unwrapped me forty-two times. Most stop at ten.
Concealment has a floor, and you are standing on it.

decode:
bnVtYmVye2ZvcnR5X3R3b19sYXllcnNfb2ZfYWxldGhlaWF9

Project: Contingency

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- A "sanitized" GitHub Pages site still exposes its git history — git log --all +
- Build a magic-byte-driven recursive unwrapper rather than guessing layers; it
- Obscure codecs (lrzip, rzip, zpaq, lzfse, bsc, snappy-frame) can be obtained without

## Source

- Repository: `hax1ng/Watchlist-ctf-2026`
- Path: `osint/aletheia/README.md`
- Commit: `37cbd696819a13a81ebac968a0a1ea2337e83f11`
- URL: https://github.com/hax1ng/Watchlist-ctf-2026/blob/37cbd696819a13a81ebac968a0a1ea2337e83f11/osint/aletheia/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
