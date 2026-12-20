# state machine

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F6CABDDEE6154BB`
> Repository: Nautilus-Institute/quals-2022
> Original path: secrecy/state_machine.c
> Source: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/secrecy/state_machine.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2022
**Difficulty:** 

## Description

include  include "secrecy.h" define CheckBuffer CheckBuffer.Data

## Concept

include  include "secrecy.h" define CheckBuffer CheckBuffer.Data

## Objective

Use the documented state machine script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- state machine
- miscellaneous

## Phases

### analysis: Review the documented script

include  include "secrecy.h" define CheckBuffer CheckBuffer.Data

**Expected:** The script's inputs and assumptions match the target.

### exploitation: state machine

Run the documented state machine script with challenge-specific values.

```c
#include 
#include "secrecy.h"

//i'm abusing shit to force specific distance
typedef struct DataStruct {
	uint8_t PaddingBuffer[0x48];
	uint8_t Data[AES_BLOCKLEN*2];
} DataStruct;
DataStruct CheckBuffer __attribute__((section(".state_machine.bss.1")));
#define CheckBuffer CheckBuffer.Data

uint8_t DataBuffer[AES_BLOCKLEN] __attribute__((section(".state_machine.bss")));
uint8_t CommandBuffer[AES_BLOCKLEN - 2] __attribute__((section(".state_machine.bss")));
int64_t BitOffset __attribute__((section(".state_machine.bss")));
int64_t DataOffset __attribute__((section(".state_machine.bss")));
int64_t CheckOffset __attribute__((section(".state_machine.bss")));

ENCRYPT(InitStateMachine)
{
	//Param1 - Command Buffer
	//Param2 - Pointer to original inputted identity
	//Param3 - Length of original identity
	uint64_t gen_crc;

	BitOffset = 0;
	DataOffset = 0;
	CheckOffset = 0;

	CallFunc(ENC_Memcpy, CommandBuffer, Param1, (void *)(sizeof(CommandBuffer)), 0);
	CallFunc(ENC_Memcpy, DataBuffer, Param2, (void *)(sizeof(DataBuffer)), 0);
	CallFunc(ENC_Memset, CheckBuffer, 0, (void *)(sizeof(CheckBuffer)), 0);

	//loop through and setup the check buffer
	for(int i = 0; i >= (16 - (BitOffset % 8) - BitCount);
	Bits &= ((1  (sizeof(CommandBuffer) * 8))
		return INVALID_STATE;

	return Bits;
}

ENCRYPT(RunStateMachine)
{
	int Run = 1;
	int64_t Ret;

	Ret = CallFunc(ENC_InitStateMachine, Param1, Param2, Param3, 0);
	if(Ret != 0)
		return Ret;

	while(Run) {
		//figure out the command
		Ret = CallFunc(ENC_GetBits, (void *)3, 0, 0, 0);
		if(Ret > 4;
	CheckOffset += Bits;
	if(CheckOffset >= (int64_t)sizeof(CheckBuffer))
		return INVALID_STATE;

	return 1;
}

ENCRYPT(XorData)
{
	int8_t Bits;
	int64_t TempCheckOffset = CheckOffset;

	//get 4 bits
	Bits = CallFunc(ENC_GetBits, (void *)4, 0, 0, 0);
	if(Bits = sizeof(DataBuffer))
			return INVALID_STATE;

		if(TempCheckOffset >= (int64_t)sizeof(CheckBuffer))
			return INVALID_STATE;
		
		CheckBuffer[TempCheckOffset] ^= DataBuffer[DataOffset];
		TempCheckOffset++;
		DataOffset++;
		Bits--;
	}

	return 1;
}

ENCRYPT(Rol)
{
	int8_t RolBits;
	int8_t RolBytes;
	uint8_t FirstByte;
	uint16_t CurBytes;
	int i;

	//3 bits for number of bits to rotate by
	//4 bits for how many bytes of data to rotate

	//get 3 bits
	RolBits = CallFunc(ENC_GetBits, (void *)3, 0, 0, 0);
	if(RolBits = sizeof(CheckBuffer))
		return INVALID_STATE;

	//rotate the needed number of bytes by the specified number of bits
	FirstByte = CheckBuffer[CheckOffset];
	for(i = 0; i > 8;
	}

	//now fix up the last byte
	CurBytes = ((uint16_t)CheckBuffer[CheckOffset + i] > 8;
	return 1;
}

ENCRYPT(Add)
{
	int8_t Bits;

	//get 3 bits
	Bits = CallFunc(ENC_GetBits, (void *)3, 0, 0, 0);
	if(Bits < 0)
		return Bits;

	CheckBuffer[CheckOffset] += Bits + 1;
	return 1;
}

ENCRYPT(Sub)
{
	int8_t Bits;

	//get 3 bits
	Bits = CallFunc(ENC_GetBits, (void *)3, 0, 0, 0);
	if(Bits < 0)
		return Bits;

	CheckBuffer[CheckOffset] -= (Bits + 1);
	return 1;
}

ENCRYPT(And)
{
	int8_t Bits;

	//get 4 bits
	Bits = CallFunc(ENC_GetBits, (void *)4, 0, 0, 0);
	if(Bits < 0)
		return Bits;

	CheckBuffer[CheckOffset] &= Bits;
	return 1;
}

ENCRYPT(BitFlip)
{
	CheckBuffer[CheckOffset] = ~CheckBuffer[CheckOffset];
	return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2022`
- Path: `secrecy/state_machine.c`
- Commit: `b71ad8a555dea27498fa5173c0489333ddfb9359`
- URL: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/secrecy/state_machine.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
