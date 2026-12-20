# mamboclient

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B77B9779D9EDB652`
> Repository: Nautilus-Institute/finals-2022
> Original path: mambo/mamboclient.c
> Source: https://github.com/Nautilus-Institute/finals-2022/blob/105a488841f4a22d3eef023622a3e2521923569d/mambo/mamboclient.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Finals 2022
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include "mambo.h"

## Concept

include  include  include  include  include  include  include  include "mambo.h"

## Objective

Use the documented mamboclient script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- mamboclient
- miscellaneous

## Tools

radare2

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include "mambo.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: mamboclient

Run the documented mamboclient script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#include "mambo.h"

struct cryptoStateStruct randomGenerator;

int baseConnect(char * target, int port)
{
	int socketFD;
	struct sockaddr_in server_addr;
	socketFD = socket(AF_INET, SOCK_STREAM, 0);
    struct timeval timeout;

	if(socketFD  length)
	{
		exit(244);
	}
	numBytes = 0;
	while (numBytes = length)
		{
			return 0;
		}
	}
}

int doPoll(int targetFD)
{
	uint8_t keyBuf[CRYPTO_KEY_LEN];
	baseFD = targetFD;

	uint8_t recvBuf[4096*3];
	uint8_t sndBuf[4096*8];

	struct regStruct remoteRS;

	uint8_t mathCommands[]   = { ADD_CMD, SUB_CMD, MUL_CMD, DIV_CMD, XOR_CMD, ROL_CMD, ROR_CMD };
	uint8_t memoryCommands[] = { LD4_CMD, LD8_CMD, ST4_CMD, ST8_CMD, PUSH_CMD, POP_CMD };

	uint8_t numRegisters;
	uint8_t registersToUse[40] = { 0 };
	size_t offset = 0;

	int numMathCommands   = PRGA(&randomGenerator) * 2;
	int numIOCommands     = PRGA(&randomGenerator);
	int numMemoryCommands = PRGA(&randomGenerator);

	if(read(targetFD, &keyBuf, CRYPTO_KEY_LEN) != 16)
	{
		return FAILED_TO_SET_KEYS;
	}
	

	for(int i = 0; i < NUM_BASE_REG; i++)
	{
		regs.base[i] = 0 ;		
	}
	regs.sp = FAKE_HEAP_SIZE/2 ;
	
	LOGI("Got Crypto Key ");
	for(int i = 0; i < CRYPTO_KEY_LEN; i++)
	{
		LOGI("%02X ", keyBuf[i]);
	}
	LOGI("\n");

	initCryptoState(keyBuf, &serverCryptoState, 9);
	initCryptoState(keyBuf, &clientCryptoState, 3);
	memset(&remoteRS, 0, sizeof(struct regStruct));

	numRegisters = (PRGA(&randomGenerator) % NUM_BASE_REG) + 6;
	LOGI("Setting %d registers\n", numRegisters);

	for(int i = 0; i < numRegisters; i++)
	{
		registersToUse[i] = PRGA(&randomGenerator) % NUM_BASE_REG;
		LOGI("Setting R%02d\n", registersToUse[i]);
		offset += setRegister(sndBuf + offset, registersToUse[i], PRGA(&randomGenerator), PRGA(&randomGenerator));
	}
	LOGI("Doing %02d math commands\n", numMathCommands);

	for(int i = 0; i < numMathCommands; i++)
	{
		uint8_t r1,r2, command;
		r1=PRGA(&randomGenerator) % numRegisters;
		r2=PRGA(&randomGenerator) % numRegisters;
		command = mathCommands[PRGA(&randomGenerator) % sizeof(mathCommands)];
		offset += encodeInstruction(command, r1, r2, 0, 0, sndBuf + offset);
	}
	
	writeBuffer(sndBuf, offset);

	parseData(sndBuf, offset);

	for(int i = 0; i < NUM_BASE_REG; i++)
	{
		remoteRS.base[i] = getRegister(i);
		LOGI("Reg %02d: %016lX %016lx\n",i, remoteRS.base[i], regs.base[i] );
		if(remoteRS.base[i] != regs.base[i]){
			exit(253);
		}
	}

	numIOCommands = numIOCommands & 1;
	
	LOGI("NIC = %d %d\n", numIOCommands, numIOCommands&1);

	if((numIOCommands & 2) == 2)
	{
		LOGI("Writing out a buffer\n");
		size_t bytesToWrite;
		uint8_t r1, r2, r3;
		uint8_t lenLow, lenHigh;
		
		r1 = PRGA(&randomGenerator) % NUM_BASE_REG;
		r2 = PRGA(&randomGenerator) % NUM_BASE_REG;
		r3 = PRGA(&randomGenerator) % NUM_BASE_REG;

		lenLow = PRGA(&randomGenerator);
		lenHigh = PRGA(&randomGenerator) % 4;
		bytesToWrite = (lenLow | (lenHigh<<8));

		offset += setRegister(sndBuf + offset, r1, PRGA(&randomGenerator), PRGA(&randomGenerator) % 25);
		offset += setRegister(sndBuf + offset, r2, PRGA(&randomGenerator) % 60, 0);
		offset += setRegister(sndBuf + offset, r3, lenLow, lenHigh);
		offset += encodeInstruction(RD_BUF, r1, r2, r3, 1, sndBuf + offset);
		offset += bytesToWrite;
		for(int i = 0; i < bytesToWrite; i++)
		{
			sndBuf[offset++] = PRGA(&randomGenerator);
		}
		writeBuffer(sndBuf, offset);
		shouldWrite = 0;
		LOGI("Before parse %03d\n",__LINE__);
		parseData(sndBuf, offset);
		LOGI("AFTER parse  %03d\n", __LINE__);
		shouldWrite = 1;
		offset = 0;
	}

	if((numIOCommands & 1) == 1)
	{
		LOGI("Reading out a buffer\n");
		size_t bytesToRead = PRGA(&randomGenerator) + PRGA(&randomGenerator);
		uint8_t r1, r2, r3;
		size_t bytesRead;
		uint8_t lenLow, lenHigh;

		r1 = PRGA(&randomGenerator) % NUM_BASE_REG;
		r2 = PRGA(&randomGenerator) % NUM_BASE_REG;
		r3 = PRGA(&randomGenerator) % NUM_BASE_REG;

		lenLow = PRGA(&randomGenerator);
		lenHigh = PRGA(&randomGenerator) % 2;
		bytesToRead = (lenLow | (lenHigh<<8));
		offset += setRegister(sndBuf + offset, r1, PRGA(&randomGenerator), PRGA(&randomGenerator) % 25);
		offset += setRegister(sndBuf + offset, r2, PRGA(&randomGenerator) % 60, 0);
		offset += setRegister(sndBuf + offset, r3, lenLow, lenHigh);
		offset += encodeInstruction(WR_BUF, r1, r2, r3, 1, sndBuf + offset);

		writeBuffer(&sndBuf,offset);
		sleep(1);

		bytesRead = getData(recvBuf, bytesToRead);
		LOGI("BR= %04ld %04ld\n", bytesRead, bytesToRead);

		shouldWrite = 0;
		LOGI("Before parse %03d\n",__LINE__);
		parseData(sndBuf, offset);
		LOGI("AFTER parse  %03d\n", __LINE__);
		shouldWrite = 1;

	}

	offset = 0;

	for(int i = 0; i < numMemoryCommands; i++)
	{
		uint8_t whichCmd = memoryCommands[PRGA(&randomGenerator) % sizeof(memoryCommands)];
		uint8_t r1, r2;
		r1 = PRGA(&randomGenerator) % NUM_BASE_REG;
		r2 = PRGA(&randomGenerator) % NUM_BASE_REG;

		offset += encodeInstruction(whichCmd, r1, r2, 0, 1,  sndBuf + offset);
	}

	writeBuffer(sndBuf, offset);

	LOGI("Before parse\n");
	shouldWrite = 0;
	parseData(sndBuf, offset);
	shouldWrite = 1;
	LOGI("AFTER parse\n");

	for(int i = 0; i < NUM_BASE_REG; i++)
	{
		remoteRS.base[i] = getRegister(i);
		LOGI("Reg %02d: %016lX %016lx\n",i, remoteRS.base[i], regs.base[i] );
		if(remoteRS.base[i] != regs.base[i]){
			LOGI("FAILED\n");
			exit(254);
		}
	}

	LOGI("[+] Success\n");

	return 0;
}

int main(int argc, char *argv[])
{
    
    int targetFD;
	uint8_t cryptoKeyBuf[CRYPTO_KEY_LEN];
	char * target;
	char * seed;
	int port;
	char * portString;

	fakeHeap = malloc(FAKE_HEAP_SIZE);
    dataBuffer = malloc(8192*4);
	memset(fakeHeap, 0, FAKE_HEAP_SIZE);
	memset(cryptoKeyBuf, 0, CRYPTO_KEY_LEN);

	target = getenv("HOST");
	portString = getenv("PORT");
	seed = getenv("SEED");

	if(target == NULL)
	{
		LOGI("Failed to get target\n");
		exit(1);
	}
	if(portString == NULL)
	{
		LOGI("Failed to get port\n");
		exit(2);
	}
	if(seed == NULL)
	{
		LOGI("Failed to get seed\n");
		exit(3);
	}
	port = atoi(portString);
	LOGI("Attempting poll on %s:%d with seed %s\n", target, port, seed);

    targetFD = baseConnect(target,port );

    if(targetFD < 0)
    {
    	printf("[!] Failed to connect to %s\n", target);
    	exit(250);
    }
    
    memset(cryptoKeyBuf, 0, CRYPTO_KEY_LEN);
    

    strncpy((char*)cryptoKeyBuf, seed , CRYPTO_KEY_LEN);

	initCryptoState(cryptoKeyBuf, &randomGenerator, 11);

    return doPoll(targetFD);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/finals-2022`
- Path: `mambo/mamboclient.c`
- Commit: `105a488841f4a22d3eef023622a3e2521923569d`
- URL: https://github.com/Nautilus-Institute/finals-2022/blob/105a488841f4a22d3eef023622a3e2521923569d/mambo/mamboclient.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
