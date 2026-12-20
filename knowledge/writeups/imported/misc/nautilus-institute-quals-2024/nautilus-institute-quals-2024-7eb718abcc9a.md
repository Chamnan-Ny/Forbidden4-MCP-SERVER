# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E52A0AF7D55B1179`
> Repository: Nautilus-Institute/quals-2024
> Original path: walker/src/main.c
> Source: https://github.com/Nautilus-Institute/quals-2024/blob/5e15c5e1a2cb100f86c22e759536327e23af5bf8/walker/src/main.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2024
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include "walk.h" define CSTATE_SIZE 2048

## Concept

include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include "walk.h" define CSTATE_SIZE 2048

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include "walk.h" define CSTATE_SIZE 2048

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#include "walk.h"

struct bufData * ringStart;

#define CSTATE_SIZE 2048
    int cStateI = 0;
    int cStateJ = 0;
struct cryptoStruct {
    uint8_t cryptoStateRead[CSTATE_SIZE];
    uint8_t cryptoStateWrite[CSTATE_SIZE];
    uint8_t cryptoKey[KEYSIZE];
    char urandom[64];
};

static struct cryptoStruct globalCrypt;

static int baseFD;
int do_tcp_accept(int lfd);
void handle_sigchld(int sig) ;
int do_tcp_listen(const char *server_ip, uint16_t port);
void pipeHandle(int sig);
void fpeHandle(int sig);
static int writeData(uint8_t * buf, unsigned int length);
static void initPRGA(uint8_t * cryptoState, int tweak);
static char PRGA(uint8_t * cryptoState) ;
void printBlockData(struct bufData * cBlock);
static int readData(uint8_t * buf, unsigned int length);

#ifdef DEBUG
int debugFD;
#endif

void pipeHandle(int sig)
{
    LOGI("I got a pipe\n");
    return ;
}

#ifdef DEBUG
void printBuf(uint8_t * buf, int len)
{
    for(int i = 0; i  0) {}
  errno = saved_errno;
}

static int __attribute__((always_inline))  readData(uint8_t * buf, unsigned int length)
{
    int readLen = 0;
    while(readLen next)
    {
        if((cBlock->flags & BLOCK_USED == 0) &&
            (cBlock->flags & BLOCK_USED == 0))
        {
            if(cBlock->next->flags & LAST_BLOCK)
            {
                cBlock->flags = LAST_BLOCK;
            }

            cBlock->size += cBlock->next->size + sizeof(struct bufData);
            cBlock->next=cBlock->next->next;
            if(cBlock->next)
            {
                cBlock->next->prev = cBlock;
            }
        }
        cBlock = cBlock->next;
    }
}

static void __attribute__((always_inline)) doAlloc()
{
    unsigned int size;
    struct bufData * cBlock = ringStart;
    int i = 0;

    if(readData((uint8_t*) &size, sizeof(size)) flags & BLOCK_USED) == 0) && ((cBlock->size + sizeof(struct bufData)) > size))
        {

            LOGI("Allocating %p\n", cBlock);
            LOGI("Checking Block %d %d %d %d\n",i++, (cBlock->flags & BLOCK_USED)==0, cBlock->size + sizeof(struct bufData), size );

            struct bufData * nextBlock = cBlock->next;
            cBlock->next = (struct bufData *) (((uintptr_t)cBlock) + sizeof(struct bufData) + size);
            LOGI("CB=%p CBN=%p DIFF = %u %u\n", cBlock, cBlock->next, (uintptr_t)cBlock->next - (uintptr_t)cBlock, size);
            if(nextBlock) {
                nextBlock->prev = cBlock->next;
            }
            
            cBlock->flags = BLOCK_USED;
            cBlock->next->next = nextBlock;
            cBlock->next->flags = BLOCK_FREE;
            cBlock->next->prev = cBlock;

            cBlock->next->size = cBlock->size - size - sizeof(struct bufData);
            cBlock->size = size;
            cBlock->allocFunc = (uintptr_t)doAlloc;
            break;
        }
        cBlock = cBlock->next;   
    }
}

static void __attribute__((always_inline)) innerFree()
{
    unsigned int size;
    struct bufData * cBlock = ringStart;
    int whichBlock = 0;
    int blockCountNum = 0;
    
    if(readData((uint8_t*) &whichBlock, sizeof(whichBlock)) prev);
            if(cBlock->prev)
            {
                LOGI("Fixing Prev Block\n");
                if(cBlock->next)
                {
                    cBlock->next->prev=cBlock->prev;
                }
                cBlock->prev->next=cBlock->next;
                cBlock->prev->flags = cBlock->prev->flags ^ BLOCK_USED;
                cBlock->prev->size += cBlock->size + sizeof(struct bufData);
            }

            coalesceBlocks();
            break;
        }
        cBlock = cBlock->next;
        blockCountNum++;
    }

    return;
}

void printBlockData(struct bufData * cBlock)
{
    LOGI("CBlock = %p\n", cBlock);
    LOGI("Next = %p\n", cBlock->next);
    LOGI("Prev = %p\n", cBlock->prev);
    LOGI("Size = %ld\n", cBlock->size);
    LOGI("Flags = %ld %d %d\n", cBlock->flags, BLOCK_USED, cBlock->flags & BLOCK_USED);
    LOGI("\n\n");
}

static void __attribute__((always_inline))  doStats()
{

    LOGI("Giving Flags\n");
    int flags = ringStart->flags;
    writeData((void*) &(ringStart->flags), sizeof(ringStart->flags));
    ringStart->flags = flags;

    struct bufData * cBlock = ringStart;
    LOGI("Doing Stats=%p %p\n", cBlock, cBlock->next);
    while(cBlock)
    {
        printBlockData(cBlock);
        cBlock = cBlock->next;
    }
}

static void __attribute__((always_inline))  doBug()
{
    int whichBlock, sizeToWrite;
    struct bufData * cur = ringStart;
    if(readData((uint8_t*) &sizeToWrite, sizeof(sizeToWrite)) next;
    }

    if((cur->flags & BLOCK_USED != 0))
    {
        for(int i = 0; i data[i] = cur->data[i] ^ PRGA(globalCrypt.cryptoStateWrite);
        }
    }
}

static void  __attribute__((always_inline)) doPropogateData()
{
    int whichBlock, sizeToWrite;
    struct bufData * cur = ringStart;
    if(readData((uint8_t*) &whichBlock, sizeof(whichBlock)) next;
    }
    LOGI("Writing %d into %d(%p) %d %d\n",sizeToWrite, whichBlock, cur, cur->size, cur->flags & BLOCK_USED);
    if((cur->flags & BLOCK_USED != 0) && ( cur->size > sizeToWrite))
    {
        LOGI("Doing write %p %d\n",&cur->data[0], sizeToWrite);
        readData(&cur->data[0], sizeToWrite);
    }    
}

static void __attribute__((always_inline)) processBlocks()
{
    struct bufData * cBlock = ringStart;
    __int128 avg = 0;
    unsigned long long count = 0;
    
    while(cBlock)
    {
        if(cBlock->flags & BLOCK_USED)
        {
            for(int i = 0 ; i size; i+= sizeof(avg))
            {
                avg += *(uint64_t *)&cBlock->data[i];
                count++;
            }
        }
        cBlock = cBlock->next;
    }
    writeData((void*) &avg, sizeof(avg));
    writeData((void*) &count, sizeof(count));
}

static void __attribute__((always_inline)) getBlockData()
{
    struct bufData * cBlock = ringStart;

    unsigned long long count = 0;
    int whichBlock  = 0;
    readData(&whichBlock, sizeof(whichBlock));
    LOGI("Getting block %d\n", whichBlock);
    
    while(cBlock)
    {
        if(whichBlock == 0)
        {
            unsigned int cBlockSize = cBlock->size;
            LOGI("Writing block %p of size %d\n", cBlock, cBlock->size);
            writeData(&cBlock->size, sizeof(cBlock->size));
            LOGI("Wrote Size %d\n", cBlockSize);
            writeData(&cBlock->data[0], cBlockSize);
            LOGI("Wrote Data\n");
            break;
        }
        whichBlock--;
        cBlock = cBlock->next;
    }

}

void rekey(void)
{
    LOGI("Opening URANDOM FD %s\n", globalCrypt.urandom);
    int urandomFd = open(globalCrypt.urandom, O_RDONLY);
    if(read(urandomFd, globalCrypt.cryptoKey, KEYSIZE) next = NULL;
    ringStart->prev = NULL;
    ringStart->flags =  FIRST_BLOCK | LAST_BLOCK;
    ringStart->size = BUCKET_SIZE;

    strcpy(globalCrypt.urandom, "/dev/urandom");

#ifdef DEBUG
    unlink("blah.log");
    debugFD =  open("blah.log", O_CREAT | O_WRONLY, 0777);
#endif
    LOGI("STARTING\n");
    LOGI("Alloct Ptr = %p CBLOCK = %d %p\n",doAlloc, sizeof(struct bufData), &globalCrypt.urandom);
    rekey();

    initPRGA(globalCrypt.cryptoStateRead,1);
    initPRGA(globalCrypt.cryptoStateWrite,31);

	while(1)
	{
        if(readData((uint8_t*) &cmd, sizeof(cmd)) < 0)
        {
            LOGI("CMD FAILED\n");
            exit(0);
        }
        LOGI("Got CMD = %d\n", cmd);

        switch(cmd)
        {
            case CMD_ALLOC:
                doAlloc();
                break;
            case CMD_STATS:
                LOGI("Stats?\n");
                doStats();
                break;
            case CMD_READINTOBUF:
                doPropogateData();
                break;
            case CMD_REKEY:
                rekey();
                break;
            case CMD_PROCESS:
                processBlocks();
                break;
            case CMD_FREE:
                innerFree();
                break;
            case CMD_BUG:
                doBug();
                break;
            case CMD_NOP:
#ifdef DEBUG
            printBuf(ringStart, BUCKET_SIZE);
#endif
                break;
            case CMD_GETDATA:
                getBlockData();
                break;
            default:
                LOGI("WTF %s\n", globalCrypt.urandom);
                doStats();
                exit(0);

        }

	}
}

int main()
{

    struct sigaction sa;

    sa.sa_handler = &handle_sigchld;
    sigemptyset(&sa.sa_mask);
    sa.sa_flags = SA_RESTART | SA_NOCLDSTOP;
    if (sigaction(SIGCHLD, &sa, 0) == -1) {
      perror(0);
      exit(1);
    }

    sa.sa_handler = &pipeHandle;
    sigemptyset(&sa.sa_mask);
    sa.sa_flags = SA_RESTART | SA_NOCLDSTOP;
    if (sigaction(SIGPIPE, &sa, 0) == -1) {
      perror(0);
      exit(1);
    }

    alarm(50);

    doChallenge();
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2024`
- Path: `walker/src/main.c`
- Commit: `5e15c5e1a2cb100f86c22e759536327e23af5bf8`
- URL: https://github.com/Nautilus-Institute/quals-2024/blob/5e15c5e1a2cb100f86c22e759536327e23af5bf8/walker/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
