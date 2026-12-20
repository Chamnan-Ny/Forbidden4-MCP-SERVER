# pwntools 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57AEAF43F0835482`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Pwn/pwntools_1/main.c
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Pwn/pwntools_1/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Friendly CTF 2024
**Difficulty:** 

## Description

include  include  include  include  include

## Concept

include  include  include  include  include

## Objective

Use the documented pwntools 1 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- pwntools 1
- binary_exploitation

## Tools

pwntools

## Phases

### analysis: Review the documented script

include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: pwntools 1

Run the documented pwntools 1 script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

void handle_timeout(){
	puts("");
	puts("too slow !!! you gotta be as quick as Glenn Rhee .");
	exit(69);
}

void setup(){
	setbuf(stdout,0);
	setbuf(stdin,0);
	setbuf(stderr,0);
	signal(SIGALRM, handle_timeout);
	alarm(5);
}

void main(){
	setup(); // don't mind this 
	char buf[32]={0};

	puts("use pwntools to establish remote connection . https://docs.pwntools.com/en/stable/intro.html");
	puts("send me your favorite movie");
	scanf("%31s",buf);
	if (buf[0]){    // checks if there is at least 1 character typed
		puts("GG");
		puts("enjoy your flag");
		system("cat flag.txt");
	}

	return;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Pwn/pwntools_1/main.c`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Pwn/pwntools_1/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
