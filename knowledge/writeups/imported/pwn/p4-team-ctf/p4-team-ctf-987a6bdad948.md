# pwn 100 shop 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1DD556E6BD69EA23`
> Repository: p4-team/ctf
> Original path: 2015-10-10-asisfin/pwn_100_shop_1/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-10-asisfin/pwn_100_shop_1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** 2015 10 10 Asisfin
**Difficulty:** 

## Description

Our marvelous Bragisdumus shop just opened. Come and see our beautiful Bragisdumus! Login as an admin! get the admin password. nc {target_ip} 1337

## Concept

Our marvelous Bragisdumus shop just opened. Come and see our beautiful Bragisdumus! Login as an admin! get the admin password. nc {target_ip} 1337

## Objective

Reproduce the documented solution for pwn 100 shop 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL
- PL (command 2)
- PL (command 3)
- ENG version

## Tools

netcat, python, file

## Phases

### analysis: PL

ENG Z zadaniem otrzymujemy binarkę serwera usługi typu CRUD z wpisami w pamięci procesu. Zgodnie z opisem celem pierwszej części jest zdobycie hasła administratora. Możemy również zalogować się na gościa z loginem i hasłem "guest". W głównej funkcji programu widzimy, że hasło administratora od momentu wczytania go z pliku "żyje" bardzo krótko: Sama funkcja wczytująca hasło z pliku wydaje się w porządku. W takim razie sprawdźmy co z wynikiem memcmp, a konkretnie gdzie na stosie znajduje się zmien

```c
password = <REDACTED_SECRET>"adminpass.txt", &length);
result = memcmp(input_password, password, length);
free(password);
```

### analysis: PL (command 2)

ENG Z zadaniem otrzymujemy binarkę serwera usługi typu CRUD z wpisami w pamięci procesu. Zgodnie z opisem celem pierwszej części jest zdobycie hasła administratora. Możemy również zalogować się na gościa z loginem i hasłem "guest". W głównej funkcji programu widzimy, że hasło administratora od momentu wczytania go z pliku "żyje" bardzo krótko: Sama funkcja wczytująca hasło z pliku wydaje się w porządku. W takim razie sprawdźmy co z wynikiem memcmp, a konkretnie gdzie na stosie znajduje się zmien

```c
char input_login[32]; // [bp-70h]
char input_password[64]; // [bp-50h]
int result; // [bp-10h]
```

### analysis: PL (command 3)

ENG Z zadaniem otrzymujemy binarkę serwera usługi typu CRUD z wpisami w pamięci procesu. Zgodnie z opisem celem pierwszej części jest zdobycie hasła administratora. Możemy również zalogować się na gościa z loginem i hasłem "guest". W głównej funkcji programu widzimy, że hasło administratora od momentu wczytania go z pliku "żyje" bardzo krótko: Sama funkcja wczytująca hasło z pliku wydaje się w porządku. W takim razie sprawdźmy co z wynikiem memcmp, a konkretnie gdzie na stosie znajduje się zmien

```c
printf("Logged in as %s\n\n", input_login);
```

### analysis: ENG version

With the task we get a binary of a CRUD service in some entries inside process memory. According to task description the goal is to get the admin password. We can also login to a gues account with user/pass "gest". In the main function of the program we can see that the admin password "lives very short" after it is read from the file: The password reading function itself seems to be fine at the first glance. Therefore we check what happens with memcmp result, specifically: where on the stack is

```c
password = <REDACTED_SECRET>"adminpass.txt", &length);
result = memcmp(input_password, password, length);
free(password);
```

### analysis: ENG version (command 2)

With the task we get a binary of a CRUD service in some entries inside process memory. According to task description the goal is to get the admin password. We can also login to a gues account with user/pass "gest". In the main function of the program we can see that the admin password "lives very short" after it is read from the file: The password reading function itself seems to be fine at the first glance. Therefore we check what happens with memcmp result, specifically: where on the stack is

```c
char input_login[32]; // [bp-70h]
char input_password[64]; // [bp-50h]
int result; // [bp-10h]
```

### analysis: ENG version (command 3)

With the task we get a binary of a CRUD service in some entries inside process memory. According to task description the goal is to get the admin password. We can also login to a gues account with user/pass "gest". In the main function of the program we can see that the admin password "lives very short" after it is read from the file: The password reading function itself seems to be fine at the first glance. Therefore we check what happens with memcmp result, specifically: where on the stack is

```c
printf("Logged in as %s\n\n", input_login);
```

## Source

- Repository: `p4-team/ctf`
- Path: `2015-10-10-asisfin/pwn_100_shop_1/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-10-asisfin/pwn_100_shop_1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
