# Beginner Menu, 408 solves, 40 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FF6EB6044265FC60`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_buckeye_ctf/pwn_beginner_menu/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_buckeye_ctf/pwn_beginner_menu/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023 Buckeye CTF
**Difficulty:** 

## Description

For this challenge we get the source and binary of a small application.

## Concept

For this challenge we get the source and binary of a small application.

## Objective

Reproduce the documented solution for Beginner Menu, 408 solves, 40 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Introduction

## Phases

### analysis: Introduction

For this challenge we get the source and binary of a small application.

Documented artifact:
fgets(buf, 50, stdin);
    if(strcmp(buf, "0\n")==0){
        printf("That's not an option\n");
        exit(0);
    }
    

	if(atoi(buf) ==1){
	    printf(joke[(rand()%5)]);
	    exit(0);
    }
	else if(atoi(buf) == 2){
	    printf(weather[(rand()%5)]);
	    exit(0);
    }
	else if(atoi(buf) ==3){
        while(num!=atoi(guess)){
	        printf("Guess the number I'm thinking of: ");
            fgets(guess, 50, stdin);
            if(atoi(guess)num){
                printf("Guess lower!\n");
            }
        }
	    exit(0);
    }
	else if(atoi(buf)==4){
	    exit(0);
    }
	else if(atoi(buf)>4){
	    printf("That's not an option\n");
	    exit(0);
    }

    print_flag();

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_buckeye_ctf/pwn_beginner_menu/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_buckeye_ctf/pwn_beginner_menu/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
