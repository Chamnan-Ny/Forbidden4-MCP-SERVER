# Changement d'architecture [1/2]

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57B71328F1C74659`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Reverse/Archi.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Reverse/Archi.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

On nous donne le binaire de la VM et un fichier binaire qui comprend le bytecode du programme. Comme il y a une partie 2/2 où on doit écrire notre propre bytecode (que je n'ai pas réussie), j'avais décidé de reverse le programme à la main pour comprendre comment le bytecode marche, plutôt que d'utiliser un outil dynamique ou d'exécution symbolique. Pour ce faire, j'ai donc reverse à la main le programme en apprenant chaque nouvelle instruction au fur et à mesure.

## Concept

Reproduce the documented solution for Changement d'architecture [1/2] and recover the flag.

## Objective

Reproduce the documented solution for Changement d'architecture [1/2] and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Instructions 32 bits
- Instructions 64 bits

## Phases

### analysis: Instructions 32 bits

Une instruction 32 bits est découpée ainsi: Ce mode d'instruction est principalement utilisé pour des opérations mathématiques. Dans ce cas, l'opération effectuée est: registers[y] <- registers[z] op registers[x] si type == 0 registers[y] <- registers[z] op x sinon. Plus précisément, les opérations autorisées sont: Il y a de plus une instruction jmp avec l'opcode 0xbb: passage en mode 64 bit si y == 9, sinon saut à l'adresse registers[y].

Documented artifact:
//  31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 21 20 09 08 07 06 05 04 03 02 01 00
// +-----------+-----------+-----------------------+-----------------------+-----------------------+
// |     z     |    type   |           x           |          opcode       |            y          |
// +-----------+-----------+-----------------------+-----------------------+-----------------------+

### analysis: Instructions 64 bits

De nouveau, type indique s'il faut prendre en compte x comme une constante (si type est non nul) ou comme registers[x]. Pour simplifier la présentation des opcodes, j'effectue la liste quand type est non nul. Note: il y a aussi un jmp_gt et jmp_lt mais ils ne sont pas utilisés.* io regarde la valeur de registers[7] et effectue l'opération suivante: si registers[7] == 0x23, alors registers[7] <- 0x76769c90b4b3e9bc; si registers[7] == 0x20, effectue puts(registers[6]); si registers[7] == 0x21, eff

Documented artifact:
//  65                   16 15 14 13 12 21 20 09 08 07 06 05 04 03 02 01 00
// +-----------//----------+-----------------------+-----------+-----------+
// |           x           |          opcode       |     y     |    type   |
// +----------//-----------+-----------------------+-----------+-----------+

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Reverse/Archi.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Reverse/Archi.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
