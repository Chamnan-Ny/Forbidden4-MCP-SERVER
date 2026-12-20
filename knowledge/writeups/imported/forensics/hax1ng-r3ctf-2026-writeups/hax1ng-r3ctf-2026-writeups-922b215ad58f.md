# Tsuki's Rhythm Game

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A30107B81B88922C`
> Repository: hax1ng/r3ctf-2026-writeups
> Original path: forensics/Tsukis-Rhythm-Game.md
> Source: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/forensics/Tsukis-Rhythm-Game.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

A rhythm game is secretly running a malicious Python mod that hides marshalled bytecode inside beatmap notes (2 bits per note from the lane field). The payload downloads a C2 implant that communicates using a custom "book cipher" — every byte is encoded as its first-occurrence offset in C:\Windows\hh.exe. The clever twist: the C2 client hands you the exact copy of hh.exe in its very first frame (XOR'd with a fixed key), letting you decode the entire session. Following the attacker's steps leads you to an RDP bitmap cache, where bmc-tools reassembles screen tiles to reveal a MetaMask seed phrase — and draining the wallet to find the flag.

## Concept

A rhythm game is secretly running a malicious Python mod that hides marshalled bytecode inside beatmap notes (2 bits per note from the lane field). The payload downloads a C2 implant that communicates using a custom "book cipher" — every byte is encoded as its first-occurrence offset in C:\Windows\hh.exe. The clever twist: the C2 client hands you the exact copy of hh.exe in its very first frame (XOR'd with a fixed key), letting you decode the entire session. Following the attacker's steps leads you to an RDP bitmap cache, where bmc-tools reassembles screen tiles to reveal a MetaMask seed phrase — and draining the wallet to find the flag.

## Objective

Reproduce the documented solution for Tsuki's Rhythm Game and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Recon
- Extracting the PyInstaller Bundle
- Extracting the PyInstaller Bundle (command 2)
- Extracting the PyInstaller Bundle (command 3)

## Tools

python, file, wireshark, tshark, ghidra

## Phases

### recon: Initial Recon

The first instinct is to poke at the game binary. Running file TsukiRhythmGame.exe confirms it's a PyInstaller bundle — a Python application that's been packaged into a self-extracting Windows executable. PyInstaller bundles include the Python interpreter, all required packages, and the compiled .pyc bytecode files, all stuffed into a PE binary. This is great news for us: there are well-known tools to pull everything back out. Meanwhile, the .tsuki chart files are clearly not plaintext — they're

```bash
file TsukiRhythmGame.exe
# TsukiRhythmGame.exe: PE32+ executable (GUI) ... Python 3.11
```

### exfiltration: Extracting the PyInstaller Bundle

pyinstxtractor-ng is a tool that knows the internal layout of PyInstaller bundles and can extract everything out — including the compiled Python bytecode files (.pyc). Think of it like unzipping a very opinionated archive. This gives us a directory full of .pyc files. The one we care about is main.pyc — the game's main logic. .pyc files are compiled Python bytecode, which we need to decompile back to readable source. We used pycdc (a bytecode decompiler that handles Python 3.11): The decompiled

```bash
python3 pyinstxtractor-ng.py TsukiRhythmGame.exe
# Output: TsukiRhythmGame.exe_extracted/
```

**Expected:** gives us a directory full of .

### exfiltration: Extracting the PyInstaller Bundle (command 2)

pyinstxtractor-ng is a tool that knows the internal layout of PyInstaller bundles and can extract everything out — including the compiled Python bytecode files (.pyc). Think of it like unzipping a very opinionated archive. This gives us a directory full of .pyc files. The one we care about is main.pyc — the game's main logic. .pyc files are compiled Python bytecode, which we need to decompile back to readable source. We used pycdc (a bytecode decompiler that handles Python 3.11): The decompiled

```bash
pycdc main.pyc > /tmp/main_dec.py
```

**Expected:** gives us a directory full of .

### exfiltration: Extracting the PyInstaller Bundle (command 3)

pyinstxtractor-ng is a tool that knows the internal layout of PyInstaller bundles and can extract everything out — including the compiled Python bytecode files (.pyc). Think of it like unzipping a very opinionated archive. This gives us a directory full of .pyc files. The one we care about is main.pyc — the game's main logic. .pyc files are compiled Python bytecode, which we need to decompile back to readable source. We used pycdc (a bytecode decompiler that handles Python 3.11): The decompiled

```python
AES_KEY = b'TsukiRhythmKey!!'
AES_IV  = b'TsukiRhythmIV!!!'
```

**Expected:** gives us a directory full of .

### analysis: Carving Updater.exe from the PCAP

The pcap captures the HTTP download of Updater.exe. tshark can export HTTP objects directly: This gives us Updater.exe (MSVC C++, 64-bit Windows PE). We load it into Ghidra for static analysis.

```bash
tshark -r traffic.pcapng --export-objects http,./carve/
```

**Expected:** gives us Updater.

### analysis: The Clever Self-Defeating Twist

Here's where the challenge gets beautiful. Looking at the raw pcap TCP stream, the very first frame from the client is raw binary — not the dotted-number encoding. It's 18,432 bytes long. What is it? It's hh.exe, XOR'd with the repeating 4-byte key 1337c0de. The C2 implant uploads the book to the server at the start of the session so the server-side operator can decode future traffic! This is operationally necessary — the attacker's C2 server needs to know which exact version of hh.exe the victi

```python
# Recover hh.exe from the first C2 frame
raw = open('C2S_00_binary.bin', 'rb').read()  # first frame payload
key = b'\x13\x37\xc0\xde'
hh_exe = bytes(raw[i] ^ key[i % 4] for i in range(len(raw)))
open('book_true.bin', 'wb').write(hh_exe)
```

### exploitation: Decoding the Session

With hh.exe in hand, decoding each frame is straightforward. For each dotted-number frame: The decoded blob is KEY(16) || AES-CBC-ciphertext || IV(16). We strip the key and IV, decrypt the ciphertext, and get the plaintext command or response. One interesting detail from inspecting the book: only 248 of 256 possible byte values appear in hh.exe. The 8 missing values (including bytes like 0x9B, 0xA3, etc.) are always sent as negative literals. We verified this matches what we see in the pcap — ex

```python
def decode_nums(frame_bytes, book):
    nums = [int(x) for x in frame_bytes.decode('ascii').split('.') if x]
    return bytes(book[v] if v >= 0 else (-v) & 0xff for v in nums)
```

**Expected:** we see in the pcap — exactly 8 distinct negative numbers appear.

### analysis: What's in Cache0000.bin?

Opening Evidence.zip with that password gives us Cache0000.bin, a 48 MB file. Running file on it or checking the first 8 bytes: That's the magic header for a Windows RDP bitmap cache file. When you use Remote Desktop, Windows caches screen tiles locally so it doesn't have to re-transmit unchanged parts of the screen — it's a bandwidth optimization. These cached tiles can be extracted and reassembled to reconstruct what the RDP session displayed. The tool for this is bmc-tools: bmc-tools produces

```bash
bmc-tools -s Cache0000.bin -d /tmp/rdpcache/ -b
# Extracts 2943 tiles and generates a composite image
```

**Expected:** 52 44 50 38 62 6D 70 00  →  "RDP8bmp\x00"

### analysis: Reading the Seed

Most words are clearly visible. Two caused us trouble: Word 10 was partially obscured by an overlapping UI element. We could see enough letters to narrow it down to two candidates: emerge or merge. This is where BIP39 checksum validation saves the day. A BIP39 seed phrase isn't just 12 random words — the last word encodes a checksum that validates the phrase. We test both candidates: merge it is. The full seed phrase: labor trophy emerge material divorce input faint bench cricket merge sunset cr

```python
from mnemonic import Mnemonic
mnemo = Mnemonic("english")
candidates = [
    "labor trophy emerge material divorce input faint bench cricket emerge sunset cream",
    "labor trophy emerge material divorce input faint bench cricket merge sunset cream",
]
for phrase in candidates:
    print(phrase.split()[9], "valid:", mnemo.check(phrase))
# emerge  valid: False
# merge   valid: True
```

### analysis: Deriving the ETH Address

BIP39 seeds generate wallets via a derivation path. MetaMask uses the standard Ethereum path m/44'/60'/0'/0/0 for the first account: That's the answer to Q11 — and submitting it releases the flag.

```python
from eth_account import Account
Account.enable_unaudited_hdwallet_features()
acct = Account.from_mnemonic(
    "labor trophy emerge material divorce input faint bench cricket merge sunset cream",
    account_path="m/44'/60'/0'/0/0"
)
print(acct.address)
# 0x27A2481a2D840C64c1f6a99842E1A63A1586237e
```

### analysis: Running It

Submitting Q11 to the challenge server:

**Expected:** [Q11] What is the ETH address?
> 0x27A2481a2D840C64c1f6a99842E1A63A1586237e

Congratulations! Here is your flag:
<REDACTED_FLAG>

## Lessons Learned

- The most elegant (and self-defeating) design choice in this challenge is that the C2 client uploads hh.exe to the server at session start.
- This is actually realistic — a real attacker's server needs to know the victim's exact file to decode responses.
- But it means the "secret" book is sitting in the pcap in plaintext (just XOR'd), handing it directly to a forensic analyst.
- Always check the first few frames of a C2 session for key material.
- PyInstaller is not obfuscation.
- Bundling Python into an EXE doesn't hide the source code.

## Source

- Repository: `hax1ng/r3ctf-2026-writeups`
- Path: `forensics/Tsukis-Rhythm-Game.md`
- Commit: `9fba9f3c4edbdf007c3b05ae0144795728fbf69e`
- URL: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/forensics/Tsukis-Rhythm-Game.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
