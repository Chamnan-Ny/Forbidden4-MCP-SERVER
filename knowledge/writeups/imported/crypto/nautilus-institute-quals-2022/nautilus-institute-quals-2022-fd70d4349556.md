# secrecy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C9E7E8C5447B51BA`
> Repository: Nautilus-Institute/quals-2022
> Original path: secrecy/secrecy.c
> Source: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/secrecy/secrecy.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Quals 2022
**Difficulty:** 

## Description

include  include  include  include  include  include "secrecy.h" include "aes.h" include "crc.h"

## Concept

include  include  include  include  include  include "secrecy.h" include "aes.h" include "crc.h"

## Objective

Use the documented secrecy script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- secrecy
- crypto

## Phases

### analysis: Review the documented script

include  include  include  include  include  include "secrecy.h" include "aes.h" include "crc.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: secrecy

Run the documented secrecy script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#include "secrecy.h"
#include "aes.h"
#include "crc.h"

uint8_t KeyData[AES_BLOCKLEN];

DEFINE_ENCRYPT_STR(NoKeyDataStr, "Unable to find key data, exiting\n");
DEFINE_ENCRYPT_STR(BadKeyDataStr, "Key data not long enough, exiting\n");
DEFINE_ENCRYPT_STR(WelcomeMsgStr, "Welcome to secrey, the key validation software for Nautilus Institute");
DEFINE_ENCRYPT_STR(KeyDataStr, "keydata");
DEFINE_ENCRYPT_STR(GetIdentityStr, "Input your identity:");
DEFINE_ENCRYPT_STR(GetVerificationStr, "Input your verification code:");
DEFINE_ENCRYPT_STR(VerificationSucceededStr, "Verification Succeeded");
DEFINE_ENCRYPT_STR(CongratsStr, "Congratulations on validating your key, please submit it to the score server for your points");

ENCRYPT(ReadKeyData)
{
	int fd;
	int readlen;

	DECRYPT_STR(KeyDataStr);
	fd = open(ENCRYPT_STR_REF(KeyDataStr), O_RDONLY);
	ENCRYPT_STR(KeyDataStr);
	if(fd  9)   NewChar1 -= 7;
		if(NewChar1 > 0xf) NewChar1 -= 0x20;
		if(NewChar1 > 0xf) return 0;
	
		if(NewChar2 > 9)   NewChar2 -= 7;
		if(NewChar2 > 0xf) NewChar2 -= 0x20;
		if(NewChar2 > 0xf) return 0;

		//write the char out
		*WriteData = (NewChar1 > 1;
}

ENCRYPT(GetData)
{
	int ReadLen;
	int DataLen;
	EncryptStrStruct *Str = (EncryptStrStruct *)Param1;
	uint8_t *Buffer = (uint8_t *)Param2;

	//ask for the identity
	DECRYPT_STR(*Str);
	puts(ENCRYPT_STR_REF(*Str));
	ENCRYPT_STR(*Str);
	Buffer[0] = 0;

	for(DataLen = 0; DataLen < (uint64_t)Param3 - 1; DataLen++) {
		ReadLen = read(0, &Buffer[DataLen], 1);
		if(ReadLen <= 0) {
			return 0;
		}

		if(Buffer[DataLen] == '\n') {
			Buffer[DataLen] = 0;
			break;
		}
	}

	Buffer[DataLen] = 0;
	return DataLen;
}

ENCRYPT(Memcpy)
{
	uint8_t *Out = (uint8_t *)Param1;
	uint8_t *In = (uint8_t *)Param2;
	uint64_t Len = (uint64_t)Param3;

	while(Len) {
		*Out = *In;
		Out++;
		In++;
		Len--;
	}

	return 0;
}

ENCRYPT(Memset)
{
	uint8_t *Out = (uint8_t *)Param1;
	uint8_t In = (uint8_t)(uint64_t)Param2;
	uint64_t Len = (uint64_t)Param3;

	while(Len) {
		*Out = In;
		Out++;
		Len--;
	}

	return 0;
}

int main(int argc, char **argv)
{
	return CallFunc(ENC_FirstDecode,0,0,0,0);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2022`
- Path: `secrecy/secrecy.c`
- Commit: `b71ad8a555dea27498fa5173c0489333ddfb9359`
- URL: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/secrecy/secrecy.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
