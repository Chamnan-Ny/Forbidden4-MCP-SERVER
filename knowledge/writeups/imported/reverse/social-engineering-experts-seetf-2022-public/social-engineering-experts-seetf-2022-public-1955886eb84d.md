# original

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-154143697AF4E304`
> Repository: Social-Engineering-Experts/SEETF-2022-Public
> Original path: reversing/stomped/src/original.c
> Source: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/reversing/stomped/src/original.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SEETF 2022 Public
**Difficulty:** 

## Description

By Sirus Shahini
	~cyn
sirus.shahini@gmail.com

Adapted for SEETF

## Concept

By Sirus Shahini
	~cyn
sirus.shahini@gmail.com

Adapted for SEETF

## Objective

Use the documented original script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- original
- reverse_engineering

## Phases

### analysis: Review the documented script

By Sirus Shahini
	~cyn
sirus.shahini@gmail.com

Adapted for SEETF

**Expected:** The script's inputs and assumptions match the target.

### exploitation: original

Run the documented original script with challenge-specific values.

```c
/*
By Sirus Shahini
	~cyn
sirus.shahini@gmail.com

Adapted for SEETF
*/

#include 
#include 
#include 

#define CHUNK_SIZE 256
#define KEY_LEN 4

unsigned char s[CHUNK_SIZE];
unsigned char t[CHUNK_SIZE];

void swap(unsigned char *p1, unsigned char *p2){
	unsigned char t = *p1;
	*p1 = *p2;
	*p2 = t;
}

void rc4_init(unsigned char *key, int key_len){
	int	i, j = 0;

	//Initial values of both vectors
	for (i = 0;i  Generated sample key: \033[96m%s\033[0m\n",key);
	printf("> Secret text: \033[1;94m%s\033[0m\n",message);
	printf("> Encrypted message: \033[1;94m");
	rc4(key, KEY_LEN, message, message_len);
	//print HEX encoding of the encrypted message
	for (i = 0; i  Decrypted RC4 data with the same key: ");
    for (i = 0; i < message_len; i++)  {
        message[i] = message[i] - 43;
        message[i] = message[i] ^ 0x69;
    }
	rc4(key, KEY_LEN, message, message_len);
	printf("\033[1;92m%s\033[0m\n",message);

	return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2022-Public`
- Path: `reversing/stomped/src/original.c`
- Commit: `68714374f3d316a6cb89357e8149f85a89c2c78c`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/reversing/stomped/src/original.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
