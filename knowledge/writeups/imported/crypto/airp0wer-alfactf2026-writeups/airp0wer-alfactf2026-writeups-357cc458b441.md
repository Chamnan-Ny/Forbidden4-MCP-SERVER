# Учёт провизии

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D763542BAE9B5935`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: provision/README.md
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/provision/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

В бэкруме аутдор-хаба, где по ночам собирают рюкзаки к первым электричкам за город, на стене до сих пор висит старый терминал учёта провизии. Через него когда-то списывали батончики, дрипы, изотоник и пакеты с сублиматами. Терминал собран из складской панели, зелёных светодиодов и очень плохих инженерных решений: снаружи — тёмный пластик и толстенный экран, внутри — эксель. Разберитесь, как получить доступ к неограниченным батончикам. Терминал учёта провизии: docs.google.com/spreadsheets/d/1LDAeCB7-vl7IhpZFvCsZCB1Sdn59m5wsccmAsTOftcA/edit

## Concept

В бэкруме аутдор-хаба, где по ночам собирают рюкзаки к первым электричкам за город, на стене до сих пор висит старый терминал учёта провизии. Через него когда-то списывали батончики, дрипы, изотоник и пакеты с сублиматами. Терминал собран из складской панели, зелёных светодиодов и очень плохих инженерных решений: снаружи — тёмный пластик и толстенный экран, внутри — эксель. Разберитесь, как получить доступ к неограниченным батончикам. Терминал учёта провизии: docs.google.com/spreadsheets/d/1LDAeCB7-vl7IhpZFvCsZCB1Sdn59m5wsccmAsTOftcA/edit

## Objective

Reproduce the documented solution for Учёт провизии and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Этап 1. Реверс валидации пароля (s1)
- Этап 2. Реверс рендеринга флага (s2 → s3)

## Tools

python, git, z3

## Phases

### analysis: Этап 1. Реверс валидации пароля (s1)

Все вычисления ведутся mod 251. Входные данные: вектор x[0..7] — ASCII-коды символов пароля, ограниченные [97, 122]. Три раунда «свёртки»: Целевой вектор: s1!A18:H18 = [92, 97, 27, 240, 199, 80, 217, 23]. Ключевое наблюдение: b6, c6, d6 — скалярные значения, линейные в x. Умножение «(линейное в x) × (константный вектор)» остаётся линейным. Значит вся система y12 = M_total · x + c_total mod 251 — обычная линейная система 8×8 над полем F₂₅₁. Решается Gaussian elimination за миллисекунды. Пароль: x

Documented artifact:
y8[k]  = (M1 · x + e1)[k]  mod 251
         M1 = s1!O30:V37,  e1 = s1!E30:L30

y10[k] = (M2a · y8 + M2b · x + e2)[k]  mod 251
         M2a = s1!X30:AE37,  M2b = s1!AG30:AN37,  e2 = s1!E31:L31

y12[k] = (M3a · y10 + M3b · y8 + b6 · v34 + c6 · v35 + d6 · v36 + e3)[k]  mod 251
         M3a = s1!AP30:AW37,  M3b = s1!AY30:BF37
         v34 = s1!E34:L34,  v35 = s1!E35:L35,  v36 = s1!E36:L36
         b6 = (m_b6 · x) mod 251  (m_b6 = s1!E40:L40, аналогично c6, d6)
         e3 = s1!E32:L32

### analysis: Этап 2. Реверс рендеринга флага (s2 → s3)

s2!B4:E4 упаковывает 8 байт пароля в 4×16-битных слова: B4 = ord(x[0]) + 256·ord(x[1]) и т.д. s2!{F,G,B,C,D,E}{r} для r ∈ [6, 70] — детерминированный PRG, 65 итераций, на каждой 4 байта выходного потока: где n — номер итерации (A6=0 ... A70=64). 65×4 = 260 байт стрима → s3!B2:B261. s3!P2:Y27 = BITXOR(s3!D2:M27, s3!B2:B261) — 26×10 байт plaintext.

Documented artifact:
F  = (((B>3)) + (D ^ (E>2)) + (E ^ (B>8)&0xFF, D'&0xFF, (E'>>8)&0xFF]

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `provision/README.md`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/provision/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
