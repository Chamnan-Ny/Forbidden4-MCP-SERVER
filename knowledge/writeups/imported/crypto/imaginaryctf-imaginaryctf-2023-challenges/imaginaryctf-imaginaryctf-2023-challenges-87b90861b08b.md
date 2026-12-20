# elliptic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AD031E1639637324`
> Repository: ImaginaryCTF/ImaginaryCTF-2023-Challenges
> Original path: Crypto/elliptic/challenge/elliptic.c
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Crypto/elliptic/challenge/elliptic.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** ImaginaryCTF 2023 Challenges
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  define ECC_CURVE secp128r1 include "ecc.h"

## Concept

include  include  include  include  include  include  include  include  define ECC_CURVE secp128r1 include "ecc.h"

## Objective

Use the documented elliptic script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- elliptic
- crypto

## Tools

openssl

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  define ECC_CURVE secp128r1 include "ecc.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: elliptic

Run the documented elliptic script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define ECC_CURVE secp128r1
#include "ecc.h"

struct signature {
  uint8_t r[NUM_ECC_DIGITS];
  uint8_t s[NUM_ECC_DIGITS];
  uint8_t hash[NUM_ECC_DIGITS+0x30]; // padding
  char msg[64];
};

struct signature *used[128];
EccPoint publicKey;
uint8_t privateKey[NUM_ECC_DIGITS];
uint8_t p_random[NUM_ECC_DIGITS];
struct signature *sigs[128];
int idx = 0;
int ox = 0;

void refreshNonce() {
  int fd = open("/dev/urandom", O_RDONLY);
  if (fd msg, sizeof(sigs[idx]->msg));
  SHA1(sigs[idx]->msg, sizeof(sigs[idx]->msg), sigs[idx]->hash);
  ecdsa_sign(sigs[idx]->r, sigs[idx]->s, privateKey, p_random, sigs[idx]->hash);

  printf("r = ");
  for (int i = 0; i r); i++) {
    printf("%02X", (unsigned char)sigs[idx]->r[i]);
  }
  printf("\n");
  printf("s = ");
  for (int i = 0; i s); i++) {
    printf("%02X", (unsigned char)sigs[idx]->s[i]);
  }
  printf("\n");

  idx++;
  idx %= 128;
}

void editMessage() {
  uint8_t r[NUM_ECC_DIGITS];
  uint8_t s[NUM_ECC_DIGITS];
  char tmp[1024];
  uint8_t hash[NUM_ECC_DIGITS+0x100]; // padding
  char msg[64];

  int ix = -1;

  refreshNonce();

  memset(r, 0, sizeof(r));
  memset(s, 0, sizeof(s));
  memset(tmp, 0, sizeof(tmp));
  memset(hash, 0, sizeof(hash));
  memset(msg, 0, sizeof(msg));

  puts("Enter the signature of the message you wish to edit:");
  printf("r = ");
  read(0, tmp, 1024);
  OPENSSL_hexstr2buf_ex(r, sizeof(r), 0, tmp, '\0');
  printf("s = ");
  read(0, tmp, 1024);
  OPENSSL_hexstr2buf_ex(s, sizeof(s), 0, tmp, '\0');
  puts("Enter the current contents of the message you wish to edit:");
  read(0, msg, sizeof(msg));
  SHA1(msg, sizeof(msg), hash);

  if (ecdsa_verify(&publicKey, hash, r, s) == 0) {
    puts("Signature verification failed.");
    return;
  }

  for (int i=0; ir, sizeof(r)) == 0 && memcmp(s, used[i]->s, sizeof(s)) == 0) {
        puts("Invalid signed message!");
        _exit(-1);
        break;
      }
    }
  }

  for (int i=0; ir, sizeof(r)) == 0 && memcmp(s, sigs[i]->s, sizeof(s)) == 0) {
        ix = i;
        break;
      }
    }
  }

  used[ox] = malloc(sizeof(struct signature));
  memcpy(used[ox]->r, r, sizeof(r));
  memcpy(used[ox]->s, s, sizeof(s));
  ox++;
  ox %= 128;
  sigs[ix] = malloc(sizeof(struct signature));
  memset(sigs[ix], 0, sizeof(struct signature));
  puts("Enter the new message to sign:");
  read(0, sigs[ix]->msg, sizeof(sigs[ix]->msg));
  SHA1(sigs[ix]->msg, sizeof(sigs[ix]->msg), sigs[ix]->hash);
  ecdsa_sign(sigs[ix]->r, sigs[ix]->s, privateKey, p_random, sigs[ix]->hash);

  printf("r = ");
  for (int i = 0; i r); i++) {
    printf("%02X", (unsigned char)sigs[ix]->r[i]);
  }
  printf("\n");
  printf("s = ");
  for (int i = 0; i s); i++) {
    printf("%02X", (unsigned char)sigs[ix]->s[i]);
  }
  printf("\n");
}

void getFlag() {
  uint8_t r[NUM_ECC_DIGITS];
  uint8_t s[NUM_ECC_DIGITS];
  char tmp[1024];
  uint8_t magic[NUM_ECC_DIGITS];
  char flag[1024];

  memset(r, 0, sizeof(r));
  memset(s, 0, sizeof(s));
  memset(tmp, 0, sizeof(tmp));
  memset(magic, 0, sizeof(magic));

  int fd = open("/dev/urandom", O_RDONLY);
  int* ptr = (int*) 0xffffffffffffffff; // safeguard

  if (fd  ");
    scanf("%d%*c", &choice);

    switch (choice) {
      case 1:
        signMessage();
        break;

      case 2:
        editMessage();
        break;

      case 3:
        getFlag();
        break;

      case 4:
        _exit(0);

      default:
        printf("Invalid choice.\n");
        break;
    }
  }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2023-Challenges`
- Path: `Crypto/elliptic/challenge/elliptic.c`
- Commit: `4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Crypto/elliptic/challenge/elliptic.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
