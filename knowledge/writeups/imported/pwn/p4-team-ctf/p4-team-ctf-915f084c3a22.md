# Today’s moon phase (pwn 150)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FA039ECF74685AC3`
> Repository: p4-team/ctf
> Original path: 2017-08-25-hackit/pwn150/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-08-25-hackit/pwn150/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** 2017 08 25 Hackit
**Difficulty:** 

## Description

PL In the task we get ARM x86 binary to work with. We can run the binary via retdec and get source. In the code we have already a nice function to read the flag. We also have to stack canary protection. This means we expect some stack buffer overflow to overwrite return pointer and jump to function which prints the flag. This points to all places where we can provide some inputs to the application. We have getline which reallocates memory automatically, so not here. We have scanf with %c so again, surely not here. We have another scanf with %5hu%c and the buffer is large enough (although retdec decompilation doesn't show this nicely). Finally we have something interesting: Again retdec doesn

## Concept

PL In the task we get ARM x86 binary to work with. We can run the binary via retdec and get source. In the code we have already a nice function to read the flag. We also have to stack canary protection. This means we expect some stack buffer overflow to overwrite return pointer and jump to function which prints the flag. This points to all places where we can provide some inputs to the application. We have getline which reallocates memory automatically, so not here. We have scanf with %c so again, surely not here. We have another scanf with %5hu%c and the buffer is large enough (although retdec decompilation doesn't show this nicely). Finally we have something interesting: Again retdec doesn

## Objective

Reproduce the documented solution for Today’s moon phase (pwn 150) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG
- ENG (command 2)
- ENG (command 3)
- PL version

## Tools

python

## Phases

### analysis: ENG

PL In the task we get ARM x86 binary to work with. We can run the binary via retdec and get source. In the code we have already a nice function to read the flag. We also have to stack canary protection. This means we expect some stack buffer overflow to overwrite return pointer and jump to function which prints the flag. This points to all places where we can provide some inputs to the application. We have getline which reallocates memory automatically, so not here. We have scanf with %c so agai

```c
snprintf((char *)&str2, 32, "%%%zus", (int64_t)(v6 % 0x10000));
scanf((char *)&str2);
```

**Expected:** return pointer and jump to function which prints the flag.

### analysis: ENG (command 2)

PL In the task we get ARM x86 binary to work with. We can run the binary via retdec and get source. In the code we have already a nice function to read the flag. We also have to stack canary protection. This means we expect some stack buffer overflow to overwrite return pointer and jump to function which prints the flag. This points to all places where we can provide some inputs to the application. We have getline which reallocates memory automatically, so not here. We have scanf with %c so agai

```c
memset((char *)&v1, 0, 512);
```

**Expected:** return pointer and jump to function which prints the flag.

### analysis: ENG (command 3)

PL In the task we get ARM x86 binary to work with. We can run the binary via retdec and get source. In the code we have already a nice function to read the flag. We also have to stack canary protection. This means we expect some stack buffer overflow to overwrite return pointer and jump to function which prints the flag. This points to all places where we can provide some inputs to the application. We have getline which reallocates memory automatically, so not here. We have scanf with %c so agai

```c
if ((int16_t)v6 < 513)
```

**Expected:** return pointer and jump to function which prints the flag.

### analysis: PL version

W zadaniu dostajemy binary ARM x86. Możemy zdekompilować go za pomocą retdec i dostaniemy source. W kodzie widać od razu ładną funkcje do wypisywania flagi. Nie ma też stack canary. To oznacza, że spodziewamy się stack buffer overflow za pomocą którego nadpiszemy adres powrotu z funkcji i skoczymy od funkcji wypisującej flagę. To sugeruje analizę miejsc, gdzie wprowadzamy do aplikacji dane. Na początku mamy getline, ale on realokuje pamięć w miarę potrzeb, więc nie tutaj. Następnie mamy scanf al

```c
snprintf((char *)&str2, 32, "%%%zus", (int64_t)(v6 % 0x10000));
scanf((char *)&str2);
```

### analysis: PL version (command 2)

W zadaniu dostajemy binary ARM x86. Możemy zdekompilować go za pomocą retdec i dostaniemy source. W kodzie widać od razu ładną funkcje do wypisywania flagi. Nie ma też stack canary. To oznacza, że spodziewamy się stack buffer overflow za pomocą którego nadpiszemy adres powrotu z funkcji i skoczymy od funkcji wypisującej flagę. To sugeruje analizę miejsc, gdzie wprowadzamy do aplikacji dane. Na początku mamy getline, ale on realokuje pamięć w miarę potrzeb, więc nie tutaj. Następnie mamy scanf al

```c
memset((char *)&v1, 0, 512);
```

### analysis: PL version (command 3)

W zadaniu dostajemy binary ARM x86. Możemy zdekompilować go za pomocą retdec i dostaniemy source. W kodzie widać od razu ładną funkcje do wypisywania flagi. Nie ma też stack canary. To oznacza, że spodziewamy się stack buffer overflow za pomocą którego nadpiszemy adres powrotu z funkcji i skoczymy od funkcji wypisującej flagę. To sugeruje analizę miejsc, gdzie wprowadzamy do aplikacji dane. Na początku mamy getline, ale on realokuje pamięć w miarę potrzeb, więc nie tutaj. Następnie mamy scanf al

```c
if ((int16_t)v6 < 513)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-08-25-hackit/pwn150/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-08-25-hackit/pwn150/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
