# crpto 200 xorcrypter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-852CE7C17B7A3004`
> Repository: p4-team/ctf
> Original path: 2015-10-22-ekoparty/crpto_200_xorcrypter/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-22-ekoparty/crpto_200_xorcrypter/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2015 10 22 Ekoparty
**Difficulty:** 

## Description

Description: The state of art on encryption, can you defeat it? CjBPewYGc2gdD3RpMRNfdDcQX3UGGmhpBxZhYhFlfQA=

## Concept

Description: The state of art on encryption, can you defeat it? CjBPewYGc2gdD3RpMRNfdDcQX3UGGmhpBxZhYhFlfQA=

## Objective

Reproduce the documented solution for crpto 200 xorcrypter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL
- ENG version

## Tools

python

## Phases

### analysis: PL

ENG Cały kod szyfrujący jest tutaj. Szyfrowanie jest bardzo proste, aż dziwne że zadanie było za 200 punktów. Szyfrowanie polega na podzieleniu wejściowego tekstu na 4 bajtowe kawałki (po dodaniu paddingu jeśli to konieczne, aby rozmiar wejścia był wielokrotnością 4 bajtów), rzutowanie ich na inta a następnie wykonywana jest operacja X xor X >>16. Jeśli oznaczymy kolejnymi literami bajty tego inta uzyskujemy: ABCD ^ ABCD >> 16 = ABCD ^ 00AB = (A^0)(B^0)(C^A)(D^B) = AB(C^A)(D^B) Jak widać dwa pie

```python
data = "CjBPewYGc2gdD3RpMRNfdDcQX3UGGmhpBxZhYhFlfQA="
decoded = base64.b64decode(data)
blocks = struct.unpack("I" * (len(decoded) / 4), decoded)
output = ''
for block in blocks:
	bytes = map(ord, struct.pack("I", block))
	result = [bytes[0] ^ bytes[2], bytes[1] ^ bytes[3],  bytes[2], bytes[3]]
	output += "".join(map(chr, result))
print(output)
```

### analysis: ENG version

Cipher code is here. The cipher is actually very simple, it was very strange that the task was worth 200 point. The cipher splits the input text in 4 byte blocks (after adding padding if necessary so that the input is a multiply of 4 bytes), casting each block to integer and the performing X xor X >>16. If we mark each byte of the single block with consecutive alphabet letters we get: ABCD ^ ABCD >> 16 = ABCD ^ 00AB = (A^0)(B^0)(C^A)(D^B) = AB(C^A)(D^B) As can be noticed, first two bytes are unc

```python
data = "CjBPewYGc2gdD3RpMRNfdDcQX3UGGmhpBxZhYhFlfQA="
decoded = base64.b64decode(data)
blocks = struct.unpack("I" * (len(decoded) / 4), decoded)
output = ''
for block in blocks:
	bytes = map(ord, struct.pack("I", block))
	result = [bytes[0] ^ bytes[2], bytes[1] ^ bytes[3],  bytes[2], bytes[3]]
	output += "".join(map(chr, result))
print(output)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2015-10-22-ekoparty/crpto_200_xorcrypter/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-22-ekoparty/crpto_200_xorcrypter/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
