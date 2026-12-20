# Vault 0037 : Crypto · VH4K Feistel8 + AES-KW + AES-CBC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E62280EE3C5A34A7`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: crypto/vault0037.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/crypto/vault0037.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

Le handout contient master.key, vault-0037.enc et un binaire vault-tool qui expose des commandes info et verify mais pas de déchiffrement. Le crypto est présent dans le binaire sous forme de fonctions non référencées : Feistel8 pour dériver la KEK depuis la master key, AES-KW (RFC 3394) pour déchiffrer la CEK, puis AES-CBC-256 pour le plaintext final.

## Concept

Le handout contient master.key, vault-0037.enc et un binaire vault-tool qui expose des commandes info et verify mais pas de déchiffrement. Le crypto est présent dans le binaire sous forme de fonctions non référencées : Feistel8 pour dériver la KEK depuis la master key, AES-KW (RFC 3394) pour déchiffrer la CEK, puis AES-CBC-256 pour le plaintext final.

## Objective

Reproduce the documented solution for Vault 0037 : Crypto · VH4K Feistel8 + AES-KW + AES-CBC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reverse du schéma
- Reverse du schéma (command 2)
- Reverse du schéma (command 3)

## Tools

python, objdump, pycryptodome

## Phases

### analysis: Reverse du schéma

Feistel8 → KEK La fonction feistel8_derive dans le binaire applique 8 tours sur 16 octets avec la master key comme matériel de ronde et le salt comme bloc d'entrée. Une S-box est compilée en dur dans le binaire (récupérée via objdump). La KEK fait 32 bytes (deux blocs Feistel concaténés). AES-KW → CEK Les 40 octets à l'offset 0x40 sont une CEK de 32 bytes encapsulée selon RFC 3394 avec la KEK. pycryptodome implémente AES-KW nativement : AES-CBC-256 → plaintext Le plaintext est un archive tar.gz.

```python
from Crypto.Cipher import AES

kek = feistel8_derive(master_key, salt)
cek = AES.new(kek, AES.MODE_SIV).decrypt_and_verify(wrapped[:32], wrapped[32:40])
# ou via Crypto.Protocol.RFC3394
```

### analysis: Reverse du schéma (command 2)

Feistel8 → KEK La fonction feistel8_derive dans le binaire applique 8 tours sur 16 octets avec la master key comme matériel de ronde et le salt comme bloc d'entrée. Une S-box est compilée en dur dans le binaire (récupérée via objdump). La KEK fait 32 bytes (deux blocs Feistel concaténés). AES-KW → CEK Les 40 octets à l'offset 0x40 sont une CEK de 32 bytes encapsulée selon RFC 3394 avec la KEK. pycryptodome implémente AES-KW nativement : AES-CBC-256 → plaintext Le plaintext est un archive tar.gz.

```python
cipher = AES.new(cek, AES.MODE_CBC, iv)
pt_gz = cipher.decrypt(ciphertext)
```

### analysis: Reverse du schéma (command 3)

Feistel8 → KEK La fonction feistel8_derive dans le binaire applique 8 tours sur 16 octets avec la master key comme matériel de ronde et le salt comme bloc d'entrée. Une S-box est compilée en dur dans le binaire (récupérée via objdump). La KEK fait 32 bytes (deux blocs Feistel concaténés). AES-KW → CEK Les 40 octets à l'offset 0x40 sont une CEK de 32 bytes encapsulée selon RFC 3394 avec la KEK. pycryptodome implémente AES-KW nativement : AES-CBC-256 → plaintext Le plaintext est un archive tar.gz.

```bash
python3 -c "import gzip,io; open('out.tar','wb').write(gzip.decompress(pt_gz))"
tar xf out.tar
cat ACCESS_TOKEN
```

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `crypto/vault0037.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/crypto/vault0037.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
