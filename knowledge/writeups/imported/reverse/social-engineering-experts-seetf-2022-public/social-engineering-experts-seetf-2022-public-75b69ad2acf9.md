# magic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-780E38C2D81743EA`
> Repository: Social-Engineering-Experts/SEETF-2022-Public
> Original path: reversing/magic/src/magic.c
> Source: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/reversing/magic/src/magic.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** SEETF 2022 Public
**Difficulty:** 

## Description

def encrypt(plain) :
	key = 0x368d1306
	cipher = ''
	for i in plain :
		cipher += chr(ord(i) ^ (key & 0xff))
		key = rol(key, 8, 32)
	return cipher

## Concept

def encrypt(plain) :
	key = 0x368d1306
	cipher = ''
	for i in plain :
		cipher += chr(ord(i) ^ (key & 0xff))
		key = rol(key, 8, 32)
	return cipher

## Objective

Use the documented magic script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- magic
- reverse_engineering
- Vue

## Phases

### analysis: Review the documented script

def encrypt(plain) :
	key = 0x368d1306
	cipher = ''
	for i in plain :
		cipher += chr(ord(i) ^ (key & 0xff))
		key = rol(key, 8, 32)
	return cipher

**Expected:** The script's inputs and assumptions match the target.

### exploitation: magic

Run the documented magic script with challenge-specific values.

```c
#include 
#include 
#include "Windows.h"
#include "rc4.h"

/*
def encrypt(plain) :
	key = 0x368d1306
	cipher = ''
	for i in plain :
		cipher += chr(ord(i) ^ (key & 0xff))
		key = rol(key, 8, 32)
	return cipher
*/

inline void antidebug2(){
	__try
	{
		RaiseException(DBG_PRINTEXCEPTION_C, 0, 0, 0);
	}
	__except (GetExceptionCode() == DBG_PRINTEXCEPTION_C)
	{
		return;
	}

	ExitProcess(-1);
}

void decryptInternal(char* plaintext) {
	unsigned int key = 0x368d1306;
	while (*plaintext) {
		*plaintext ^= (unsigned char)key;
		plaintext++;
		DWORD dwStart = timeGetTime();
		__asm rol key, 8
		if ((timeGetTime() - dwStart) > 1500) {
			ExitProcess(-1);
		}
		//antidebug2();
	}
	antidebug2();
}

void promptDecrypt(char* plaintext, char* key, int count) {
	for (int i = 0; i  1500) {
			ExitProcess(-1);
		}
	}
	antidebug2();
}

unsigned long djb2(unsigned char* str)
{
	unsigned long hash = 5381;
	int c;

	while (c = *str++)
		hash = ((hash  1500) {
				ExitProcess(-1);
			}
		}
		char flag[] = { 0xea, 0x3a, 0x47, 0x3d, 0xa1, 0x9d, 0xd4, 0x81, 0x48, 0x81, 0x45, 0xfe, 0xf4, 0x0c, 0xdd, 0xab, 0x86, 0xc2, 0x99, 0xfd, 0x19, 0x83, 0xc7, 0x13, 0x54, 0x69, 0xaa, 0x4b, 0x4b, 0x18, 0x33, 0xd5, 0xe6, 0xd8 };
		RC4(input,flag,flag);
		if (IsDebuggerPresent()) {
			ExitProcess(-1);
		}
		printf("%s", flag);
		return 0;
	}
	printf("nope");
	return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2022-Public`
- Path: `reversing/magic/src/magic.c`
- Commit: `68714374f3d316a6cb89357e8149f85a89c2c78c`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/reversing/magic/src/magic.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
