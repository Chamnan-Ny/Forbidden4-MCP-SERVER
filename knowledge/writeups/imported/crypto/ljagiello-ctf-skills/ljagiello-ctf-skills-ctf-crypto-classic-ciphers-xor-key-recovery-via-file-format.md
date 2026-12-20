# CTF Crypto - Classic Ciphers - XOR Key Recovery via File Format Headers (MetaCTF Flash 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4EEADF9AEAF34711`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/classic-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#xor-key-recovery-via-file-format-headers-metactf-flash-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(In The Door): A file claims to be a known format (e.g., PDF, PNG, ZIP) but file reports it as "data". The file has been XOR-encrypted with a repeating key. Recover the key by XOR-ing the encrypted bytes against the expected file format header, then extend the key using known structural elements at the end of the file.

## Concept

Apply the documented XOR Key Recovery via File Format Headers (MetaCTF Flash 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented XOR Key Recovery via File Format Headers (MetaCTF Flash 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (In The Door): A file claims to be a known format (e.g., PDF, PNG, ZIP) but file reports it as "data". The file has been XOR-encrypted with a repeating key. Recover the key by XOR-
- XOR Key Recovery via File Format Headers (MetaCTF Flash 2026)

## Tools

python, file

## Phases

### analysis: Recognize XOR Key Recovery via File Format Headers (MetaCTF Flash 2026)

(In The Door): A file claims to be a known format (e.g., PDF, PNG, ZIP) but file reports it as "data". The file has been XOR-encrypted with a repeating key. Recover the key by XOR-ing the encrypted bytes against the expected file format header, then extend the key using known structural elements at the end of the file.

### exploitation: XOR Key Recovery via File Format Headers (MetaCTF Flash 2026)

Apply the documented xor key recovery via file format headers (metactf flash 2026) technique with challenge-specific parameters and inspect the result.

```python
# Step 1: XOR first bytes against expected header to derive key start
encrypted = open('encrypted.pdf', 'rb').read()

# PDF files always start with %PDF-1.
expected_header = b'%PDF-1.'
key_start = bytes(a ^ b for a, b in zip(encrypted[:len(expected_header)], expected_header))
print(f"Key prefix: {key_start}")  # e.g., b'h4ck4ll'

# Step 2: Extend key using known trailer structures
# PDF files end with %%EOF (possibly followed by newline)
# Try known trailer patterns at the end of the file
pdf_trailers = [b'%%EOF\n', b'%%EOF\r\n', b'%%EOF']
for trailer in pdf_trailers:
    tail = encrypted[-len(trailer):]
    key_tail = bytes(a ^ b for a, b in zip(tail, trailer))
    print(f"Key tail candidate: {key_tail}")

# Step 3: Once key length is known, combine fragments
# Common structures to anchor: 'startxref', 'trailer', 'endobj'
key = b'h4ck4llth3cryp70'  # 16-byte repeating key
key_len = len(key)

# Step 4: Decrypt entire file
decrypted = bytes(encrypted[i] ^ key[i % key_len] for i in range(len(encrypted)))
with open('decrypted.pdf', 'wb') as f:
    f.write(decrypted)

# Verify
import subprocess
result = subprocess.run(['file', 'decrypted.pdf'], capture_output=True, text=True)
print(result.stdout)  # Should show: PDF document
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/classic-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#xor-key-recovery-via-file-format-headers-metactf-flash-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
