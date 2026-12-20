# helpers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-088BF1172F43FCF6`
> Repository: Nautilus-Institute/quals-2022
> Original path: pretty-random-function/src/helpers.c
> Source: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/pretty-random-function/src/helpers.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Quals 2022
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  include  include "openssl/rand.h" include "openssl/crypto.h" include "openssl/ssl.h" include "challenge_consts.h" include "ssl_helper.h"

## Concept

include  include  include  include  include  include  include  include  include  include "openssl/rand.h" include "openssl/crypto.h" include "openssl/ssl.h" include "challenge_consts.h" include "ssl_helper.h"

## Objective

Use the documented helpers script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- helpers
- crypto

## Tools

openssl, dig

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  include  include "openssl/rand.h" include "openssl/crypto.h" include "openssl/ssl.h" include "challenge_consts.h" include "ssl_helper.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: helpers

Run the documented helpers script with challenge-specific values.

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

#include "openssl/rand.h"
#include "openssl/crypto.h"
#include "openssl/ssl.h"
#include "challenge_consts.h"
#include "ssl_helper.h"

int socketFD = -1;
uint32_t dataSent = 0;
uint32_t dataRecieved = 0;

int do_tcp_listen(const char *server_ip, uint16_t port)
{
    struct sockaddr_in addr;
    int optval = 1;
    int lfd;
    int ret;

    lfd = socket(AF_INET, SOCK_STREAM, 0);
    if (lfd  max_psk_len)
    {
        result_len = max_psk_len - 1;
    }

    memcpy(psk, result, result_len);
    dumpBuf("SPSK", psk, result_len);

    return result_len;
err:
    return 0;
}

void sleepThread() // this gives a function without a stack canary to ovewrite from the other thread, so you don't need a full pivot
{
    struct timeval timeout;
    timeout.tv_sec = 0;
    timeout.tv_usec = 0x300;
    select(0,NULL,NULL,NULL,&timeout);
}

int doPOWChallenge()
{
    PRINT("Starting POW Challenge with client\n");
    uint8_t challenge[POW_CHAL_SIZE]; 
    uint8_t resp[POW_CHAL_RESP_SIZE]; 
    SHA512_CTX ctx;
    unsigned char digest[SHA512_DIGEST_LENGTH];
    uint32_t ret;

    RAND_bytes(challenge,POW_CHAL_SIZE);

    dumpBuf("CHA1", challenge, POW_CHAL_SIZE);
    write(socketFD, challenge, POW_CHAL_SIZE); //well below mtu
    read(socketFD, resp, POW_CHAL_RESP_SIZE); //well below mtu should be safe
    dumpBuf("RESP", resp, POW_CHAL_RESP_SIZE);
    dumpBuf("CHA2", challenge, POW_CHAL_SIZE);

    if(memcmp(resp, challenge, POW_CHAL_SIZE) != 0)
    {
        return -1;
    }
    PRINT("Client responded with chal\n");

    SHA384_Init(&ctx);
    SHA384_Update(&ctx, resp, POW_CHAL_RESP_SIZE);
    SHA384_Final(digest, &ctx);
    dumpBuf("DIG", digest, 4);

    ret = digest[0] | (digest[1]<<8) | (digest[2] << 16) | (digest[3] << 24);
    ret = ret & POW_MASK;
    
    PRINT("Challenge result = %d\n", ret==0);
    return (ret == 0);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2022`
- Path: `pretty-random-function/src/helpers.c`
- Commit: `b71ad8a555dea27498fa5173c0489333ddfb9359`
- URL: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/pretty-random-function/src/helpers.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
