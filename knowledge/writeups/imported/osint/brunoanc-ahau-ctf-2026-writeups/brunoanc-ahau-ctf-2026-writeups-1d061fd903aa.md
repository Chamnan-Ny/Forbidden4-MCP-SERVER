# Donde estan?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5842692DCD3F13F6`
> Repository: brunoanc/ahau-ctf-2026-writeups
> Original path: osint/donde_estan/donde_estan.md
> Source: https://github.com/brunoanc/ahau-ctf-2026-writeups/blob/3353491bacd5d51ee07ece74b7aea4c624d7bca8/osint/donde_estan/donde_estan.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** Unknown
**Difficulty:** 

## Description

Hace unos meses fui a una playa con unos amigos, pero los perdí de vista, necesito ayuda para ubicarlos ya que solo me enviaron una foto de referencia diciendo que están yendo hacia ahí. ¿Podrías encontrar su ubicación exacta? Formato de la flag: <REDACTED_FLAG>

## Concept

Hace unos meses fui a una playa con unos amigos, pero los perdí de vista, necesito ayuda para ubicarlos ya que solo me enviaron una foto de referencia diciendo que están yendo hacia ahí. ¿Podrías encontrar su ubicación exacta? Formato de la flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Donde estan? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Extracción

## Phases

### analysis: Extracción

Con Sisal como candidato principal, faltaba confirmar el municipio y el color exacto de la baliza para armar la flag en el formato playa_municipio_color. Sisal pertenece al municipio de Hunucmá, y las balizas de la zona suelen ser de color rojo. Probé: y esa fue la flag correcta.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `brunoanc/ahau-ctf-2026-writeups`
- Path: `osint/donde_estan/donde_estan.md`
- Commit: `3353491bacd5d51ee07ece74b7aea4c624d7bca8`
- URL: https://github.com/brunoanc/ahau-ctf-2026-writeups/blob/3353491bacd5d51ee07ece74b7aea4c624d7bca8/osint/donde_estan/donde_estan.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
