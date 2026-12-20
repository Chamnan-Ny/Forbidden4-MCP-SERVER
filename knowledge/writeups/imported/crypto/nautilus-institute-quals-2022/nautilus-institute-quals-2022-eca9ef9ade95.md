# encryption

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68F4306FECFDC2ED`
> Repository: Nautilus-Institute/quals-2022
> Original path: secrecy/encryption.c
> Source: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/secrecy/encryption.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Quals 2022
**Difficulty:** 

## Description

include  include  include "secrecy.h" include "aes.h" include "crc.h" include "firstdecodeoffset.h"

## Concept

include  include  include "secrecy.h" include "aes.h" include "crc.h" include "firstdecodeoffset.h"

## Objective

Use the documented encryption script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- encryption
- crypto

## Phases

### analysis: Review the documented script

include  include  include "secrecy.h" include "aes.h" include "crc.h" include "firstdecodeoffset.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: encryption

Run the documented encryption script with challenge-specific values.

```c
#include 
#include 
#include "secrecy.h"
#include "aes.h"
#include "crc.h"
#include "firstdecodeoffset.h"

//note, these two keys are altered in 2 places during init
uint8_t FuncKeyData[AES_BLOCKLEN] = {0xe1, 0x8c, 0x9b, 0x4d, 0x60, 0xb2, 0xaf, 0x4a, 0x4a, 0x1f, 0xf7, 0x3f, 0xc5, 0x0d, 0x62, 0x5b};
uint8_t StrKeyData[AES_BLOCKLEN] = {0xcb, 0x52, 0xda, 0x85, 0xc5, 0x79, 0xd4, 0x35, 0x95, 0xd5, 0x03, 0x60, 0x75, 0x3e, 0x99, 0xb2};

//do this to make it less obvious that the value is fixed
uint32_t EncFuncTableCRC = 0x11223344;

__attribute__((constructor)) static void AlterKeyData()
{
	FuncKeyData[5] = 0xd2;
	StrKeyData[8] = 0x85;
}

uint64_t ConfirmFuncTable(uint64_t Func)
{
	int32_t gen_crc;
	uint64_t RIP;
	uint64_t TempAddr;

	//calculate our RIP
	RIP = (uint64_t)EncryptedFuncs[0].Func - FIRST_DECODE_OFFSET;

	DecryptFunc(ENC_crc32);

	//generate a crc of the EncryptedFuncs table
	gen_crc = 0;
	for(int i = 0; i  ENCRYPTED_FUNC_COUNT)
		return 0;

	if((Func > ENCRYPTION_START_CRC_CHECK) && !ConfirmFuncTable(Func))
		exit(0);

	//decrypt the function
	if(!DecryptFunc(Func)) {
		exit(0);
	}

	//call the function
	Ret = EncryptedFuncs[Func].Func(Param1, Param2, Param3, Param4);

	//encrypt the function
	EncryptFunc(Func);

	return Ret;
}

int DecryptFunc(EncryptedFuncEnum Func)
{
	int64_t enc_funclen, dec_funclen, orig_funclen;
	int32_t gen_crc;

	//decrypt an encrypted function

	//get the original function length by looking up the CRCs
	if(Func >= ENCRYPTION_START_CRC_CHECK) {
		for(enc_funclen = 0, dec_funclen = 0x100; enc_funclen = ENCRYPTION_START_CRC_CHECK) {
		//get the original function length by looking up the CRCs
		for(funclen1 = 0, funclen2 = 0x100; funclen1  0; i--)
		buffer[buflen+i-1] = PaddingLen;

	buflen += PaddingLen;

	//go through and decrypt a block
	AES_init_ctx_iv(&ctx, Key, IV);
	AES_CBC_encrypt_buffer(&ctx, buffer, buflen);

	return buflen;
}

uint32_t DecryptBlock(const uint8_t *Key, uint8_t *buffer, uint32_t buflen, uint8_t *IV) {
	struct AES_ctx ctx;
	uint8_t PaddingLen;
	uint8_t TempBuffer[32];

	if(buflen == 32) {
		memcpy(TempBuffer, buffer, sizeof(TempBuffer));
	}

	//go through and decrypt a block
	AES_init_ctx_iv(&ctx, Key, IV);
	AES_CBC_decrypt_buffer(&ctx, buffer, buflen);

	//now handle padding bytes
	PaddingLen = buffer[buflen-1];
	if(((uint8_t)(PaddingLen-1) >= AES_BLOCKLEN)) {
		return INVALID_DECRYPT_BLOCK;
	}
	else {
		//make sure all bytes match for padding allowing a padding oracle attack
		for(uint32_t i = PaddingLen; i; i--) {
			if(buffer[buflen-i] != PaddingLen)
				return INVALID_PADDING;
		}
	}

	return buflen - PaddingLen;
}

ENCRYPT(DecryptStr)
{
	EncryptStrStruct *StrData = (EncryptStrStruct *)Param1;
	int64_t dec_len;
	uint8_t StrIV[16];

	//decrypt a string
	dec_len = StrData->Size + (AES_BLOCKLEN - (StrData->Size % AES_BLOCKLEN));

	//copy the low byte of StrSize into the rest of StrIV
	memset(StrIV, StrData->Size & 0xff, sizeof(StrIV));

	//now decrypt the string
	dec_len = DecryptBlock(StrKeyData, StrData->Str, dec_len, StrIV);
	if(dec_len != StrData->Size) {
		return 0;
	}

	return 1;
}

ENCRYPT(EncryptStr)
{
	EncryptStrStruct *StrData = (EncryptStrStruct *)Param1;
	int64_t dec_len;
	uint8_t StrIV[16];

	//encrypt a string

	//copy the low byte of StrSize into the rest of StrIV
	memset(StrIV, StrData->Size & 0xff, sizeof(StrIV));

	//now encrypt the string
	EncryptBlock(StrKeyData, StrData->Str, StrData->Size, StrIV);

	return 1;
}

//create a .tm_clone_table area, we embed this into the .data area via a custom linker script
//so it doesn't show up as a separate section but in order to make use of this during load we need this section name
static uint64_t __TMC_END__[] __attribute__((used, section(".tm_clone_table"), aligned(sizeof(void*)))) = { };
static uint64_t __TMC_LIST__[] __attribute__((used, section(".tm_clone_table"), aligned(sizeof(void*)))) = { 0 };

void _ITM_registerTMCloneTable(void *ptr, void *size)
{
	FuncKeyData[1] = 0x6c;
	StrKeyData[3] = 0x05;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2022`
- Path: `secrecy/encryption.c`
- Commit: `b71ad8a555dea27498fa5173c0489333ddfb9359`
- URL: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/secrecy/encryption.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
