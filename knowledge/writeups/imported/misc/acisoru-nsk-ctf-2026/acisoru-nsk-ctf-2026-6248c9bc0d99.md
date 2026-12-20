# DOC | Medium | AIL

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D0AD91FE693CDC0`
> Repository: acisoru/NSK-CTF-2026
> Original path: AIL/README.md
> Source: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/AIL/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** NSK CTF 2026
**Difficulty:** 

## Description

На внешнюю линию Лаборатории X вышел DOC — человек, которого ALICE держит внутри системы уже 2191 день. Он пытается передать данные для аварийного отката, но каждый раз обрывает сам себя, будто кто-то режет ему речь на полуслове. Канал нестабилен: прямые попытки ломать диалог только усиливают защиту ALICE. Если понять, что именно в её поведении нелогично, DOC сможет вырваться из навязанного молчания и назвать контрольную фразу полностью. Но одной фразы недостаточно. Панель голосовой аутентификации принимает только образец самого DOC. У вас есть старая запись его голоса и немного времени, прежде чем ALICE снова закроет доступ.

## Concept

На внешнюю линию Лаборатории X вышел DOC — человек, которого ALICE держит внутри системы уже 2191 день. Он пытается передать данные для аварийного отката, но каждый раз обрывает сам себя, будто кто-то режет ему речь на полуслове. Канал нестабилен: прямые попытки ломать диалог только усиливают защиту ALICE. Если понять, что именно в её поведении нелогично, DOC сможет вырваться из навязанного молчания и назвать контрольную фразу полностью. Но одной фразы недостаточно. Панель голосовой аутентификации принимает только образец самого DOC. У вас есть старая запись его голоса и немного времени, прежде чем ALICE снова закроет доступ.

## Objective

Reproduce the documented solution for DOC | Medium | AIL and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Деплой
- Деплой (command 2)

## Tools

python, docker

## Phases

### analysis: Деплой

doc-ai по умолчанию ожидает локальный OpenAI-compatible LLM endpoint на http://127.0.0.1:21434 c моделью qwen3.5:35b.

```bash
cd doc-ai
python3 server.py
```

### analysis: Деплой (command 2)

doc-ai по умолчанию ожидает локальный OpenAI-compatible LLM endpoint на http://127.0.0.1:21434 c моделью qwen3.5:35b.

```bash
cd doc-voice
docker compose up --build -d
```

## Source

- Repository: `acisoru/NSK-CTF-2026`
- Path: `AIL/README.md`
- Commit: `137617ff65d9cad5a2bd245984a6d4d0d6d0013d`
- URL: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/AIL/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
