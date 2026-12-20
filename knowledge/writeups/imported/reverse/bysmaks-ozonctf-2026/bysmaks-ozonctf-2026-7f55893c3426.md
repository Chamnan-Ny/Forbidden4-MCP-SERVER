# SEOT Yogurt Storage Solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-28C7AFE7CA326FF3`
> Repository: bysmaks/OzonCTF-2026
> Original path: reverse/SEOT_Storage/solve/solve.md
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/reverse/SEOT_Storage/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

Password: i do not love yogurt i adore it Финальная версия таска состоит из одного основного бинаря: seot_storage. Он печатает баннер, показывает ASCII art, даёт 10 секунд на голосовой ввод, после чего прогоняет распознанную фразу через arm64 verifier с nanomites. Если фраза верная, бинарь сначала произносит: Congrats, yogurt master. I have a message for you! а затем диктует флаг по символам. В таске есть три важные части: 1. speech-to-text обвязка 2. слабый anti-VM 3. основной verifier в src/verifier/OZVerifierCore.m Ключевая логика находится в verifier: 8 nanomite-site функций на arm64 SIGTRAP handler 8 relation-checks вместо прямого strcmp encrypted flag blob ключ расшифровки, который соб

## Concept

Password: i do not love yogurt i adore it Финальная версия таска состоит из одного основного бинаря: seot_storage. Он печатает баннер, показывает ASCII art, даёт 10 секунд на голосовой ввод, после чего прогоняет распознанную фразу через arm64 verifier с nanomites. Если фраза верная, бинарь сначала произносит: Congrats, yogurt master. I have a message for you! а затем диктует флаг по символам. В таске есть три важные части: 1. speech-to-text обвязка 2. слабый anti-VM 3. основной verifier в src/verifier/OZVerifierCore.m Ключевая логика находится в verifier: 8 nanomite-site функций на arm64 SIGTRAP handler 8 relation-checks вместо прямого strcmp encrypted flag blob ключ расшифровки, который соб

## Objective

Reproduce the documented solution for SEOT Yogurt Storage Solve and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. Nanomites on arm64
- Где лежит смысловая проверка
- 1. Найти вход verifier
- 3. Увидеть runtime shuffle

## Tools

strings

## Phases

### analysis: 3. Nanomites on arm64

В verifier есть 8 функций: sub_100004800 ... sub_100004854 Каждая делает: Настоящая логика выполняется не внутри этих функций, а в sub_100004B18(...): handler читает PC из ucontext_t понимает, какой site сработал исполняет соответствующую relation-ветку кладёт результат в x0 двигает pc на site + 4 Именно поэтому при поверхностной отладке видно много brk, но сама проверка спрятана в signal handler.

```asm
brk #imm
ret
```

### analysis: Где лежит смысловая проверка

В текущем бинаре смысловая проверка уже не разложена на именованные relation- функции. В IDA видно 8 relation-веток внутри sub_100004B18(...): суммы по индексам rotate/xor fold проверка маски пробелов парные комбинации символов bucket mixing классификация гласных/согласных Потом каждый raw result сравнивается не напрямую, а через: То есть runtime-generated sequence запутывает форму сравнения, но не меняет сам правильный ответ.

```c
expected = kObfuscatedTargets[i] ^ kStaticSalts[i]
dynamicMask = derivedMask
lhs = rotl(raw ^ dynamicMask, shift)
rhs = rotl(expected ^ dynamicMask, shift)
```

### analysis: 1. Найти вход verifier

В start после успешного speech recognition вызывается: Это и есть главный вход.

Documented artifact:
sub_100003FF8(transcript, &flag, &verificationError)

### analysis: 3. Увидеть runtime shuffle

sub_100004860(...) генерирует: sequence[] executionOrder[] Из: pid ppid mach_absolute_time адресов функций stack probe Это меняет порядок прохождения relation-checks и маски, но сами target values остаются завязаны на один и тот же пароль, а то есть

Documented artifact:
0xe1fce1d345786299
0xd896fc033de1de1c
0x9125c73e57d6eb10
0x8f74426db8fccc90
0x67e7cdd2bc1f8795
0x05edd94f8bfdc865
0x58dc7510d98b5ad5
0x083711a777357cff

### analysis: 5. Расшифровать blob

После успешной проверки verifier сворачивает rawResults в master key, после чего: Результат: <REDACTED_FLAG>

```c
blob[i] ^= splitmix64(key)
```

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `reverse/SEOT_Storage/solve/solve.md`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/reverse/SEOT_Storage/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
