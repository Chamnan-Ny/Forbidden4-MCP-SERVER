# username | safe }} NavajaSupport Panel

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8C3A5C0FB1EFD261`
> Repository: CaliphalHounds/nnctf2025_writeups
> Original path: web/Navaja_Support_Bot/solver/writeup.md
> Source: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/web/Navaja_Support_Bot/solver/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

El bot de soporte de Navaja está on fire. Lanza tus consultas al admin y cuéntale si pillaste un miguelito sospechoso o si te dejaron tirado sin cena en plena noche. Aquí es donde se reportan las movidas más épicas, como las FLAGS.

## Concept

El bot de soporte de Navaja está on fire. Lanza tus consultas al admin y cuéntale si pillaste un miguelito sospechoso o si te dejaron tirado sin cena en plena noche. Aquí es donde se reportan las movidas más épicas, como las FLAGS.

## Objective

Reproduce the documented solution for username | safe }} NavajaSupport Panel and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Resolución

## Phases

### exploitation: Resolución

El reto consiste en una aplicación web que permite a los usuarios crear y compartir mensajes de texto. Al revisar el código fuente, se observa un endpoint diseñado específicamente para enviar el mensaje al usuario admin, quien posteriormente visitará el perfil del creador del mensaje. La flag se encuentra en el perfil del usuario admin, por lo que el objetivo es lograr la ejecución de un ataque XSS. Analizando el archivo auth.html, se identifica que la vulnerabilidad reside en el campo del usern

**Expected:** {{ username | safe }} NavajaSupport Panel

## Source

- Repository: `CaliphalHounds/nnctf2025_writeups`
- Path: `web/Navaja_Support_Bot/solver/writeup.md`
- Commit: `6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692`
- URL: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/web/Navaja_Support_Bot/solver/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
