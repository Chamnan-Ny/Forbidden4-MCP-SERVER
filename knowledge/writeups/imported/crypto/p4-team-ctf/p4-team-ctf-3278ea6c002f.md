# crypto100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11BB8D0079E89384`
> Repository: p4-team/ctf
> Original path: 2015-11-20-dctffinals/crypto100/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-11-20-dctffinals/crypto100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** 2015 11 20 Dctffinals
**Difficulty:** 

## Description

Crytpo 100 (crypto, 100p) PL ENG Treść zadania była następująca "Przechwycono rozmowę hackera w której wymienia tajne hasło. Prawie na pewno jest alfabetem morsa. Głupi protokół usunął wszystkie spacje. Odnajdź hasło." Rozwiązanie to dctf{md5}. Użyliśmy kodu z https://gist.github.com/ebuckley/1842461, przerabijąc go dodając obsługę cyfr i ograniczając obsługę liter do A-F. Jednak zwracał coś około 20 milionów możliwych hashy. Próbowaliśmy też różnych słownikowych solverów, ale bez skutku. Po jedenastu godzinach(z 24)organizatorzy zorientowali się, że zadanie jest niemożliwe do zrobienia. Zmienili kod zadania na: Teraz nie trudno sie domyślić ze â€‹ to spacje, a zadanie staje się banalnie proste. Zostało rozwiązane przez wszystkie drużyny. Przetłumaczona wiadomość

## Concept

Crytpo 100 (crypto, 100p) PL ENG Treść zadania była następująca "Przechwycono rozmowę hackera w której wymienia tajne hasło. Prawie na pewno jest alfabetem morsa. Głupi protokół usunął wszystkie spacje. Odnajdź hasło." Rozwiązanie to dctf{md5}. Użyliśmy kodu z https://gist.github.com/ebuckley/1842461, przerabijąc go dodając obsługę cyfr i ograniczając obsługę liter do A-F. Jednak zwracał coś około 20 milionów możliwych hashy. Próbowaliśmy też różnych słownikowych solverów, ale bez skutku. Po jedenastu godzinach(z 24)organizatorzy zorientowali się, że zadanie jest niemożliwe do zrobienia. Zmienili kod zadania na: Teraz nie trudno sie domyślić ze â€‹ to spacje, a zadanie staje się banalnie proste. Zostało rozwiązane przez wszystkie drużyny. Przetłumaczona wiadomość

## Objective

Reproduce the documented solution for crypto100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG version

## Phases

### analysis: ENG version

The task was as follows "We have captured hackers conversation in which he mentions secret password. Is for almost 100% encoded with morse alphabet. Dumb protocol erases all spaces. Get the password" Flag is in format <REDACTED_FLAG>

**Expected:** ..-......-..--.-..--..-..-.--..-.-..-.....-..-.--..--.....-.-.-----..-..-...-.-..---..---.....--.-.....--.--..-....-.-.-.----....-.--....-.-......--.-.-..--..--..-.----....--.-.....-----..--.-.....---..-..-......--...--.-.......-.-.--.-.-----.--...--..-.-.---.--.--...--.--....-.-...--..-.-.----..-.---..-.-.-...-...-..-.--.-.......-.....-.-.--.-.-----..-.--...-..-.------.-.-.....-.---.-..-----.-.--.--......-....-.....--..--..-.--.-....--..-.--..--..-..-...-..-.--..--.--.-..-----.-....--.--..-...--.-.-.-....-.-------..-.-.-...-...-..-.--.-.......-........-..-.-.---...--.--.-.-.-.--.-.-..--..----.-.-..........-....---.--..--.--.---.-.-.--.-..-.......-.---.-.....-..-.-.---......-.--..--.-..---.-.-.--....-.....-.-..-.-...-..-.--..-.--.-...--.--...------.--.-.---..-.-..-----.-.-.-..-...-.--.--.-....-..-...-.-.-.------...-.--..---.--..-........---..-.-...-...--..-.-..-......-.--.-....-....-..----.-.-.-.....-.---.-..-----.-.--.--.-....-.........-.-...--.--.---.-.-.--.-..-.-----...--.--.----...
...
..â€‹-â€‹..â€‹...â€‹.â€‹-..-â€‹-â€‹.-.â€‹.â€‹--â€‹.â€‹.-..â€‹-.--â€‹..â€‹-.â€‹-â€‹.â€‹.-.â€‹.â€‹...â€‹-â€‹..â€‹-.â€‹--.â€‹.--â€‹....â€‹.â€‹-.â€‹-.--â€‹---â€‹..-â€‹..-.â€‹..â€‹-.â€‹-..â€‹---â€‹..-

## Source

- Repository: `p4-team/ctf`
- Path: `2015-11-20-dctffinals/crypto100/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-11-20-dctffinals/crypto100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
