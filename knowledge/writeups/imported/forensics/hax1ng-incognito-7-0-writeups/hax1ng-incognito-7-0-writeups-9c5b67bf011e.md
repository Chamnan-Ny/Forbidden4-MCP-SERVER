# Dead OS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-797B46209894EA6C`
> Repository: hax1ng/Incognito-7.0-Writeups
> Original path: forensics/Dead_OS/writeup.md
> Source: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/forensics/Dead_OS/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

A 20 GB Windows VHD with a tampered MBR hides a base64-encoded AES ciphertext right in the bootloader error string. A password-protected zip buried deep in AppData holds the AES key — crack the zip with rockyou, decrypt the MBR blob, get the flag.

## Concept

Reproduce the documented solution for Dead OS and recover the flag.

## Objective

Reproduce the documented solution for Dead OS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 8/8 snippets parsed; none executed.

## Indicators

- Initial Recon
- Initial Recon (command 2)
- Initial Recon (command 3)
- The Hidden Vault

## Tools

python, strings, file, john, sleuthkit, pycryptodome

## Phases

### recon: Initial Recon

With a 20 GB disk image, the first instinct is to not open it in a hex editor and cry. Instead, we start cheap: And this immediately hands us something weird. The file command parses the MBR of VHD images and prints the bootloader text — and here it prints something that should NOT be in a bootloader: That's not a coincidence. iumuhAh5x1NWNh6Twkk9xDn0ZwlKn3yJ7C4FVZ1z/PY= is 44 characters of base64, which decodes to exactly 32 bytes. It was stitched right into the middle of the "Missing operating

```bash
file Dead_OS.vhd
```

### recon: Initial Recon (command 2)

With a 20 GB disk image, the first instinct is to not open it in a hex editor and cry. Instead, we start cheap: And this immediately hands us something weird. The file command parses the MBR of VHD images and prints the bootloader text — and here it prints something that should NOT be in a bootloader: That's not a coincidence. iumuhAh5x1NWNh6Twkk9xDn0ZwlKn3yJ7C4FVZ1z/PY= is 44 characters of base64, which decodes to exactly 32 bytes. It was stitched right into the middle of the "Missing operating

Documented artifact:
iumuhAh5x1NWNh6Twkk9xDn0ZwlKn3yJ7C4FVZ1z/PY=ing system

### recon: Initial Recon (command 3)

With a 20 GB disk image, the first instinct is to not open it in a hex editor and cry. Instead, we start cheap: And this immediately hands us something weird. The file command parses the MBR of VHD images and prints the bootloader text — and here it prints something that should NOT be in a bootloader: That's not a coincidence. iumuhAh5x1NWNh6Twkk9xDn0ZwlKn3yJ7C4FVZ1z/PY= is 44 characters of base64, which decodes to exactly 32 bytes. It was stitched right into the middle of the "Missing operating

```bash
mmls Dead_OS.vhd
```

### analysis: The Hidden Vault

We list the NTFS filesystem using The Sleuth Kit's fls — this lets us enumerate files without mounting the image: The offset 104448 is the sector start of the NTFS partition (from mmls output) converted to sectors. Buried in the output: There it is — the "hidden vault". A second breadcrumb confirms it: HiddenApp.lnk exists in the user's Recent shortcuts, meaning someone actually opened it. We extract the zip using icat — another Sleuth Kit tool that reads a file by its inode number directly from

```bash
fls -o 104448 -r Dead_OS.vhd
```

**Expected:** r/r 109998-128-1:   Users/You/AppData/Roaming/HiddenApp/key.zip

### analysis: The Hidden Vault (command 2)

We list the NTFS filesystem using The Sleuth Kit's fls — this lets us enumerate files without mounting the image: The offset 104448 is the sector start of the NTFS partition (from mmls output) converted to sectors. Buried in the output: There it is — the "hidden vault". A second breadcrumb confirms it: HiddenApp.lnk exists in the user's Recent shortcuts, meaning someone actually opened it. We extract the zip using icat — another Sleuth Kit tool that reads a file by its inode number directly from

```bash
icat -o 104448 Dead_OS.vhd 109998-128-1 > key.zip
```

**Expected:** r/r 109998-128-1:   Users/You/AppData/Roaming/HiddenApp/key.zip

### analysis: The Lock

ZipCrypto (the old-style zip encryption) is weak in specific ways. We tried the obvious passwords first — password, HiddenApp, incognito, and the base64 string from the MBR itself. All wrong. We also tried a bkcrack plaintext attack — bkcrack is a tool that can crack ZipCrypto if you know some of the plaintext inside the zip. Our hypothesis: maybe the MBR blob decodes to the plaintext of key.txt. We fed the 32 decoded bytes from the MBR to bkcrack as "known plaintext". It ran for about 5 minutes

```bash
zip2john key.zip > key.hash
john --wordlist=/usr/share/wordlists/rockyou.txt key.hash
```

**Expected:** Passw0rd123      (key.zip/key.txt)

### exploitation: Building the Exploit

With the password in hand: Exactly 32 bytes. That's an AES-256 key. The pieces snap into place: the MBR blob is AES-256 ciphertext, and key.txt is the key. Now we just need to pick the right AES mode. The ciphertext is exactly one 32-byte block, which rules out anything that needs multiple blocks to make sense (like CBC chaining). ECB (Electronic Codebook) mode — the simplest mode, where each block is encrypted independently — is the obvious first try. Here's the full decrypt: The .rstrip(b"\x01

```bash
unzip -P 'Passw0rd123' key.zip
cat key.txt
# ThisIsA32ByteKeyForAES256!!12345
```

### exploitation: Building the Exploit (command 2)

With the password in hand: Exactly 32 bytes. That's an AES-256 key. The pieces snap into place: the MBR blob is AES-256 ciphertext, and key.txt is the key. Now we just need to pick the right AES mode. The ciphertext is exactly one 32-byte block, which rules out anything that needs multiple blocks to make sense (like CBC chaining). ECB (Electronic Codebook) mode — the simplest mode, where each block is encrypted independently — is the obvious first try. Here's the full decrypt: The .rstrip(b"\x01

```python
from Crypto.Cipher import AES
import base64

ct = base64.b64decode("iumuhAh5x1NWNh6Twkk9xDn0ZwlKn3yJ7C4FVZ1z/PY=")
key = b"ThisIsA32ByteKeyForAES256!!12345"
pt = AES.new(key, AES.MODE_ECB).decrypt(ct)
print(pt.rstrip(b"\x01").decode())
```

### analysis: Running It

There's the flag. The OS was dead. We revived it.

```bash
python3 solve.py
```

## Lessons Learned

- file on a disk image is free and fast. The file command parses MBR text and will literally print embedded strings for you. This one printed the base64 ciphertext directly to the terminal. Always start here.
- The classic CTF forensics loop: find the clue (MBR blob) → find the artifact (HiddenApp/key.zip) → crack the weak lock (ZipCrypto + rockyou) → use the strong key (AES-256) → profit. Each step gates the next.
- fls + icat > mounting. Mounting a 20 GB VHD in WSL/Kali is a pain. Sleuth Kit's fls and icat let you enumerate and extract files directly from the image at the partition offset without any mounting gymnastics.
- Try ECB first for single-block ciphertexts. One block = ECB is probably right. CBC needs at least two blocks to be meaningfully different from ECB.
- Dictionary attack before clever cryptanalysis. ZipCrypto has real weaknesses (bkcrack is legitimate), but rockyou + john takes 1 second. Always exhaust the cheap options first.

## Source

- Repository: `hax1ng/Incognito-7.0-Writeups`
- Path: `forensics/Dead_OS/writeup.md`
- Commit: `a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c`
- URL: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/forensics/Dead_OS/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
