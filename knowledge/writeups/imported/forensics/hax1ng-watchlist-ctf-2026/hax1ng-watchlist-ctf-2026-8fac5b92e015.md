# Tmpfs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-02375AECDE54CE03`
> Repository: hax1ng/Watchlist-ctf-2026
> Original path: forensics/tmpfs/README.md
> Source: https://github.com/hax1ng/Watchlist-ctf-2026/blob/37cbd696819a13a81ebac968a0a1ea2337e83f11/forensics/tmpfs/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

[ FILE REF: S2E1 "THE CONTINGENCY" // SAFEHOUSE ASSET -- MEMORY ACQUISITION ] He erased what he could see. He erased it from disk. He erased it from the directory listing... He did not understand that the process holding his file was still alive, and the kernel was still tracking the pages, and the memory had not yet been recycled. The disk image is empty. The memory is not. Find what he kept. Find what he was about to send. Find who he is. Artifact: reyes_memory.7z (389 MB) → reyes.lime (LiME memory image) + symbol JSON Note: the 389 MB memory image is not committed for size. The included solve.py is fully self-contained (the extracted ciphertext is embedded) and reproduces the final decrypt without the image.

## Concept

Reproduce the documented solution for Tmpfs and recover the flag.

## Objective

Reproduce the documented solution for Tmpfs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/4 snippets parsed; none executed.

## Indicators

- Initial analysis
- Initial analysis (command 2)
- The core concept
- Solving it

## Tools

netcat, python, strings, file, volatility, tcpdump

## Phases

### analysis: Initial analysis

The artifact decompresses to a LiME Linux memory image (reyes.lime, ~2 GB) plus a Volatility symbol table (ubuntu-6.8.0-124-generic.json). The story is textbook: "deleted" from disk and directory, but a live process still held the file and the kernel still had the pages — so it survives in RAM. Volatility 3 (run under Python 3.13 to avoid a cffi mismatch) gives the process list: Interesting processes: python3(1437), plus tcpdump, nc, gpg-agent (the latter three are red herrings). The Python proc

```bash
# symbol json goes in volatility3/symbols/linux/ first
vol -f reyes.lime linux.pslist
vol -f reyes.lime linux.psaux
vol -f reyes.lime -p 1437 linux.envars
```

### analysis: Initial analysis (command 2)

The artifact decompresses to a LiME Linux memory image (reyes.lime, ~2 GB) plus a Volatility symbol table (ubuntu-6.8.0-124-generic.json). The story is textbook: "deleted" from disk and directory, but a live process still held the file and the kernel still had the pages — so it survives in RAM. Volatility 3 (run under Python 3.13 to avoid a cffi mismatch) gives the process list: Interesting processes: python3(1437), plus tcpdump, nc, gpg-agent (the latter three are red herrings). The Python proc

```bash
python3 /tmp/.cache/vault.py --keytail 0e8a7c5d2f1b3e6a
```

### analysis: The core concept

The decryption key is split across argv and the environment, both recoverable straight from process memory: linux.envars on PID 1437 → VAULT_KEY_HEAD=8b3f7e2a1c4d6f9b, VAULT_LOC=/tmp/.cache/.vault.enc the --keytail argv → 0e8a7c5d2f1b3e6a The encrypted blob itself is still in RAM. Grepping VLT1 in the LiME image finds the staging script with VAULT_ENC_B64="VkxUM..." — base64 of a VLT1-magic blob (4-byte magic + 288 bytes of ciphertext). It's AES-128-CBC with a zero IV.

Documented artifact:
KEY = head + tail = 8b3f7e2a1c4d6f9b0e8a7c5d2f1b3e6a  (16-byte AES-128 key)

### analysis: Solving it

solve.py base64-decodes the blob, strips the VLT1 magic, and decrypts with the reassembled key: The auth_phrase is the flag body.

```python
blob = base64.b64decode(b64)
assert blob[:4] == b"VLT1"
ct  = blob[4:]
key = bytes.fromhex("8b3f7e2a1c4d6f9b" + "0e8a7c5d2f1b3e6a")  # head + tail
pt  = AES.new(key, AES.MODE_CBC, b"\x00"*16).decrypt(ct)
```

### analysis: Solving it (command 2)

solve.py base64-decodes the blob, strips the VLT1 magic, and decrypts with the reassembled key: The auth_phrase is the flag body.

```bash
python3 solve.py
keylen 16 ctlen 288
unpadded: {
  "operative": "Marcus Reyes",
  "handler": "Greer",
  "program": "Northern Lights / Contingency",
  "auth_phrase": "volatile_storage_has_a_half_life",
  ...
}
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- RAM forensics with Volatility 3: linux.pslist / linux.psaux / linux.envars
- Keys split between argv and environ are a common "don't put it all in one place"
- strings + a known magic (VLT1) quickly locates a ciphertext blob in a multi-GB

## Source

- Repository: `hax1ng/Watchlist-ctf-2026`
- Path: `forensics/tmpfs/README.md`
- Commit: `37cbd696819a13a81ebac968a0a1ea2337e83f11`
- URL: https://github.com/hax1ng/Watchlist-ctf-2026/blob/37cbd696819a13a81ebac968a0a1ea2337e83f11/forensics/tmpfs/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
