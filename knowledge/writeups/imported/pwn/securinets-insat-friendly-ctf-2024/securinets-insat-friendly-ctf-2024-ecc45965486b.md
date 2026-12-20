# pwntools 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-411F29F77246CD3F`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Pwn/pwntools_3/main.c
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Pwn/pwntools_3/main.c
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

Use the documented pwntools 3 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- pwntools 3
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: pwntools 3

Run the documented pwntools 3 script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

void handle_timeout(){
	puts("you gotta be as quick as Glenn Rhee .");
	exit(69);
}

void setup(){
	setbuf(stdout,0);
	setbuf(stdin,0);
	setbuf(stderr,0);
	signal(SIGALRM, handle_timeout);
	alarm(3);
}

void main(){
	setup(); // don't mind this 

	int fd=open("/dev/urandom",1);
	int seed,guess,i;
	int values[0x10];
	int inputs[0x10];
	read(fd,&seed,sizeof(seed));
	srand(seed);
	for (i=0;i<0x10;i++)
		values[i]=rand();
	// just getting some random numbers , dont mind it

	for (i=0;i<0x10;i++)
		printf("%d\n",values[i]);
	
	puts("can you do it in 3 seconds ? i doubt it");

	for (i=0;i<0x10;i++)
		scanf("%d%*n",&inputs[i]);  // asks for 16 integers from input

	
	if (!memcmp(inputs,values,4*0x10)){   // compares the integers you inputted with the random integers 
		alarm(0);
		puts("You're quick with it , i wonder how !!!");
		puts("here's your flag !!!");
		system("cat flag.txt");
	}

	return;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Pwn/pwntools_3/main.c`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Pwn/pwntools_3/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
