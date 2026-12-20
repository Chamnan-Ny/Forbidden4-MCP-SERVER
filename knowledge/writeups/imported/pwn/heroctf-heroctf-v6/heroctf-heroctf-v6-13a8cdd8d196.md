# Heappie

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7DDF7148E174D0F6`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Pwn/Heappie/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Pwn/Heappie/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

Heappie is a simple application that allows you to save and play your favorite songs. Find a way to exploit it and read the flag. Format : <REDACTED_FLAG> Author : xanhacks

## Concept

Heappie is a simple application that allows you to save and play your favorite songs. Find a way to exploit it and read the flag. Format : <REDACTED_FLAG> Author : xanhacks

## Objective

Reproduce the documented solution for Heappie and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up
- Write Up (command 2)
- Write Up (command 3)

## Tools

python, pwntools, checksec, file

## Phases

### analysis: Write Up

The objective is to display the flag by calling the win function: To do that, we will overwrite the play function pointer of the Music struct: Once the function pointer is overwritten, playing a song will call the win function and display the flag. The overflow is possible due to this scanf call, which does not check the size of the user input: So we will fill the 128 bytes of the description buffer and then overwrite the play attribute of the next Music struct that is added. Of course, the next

```c
void win() {
    char flag[64];
    FILE* f = fopen("flag.txt", "r");
    if (f == NULL) {
        puts("Flag file is missing!");
        exit(1);
    }

    fgets(flag, sizeof(flag), f);
    printf("Flag: %s", flag);
    fclose(f);
}
```

### analysis: Write Up (command 2)

The objective is to display the flag by calling the win function: To do that, we will overwrite the play function pointer of the Music struct: Once the function pointer is overwritten, playing a song will call the win function and display the flag. The overflow is possible due to this scanf call, which does not check the size of the user input: So we will fill the 128 bytes of the description buffer and then overwrite the play attribute of the next Music struct that is added. Of course, the next

```c
typedef struct Music {
    void (*play)(struct Music*);

    char title[32];
    char artist[32];
    char description[128];
} Music;
```

### analysis: Write Up (command 3)

The objective is to display the flag by calling the win function: To do that, we will overwrite the play function pointer of the Music struct: Once the function pointer is overwritten, playing a song will call the win function and display the flag. The overflow is possible due to this scanf call, which does not check the size of the user input: So we will fill the 128 bytes of the description buffer and then overwrite the play attribute of the next Music struct that is added. Of course, the next

```c
printf("Enter music description: ");
scanf("%s", music->description);
```

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Pwn/Heappie/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Pwn/Heappie/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
