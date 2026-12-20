# Wanna more features?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D6495F52BD26AE85`
> Repository: apoirrier/CTFs-writeups
> Original path: DGHack2022/Reverse/WannaMore.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2022/Reverse/WannaMore.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** DGHack 2022
**Difficulty:** 

## Description

On nous donne accès à un serveur. J'ai passé un temps fou à trouver où se trouve le programme, qui finalement se trouve être dans le dossier /opt/h4sh. Le dossier a la structure suivante : start-H4SH.sh est le code suivant : Il charge donc les librairies contenues dans lib et le fichier features.xml, puis lance start-H4SH.bin. On peut lire le fichier features : Il y a donc une signature qui garantit l'authenticité du fichier. Malheureusement, on ne peut pas lire start-H4SH.bin, le fichier est seulement exécutable. Le flag est probablement dedans. La librairie libcrypto.so.1.1 semble être une librairie standard, tandis que libfeatures.so contient deux fonctions : app_behavior et print_hash. On apprend en regardant le code qu'il y a une fonctionnalité cachée : sha10x256. Il faut probablement l'appeler pour avoir le flag. Malheureusement, le flag est inclus dans le binaire principal et non

## Concept

Reproduce the documented solution for Wanna more features? and recover the flag.

## Objective

Reproduce the documented solution for Wanna more features? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, strings, ghidra

## Phases

### exploitation: Solution

On sait qu'il est possible de fournir nos propres librairies en changeant LD_LIBRARY_PATH. Je vois donc deux méthodes : la première est de comprendre comment la signature du fichier features.xml est vérifiée, et faire en sorte que la signature réussisse en changeant la fonction appelée pour la vérification. Une autre méthode est d'extraire le code de start-H4SH.bin qui est chargé en mémoire lors de l'exécution. Je pars plutôt sur la seconde méthode. Pour ce faire, je réécris la fonction app_beha

```c
void app_behavior(char* type, char* data);
void print_hash(int a, long b);
```

### exploitation: Solution (command 2)

On sait qu'il est possible de fournir nos propres librairies en changeant LD_LIBRARY_PATH. Je vois donc deux méthodes : la première est de comprendre comment la signature du fichier features.xml est vérifiée, et faire en sorte que la signature réussisse en changeant la fonction appelée pour la vérification. Une autre méthode est d'extraire le code de start-H4SH.bin qui est chargé en mémoire lors de l'exécution. Je pars plutôt sur la seconde méthode. Pour ce faire, je réécris la fonction app_beha

```c
#include 
#include 
#include 

void hexDump(void *addr, int len) 
{
    unsigned char *pc = (unsigned char*)addr;

    for (int i = 0; i 

void print_hash(int a, long b) {}
```

### exploitation: Solution (command 3)

On sait qu'il est possible de fournir nos propres librairies en changeant LD_LIBRARY_PATH. Je vois donc deux méthodes : la première est de comprendre comment la signature du fichier features.xml est vérifiée, et faire en sorte que la signature réussisse en changeant la fonction appelée pour la vérification. Une autre méthode est d'extraire le code de start-H4SH.bin qui est chargé en mémoire lors de l'exécution. Je pars plutôt sur la seconde méthode. Pour ce faire, je réécris la fonction app_beha

```bash
gcc -o features.o -c features.c && gcc -shared -o libfeatures.so features.o -lm
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `DGHack2022/Reverse/WannaMore.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2022/Reverse/WannaMore.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
