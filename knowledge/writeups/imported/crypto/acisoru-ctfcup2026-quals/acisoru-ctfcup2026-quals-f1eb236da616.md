# Weird RSA | crypto, beginner

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-327745633B7FD632`
> Repository: acisoru/ctfcup2026-quals
> Original path: crypto/weird-rsa/README.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/crypto/weird-rsa/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

Только public/weird-rsa.tar.gz. Внутри: chall.sage — скрипт шифрования; output.txt — открытые параметры p, e, N, c.

## Concept

Только public/weird-rsa.tar.gz. Внутри: chall.sage — скрипт шифрования; output.txt — открытые параметры p, e, N, c.

## Objective

Reproduce the documented solution for Weird RSA | crypto, beginner and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Решение

## Tools

sage

## Phases

### analysis: Решение

1. Факторизуем модуль: $N = P \cdot Q$. 2. Считаем аналог функции Эйлера — количество обратимых элементов кольца $R / (N) \cong \mathbb{F}_{257^{58}} \times \mathbb{F}_{257^{59}}$: $$\varphi(N) = (257^{58} - 1)\,(257^{59} - 1).$$ 3. Находим приватную экспоненту $d = e^{-1} \bmod \varphi(N)$. 4. Расшифровываем $m = c^d \bmod N$ и читаем коэффициенты $m$ как байты флага. Код решения — solve/solve.sage.

**Expected:** > cd solve && cp ../src/output.txt . && sage solve.sage
factor degrees: [58, 59]
<REDACTED_FLAG>

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `crypto/weird-rsa/README.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/crypto/weird-rsa/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
