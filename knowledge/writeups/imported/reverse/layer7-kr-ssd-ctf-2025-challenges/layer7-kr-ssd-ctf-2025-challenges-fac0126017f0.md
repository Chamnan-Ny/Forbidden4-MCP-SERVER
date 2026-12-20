# DSArrrrrgh

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6CD4760381C65AD1`
> Repository: layer7-kr/SSD-CTF-2025-Challenges
> Original path: REV/its mine everything!!!/exploit/README.md
> Source: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/REV/its%20mine%20everything!!!/exploit/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SSD CTF 2025 Challenges
**Difficulty:** 

## Description

Public ssd ctf 2025 challenges write-up for DSArrrrrgh.

## Concept

Public ssd ctf 2025 challenges write-up for DSArrrrrgh.

## Objective

Reproduce the documented solution for DSArrrrrgh and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
int __fastcall main(int argc, const char **argv, const char **envp)
{
  ssize_t v3; // x0
  int v4; // w9
  __int64 v7; // x8
  __int64 v8; // x9
  __int64 v9; // t2
  __int64 v10; // x8
  unsigned __int64 v11; // x9
  unsigned __int64 v12; // x8
  int v13; // w10
  int v14; // w8
  int v15; // w10
  int v16; // w10
  unsigned __int64 v17; // t2
  int v18; // w10
  __int64 v19; // x8
  unsigned int v20; // w11
  unsigned int v21; // w10
  unsigned __int64 v22; // x19
  const char *v23; // x0
  _BYTE v25[256]; // [xsp+18h] [xbp-128h] BYREF

  printf("Enter input: ");
  fflush(__stdoutp);
  v3 = read(0, v25, 0x100uLL);
  if ( v3 < 1 )
  {
    puts("No input");
    return 1;
  }
  else
  {
    while ( 1 )
    {
      v4 = (unsigned __int8)v25[v3 - 1];
      if ( v4 != 10 && v4 != 13 )
        break;
      if ( (unsigned __int64)v3-- <= 1 )
      {
        v8 = 0xCBF29CE484222325LL;
        goto LABEL_11;
      }
    }
    v7 = 0LL;
    v8 = 0xCBF29CE484222325LL;
    do
      v8 = 0x100000001B3LL * (v8 ^ (unsigned __int8)v25[v7++]);
    while ( v3 != v7 );
LABEL_11:
    v9 = __ROR8__(
           ((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x11) << 8) ^ __ROR8__(*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x10) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0xF) << 56) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0xE) << 48) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0xD) << 40) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0xC) << 32) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0xB) << 24) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0xA) << 16) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 9) << 8) ^ __ROR8__(*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 8) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 7) << 56) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 6) << 48) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 5) << 40) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 4) << 32) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 3) << 24) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 2) << 16) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 1) << 8) ^ __ROR8__(v8 ^ *(unsigned __int8 *)((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL), 57), 57), 57), 57), 57), 57), 57), 57), 57), 57), 57), 57), 57), 57), 57), 57), 57),
           57);
    v10 = __ROR8__(
            ((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x1F) << 56) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x1E) << 48) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x1D) << 40) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x1C) << 32) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x1B) << 24) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x1A) << 16) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x19) << 8) ^ __ROR8__(*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x18) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x17) << 56) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x16) << 48) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x15) << 40) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x14) << 32) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x13) << 24) ^ __ROR8__(((unsigned __int64)*(unsigned __int8 *)(((unsigned __int64)&SECRET_KEY & 0xFFFFFFFFFFFFFFLL) + 0x12) << 16) ^ v9, 57), 57), 57), 57), 57), 57), 57), 57), 57), 57), 57), 57), 57),
            57);
    v11 = (((unsigned int)v1
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
unsigned __int64 init_target()
{
  __int64 v0; // x9
  int64x2_t v17; // q7
  int64x2_t v18; // q17
  int64x2_t v19; // q19
  int64x2_t v20; // q20
  int64x2_t v21; // q21
  int64x2_t v22; // q22
  int64x2_t v23; // q23
  int64x2_t v24; // q24
  int8x16_t v26; // q18
  int8x16_t v27; // q10
  int8x16_t v28; // q17
  int8x16_t v29; // q17
  int8x16_t v30; // q1
  int8x16_t v31; // q26
  int8x16_t v33; // q21
  int8x16_t v36; // q21
  int8x16_t v40; // q19
  int8x16_t v42; // q21
  int8x16_t v44; // q23
  int8x16_t v46; // q24
  int8x16_t v50; // q19
  int8x16_t v51; // q17
  int8x16_t v53; // q20
  int8x16_t v55; // q20
  int8x16_t v59; // q19
  int8x16_t v62; // q20
  int8x16_t v65; // q19
  int8x16_t v69; // q17
  int8x16_t v70; // q17
  int8x16_t v72; // q20
  int8x16_t v75; // q20
  int8x16_t v76; // q22
  int8x16_t v80; // q20
  int8x16_t v82; // q20
  int8x16_t v84; // q21
  int8x16_t v89; // q19
  int8x16_t v90; // q17
  int8x16_t v92; // q21
  int8x16_t v94; // q21
  int8x16_t v98; // q19
  int8x16_t v101; // q21
  int8x16_t v104; // q19
  int8x16_t v106; // q2
  int8x16_t v109; // q0
  int8x16_t v110; // q0
  int8x16_t v111; // q19
  int8x16_t v113; // q21
  int8x16_t v115; // q22
  int8x16_t v117; // q23
  int8x16_t v119; // q24
  int8x16_t v120; // q4
  int8x16_t v121; // q13
  int8x16_t v130; // q19
  int8x16_t v131; // q19
  int8x16_t v132; // q21
  int8x16_t v134; // q22
  int8x16_t v136; // q23
  int8x16_t v138; // q23
  int8x16_t v140; // q23
  int8x16_t v141; // q28
  int8x16_t v142; // q23
  int8x16_t v149; // q17
  int8x16_t v152; // q28
  int8x16_t v153; // q28
  int8x16_t v154; // q29
  int8x16_t v156; // q29
  int8x16_t v158; // q29
  int8x16_t v160; // q29
  int8x16_t v162; // q29
  int8x16_t v163; // q5
  int8x16_t v164; // q29
  int8x16_t v171; // q4
  int8x16_t v174; // q5
  int8x16_t v175; // q5
  int8x16_t v178; // q6
  int8x16_t v181; // q6
  int8x16_t v184; // q6
  int8x16_t v187; // q2
  int8x16_t v190; // q3
  int8x16_t v193; // q2
  int8x16_t v194; // q2
  int8x16_t v195; // q3
  int8x16_t v200; // q2
  int8x16_t v203; // q3
  int8x16_t v206; // q3
  int8x16_t v208; // q3
  int8x16_t v212; // q2
  int8x16_t v213; // q2
  int8x16_t v216; // q3
  int8x16_t v218; // q3
  int8x16_t v222; // q2
  int8x16_t v225; // q1
  int8x16_t v227; // q2
  int8x16_t v231; // q1
  int8x16_t v232; // q1
  int8x16_t v235; // q2
  int8x16_t v238; // q2
  int8x16_t v240; // q2
  int8x16_t v244; // q1
  int8x16_t v247; // q2
  int8x16_t v250; // q1
  int8x16_t v251; // q1
  int8x16_t v254; // q2
  int8x16_t v257; // q2
  int8x16_t v260; // q2
  int8x16_t v262; // q2
  int8x16_t v265; // q1
  int8x16_t v269; // q1
  int8x16_t v270; // q1
  int8x16_t v273; // q2
  int8x16_t v275; // q2
  int8x16_t v279; // q4
  int8x16_t v282; // q3
  int8x16_t v285; // q3
  __int64 v293; // x9
  unsigned int v294; // w10
  _BYTE *v295; // x14
  __int64 v296; // x15
  __int64 v297; // x17
  char v298; // w0
  __int64 v299; // x1
  char v300; // w2
  __int64 v301; // x3
  char v302; // w4
  char v303; // w16
  char v304; // w0
  char v305; // w2
  char v306; // w4
  char v307; // w16
  char v308; // w0
  char v309; // w2
  char v310; // w4
  char v311; // w16
  char v312; // w0
  char v313; // w2
  char v314; // w4
  __int64 i; // x9
  __int64 v316; // x9
  unsigned __int64 result; // x0
  unsigned __int64 v366; // t2
  __int64 v367; // t2
  __int64 v368; // x8
  unsigned __int64 v369; // x10
  unsigned __int64 v370; // x8
  int v371; // w11
  int v372; // w8
  int v373; // w11
  int v374; // w11
  unsigned __int64 v375; // t2
  int v376; // w11
  __int64 v377; // x8
  unsigned int v378; // w12
  unsigned int v379; // w11
  int64x2_t v380; // [xsp+10h] [xbp-4C0h]
  int8x16_t v381; // [xsp+60h] [xbp-470h]
  int8x16_t v382; // [xsp+C0h] [xbp-410h]
  int8x16_t v383; // [xsp+E0h] [xbp-3F0h]
  int8x16_t v384; // [xsp+140h] [xbp-390h]
  int8x16_t v385; // [xsp+160h] [xbp-370h]
  int8x16_t v386; // [xsp+1C0h] [xbp-310h]
  int8x16_t v387; // [xsp+1E0h] [xbp-2F0h]
  int64x2_t v388; // [xsp+1F0h] [xbp-2E0h]
  int64x2_t v389; // [xsp+200h] [xbp-2D0h]
  int64x2_t v390; // [xsp+210h] [xbp-2C0h]
  int64x2_t v391; // [xsp+220h] [xbp-2B0h]
  int64x2_t v392; // [xsp+230h] [xbp-2A0h]
  int64x2_t v393; // [xsp+240h] [xbp-290h]
  int64x2_t v394; // [xsp+250h] [xbp-280h]
  __int128 v395; // [xsp+280h] [xbp-250h]
  _OWORD v396[11]; // [xsp+290h] [xbp-240h] BYREF
  _BYTE v397[256]; // [xsp+348h] [xbp-188h]

  v0 = 0LL;
  _X10 = 0xDE7309AA1B44228FLL;
  _X11 = 0x40E25519C7B13A6DLL;
  _W12 = -1;
  __asm
  {
    CRC32CX         W12, W12, X11
    CRC32CX         W12, W12, X10
  }
  _Q0 = vmull_p64(0x40E25519C7B13A6DuLL, 0xDE7309AA1B44228FLL);
  _X10 = 0x91EE2DC3175A5A20LL;
  _X11 = 0xF1BE04673190CE52LL;
  __asm
  {
    CRC32CX         W12, W12, X11
    CRC32CX         W12, W12, X10
  }
  _Q1 = vmull_p64(0xF1BE04673190CE52LL, 0x91EE2DC3175A5A20LL);
  __asm { EOR3            V0.16B, V1.16B, V0.16B, V2.16B }
  v395 = _Q0;
  v17 = (int64x2_t)xmmword_
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
// gcc -O2 -march=armv8-a+crypto+crc -o solve solve.c
#include 
#include 
#include 
#include 
#include 

static const uint8_t SECRET_KEY[32] = {
    0x6D,0x3A,0xB1,0xC7,0x19,0x55,0xE2,0x40,
    0x8F,0x22,0x44,0x1B,0xAA,0x09,0x73,0xDE,
    0x52,0xCE,0x90,0x31,0x67,0x04,0xBE,0xF1,
    0x20,0x5A,0x5A,0x17,0xC3,0x2D,0xEE,0x91
};

static const uint8_t FLAG_NONCE[16] = {
    0x50,0x36,0x70,0x9A,0x2D,0x13,0x8C,0xB6,
    0x5A,0xCC,0xA7,0x21,0xEF,0x10,0x94,0x4D
};
static const uint8_t FLAG_CIPH[24] = {
    0x4C,0x16,0xAD,0xB9,0x83,0x3E,0x71,0xFF,
    0xE4,0xE5,0x3A,0x52,0x09,0x80,0x46,0x54,
    0xF5,0x4A,0xC3,0x59,0x3D,0xA7,0x10,0x70
};
static const unsigned FLAG_LEN = 24;

static const uint8_t SBOX[256] = {
  0x63,0x7c,0x77,0x7b,0xf2,0x6b,0x6f,0xc5,0x30,0x01,0x67,0x2b,0xfe,0xd7,0xab,0x76,
  0xca,0x82,0xc9,0x7d,0xfa,0x59,0x47,0xf0,0xad,0xd4,0xa2,0xaf,0x9c,0xa4,0x72,0xc0,
  0xb7,0xfd,0x93,0x26,0x36,0x3f,0xf7,0xcc,0x34,0xa5,0xe5,0xf1,0x71,0xd8,0x31,0x15,
  0x04,0xc7,0x23,0xc3,0x18,0x96,0x05,0x9a,0x07,0x12,0x80,0xe2,0xeb,0x27,0xb2,0x75,
  0x09,0x83,0x2c,0x1a,0x1b,0x6e,0x5a,0xa0,0x52,0x3b,0xd6,0xb3,0x29,0xe3,0x2f,0x84,
  0x53,0xd1,0x00,0xed,0x20,0xfc,0xb1,0x5b,0x6a,0xcb,0xbe,0x39,0x4a,0x4c,0x58,0xcf,
  0xd0,0xef,0xaa,0xfb,0x43,0x4d,0x33,0x85,0x45,0xf9,0x02,0x7f,0x50,0x3c,0x9f,0xa8,
  0x51,0xa3,0x40,0x8f,0x92,0x9d,0x38,0xf5,0xbc,0xb6,0xda,0x21,0x10,0xff,0xf3,0xd2,
  0xcd,0x0c,0x13,0xec,0x5f,0x97,0x44,0x17,0xc4,0xa7,0x7e,0x3d,0x64,0x5d,0x19,0x73,
  0x60,0x81,0x4f,0xdc,0x22,0x2a,0x90,0x88,0x46,0xee,0xb8,0x14,0xde,0x5e,0x0b,0xdb,
  0xe0,0x32,0x3a,0x0a,0x49,0x06,0x24,0x5c,0xc2,0xd3,0xac,0x62,0x91,0x95,0xe4,0x79,
  0xe7,0xc8,0x37,0x6d,0x8d,0xd5,0x4e,0xa9,0x6c,0x56,0xf4,0xea,0x65,0x7a,0xae,0x08,
  0xba,0x78,0x25,0x2e,0x1c,0xa6,0xb4,0xc6,0xe8,0xdd,0x74,0x1f,0x4b,0xbd,0x8b,0x8a,
  0x70,0x3e,0xb5,0x66,0x48,0x03,0xf6,0x0e,0x61,0x35,0x57,0xb9,0x86,0xc1,0x1d,0x9e,
  0xe1,0xf8,0x98,0x11,0x69,0xd9,0x8e,0x94,0x9b,0x1e,0x87,0xe9,0xce,0x55,0x28,0xdf,
  0x8c,0xa1,0x89,0x0d,0xbf,0xe6,0x42,0x68,0x41,0x99,0x2d,0x0f,0xb0,0x54,0xbb,0x16
};
static inline uint8_t xtime(uint8_t x){ return (uint8_t)((x>7)*0x1B)); }

static void aes128_key_expand(const uint8_t key[16], uint8_t rk[11][16]) {
    memcpy(rk[0], key, 16);
    uint8_t rcon = 1;
    for (int i = 1; i >(8*i)) & 0xFF;
        ctr++;
        uint8_t ks[16];
        aes128_enc_block_arm(ctr_blk, ks, rk);
        size_t m = n<16?n:16;
        for (size_t i=0;i<m;i++) dst[i] = src[i] ^ ks[i];
        dst += m; src += m; n -= m;
    }
}

static void derive_k0(uint8_t out16[16]){
    const uint64_t *p = (const uint64_t*)SECRET_KEY;
    poly128_t m1 = vmull_p64((poly64_t)p[0], (poly64_t)p[1]);
    poly128_t m2 = vmull_p64((poly64_t)p[2], (poly64_t)p[3]);
    uint8x16_t x = veorq_u8(vreinterpretq_u8_p128(m1), vreinterpretq_u8_p128(m2));
    uint32_t crc = 0xFFFFFFFFu;
    crc = __crc32cd(crc, p[0]); crc = __crc32cd(crc, p[1]);
    crc = __crc32cd(crc, p[2]); crc = __crc32cd(crc, p[3]);
    uint8x16_t c = vdupq_n_u8((uint8_t)(crc & 0xFF));
    x = veorq_u8(x, c);
    vst1q_u8(out16, x);
}

int main(){
    uint8_t k0[16];
    derive_k0(k0);

    uint8_t rkb[11][16]; aes128_key_expand(k0, rkb);
    uint8x16_t rk[11]; for (int i=0;i<11;i++) rk[i] = vld1q_u8(rkb[i]);

    uint8_t pt[128]={0};
    aes128_ctr_xor(pt, FLAG_CIPH, FLAG_LEN, FLAG_NONCE, rk);

    printf("%.*s\n", FLAG_LEN, pt);
    return 0;
}
```

## Source

- Repository: `layer7-kr/SSD-CTF-2025-Challenges`
- Path: `REV/its mine everything!!!/exploit/README.md`
- Commit: `3efa3324bccffbbee1931429cf17e8f29063f47c`
- URL: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/REV/its%20mine%20everything!!!/exploit/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
