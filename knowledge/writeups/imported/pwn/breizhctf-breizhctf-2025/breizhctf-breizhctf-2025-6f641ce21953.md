# pwn - Jackpwn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8BC9F10180F28A7A`
> Repository: BreizhCTF/breizhctf-2025
> Original path: pwn/jackpwn/solve/WRITEUP.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/pwn/jackpwn/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

La fonction read_input ne prend pas en compte la taille du buffer passé en argument, il y a donc un buffer overflow. La variable ctx.mise est concernée par ce buffer overflow et est située juste avant le solde. Il faut donc envoyer plus de 32 caractères pour changer le solde de manière arbitraire. La mise doit être valide pour être acceptée. Elle doit vérifier une des conditions suivantes : Le joueur peut donc envoyer "pair" suivi d'un null-byte et de 32-4-1 caractères, puis la valeur 0x1337-2 en little-endian pour valider le challenge. Il faut gagner la manche pour avoir un solde égal à 0x1337 et afficher le flag.

## Concept

La fonction read_input ne prend pas en compte la taille du buffer passé en argument, il y a donc un buffer overflow. La variable ctx.mise est concernée par ce buffer overflow et est située juste avant le solde. Il faut donc envoyer plus de 32 caractères pour changer le solde de manière arbitraire. La mise doit être valide pour être acceptée. Elle doit vérifier une des conditions suivantes : Le joueur peut donc envoyer "pair" suivi d'un null-byte et de 32-4-1 caractères, puis la valeur 0x1337-2 en little-endian pour valider le challenge. Il faut gagner la manche pour avoir un solde égal à 0x1337 et afficher le flag.

## Objective

Reproduce the documented solution for pwn - Jackpwn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Vulnérabilité
- Vulnérabilité (command 2)
- Vulnérabilité (command 3)

## Tools

python

## Phases

### analysis: Vulnérabilité

La fonction read_input ne prend pas en compte la taille du buffer passé en argument, il y a donc un buffer overflow. La variable ctx.mise est concernée par ce buffer overflow et est située juste avant le solde. Il faut donc envoyer plus de 32 caractères pour changer le solde de manière arbitraire. La mise doit être valide pour être acceptée. Elle doit vérifier une des conditions suivantes : Le joueur peut donc envoyer "pair" suivi d'un null-byte et de 32-4-1 caractères, puis la valeur 0x1337-2 e

```c
void read_input(char *buf) {
    char c;
    while (1) {
        c = getchar();
        if (c == '\n') {
            *(buf++) = 0;
            break;
        } else if (c == EOF) {
            exit(0);
        }
        *(buf++) = c;
    }
}
// [...]

int main() {
    // [...]
    read_input(ctx.mise);
    // [...]
```

### analysis: Vulnérabilité (command 2)

La fonction read_input ne prend pas en compte la taille du buffer passé en argument, il y a donc un buffer overflow. La variable ctx.mise est concernée par ce buffer overflow et est située juste avant le solde. Il faut donc envoyer plus de 32 caractères pour changer le solde de manière arbitraire. La mise doit être valide pour être acceptée. Elle doit vérifier une des conditions suivantes : Le joueur peut donc envoyer "pair" suivi d'un null-byte et de 32-4-1 caractères, puis la valeur 0x1337-2 e

```c
struct {
    char mise[32];
    int solde;
} ctx;
```

### analysis: Vulnérabilité (command 3)

La fonction read_input ne prend pas en compte la taille du buffer passé en argument, il y a donc un buffer overflow. La variable ctx.mise est concernée par ce buffer overflow et est située juste avant le solde. Il faut donc envoyer plus de 32 caractères pour changer le solde de manière arbitraire. La mise doit être valide pour être acceptée. Elle doit vérifier une des conditions suivantes : Le joueur peut donc envoyer "pair" suivi d'un null-byte et de 32-4-1 caractères, puis la valeur 0x1337-2 e

```c
if (!strcmp(ctx.mise, "rouge")) {
    valide = rouge = 1;
} else if (!strcmp(ctx.mise, "noir")) {
    valide = noir = 1;
} else if (!strcmp(ctx.mise, "pair")) {
    valide = pair = 1;
} else if (!strcmp(ctx.mise, "impair")) {
    valide = impair = 1;
} else {
    puts("Mise invalide");
}
```

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `pwn/jackpwn/solve/WRITEUP.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/pwn/jackpwn/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
