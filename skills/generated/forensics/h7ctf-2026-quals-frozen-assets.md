---
id: h7ctf-2026-quals-frozen-assets
name: H7CTF 2026 Quals — Frozen Assets
description: # Frozen Assets **Category:** Forensics · **Difficulty:** Insane · **Points:** 1000 **Flag:** `<REDACTED_FLAG>` ## Challenge Description > DESKTOP-M-HALE keeps the finance team's books, and overnight every file on its E: drive > turned to expensive noise. Security pulled a full image of the box while it was still warm. > > Whatever froze the assets left a copy of itself behind. Rude of it, and useful to you. Author: abu ## Overview / TL;DR A finance workstation got ransomwared, and incident response handed us a triage export. The twist: the endpoint AV (Avast) *quarantined* the ransomware bina
category: forensics
triggers: [frozen assets, challenge description, overview tl dr, initial analysis, the vulnerability core concept, exploitation, key takeaways, h7ctf, quals, frozen]
tools: [Python]
artifacts: [.zip, .txt, .xml, .db]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: forensics-tech-frozen-assets-52d7dd4b
source_type: technique
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# H7CTF 2026 Quals — Frozen Assets

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `forensics-tech-frozen-assets-52d7dd4b.json` (`TECH-5D02C5EEF0EDFA1C`)
**Source validation:** `imported`

## When to use

- Frozen Assets
- Challenge Description
- Overview / TL;DR
- Initial Analysis
- The Vulnerability / Core Concept
- Exploitation
- Key Takeaways

## Steps

### 1. Challenge Description

> DESKTOP-M-HALE keeps the finance team's books, and overnight every file on its E: drive > turned to expensive noise. Security pulled a full image of the box while it was still warm. > > Whatever froze the assets left a copy of itself behind. Rude of it, and useful to you. Author: abu

**Expected:** Produce the intermediate result or answer described here.

### 2. Overview / TL;DR

A finance workstation got ransomwared, and incident response handed us a triage export. The twist: the endpoint AV (Avast) *quarantined* the ransomware binary before it could fully run — so a copy of the malware itself is sitting encrypted in Avast's own "chest" (its quarantine vault) right there in the triage data. Decrypt the chest, pull the ransomware sample back out, statically reverse its crypto routine (no execution needed), and use what we learn to decrypt every file it touched on the E: drive.

**Expected:** Produce the intermediate result or answer described here.

### 3. Initial Analysis

The handout (`IR-DESKTOP-M-HALE.zip`) was a triage export containing: - An `E:\` directory full of `*.enc` files (the finance team's encrypted documents) sitting next to their original filenames. - A `READ_ME.txt` noting: *"User reports files on E: are encrypted. Avast quarantined something before it ran. Recover the E: files."* - `ProgramData\Avast Software\Avast\chest\` — Avast's quarantine store, containing `index.xml` (a manifest of quarantined items) and a `$VAULT\vault.db` file. - `Program Files\Avast Software\Avast\aswntsqlite.dll` — Avast's own SQLite wrapper library, shipped right there in the triage export. `index.xml` lists two quarantined items: a generic heuristic hit (`setup_helper.tmp`, flagged `Win32:Evo-gen`) and, more interestingly, a file originally named `ProtonVPN_x64final.exe`, flagged `Win32:RansomX-gen [Ransom]`. That's our suspect — a fake VPN installer that was actually the ransomware dropper, caught and quarantined by Avast before it could finish. The catch: 

**Expected:** Produce the intermediate result or answer described here.

### 4. The Vulnerability / Core Concept

Two separate "the attacker/tool left evidence of itself behind" tricks stack here: **1. Known-plaintext attack to locate the XOR key.** Every valid SQLite database starts with the fixed 16-byte magic string `SQLite format 3\0`. If `vault.db`'s first 16 bytes are the *ciphertext* of that known plaintext, XOR-ing ciphertext against plaintext recovers the first 16 bytes of the actual XOR key — a textbook known-plaintext attack. Search for that 16-byte fragment inside `aswntsqlite.dll`, and (assuming the fragment is unique, which we verify) its location tells us exactly where the full 16 KiB repeating key lives in the DLL. **2. Static recovery of the ransomware's own encryption key.** The ransomware sample recovered from the chest doesn't need to be executed to learn what key it used. Disassembling its `main` routine reveals the classic (and classically weak) Windows CryptoAPI sequence: `CryptCreateHash(CALG_MD5)` → `CryptHashData(..., cbData=0)` → `CryptDeriveKey(CALG_AES_128)`, with the 

**Expected:** Produce the intermediate result or answer described here.

### 5. Exploitation

All of this is automated in `solve.py` — it never executes the recovered Windows binary, it only disassembles/analyzes it statically and then applies pure Python crypto. At a high level: 1. **Recover the chest XOR key.** Read `vault.db`'s first 16 bytes, XOR against the known SQLite header (`SQLite format 3\0`), and search for that 16-byte fragment inside `aswntsqlite.dll`. The match location marks the start of the embedded 16 KiB key: 2. **Decrypt the vault.** XOR the entire `vault.db` against the repeating 16 KiB key, then confirm it's a healthy SQLite database with `PRAGMA integrity_check`. 3. **Pull the quarantined sample out of Avast's chest schema.** The chest database stores quarantined file contents split across `vault` (metadata), `crossRef`, and `stream` (the actual bytes) tables — a simple three-way join reassembles the original file, here `ProtonVPN_x64final.exe` (153,282 bytes), exactly as index.xml had already hinted. 4. **Derive the ransomware's AES key without running i

```python
sqlite_header = b'SQLite format 3\x00'
   key_prefix = bytes(a ^ b for a, b in zip(vault[:16], sqlite_header))
   key_start = dll.find(key_prefix)
   assert key_start >= 0 and dll.find(key_prefix, key_start + 1) < 0  # must be unique
   vault_key = dll[key_start:key_start + 16384]
   

   aes_key = hashlib.md5(b'').digest()
   # d41d8cd98f00b204e9800998ecf8427e
   

   plaintext = unpad(AES.new(aes_key, AES.MODE_CBC, iv=bytes(16)).decrypt(ciphertext), 16)
```

**Expected:** Produce the intermediate result or answer described here.

### 6. Key Takeaways

- AV quarantine stores ("chests") are not inert — if the vault format is known (or reverse-engineerable) and the vendor's own DLL ships the key material right next to it, you can recover whatever was quarantined, including live malware samples, straight from a triage export. - A known-plaintext attack doesn't require fancy tooling: if you know *any* fixed bytes the plaintext must start with (a magic number, a header), you can recover that much of an XOR key immediately and then hunt for where it lives. - Never assume you need to execute a malware sample to learn its key schedule. Static disassembly of the CryptoAPI call sequence (`CryptCreateHash` → `CryptHashData` → `CryptDeriveKey`) tells you the exact hash algorithm, input, and derived cipher/mode — often enough to fully reconstruct the key without ever letting the binary run. - `CryptHashData` called with zero-length input is a huge tell: it means the "key material" is just `HASH("")`, a constant, not anything secret or victim-spec

**Expected:** Produce the intermediate result or answer described here.

## Placeholders to review

`MODE_CBC`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
