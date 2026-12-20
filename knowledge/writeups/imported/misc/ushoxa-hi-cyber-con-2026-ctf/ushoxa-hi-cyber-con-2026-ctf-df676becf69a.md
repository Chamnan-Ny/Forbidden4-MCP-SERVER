# C3 Vault

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FEF24F6FE591B920`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: hardware/C3 Vault/C3 Vault.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/hardware/C3%20Vault/C3%20Vault.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The archive supplies an ESP32-C3 flash image and an eFuse readout from a deliberately insecure laboratory fixture. The flash stores enrollment credentials. The flag exists only on the live challenge service. Archive SHA-256: The recovery note warns that a stale enrollment namespace can survive migration. Recovering a credential is not enough; it must be the current one.

## Concept

The archive supplies an ESP32-C3 flash image and an eFuse readout from a deliberately insecure laboratory fixture. The flash stores enrollment credentials. The flag exists only on the live challenge service. Archive SHA-256: The recovery note warns that a stale enrollment namespace can survive migration. Recovering a credential is not enough; it must be the current one.

## Objective

Reproduce the documented solution for C3 Vault and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Decrypt the flash
- Recover the current enrollment record
- Answer the service's fresh challenge
- Answer the service's fresh challenge (command 2)

## Tools

python, strings, file

## Phases

### exploitation: Decrypt the flash

The saved decoder takes 32 candidate key bytes from efuse_read.bin[0x70:0x90], tries the recorded and reversed byte order, and checks the partition-table magic at flash offset 0x8000. For this fixture, flash decryption operates in 128-byte units using AES-XTS. The tweak is the four-byte little-endian physical address followed by twelve zero bytes. The input and output unit bytes are reversed around the XTS operation: The correct candidate produces partition-table magic aa 50. That structural che

```python
tweak = address.to_bytes(4, "little") + bytes(12)
decryptor = Cipher(algorithms.AES(key), modes.XTS(tweak)).decryptor()
plaintext_unit = decryptor.update(ciphertext_unit[::-1])[::-1]
```

**Expected:** output unit bytes are reversed around the XTS operation: The correct candidate produces partition-table magic aa 50.

### exploitation: Recover the current enrollment record

The decrypted image contains the 64-byte NVS encryption key at 0xf000. The NVS partition begins at 0x9000. NVS entries require their own XTS processing. The script reads the entry-state bitmap and decrypts occupied 32-byte entries from the original flash bytes. Here the tweak is the entry offset relative to the NVS partition, encoded as a 16-byte little-endian integer. It is different from the physical-address tweak used for flash encryption. Inspection recovered the current device ID, seed, and

**Expected:** device = ee0315f3953aad298d7f3f43973ad618
seed   = 826e4e9e65c0ce89f413b7c291bb7e84185c64d4ec8769805227253b985083c5
epoch  = 7

### analysis: Answer the service's fresh challenge

Derive the device key: The original session connected over TLS to the challenge instance on port 1337. Its banner supplied a 32-byte hexadecimal challenge. Compute: Send auth followed by the 64 hexadecimal characters and a newline. Preserve both domain-separation strings, their terminating zero bytes, the byte order of the epoch, and the ordering of nonce and device ID. The server returned:

```python
key = hmac.new(
    seed,
    b"c3-vault/device-key/v2\0" + device + struct.pack("<I", 7),
    hashlib.sha256,
).digest()
```

**Expected:** VAULT OPENED
<REDACTED_FLAG>

### analysis: Answer the service's fresh challenge (command 2)

Derive the device key: The original session connected over TLS to the challenge instance on port 1337. Its banner supplied a 32-byte hexadecimal challenge. Compute: Send auth followed by the 64 hexadecimal characters and a newline. Preserve both domain-separation strings, their terminating zero bytes, the byte order of the epoch, and the ordering of nonce and device ID. The server returned:

```python
response = hmac.new(
    key,
    b"C3VAULT-AUTH-V2\0" + nonce + device,
    hashlib.sha256,
).hexdigest()
```

**Expected:** VAULT OPENED
<REDACTED_FLAG>

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `hardware/C3 Vault/C3 Vault.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/hardware/C3%20Vault/C3%20Vault.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
