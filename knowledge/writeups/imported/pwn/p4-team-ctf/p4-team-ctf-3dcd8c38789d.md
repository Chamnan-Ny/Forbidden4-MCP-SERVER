# pwn 500 rhinoxorus

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C01D9539F2809615`
> Repository: p4-team/ctf
> Original path: 2015-09-16-csaw/pwn_500_rhinoxorus/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-09-16-csaw/pwn_500_rhinoxorus/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** 2015 09 16 CSAW
**Difficulty:** 

## Description

Dostajemy program i analizujemy go. Po uruchomieniu wczytuje on zawartość pliku password.txt do zmiennej globalnej, i zaczyna nasłuchiwać na porcie 24242 i forkuje się dla każdego połączenia. Każdy fork wczytuje 256 bajtów od usera i wywołuje jakąś funkcję z globalnej tablicy funkcji: Każda z funkcji jest podobna, i wygląda mniej więcej tak: Od razu widać że łatwo wywołać przepełnienie bufora, ale niestety - stos jest chroniony kanarkami więc nie będzie tak łatwo. W kodzie widać też nieużywaną nigdzie funkcję socksend która wysyła podany w argumencie bufor do podanego w argumencie socketa. Po chwili zastanowienia dochodzimy do wniosku że możemy pominąć kanarka po prostu xorując go z zerami.

## Concept

Dostajemy program i analizujemy go. Po uruchomieniu wczytuje on zawartość pliku password.txt do zmiennej globalnej, i zaczyna nasłuchiwać na porcie 24242 i forkuje się dla każdego połączenia. Każdy fork wczytuje 256 bajtów od usera i wywołuje jakąś funkcję z globalnej tablicy funkcji: Każda z funkcji jest podobna, i wygląda mniej więcej tak: Od razu widać że łatwo wywołać przepełnienie bufora, ale niestety - stos jest chroniony kanarkami więc nie będzie tak łatwo. W kodzie widać też nieużywaną nigdzie funkcję socksend która wysyła podany w argumencie bufor do podanego w argumencie socketa. Po chwili zastanowienia dochodzimy do wniosku że możemy pominąć kanarka po prostu xorując go z zerami.

## Objective

Reproduce the documented solution for pwn 500 rhinoxorus and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- rhinoxorus (pwn, 500p, ? solves)
- rhinoxorus (pwn, 500p, ? solves) (command 2)
- rhinoxorus (pwn, 500p, ? solves) (command 3)

## Phases

### exploitation: rhinoxorus (pwn, 500p, ? solves)

Dostajemy program i analizujemy go. Po uruchomieniu wczytuje on zawartość pliku password.txt do zmiennej globalnej, i zaczyna nasłuchiwać na porcie 24242 i forkuje się dla każdego połączenia. Każdy fork wczytuje 256 bajtów od usera i wywołuje jakąś funkcję z globalnej tablicy funkcji: Każda z funkcji jest podobna, i wygląda mniej więcej tak: Od razu widać że łatwo wywołać przepełnienie bufora, ale niestety - stos jest chroniony kanarkami więc nie będzie tak łatwo. W kodzie widać też nieużywaną n

Documented artifact:
bytes_read = recv(sockfd, recv_buf, (unsigned int)BUF_SIZE, 0);
if (bytes_read > 0)
    func_array[recv_buf[0]](recv_buf, (unsigned int)bytes_read);

### exploitation: rhinoxorus (pwn, 500p, ? solves) (command 2)

Dostajemy program i analizujemy go. Po uruchomieniu wczytuje on zawartość pliku password.txt do zmiennej globalnej, i zaczyna nasłuchiwać na porcie 24242 i forkuje się dla każdego połączenia. Każdy fork wczytuje 256 bajtów od usera i wywołuje jakąś funkcję z globalnej tablicy funkcji: Każda z funkcji jest podobna, i wygląda mniej więcej tak: Od razu widać że łatwo wywołać przepełnienie bufora, ale niestety - stos jest chroniony kanarkami więc nie będzie tak łatwo. W kodzie widać też nieużywaną n

Documented artifact:
unsigned char func_32(unsigned char *buf, unsigned int count)
{
    unsigned int i;
    unsigned char localbuf[0x84]; // stała 0x84 jest różna dla każdej funkcji w tablicy
    unsigned char byte=0x84; // stała 0x84 jest różna dla każdej funkcji w tablicy

    memset(localbuf, byte, sizeof(localbuf));
    printf("in function func_32, count is %u, bufsize is 0x84\n", count);

    if (0 == --count)
         return 0;

    for (i = 0; i < count; ++i)
         localbuf[i] ^= buf[i];

    func_array[localbuf[0]](localbuf+1, count);
    return 0;
}

### exploitation: rhinoxorus (pwn, 500p, ? solves) (command 3)

Dostajemy program i analizujemy go. Po uruchomieniu wczytuje on zawartość pliku password.txt do zmiennej globalnej, i zaczyna nasłuchiwać na porcie 24242 i forkuje się dla każdego połączenia. Każdy fork wczytuje 256 bajtów od usera i wywołuje jakąś funkcję z globalnej tablicy funkcji: Każda z funkcji jest podobna, i wygląda mniej więcej tak: Od razu widać że łatwo wywołać przepełnienie bufora, ale niestety - stos jest chroniony kanarkami więc nie będzie tak łatwo. W kodzie widać też nieużywaną n

Documented artifact:
gadget_pop:
add     esp, 0Ch    ; pominięcie 3 elementów na stosie
pop     ebx         ; zdjęcie elementu ze stosu (i zapisanie do ebx)
pop     esi         ; zdjęcie elementu ze stosu (i zapisanie do esi)
pop     edi         ; zdjęcie elementu ze stosu (i zapisanie do edi)
pop     ebp         ; zdjęcie elementu ze stosu (i zapisanie do ebp)
retn                ; zdjęcie elementu ze stosu i skoczenie od niego

## Source

- Repository: `p4-team/ctf`
- Path: `2015-09-16-csaw/pwn_500_rhinoxorus/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-09-16-csaw/pwn_500_rhinoxorus/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
