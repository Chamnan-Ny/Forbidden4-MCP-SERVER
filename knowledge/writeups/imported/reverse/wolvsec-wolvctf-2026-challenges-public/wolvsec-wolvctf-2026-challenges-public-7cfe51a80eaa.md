# ecu64

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3B6C7A811BBB0114`
> Repository: WolvSec/WolvCTF-2026-Challenges-Public
> Original path: Rev/Motor City Hotwire/challenge/src/ecu64.c
> Source: https://github.com/WolvSec/WolvCTF-2026-Challenges-Public/blob/e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54/Rev/Motor%20City%20Hotwire/challenge/src/ecu64.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** WolvCTF 2026 Challenges Public
**Difficulty:** 

## Description

ECU SecurityAccess (ARCH-4, 64-bit, ARM Thumb). AI-hardened keygen.
 *
 * UDS 0x27:  27 01 -> 67 01             (seed is public, ECU emits it)
 *            27 02  -> decrypt-gated flag (NO compare, no stored key/flag)
 *
 * keystream block = SHA256( LE64(transform(key)^SEED) || LE64(key) || LE32(ctr) );
 * flag encrypted (at build) under keystream(a) where a = transform^-1(SEED). Output
 * is the flag iff (transform(key)^SEED, key) == (0, a) iff key == a. The solver
 * reconstructs `transform` from this firmware, inverts it, and computes
 * a = transform^-1(SEED): the standard UDS "key derived from seed" relation, made
 * visible because the firmware computes transform(key)^SEED on the live path. The
 * emitted seed does NOT decrypt the flag (correct keystream hides the secret a).
 *
 * Hardening vs a plain readable Feistel:
 *   - NO static crypto constants: the S-box (a real permutati

## Concept

ECU SecurityAccess (ARCH-4, 64-bit, ARM Thumb). AI-hardened keygen.
 *
 * UDS 0x27:  27 01 -> 67 01             (seed is public, ECU emits it)
 *            27 02  -> decrypt-gated flag (NO compare, no stored key/flag)
 *
 * keystream block = SHA256( LE64(transform(key)^SEED) || LE64(key) || LE32(ctr) );
 * flag encrypted (at build) under keystream(a) where a = transform^-1(SEED). Output
 * is the flag iff (transform(key)^SEED, key) == (0, a) iff key == a. The solver
 * reconstructs `transform` from this firmware, inverts it, and computes
 * a = transform^-1(SEED): the standard UDS "key derived from seed" relation, made
 * visible because the firmware computes transform(key)^SEED on the live path. The
 * emitted seed does NOT decrypt the flag (correct keystream hides the secret a).
 *
 * Hardening vs a plain readable Feistel:
 *   - NO static crypto constants: the S-box (a real permutati

## Objective

Use the documented ecu64 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- ecu64
- reverse_engineering
- Python

## Tools

python

## Phases

### analysis: Review the documented script

ECU SecurityAccess (ARCH-4, 64-bit, ARM Thumb). AI-hardened keygen.
 *
 * UDS 0x27:  27 01 -> 67 01             (seed is public, ECU emits it)
 *            27 02  -> decrypt-gated flag (NO compare, no stored key/flag)
 *
 * keystream block = SHA256( LE64(transform(key)^SEED) || LE64(key) || LE32(ctr) );
 * flag encrypted (at build) under keystream(a) where a = transform^-1(SEED). Output
 * is the flag iff (transform(key)^SEED, key) == (0, a) iff key == a. The solver
 * reconstructs `transform` from this firmware, inverts it, and computes
 * a = transform^-1(SEED): the standard UDS "key derived from seed" relation, made
 * visible because the firmware computes transform(key)^SEED on the live path. The
 * emitted seed does NOT decrypt the flag (correct keystream hides the secret a).
 *
 * Hardening vs a plain readable Feistel:
 *   - NO static crypto constants: the S-box (a real permutati

**Expected:** The script's inputs and assumptions match the target.

### exploitation: ecu64

Run the documented ecu64 script with challenge-specific values.

```c
/* ECU SecurityAccess (ARCH-4, 64-bit, ARM Thumb). AI-hardened keygen.
 *
 * UDS 0x27:  27 01 -> 67 01             (seed is public, ECU emits it)
 *            27 02  -> decrypt-gated flag (NO compare, no stored key/flag)
 *
 * keystream block = SHA256( LE64(transform(key)^SEED) || LE64(key) || LE32(ctr) );
 * flag encrypted (at build) under keystream(a) where a = transform^-1(SEED). Output
 * is the flag iff (transform(key)^SEED, key) == (0, a) iff key == a. The solver
 * reconstructs `transform` from this firmware, inverts it, and computes
 * a = transform^-1(SEED): the standard UDS "key derived from seed" relation, made
 * visible because the firmware computes transform(key)^SEED on the live path. The
 * emitted seed does NOT decrypt the flag (correct keystream hides the secret a).
 *
 * Hardening vs a plain readable Feistel:
 *   - NO static crypto constants: the S-box (a real permutation) and every
 *     per-round multiplier / round key / add const / rotate / structure bit are
 *     DERIVED at init from one 64-bit seed via xorshift64*. Nothing to grep.
 *   - NOT a textbook Feistel: per-round whitening multiply + a per-round OP bit
 *     flipping which half is mixed -> "recognise Feistel, reverse rounds" fails.
 *   - Decrypt-gated: wrong key -> indistinguishable garbage; no compare to patch.
 *   - SHA-256 on the key->flag path -> symbolic execution path-explodes.
 *   - 64-bit key -> 2^64 brute (~585 yrs @1e9/s).
 *   - Flag material = transform(transform(SEED)) is never emitted and never
 *     computed by the firmware, so the emitted seed does NOT decrypt the flag
 *     (the ARCH-3/v32 leak is closed).
 */
#include 

#define NROUNDS 16
#define INIT_SEED   0xA5A5F00DC0DE1234ULL
#define PRNG_MUL    0x2545F4914F6CDD1DULL
static const uint64_t SEED_FIXED = 0x1A2B3C4D5E6F7788ULL;

/* ---- derived schedule (filled by derive(); nothing precomputed in .rodata) ---- */
static uint8_t  SBOX[256];
static uint32_t MW[NROUNDS], MF[NROUNDS], RK[NROUNDS], ADDc[NROUNDS], ROTa[NROUNDS];
static uint8_t  OP[NROUNDS];

static uint64_t prng_s;
static uint64_t prng_next(void){
    uint64_t x = prng_s;
    x ^= x >> 12; x ^= x > 27;
    prng_s = x;
    return x * PRNG_MUL;
}
static void derive(void){
    prng_s = INIT_SEED;
    for (int i = 0; i  0; i--){                 /* Fisher-Yates permutation */
        uint32_t j = (uint32_t)prng_next() % (uint32_t)(i + 1);  /* 32-bit UDIV */
        uint8_t t = SBOX[i]; SBOX[i] = SBOX[j]; SBOX[j] = t;
    }
    for (int i = 0; i  invertible mod 2^32 */
        MF[i]   = (uint32_t)prng_next() | 1u;
        RK[i]   = (uint32_t)prng_next();
        ADDc[i] = (uint32_t)prng_next();
        ROTa[i] = ((uint32_t)prng_next() % 31u) + 1;
        OP[i]   = (uint8_t)(prng_next() & 1);
    }
}

static uint32_t rotl32(uint32_t x, int r){ return (x > (32 - r)); }
static uint32_t subbytes32(uint32_t x){
    uint8_t b0 = SBOX[x & 0xFF], b1 = SBOX[(x >> 8) & 0xFF],
            b2 = SBOX[(x >> 16) & 0xFF], b3 = SBOX[(x >> 24) & 0xFF];
    return (uint32_t)b0 | ((uint32_t)b1 > 32), R = (uint32_t)blk;
    for (int i = 0; i flag path) ---- */
typedef struct { uint32_t s[8]; uint64_t len; uint8_t buf[64]; int n; } sha_t;
static uint32_t ror(uint32_t x, int r){ return (x >> r) | (x s[0]=0x6a09e667;c->s[1]=0xbb67ae85;c->s[2]=0x3c6ef372;c->s[3]=0xa54ff53a;c->s[4]=0x510e527f;c->s[5]=0x9b05688c;c->s[6]=0x1f83d9ab;c->s[7]=0x5be0cd19;c->len=0;c->n=0;}
static void sbk(sha_t*c,const uint8_t*p){uint32_t w[64];for(int i=0;i>3),b=ror(w[i-2],17)^ror(w[i-2],19)^(w[i-2]>>10);w[i]=w[i-16]+a+w[i-7]+b;}uint32_t a=c->s[0],b=c->s[1],cc=c->s[2],d=c->s[3],e=c->s[4],f=c->s[5],g=c->s[6],h=c->s[7];for(int i=0;is[0]+=a;c->s[1]+=b;c->s[2]+=cc;c->s[3]+=d;c->s[4]+=e;c->s[5]+=f;c->s[6]+=g;c->s[7]+=h;}
static void su(sha_t*c,const uint8_t*p,int len){c->len+=len;while(len){int k=64-c->n;if(k>len)k=len;for(int i=0;ibuf[c->n+i]=p[i];c->n+=k;p+=k;len-=k;if(c->n==64){sbk(c,c->buf);c->n=0;}}}
static void sf(sha_t*c,uint8_t*o){uint64_t b=c->len*8;uint8_t pad=0x80;su(c,&pad,1);uint8_t z=0;while(c->n!=56)su(c,&z,1);uint8_t L[8];for(int i=0;i>(56-8*i));su(c,L,8);for(int i=0;is[i]>>24;o[i*4+1]=c->s[i]>>16;o[i*4+2]=c->s[i]>>8;o[i*4+3]=c->s[i];}}
static void sha256(const uint8_t*p,int n,uint8_t*o){sha_t c;si(&c);su(&c,p,n);sf(&c,o);}

/* ---- baked ciphertext: FLAG ^ keystream(transform(transform(SEED))) ---- */
static const uint8_t ENC_FLAG[]={0x21,0x89,0x0d,0xed,0x64,0xb7,0x68,0x34,0xf4,0xdc,0xe9,0x4c,0x51,0xe1,0x19,0xab,0x02,0x9d,0x12,0x3e,0xb4,0x5e,0x9a,0xf5,0x72,0x1c,0xee,0x87,0x98,0x84,0x63,0x10,0x4c,0x26,0x7c,0x34,0x8c,0x6c};
#define FLAG_LEN ((int)sizeof(ENC_FLAG))

/* keystream block = SHA256( LE64(transform(key)^SEED) || LE64(key) || LE32(ctr) ).
 * The transform(key)^SEED term is the (visible) seed->key relation: it vanishes
 * exactly when transform(key)==SEED, i.e. key == transform^-1(SEED). The key term
 * injects the secret answer into the correct keystream so the emitted seed cannot
 * decrypt the flag. */
static void decrypt_with(uint64_t key,char*out){
    uint64_t lo = transform(key) ^ SEED_FIXED;
    uint64_t hi = key;
    uint8_t blk[20];
    for(int i=0;i>(8*i));
    for(int i=0;i>(8*i));
    uint8_t ks[32]; uint32_t ctr=0; int left=0;
    for(int i=0;i>8); blk[18]=(uint8_t)(ctr>>16); blk[19]=(uint8_t)(ctr>>24);
            sha256(blk,20,ks); ctr++; left=32; }
        out[i]=(char)(ENC_FLAG[i]^ks[32-left]); left--;
    }
    out[FLAG_LEN]=0;
}

int uds_read_line(char*buf,int max); void uds_write(const char*s); void uds_write_hex(const uint8_t*b,int n);
static int hv(char c){if(c>='0'&&c='a'&&c='A'&&c0){
        int n=ph(line,msg,sizeof msg); if(n>(56-8*i));
            uds_write_hex(r,10); uds_write("\n"); seeded=1;
        } else if(msg[0]==0x27&&msg[1]==0x02&&n>=10&&seeded){
            uint64_t key=0; for(int i=0;i
int uds_read_line(char*b,int m){(void)b;(void)m;return 0;}
void uds_write(const char*s){(void)s;}
void uds_write_hex(const uint8_t*b,int n){(void)b;(void)n;}
int main(void){
    derive();
    printf("SBOX16:"); for(int i=0;i<16;i++)printf(" %02x",SBOX[i]); printf("\n");
    printf("SBOXsum:%d\n",({int s=0;for(int i=0;i<256;i++)s+=SBOX[i];s;}));
    for(int i=0;i<NROUNDS;i++)
        printf("R%02d MW=%08x MF=%08x RK=%08x ADD=%08x ROT=%u OP=%u\n",
               i,MW[i],MF[i],RK[i],ADDc[i],ROTa[i],OP[i]);
    uint64_t tv[4]={0x0ULL,0x1ULL,0x1A2B3C4D5E6F7788ULL,0xFFFFFFFFFFFFFFFFULL};
    for(int i=0;i<4;i++)printf("T(%016llx)=%016llx\n",
        (unsigned long long)tv[i],(unsigned long long)transform(tv[i]));
    return 0;
}
#endif
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `WolvSec/WolvCTF-2026-Challenges-Public`
- Path: `Rev/Motor City Hotwire/challenge/src/ecu64.c`
- Commit: `e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54`
- URL: https://github.com/WolvSec/WolvCTF-2026-Challenges-Public/blob/e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54/Rev/Motor%20City%20Hotwire/challenge/src/ecu64.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
