# verify

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EEBD57A025E225BC`
> Repository: Nautilus-Institute/finals-2024
> Original path: codewords/data/hypeboy/patches/patch@hypeboy@1723325170-3358005b-4764-4a44-ae1c-fcca15ddb1e8/verify.c
> Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723325170-3358005b-4764-4a44-ae1c-fcca15ddb1e8/verify.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Finals 2024
**Difficulty:** 

## Description

include  define FOR(i,n) for (i = 0;i < n;++i) define sv static void

## Concept

include  define FOR(i,n) for (i = 0;i < n;++i) define sv static void

## Objective

Use the documented verify script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- verify
- miscellaneous

## Phases

### analysis: Review the documented script

include  define FOR(i,n) for (i = 0;i < n;++i) define sv static void

**Expected:** The script's inputs and assumptions match the target.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c,int h)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  if (h) {
    FOR(i,16) x[i] += y[i];
    FOR(i,4) {
      x[5*i] -= ld32(c+4*i);
      x[6+i] -= ld32(in+4*i);
    }
    FOR(i,4) {
      st32(out+4*i,x[5*i]);
      st32(out+16+4*i,x[6+i]);
    }
  } else
    FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

static int crypto_core_salsa20(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  core(out,in,k,c,0);
  return 0;
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {131, 70, 138, 184, 249, 188, 4, 109, 86, 182, 140, 134, 22, 217, 47, 118, 219, 226, 54, 217, 158, 245, 240, 90, 247, 113, 250, 85, 31, 33, 232, 253, 177, 140, 215, 51, 172, 89, 24, 71, 26, 175, 140, 40, 53, 91, 3, 84, 151, 2, 11, 30, 3, 219, 2, 212, 246, 35, 76, 245, 90, 91, 99, 53};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {113, 50, 31, 212, 138, 244, 230, 222, 52, 44, 31, 217, 133, 40, 239, 178};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[8] = token;
    ((uint32_t*)k)[16] = token;
    ((uint32_t*)k)[24] = token;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    crypto_core_salsa20(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c,int h)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  if (h) {
    FOR(i,16) x[i] += y[i];
    FOR(i,4) {
      x[5*i] -= ld32(c+4*i);
      x[6+i] -= ld32(in+4*i);
    }
    FOR(i,4) {
      st32(out+4*i,x[5*i]);
      st32(out+16+4*i,x[6+i]);
    }
  } else
    FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

static int crypto_core_salsa20(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  core(out,in,k,c,0);
  return 0;
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {112, 220, 99, 142, 132, 244, 228, 10, 196, 203, 239, 50, 197, 62, 109, 11, 21, 70, 93, 178, 66, 112, 211, 160, 13, 26, 5, 61, 118, 118, 224, 9, 221, 45, 145, 215, 7, 251, 230, 239, 27, 40, 125, 122, 146, 34, 71, 239, 212, 108, 126, 70, 190, 120, 228, 231, 145, 207, 176, 67, 240, 254, 179, 242};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {55, 252, 133, 162, 28, 19, 6, 232, 228, 114, 142, 135, 218, 117, 180, 242};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[8] = token;
    ((uint32_t*)k)[16] = token;
    ((uint32_t*)k)[24] = token;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    crypto_core_salsa20(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c,int h)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  if (h) {
    FOR(i,16) x[i] += y[i];
    FOR(i,4) {
      x[5*i] -= ld32(c+4*i);
      x[6+i] -= ld32(in+4*i);
    }
    FOR(i,4) {
      st32(out+4*i,x[5*i]);
      st32(out+16+4*i,x[6+i]);
    }
  } else
    FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

static int crypto_core_salsa20(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  core(out,in,k,c,0);
  return 0;
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {252, 22, 181, 66, 46, 31, 249, 79, 33, 59, 70, 180, 113, 170, 147, 221, 230, 236, 236, 83, 206, 70, 128, 74, 90, 197, 20, 252, 104, 251, 142, 213, 248, 3, 119, 107, 34, 166, 37, 112, 175, 108, 140, 20, 224, 60, 52, 195, 229, 177, 139, 131, 139, 144, 131, 34, 0, 217, 150, 147, 113, 12, 146, 73};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {180, 233, 111, 190, 158, 30, 171, 121, 11, 3, 11, 25, 18, 82, 165, 62};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[8] = token;
    ((uint32_t*)k)[16] = token;
    ((uint32_t*)k)[24] = token;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c, 0);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {25, 110, 150, 146, 17, 238, 219, 173, 5, 68, 15, 66, 232, 177, 184, 107, 98, 255, 48, 99, 44, 26, 61, 5, 152, 81, 29, 75, 158, 209, 1, 73, 162, 231, 165, 177, 38, 60, 240, 51, 37, 239, 62, 66, 36, 88, 70, 124, 184, 55, 200, 185, 134, 64, 47, 218, 8, 63, 168, 236, 6, 211, 56, 245};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {132, 145, 75, 247, 139, 199, 11, 146, 196, 53, 198, 49, 28, 144, 80, 90};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[8] = token;
    ((uint32_t*)k)[16] = token;
    ((uint32_t*)k)[24] = token;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {79, 42, 109, 2, 45, 210, 26, 195, 225, 230, 179, 247, 241, 157, 237, 68, 130, 254, 68, 5, 39, 161, 41, 226, 168, 8, 211, 209, 84, 49, 53, 254, 189, 147, 184, 146, 51, 119, 25, 53, 98, 206, 233, 168, 217, 52, 59, 18, 163, 160, 154, 164, 134, 181, 170, 199, 68, 144, 67, 247, 175, 93, 104, 232};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {29, 150, 121, 154, 255, 69, 47, 229, 144, 246, 213, 34, 132, 95, 5, 205};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {188, 19, 244, 234, 75, 18, 160, 26, 178, 200, 255, 113, 247, 42, 155, 226, 38, 246, 9, 233, 12, 225, 49, 96, 255, 62, 245, 109, 47, 30, 252, 69, 225, 141, 24, 39, 152, 66, 94, 253, 134, 158, 182, 70, 147, 212, 111, 144, 206, 91, 201, 179, 185, 82, 32, 44, 207, 173, 32, 10, 87, 143, 6, 226};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {205, 47, 217, 111, 12, 184, 89, 99, 210, 116, 130, 1, 222, 228, 12, 165};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {157, 235, 203, 244, 198, 237, 189, 125, 14, 27, 42, 106, 163, 84, 16, 15, 28, 233, 115, 184, 147, 119, 106, 42, 113, 79, 124, 240, 52, 40, 117, 183, 177, 56, 129, 27, 96, 34, 56, 176, 194, 121, 32, 181, 157, 228, 184, 81, 86, 82, 183, 250, 92, 144, 63, 135, 75, 223, 150, 247, 23, 24, 81, 107};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {249, 65, 210, 2, 246, 113, 235, 205, 165, 183, 205, 208, 170, 58, 11, 221};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {187, 47, 23, 235, 81, 8, 19, 107, 240, 101, 170, 205, 83, 198, 205, 180, 25, 240, 128, 210, 143, 87, 90, 55, 217, 173, 194, 117, 116, 180, 106, 66, 138, 60, 56, 178, 176, 67, 59, 8, 137, 169, 4, 32, 206, 223, 189, 140, 181, 130, 39, 244, 177, 86, 81, 141, 120, 241, 72, 120, 107, 52, 112, 66};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {185, 100, 23, 229, 242, 48, 239, 58, 175, 146, 55, 212, 192, 209, 191, 63};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {174, 204, 130, 176, 231, 67, 97, 220, 0, 74, 248, 83, 170, 244, 98, 253, 200, 181, 13, 144, 224, 165, 198, 53, 41, 15, 155, 192, 150, 3, 163, 2, 123, 52, 203, 201, 113, 74, 20, 184, 46, 8, 218, 35, 68, 139, 72, 74, 133, 172, 221, 155, 199, 65, 23, 80, 171, 177, 151, 17, 28, 87, 97, 185};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {47, 204, 103, 83, 230, 126, 22, 34, 128, 95, 215, 10, 48, 109, 72, 59};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {40, 50, 180, 22, 204, 104, 56, 17, 192, 44, 194, 42, 79, 155, 64, 142, 76, 228, 128, 104, 238, 57, 32, 16, 170, 39, 11, 79, 82, 80, 220, 15, 230, 221, 182, 53, 224, 121, 62, 20, 103, 195, 225, 190, 208, 120, 9, 65, 192, 137, 141, 91, 20, 11, 51, 61, 173, 255, 75, 145, 54, 6, 139, 44};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {61, 4, 205, 222, 4, 74, 65, 194, 34, 83, 141, 221, 7, 0, 85, 6};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {207, 174, 88, 107, 46, 164, 141, 25, 180, 161, 4, 65, 177, 51, 206, 237, 129, 70, 133, 221, 49, 115, 199, 237, 166, 190, 43, 18, 221, 170, 197, 190, 37, 174, 185, 51, 44, 3, 250, 31, 88, 244, 247, 73, 65, 104, 253, 243, 167, 217, 12, 186, 242, 234, 26, 12, 114, 235, 138, 142, 38, 128, 195, 103};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {62, 130, 96, 111, 228, 38, 18, 209, 64, 165, 18, 38, 23, 185, 89, 46};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {160, 203, 241, 47, 238, 188, 139, 175, 74, 50, 109, 198, 63, 139, 100, 105, 146, 1, 169, 150, 149, 29, 62, 40, 63, 212, 211, 235, 39, 245, 220, 153, 57, 166, 193, 221, 35, 42, 10, 127, 157, 56, 79, 222, 189, 10, 83, 144, 11, 22, 134, 2, 190, 151, 128, 247, 87, 150, 120, 141, 186, 26, 194, 153};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {175, 33, 142, 251, 172, 254, 246, 107, 142, 100, 82, 13, 20, 165, 36, 229};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {83, 248, 147, 3, 231, 221, 156, 163, 191, 135, 122, 184, 146, 156, 52, 3, 93, 210, 163, 214, 115, 48, 10, 183, 64, 221, 99, 44, 12, 122, 76, 75, 82, 74, 120, 234, 47, 205, 70, 214, 112, 116, 56, 136, 20, 208, 13, 165, 109, 107, 145, 222, 229, 125, 231, 20, 55, 33, 148, 15, 249, 144, 229, 63};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {90, 68, 11, 251, 210, 190, 219, 11, 76, 215, 47, 149, 232, 214, 109, 134};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {101, 245, 244, 48, 197, 112, 230, 163, 34, 167, 164, 136, 145, 51, 94, 88, 10, 36, 4, 67, 221, 189, 216, 230, 199, 12, 228, 170, 64, 194, 244, 204, 70, 146, 135, 196, 251, 0, 85, 131, 107, 61, 230, 121, 214, 141, 154, 213, 133, 24, 54, 126, 94, 161, 177, 51, 115, 140, 203, 182, 144, 137, 84, 3};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {167, 250, 71, 16, 171, 103, 108, 2, 235, 32, 35, 65, 198, 6, 84, 20};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {65, 111, 0, 133, 125, 88, 66, 202, 189, 30, 12, 106, 41, 92, 153, 195, 77, 135, 6, 48, 29, 34, 72, 217, 182, 43, 100, 203, 31, 53, 85, 47, 72, 176, 155, 14, 231, 156, 44, 151, 39, 225, 208, 189, 220, 10, 220, 177, 58, 25, 195, 41, 172, 21, 200, 229, 133, 221, 191, 180, 226, 98, 186, 82};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {118, 217, 184, 95, 176, 121, 51, 254, 127, 12, 63, 12, 29, 150, 151, 191};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {77, 171, 142, 87, 137, 74, 201, 71, 228, 198, 132, 230, 162, 17, 70, 217, 211, 9, 208, 87, 224, 179, 115, 39, 116, 138, 161, 245, 204, 212, 171, 67, 243, 58, 75, 213, 144, 238, 192, 221, 20, 213, 254, 106, 174, 48, 89, 89, 242, 124, 154, 23, 184, 49, 35, 101, 65, 212, 83, 115, 13, 237, 248, 250};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {75, 132, 96, 178, 76, 145, 160, 204, 236, 190, 210, 226, 190, 225, 136, 218};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {64, 111, 110, 51, 34, 178, 74, 166, 15, 212, 222, 167, 91, 140, 170, 150, 45, 110, 167, 222, 227, 54, 11, 237, 22, 244, 193, 84, 206, 207, 93, 11, 31, 25, 240, 222, 73, 237, 218, 93, 234, 76, 19, 181, 210, 2, 9, 113, 186, 101, 62, 4, 192, 196, 99, 54, 149, 180, 0, 97, 54, 54, 145, 197};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {138, 157, 73, 187, 27, 116, 32, 58, 226, 181, 190, 166, 218, 247, 248, 169};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {158, 16, 103, 238, 136, 197, 226, 226, 189, 62, 100, 228, 214, 104, 159, 39, 104, 11, 25, 30, 223, 124, 72, 49, 167, 194, 191, 137, 21, 204, 232, 148, 208, 250, 168, 60, 233, 2, 153, 5, 47, 184, 117, 117, 47, 77, 23, 156, 235, 20, 97, 185, 104, 204, 73, 27, 76, 231, 104, 40, 27, 51, 164, 184};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {34, 214, 234, 206, 216, 50, 131, 226, 24, 161, 75, 122, 156, 209, 189, 26};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {226, 106, 223, 103, 251, 117, 91, 232, 198, 119, 45, 194, 210, 200, 74, 215, 82, 169, 200, 3, 181, 147, 11, 173, 135, 126, 245, 73, 118, 104, 128, 221, 73, 153, 78, 120, 104, 230, 124, 107, 70, 135, 168, 241, 97, 49, 136, 15, 99, 117, 81, 152, 34, 55, 149, 63, 212, 13, 225, 157, 151, 61, 60, 188};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {105, 120, 173, 100, 20, 133, 3, 206, 22, 19, 74, 248, 1, 76, 108, 180};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {39, 254, 15, 118, 142, 253, 185, 249, 165, 46, 47, 107, 254, 201, 117, 202, 152, 12, 56, 200, 50, 62, 132, 95, 143, 44, 214, 93, 22, 214, 99, 181, 139, 82, 234, 113, 81, 105, 118, 0, 162, 36, 160, 193, 54, 153, 130, 226, 22, 83, 136, 207, 56, 134, 190, 109, 153, 196, 21, 62, 150, 81, 107, 56};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {165, 68, 53, 157, 94, 215, 179, 158, 6, 212, 174, 85, 78, 179, 123, 47};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {205, 204, 217, 3, 244, 129, 216, 222, 100, 18, 31, 29, 25, 158, 215, 97, 222, 71, 134, 147, 55, 114, 126, 129, 75, 174, 80, 49, 122, 125, 4, 238, 208, 51, 133, 221, 234, 53, 53, 23, 249, 185, 234, 145, 148, 157, 193, 154, 5, 211, 165, 120, 237, 153, 220, 70, 237, 207, 192, 220, 65, 239, 221, 239};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {195, 6, 93, 126, 184, 103, 252, 136, 5, 31, 48, 26, 99, 253, 100, 146};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {241, 31, 108, 195, 212, 172, 85, 95, 112, 222, 173, 108, 130, 173, 250, 118, 67, 11, 28, 141, 36, 107, 240, 112, 55, 199, 49, 166, 255, 231, 158, 147, 59, 247, 34, 171, 230, 71, 8, 214, 174, 254, 132, 33, 210, 203, 241, 147, 163, 125, 120, 2, 122, 140, 248, 15, 162, 107, 46, 98, 102, 131, 136, 218};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {112, 0, 75, 9, 225, 0, 187, 82, 165, 237, 84, 140, 65, 197, 121, 14};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {57, 117, 78, 219, 94, 202, 254, 110, 145, 190, 191, 206, 168, 199, 165, 160, 214, 48, 129, 128, 220, 157, 35, 39, 211, 146, 93, 10, 247, 239, 117, 28, 177, 15, 17, 210, 15, 48, 161, 53, 93, 214, 164, 167, 0, 11, 186, 36, 213, 240, 231, 49, 17, 245, 2, 219, 239, 218, 33, 155, 110, 249, 77, 240};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {157, 3, 208, 7, 46, 94, 73, 135, 167, 72, 68, 149, 82, 170, 51, 27};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {93, 172, 241, 40, 245, 38, 223, 141, 121, 99, 150, 52, 169, 157, 70, 39, 195, 222, 181, 43, 142, 178, 75, 93, 166, 65, 189, 163, 92, 239, 181, 248, 133, 151, 127, 36, 7, 234, 40, 98, 66, 142, 102, 148, 211, 104, 25, 116, 57, 66, 115, 73, 23, 202, 245, 38, 17, 219, 167, 245, 68, 166, 195, 162};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {94, 116, 135, 188, 23, 186, 192, 38, 83, 30, 26, 149, 36, 36, 22, 13};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {45, 194, 84, 120, 181, 205, 51, 172, 35, 122, 132, 49, 173, 131, 196, 221, 252, 53, 148, 159, 8, 220, 138, 120, 165, 214, 4, 160, 84, 203, 116, 18, 35, 24, 170, 187, 130, 100, 225, 245, 233, 250, 194, 52, 141, 232, 67, 115, 109, 214, 204, 244, 234, 130, 184, 116, 242, 19, 208, 201, 0, 206, 226, 98};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {229, 0, 20, 21, 89, 197, 194, 217, 51, 204, 38, 58, 136, 190, 5, 232};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {107, 74, 107, 134, 221, 120, 97, 137, 193, 208, 117, 52, 142, 121, 162, 90, 48, 9, 36, 254, 207, 233, 187, 122, 203, 243, 159, 20, 165, 95, 214, 101, 6, 65, 164, 34, 195, 139, 107, 15, 135, 180, 155, 4, 138, 251, 123, 163, 106, 140, 111, 95, 97, 221, 243, 75, 159, 88, 121, 121, 70, 198, 78, 234};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {86, 163, 20, 0, 133, 83, 200, 202, 40, 21, 145, 243, 132, 36, 201, 230};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {131, 161, 239, 206, 89, 49, 22, 227, 125, 115, 71, 37, 193, 116, 5, 67, 46, 156, 206, 101, 253, 238, 71, 145, 237, 163, 59, 126, 76, 245, 129, 18, 53, 232, 193, 245, 167, 73, 177, 22, 12, 59, 109, 97, 245, 7, 108, 179, 242, 8, 157, 198, 114, 90, 227, 64, 0, 83, 21, 238, 244, 65, 196, 186};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {155, 92, 148, 225, 143, 156, 114, 73, 21, 235, 57, 48, 227, 196, 213, 197};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {129, 184, 253, 11, 248, 123, 218, 31, 107, 118, 16, 193, 42, 155, 235, 98, 112, 74, 58, 254, 48, 162, 104, 241, 94, 211, 123, 67, 144, 207, 127, 216, 46, 195, 131, 186, 94, 205, 189, 181, 104, 207, 81, 147, 249, 31, 228, 251, 178, 97, 194, 65, 45, 129, 165, 168, 219, 124, 182, 75, 72, 48, 45, 119};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {9, 144, 28, 228, 190, 43, 199, 240, 231, 186, 140, 218, 203, 40, 25, 65};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {254, 157, 207, 14, 233, 125, 67, 118, 44, 98, 45, 54, 54, 196, 219, 25, 213, 93, 172, 190, 139, 182, 124, 118, 0, 55, 73, 0, 96, 95, 130, 208, 92, 247, 11, 220, 122, 186, 18, 65, 232, 250, 135, 232, 184, 5, 68, 222, 11, 127, 11, 171, 50, 3, 54, 109, 37, 110, 117, 234, 42, 77, 156, 170};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {171, 186, 0, 167, 39, 222, 167, 37, 18, 186, 115, 153, 43, 19, 109, 46};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {117, 167, 40, 101, 221, 84, 225, 219, 31, 201, 155, 108, 236, 88, 230, 255, 178, 53, 248, 225, 172, 171, 160, 109, 78, 131, 104, 7, 48, 167, 148, 197, 155, 143, 71, 84, 40, 103, 210, 171, 9, 220, 119, 192, 183, 98, 153, 237, 195, 42, 26, 6, 167, 190, 171, 67, 248, 176, 28, 243, 54, 133, 1, 77};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {124, 170, 73, 254, 222, 249, 217, 212, 56, 162, 61, 93, 245, 185, 121, 165};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {94, 156, 77, 183, 103, 176, 227, 220, 152, 175, 186, 104, 18, 17, 187, 34, 16, 205, 67, 153, 87, 201, 3, 96, 0, 246, 174, 185, 215, 15, 211, 88, 251, 218, 234, 237, 35, 192, 135, 39, 233, 85, 225, 74, 113, 88, 127, 162, 50, 152, 139, 236, 40, 32, 37, 62, 169, 161, 41, 108, 214, 214, 193, 137};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {14, 86, 41, 27, 205, 128, 231, 12, 19, 109, 61, 167, 96, 31, 199, 53};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {84, 73, 221, 110, 27, 32, 248, 136, 201, 141, 161, 7, 239, 108, 119, 34, 149, 133, 85, 247, 251, 152, 20, 28, 191, 47, 170, 242, 243, 19, 46, 156, 78, 152, 193, 180, 103, 164, 29, 160, 129, 22, 75, 16, 81, 95, 210, 240, 1, 85, 192, 131, 162, 210, 194, 37, 174, 16, 20, 49, 170, 173, 82, 139};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {2, 91, 85, 137, 146, 139, 127, 155, 220, 80, 206, 234, 140, 87, 245, 179};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {72, 240, 178, 97, 59, 90, 84, 175, 122, 208, 243, 203, 69, 247, 219, 56, 67, 25, 80, 158, 234, 154, 169, 138, 236, 167, 167, 23, 212, 207, 137, 162, 153, 164, 72, 103, 48, 87, 34, 108, 210, 43, 167, 160, 81, 171, 131, 139, 168, 205, 232, 147, 193, 248, 134, 78, 236, 75, 250, 88, 227, 232, 192, 230};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {63, 182, 21, 84, 139, 52, 71, 255, 124, 114, 73, 42, 118, 161, 194, 165};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {40, 73, 26, 201, 95, 59, 52, 227, 29, 93, 235, 206, 59, 162, 11, 82, 66, 91, 73, 73, 97, 80, 114, 224, 90, 67, 164, 155, 107, 216, 69, 53, 72, 240, 10, 120, 239, 205, 190, 159, 146, 45, 118, 7, 177, 170, 200, 129, 58, 193, 54, 168, 6, 17, 237, 89, 45, 128, 201, 65, 163, 204, 134, 124};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {182, 121, 56, 207, 57, 21, 249, 68, 95, 75, 167, 139, 242, 145, 78, 76};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {161, 86, 90, 49, 140, 232, 74, 133, 226, 38, 32, 214, 30, 116, 2, 249, 72, 10, 202, 45, 230, 122, 213, 201, 182, 56, 175, 210, 218, 236, 113, 73, 22, 1, 130, 138, 40, 30, 77, 108, 178, 134, 64, 154, 161, 229, 240, 255, 56, 255, 74, 38, 24, 99, 83, 227, 183, 53, 59, 29, 80, 49, 124, 184};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {149, 43, 13, 121, 196, 174, 23, 92, 108, 74, 118, 119, 92, 42, 237, 205};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {225, 224, 174, 175, 236, 99, 207, 87, 146, 125, 23, 87, 203, 253, 15, 66, 233, 128, 179, 103, 210, 255, 55, 84, 125, 123, 1, 24, 83, 223, 107, 151, 116, 78, 192, 233, 125, 229, 70, 118, 2, 213, 206, 236, 131, 204, 49, 207, 71, 177, 242, 61, 94, 71, 240, 44, 57, 146, 164, 137, 126, 185, 126, 64};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {220, 102, 140, 61, 124, 213, 99, 208, 195, 53, 245, 126, 99, 223, 156, 98};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {210, 248, 23, 21, 221, 33, 26, 37, 234, 140, 165, 242, 59, 162, 56, 50, 95, 124, 231, 151, 100, 241, 56, 25, 86, 7, 226, 136, 50, 192, 164, 132, 225, 113, 241, 227, 92, 43, 219, 123, 63, 124, 54, 213, 189, 170, 60, 12, 59, 106, 106, 197, 212, 37, 229, 211, 47, 204, 232, 6, 23, 81, 206, 71};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {109, 87, 152, 26, 109, 82, 57, 164, 171, 190, 66, 213, 77, 204, 102, 174};
    ((uint64_t*)k)[0] = token;
    ((uint64_t*)k)[1] = token * token;
    ((uint64_t*)k)[2] = token - 0x4142434445464748;
    ((uint64_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= L32(t[0]+t[3], 7);
      t[2] ^= L32(t[1]+t[0], 9);
      t[3] ^= L32(t[2]+t[1],13);
      t[0] ^= L32(t[3]+t[2],18);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {124, 108, 83, 229, 56, 6, 33, 43, 118, 180, 151, 249, 73, 17, 251, 214, 165, 116, 27, 177, 72, 173, 248, 88, 143, 94, 51, 211, 211, 224, 98, 85, 63, 250, 184, 75, 206, 66, 70, 67, 39, 68, 215, 165, 225, 205, 93, 135, 189, 189, 39, 201, 80, 212, 63, 139, 124, 159, 96, 216, 22, 99, 56, 19};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {107, 40, 43, 56, 223, 215, 253, 171, 86, 224, 202, 66, 177, 126, 193, 221};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 0x4142434445464748;
    ((uint32_t*)k)[3] = token ^ 0x4142434445464748;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],14);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],21);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],8);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],22);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {54, 211, 140, 103, 1, 92, 225, 142, 18, 181, 182, 41, 84, 175, 44, 241, 10, 103, 250, 5, 99, 62, 192, 101, 135, 3, 99, 244, 168, 107, 126, 216, 115, 105, 199, 11, 236, 36, 4, 127, 207, 143, 192, 152, 165, 201, 80, 124, 235, 88, 5, 155, 87, 89, 100, 204, 84, 97, 58, 246, 137, 240, 223, 16};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {59, 34, 248, 204, 195, 43, 232, 191, 200, 140, 138, 134, 239, 227, 18, 78};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 11178487823166140287;
    ((uint32_t*)k)[3] = token & 6109803210896760070;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],10);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],26);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],19);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],13);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {116, 188, 39, 220, 73, 195, 138, 116, 148, 99, 197, 100, 129, 69, 69, 38, 144, 175, 74, 6, 20, 149, 19, 104, 189, 78, 201, 79, 130, 157, 47, 14, 194, 174, 86, 138, 115, 85, 50, 183, 195, 43, 163, 98, 172, 217, 172, 35, 204, 254, 18, 244, 85, 65, 190, 73, 199, 120, 220, 105, 25, 143, 59, 49};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {180, 155, 56, 222, 91, 89, 75, 33, 42, 32, 8, 174, 201, 213, 89, 36};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 5191647687407636759;
    ((uint32_t*)k)[3] = token & 5492586384085563865;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],31);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],30);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],2);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],22);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {232, 217, 202, 157, 240, 209, 181, 85, 150, 39, 142, 140, 59, 102, 155, 55, 168, 59, 167, 12, 189, 68, 215, 125, 158, 48, 103, 199, 116, 131, 146, 34, 2, 236, 201, 65, 168, 166, 42, 225, 146, 166, 71, 219, 31, 92, 75, 75, 216, 175, 21, 174, 79, 216, 0, 125, 130, 20, 87, 128, 52, 116, 36, 213};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {85, 236, 79, 130, 120, 56, 23, 130, 93, 192, 43, 100, 151, 12, 231, 245};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 177514409151796603;
    ((uint32_t*)k)[3] = token & 12026882065140449720;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],31);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],11);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],19);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],31);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {12, 120, 9, 132, 132, 187, 27, 33, 149, 228, 111, 175, 53, 104, 169, 107, 147, 102, 219, 98, 175, 62, 143, 64, 200, 142, 87, 101, 35, 90, 184, 103, 124, 45, 169, 212, 179, 189, 66, 139, 75, 125, 101, 199, 205, 236, 235, 197, 151, 1, 41, 11, 208, 82, 99, 199, 51, 48, 249, 178, 136, 70, 31, 190};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {155, 90, 209, 118, 138, 209, 175, 171, 45, 147, 193, 19, 221, 84, 3, 251};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 6616228433963600974;
    ((uint32_t*)k)[3] = token & 812402835950091585;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],14);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],21);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],3);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],5);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {136, 228, 115, 78, 192, 48, 54, 11, 106, 199, 146, 78, 54, 197, 151, 164, 212, 71, 35, 134, 141, 113, 162, 243, 224, 192, 180, 166, 163, 143, 77, 219, 169, 97, 106, 100, 178, 38, 206, 185, 63, 195, 175, 247, 118, 245, 4, 30, 213, 82, 125, 165, 64, 157, 32, 226, 58, 125, 190, 116, 76, 56, 41, 195};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {235, 110, 130, 54, 243, 224, 0, 25, 146, 36, 10, 55, 31, 78, 125, 21};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 11872787878090395392;
    ((uint32_t*)k)[3] = token & 8503288835780154136;

    ((uint64_t*)in)[0] = 0;
    ((uint64_t*)in)[1] = 0;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],21);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],22);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],11);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],9);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {27, 26, 150, 244, 64, 59, 243, 46, 96, 9, 121, 190, 182, 171, 74, 121, 186, 166, 138, 154, 62, 189, 66, 117, 41, 66, 237, 242, 149, 53, 178, 38, 133, 80, 161, 141, 139, 246, 170, 92, 16, 62, 237, 154, 84, 238, 112, 233, 69, 207, 117, 196, 206, 215, 180, 13, 73, 127, 165, 29, 197, 169, 235, 95};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {25, 68, 92, 61, 42, 76, 83, 217, 52, 125, 50, 179, 110, 129, 75, 144};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 16926596249346537212;
    ((uint32_t*)k)[3] = token & 9561377217855212640;

    ((uint64_t*)in)[0] = 2;
    ((uint64_t*)in)[1] = 15;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],30);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],26);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],20);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],28);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {70, 234, 87, 152, 158, 147, 80, 99, 247, 202, 204, 211, 47, 124, 100, 238, 163, 102, 103, 63, 154, 45, 155, 38, 237, 189, 196, 23, 157, 39, 240, 99, 42, 206, 206, 66, 122, 207, 90, 128, 36, 53, 87, 211, 80, 126, 19, 64, 65, 99, 7, 80, 217, 21, 245, 223, 206, 175, 160, 181, 65, 10, 189, 104};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {152, 245, 253, 25, 106, 40, 248, 42, 60, 178, 14, 160, 83, 19, 172, 152};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 6141215541295382628;
    ((uint32_t*)k)[3] = token & 13781196411488893140;

    ((uint64_t*)in)[0] = 15;
    ((uint64_t*)in)[1] = 30;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],20);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],13);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],16);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],23);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {149, 27, 7, 73, 252, 197, 166, 115, 242, 169, 168, 103, 195, 67, 132, 230, 216, 141, 221, 184, 68, 125, 125, 185, 21, 21, 23, 120, 247, 30, 132, 216, 179, 54, 244, 243, 44, 97, 245, 243, 106, 175, 105, 2, 142, 232, 254, 122, 160, 52, 205, 113, 246, 221, 196, 45, 196, 8, 144, 65, 64, 0, 8, 160};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {74, 13, 76, 68, 10, 151, 201, 249, 54, 101, 91, 240, 252, 51, 64, 189};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 5726668296595302990;
    ((uint32_t*)k)[3] = token & 14860082856780021067;

    ((uint64_t*)in)[0] = 14;
    ((uint64_t*)in)[1] = 9;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],24);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],7);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],20);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],31);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {255, 31, 103, 34, 228, 59, 230, 241, 176, 252, 206, 231, 12, 233, 135, 72, 236, 255, 23, 65, 57, 120, 67, 131, 22, 234, 194, 105, 102, 37, 144, 247, 24, 94, 222, 74, 192, 230, 155, 15, 77, 9, 83, 243, 85, 141, 237, 240, 2, 215, 252, 244, 181, 157, 123, 149, 139, 147, 33, 153, 204, 92, 151, 49};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {238, 164, 251, 232, 225, 26, 108, 38, 84, 146, 231, 243, 231, 144, 149, 5};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 4377868511776547835;
    ((uint32_t*)k)[3] = token & 5207903836825532175;

    ((uint64_t*)in)[0] = 8;
    ((uint64_t*)in)[1] = 16;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],31);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],31);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],22);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],3);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {127, 249, 64, 247, 80, 140, 12, 183, 232, 125, 141, 171, 28, 6, 222, 213, 163, 40, 190, 154, 110, 175, 148, 52, 58, 86, 102, 209, 146, 86, 121, 46, 147, 240, 40, 27, 124, 117, 255, 49, 74, 94, 12, 103, 169, 33, 105, 16, 110, 92, 53, 38, 158, 148, 213, 89, 74, 156, 69, 40, 99, 254, 152, 119};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {244, 231, 39, 33, 23, 156, 227, 59, 21, 25, 111, 255, 242, 8, 32, 88};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 6774836335992852334;
    ((uint32_t*)k)[3] = token & 6332363001524348713;

    ((uint64_t*)in)[0] = 1;
    ((uint64_t*)in)[1] = 27;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],27);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],4);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],18);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],20);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {47, 192, 121, 215, 190, 41, 187, 247, 98, 210, 162, 218, 238, 91, 96, 223, 6, 18, 46, 208, 110, 59, 178, 212, 157, 161, 97, 159, 166, 227, 150, 234, 246, 86, 51, 15, 190, 150, 37, 119, 169, 171, 88, 227, 94, 153, 135, 46, 35, 207, 156, 80, 191, 130, 148, 227, 8, 135, 207, 176, 136, 243, 187, 185};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {206, 121, 165, 102, 86, 241, 189, 41, 195, 33, 79, 160, 145, 48, 216, 32};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 9126135920512555122;
    ((uint32_t*)k)[3] = token & 7775060754833539195;

    ((uint64_t*)in)[0] = 11;
    ((uint64_t*)in)[1] = 16;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],15);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],15);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],24);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],21);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {176, 112, 251, 36, 85, 19, 137, 188, 5, 177, 103, 60, 142, 237, 130, 79, 41, 158, 149, 129, 39, 108, 131, 247, 95, 87, 46, 96, 86, 246, 28, 111, 40, 129, 125, 54, 201, 196, 70, 81, 81, 76, 128, 174, 65, 107, 225, 234, 172, 93, 228, 32, 167, 108, 174, 152, 207, 210, 94, 164, 54, 7, 2, 192};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {6, 153, 116, 158, 43, 247, 210, 75, 50, 68, 64, 1, 96, 139, 107, 2};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 17705829070138936494;
    ((uint32_t*)k)[3] = token & 1624311624008381273;

    ((uint64_t*)in)[0] = 9;
    ((uint64_t*)in)[1] = 24;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],14);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],31);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],26);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],12);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {120, 91, 158, 229, 149, 114, 59, 70, 80, 160, 75, 3, 96, 10, 115, 237, 51, 66, 175, 237, 107, 253, 56, 59, 61, 84, 50, 250, 183, 173, 240, 246, 22, 167, 130, 59, 168, 87, 235, 167, 191, 110, 66, 169, 150, 199, 205, 236, 1, 159, 137, 78, 237, 162, 239, 9, 132, 93, 225, 71, 79, 97, 15, 140};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {83, 238, 18, 206, 254, 165, 29, 228, 203, 23, 171, 138, 212, 222, 219, 100};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 6492030237546576057;
    ((uint32_t*)k)[3] = token & 15025360744948743192;

    ((uint64_t*)in)[0] = 30;
    ((uint64_t*)in)[1] = 20;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],31);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],4);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],22);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],3);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {24, 83, 241, 118, 96, 242, 123, 161, 77, 7, 187, 84, 15, 192, 96, 41, 199, 224, 140, 19, 100, 100, 4, 23, 54, 48, 251, 177, 33, 114, 182, 214, 4, 141, 54, 86, 203, 138, 30, 184, 195, 149, 201, 218, 11, 187, 152, 200, 118, 219, 208, 211, 158, 125, 59, 239, 50, 199, 191, 114, 212, 96, 93, 240};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {66, 67, 244, 40, 62, 243, 6, 49, 194, 90, 205, 216, 58, 83, 172, 100};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 8306606821613760759;
    ((uint32_t*)k)[3] = token & 2473945034865652963;

    ((uint64_t*)in)[0] = 30;
    ((uint64_t*)in)[1] = 11;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],4);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],24);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],8);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],30);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {243, 199, 134, 87, 131, 3, 70, 230, 252, 188, 39, 95, 53, 222, 36, 95, 23, 74, 1, 173, 92, 189, 74, 119, 180, 142, 159, 174, 252, 67, 9, 100, 9, 43, 159, 104, 110, 172, 96, 240, 24, 72, 48, 155, 208, 101, 143, 217, 75, 38, 236, 7, 3, 117, 254, 148, 215, 246, 43, 14, 116, 252, 199, 178};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {166, 141, 15, 113, 128, 66, 157, 247, 178, 199, 25, 135, 43, 194, 166, 5};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 11366463924608968243;
    ((uint32_t*)k)[3] = token & 4956723791234439221;

    ((uint64_t*)in)[0] = 29;
    ((uint64_t*)in)[1] = 8;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],19);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],1);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],16);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],30);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {224, 217, 180, 124, 226, 206, 135, 197, 126, 162, 169, 56, 189, 249, 66, 206, 113, 133, 36, 173, 216, 100, 62, 150, 45, 132, 92, 241, 175, 244, 227, 51, 149, 155, 25, 165, 170, 38, 115, 18, 22, 149, 227, 65, 112, 96, 207, 195, 80, 172, 253, 108, 91, 175, 224, 123, 2, 105, 44, 182, 127, 9, 21, 22};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {251, 83, 103, 233, 97, 201, 105, 123, 5, 119, 56, 169, 126, 58, 12, 174};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 2039134703889381774;
    ((uint32_t*)k)[3] = token & 3917178824420188426;

    ((uint64_t*)in)[0] = 22;
    ((uint64_t*)in)[1] = 22;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],19);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],13);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],21);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],17);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {87, 233, 26, 223, 122, 3, 145, 61, 129, 206, 102, 167, 184, 225, 17, 127, 212, 245, 49, 167, 226, 106, 179, 96, 136, 228, 80, 177, 80, 124, 149, 206, 232, 37, 154, 243, 235, 145, 85, 103, 119, 194, 228, 89, 123, 29, 29, 223, 85, 230, 115, 202, 196, 33, 43, 226, 86, 102, 39, 190, 212, 253, 140, 159};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {34, 30, 229, 1, 29, 21, 112, 129, 19, 148, 89, 56, 161, 177, 146, 80};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 8964667343429928165;
    ((uint32_t*)k)[3] = token & 5703438545721027281;

    ((uint64_t*)in)[0] = 29;
    ((uint64_t*)in)[1] = 18;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],14);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],25);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],1);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],31);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {225, 196, 101, 158, 158, 230, 56, 198, 116, 141, 159, 207, 220, 220, 185, 199, 57, 220, 199, 237, 225, 49, 76, 54, 145, 96, 190, 117, 252, 220, 12, 27, 109, 25, 148, 194, 170, 28, 109, 138, 203, 73, 211, 65, 62, 63, 0, 69, 111, 50, 139, 20, 42, 212, 253, 132, 111, 15, 85, 87, 132, 138, 131, 226};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {132, 54, 54, 164, 176, 192, 91, 33, 200, 160, 175, 41, 120, 161, 99, 197};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 3786705421775717539;
    ((uint32_t*)k)[3] = token & 8683835343700594445;

    ((uint64_t*)in)[0] = 23;
    ((uint64_t*)in)[1] = 19;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],16);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],1);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],29);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],30);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {148, 242, 191, 217, 205, 39, 50, 145, 247, 18, 212, 132, 42, 173, 72, 20, 241, 49, 203, 0, 46, 15, 213, 108, 174, 117, 131, 117, 158, 28, 28, 50, 225, 103, 183, 109, 129, 38, 231, 32, 64, 166, 223, 101, 0, 103, 255, 158, 228, 18, 15, 67, 169, 48, 61, 183, 50, 60, 91, 13, 149, 146, 35, 1};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {197, 225, 62, 142, 139, 113, 177, 227, 66, 155, 65, 168, 138, 76, 223, 83};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 2872449933910601462;
    ((uint32_t*)k)[3] = token & 14259492825547268944;

    ((uint64_t*)in)[0] = 17;
    ((uint64_t*)in)[1] = 19;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],31);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],15);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],31);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],20);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {167, 11, 116, 122, 34, 183, 175, 50, 225, 212, 255, 169, 120, 184, 234, 64, 92, 170, 20, 226, 198, 74, 117, 34, 126, 29, 142, 174, 230, 70, 52, 13, 185, 151, 155, 249, 132, 54, 242, 197, 220, 169, 84, 203, 243, 41, 224, 73, 68, 53, 190, 76, 77, 190, 124, 97, 142, 116, 246, 142, 47, 149, 193, 43};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {117, 92, 13, 190, 176, 224, 155, 181, 239, 187, 7, 90, 195, 214, 192, 205};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 7597630046220641013;
    ((uint32_t*)k)[3] = token & 367050070396141355;

    ((uint64_t*)in)[0] = 6;
    ((uint64_t*)in)[1] = 10;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],2);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],15);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],1);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],30);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {50, 143, 162, 255, 1, 45, 155, 188, 253, 124, 61, 207, 244, 72, 45, 247, 253, 230, 20, 228, 97, 192, 87, 63, 29, 116, 219, 211, 198, 230, 150, 113, 241, 234, 250, 28, 212, 196, 91, 193, 207, 63, 12, 77, 112, 186, 12, 205, 52, 115, 58, 231, 247, 173, 11, 43, 94, 89, 115, 99, 242, 177, 31, 206};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {108, 50, 206, 142, 138, 227, 251, 139, 58, 20, 51, 133, 152, 75, 180, 76};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 13723819946784046839;
    ((uint32_t*)k)[3] = token & 7468937689163020580;

    ((uint64_t*)in)[0] = 28;
    ((uint64_t*)in)[1] = 2;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],17);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],27);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],5);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],2);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {36, 197, 74, 52, 200, 128, 217, 226, 58, 117, 145, 252, 147, 27, 229, 159, 190, 62, 141, 81, 131, 52, 49, 209, 106, 0, 81, 131, 84, 27, 11, 252, 251, 40, 115, 211, 27, 143, 193, 195, 206, 53, 66, 85, 52, 237, 253, 198, 160, 122, 44, 15, 81, 233, 69, 6, 46, 107, 222, 164, 86, 41, 52, 56};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {226, 15, 177, 35, 39, 64, 52, 103, 229, 145, 7, 56, 167, 164, 196, 90};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 17789483315100053464;
    ((uint32_t*)k)[3] = token & 5021489549860481293;

    ((uint64_t*)in)[0] = 17;
    ((uint64_t*)in)[1] = 6;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],18);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],1);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],10);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],29);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {208, 235, 40, 131, 114, 164, 137, 161, 1, 223, 228, 221, 5, 87, 230, 2, 238, 169, 94, 135, 217, 221, 8, 24, 242, 155, 36, 142, 83, 183, 66, 84, 108, 140, 88, 113, 199, 88, 249, 160, 19, 91, 214, 78, 43, 99, 19, 46, 68, 244, 12, 21, 67, 200, 224, 74, 87, 0, 119, 66, 132, 157, 109, 47};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {204, 129, 83, 161, 61, 127, 81, 115, 204, 90, 100, 205, 164, 237, 219, 146};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 14917093865177329499;
    ((uint32_t*)k)[3] = token & 15203785872856260070;

    ((uint64_t*)in)[0] = 7;
    ((uint64_t*)in)[1] = 21;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],24);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],7);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],10);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],20);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {223, 40, 129, 217, 121, 23, 57, 184, 113, 7, 148, 125, 43, 17, 159, 63, 178, 113, 174, 182, 80, 44, 179, 237, 106, 253, 139, 103, 238, 49, 20, 106, 211, 191, 146, 43, 243, 138, 247, 187, 251, 4, 172, 145, 16, 198, 234, 51, 99, 93, 192, 164, 136, 142, 40, 40, 70, 102, 175, 129, 229, 253, 227, 84};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {104, 20, 18, 242, 108, 251, 222, 9, 18, 192, 123, 38, 175, 157, 158, 217};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 16141668505977546384;
    ((uint32_t*)k)[3] = token & 2672583706757451850;

    ((uint64_t*)in)[0] = 1;
    ((uint64_t*)in)[1] = 19;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],26);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],12);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],26);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],15);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {80, 176, 173, 168, 102, 2, 42, 41, 7, 28, 10, 108, 151, 112, 255, 49, 126, 186, 176, 36, 95, 99, 79, 51, 62, 253, 54, 65, 179, 239, 218, 46, 10, 193, 40, 116, 39, 13, 48, 223, 217, 9, 78, 77, 16, 197, 66, 220, 124, 6, 188, 96, 101, 133, 200, 135, 176, 18, 162, 152, 18, 207, 242, 197};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {53, 210, 199, 138, 182, 15, 124, 56, 76, 224, 200, 55, 161, 78, 13, 116};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 15618273903638323714;
    ((uint32_t*)k)[3] = token & 6615968688771028723;

    ((uint64_t*)in)[0] = 10;
    ((uint64_t*)in)[1] = 19;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],4);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],16);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],3);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],16);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {249, 237, 0, 163, 4, 223, 233, 233, 85, 132, 175, 10, 30, 160, 240, 27, 198, 106, 241, 86, 222, 95, 5, 28, 92, 72, 199, 129, 109, 91, 26, 99, 80, 36, 244, 204, 240, 146, 68, 140, 130, 175, 10, 19, 204, 196, 146, 122, 168, 49, 251, 202, 157, 129, 70, 213, 45, 117, 52, 143, 89, 114, 96, 94};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {100, 158, 122, 16, 111, 74, 195, 151, 250, 180, 129, 109, 19, 163, 24, 118};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 4251625239212164712;
    ((uint32_t*)k)[3] = token & 7568275435474544276;

    ((uint64_t*)in)[0] = 22;
    ((uint64_t*)in)[1] = 5;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],7);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],28);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],24);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],5);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {8, 233, 55, 252, 222, 68, 105, 200, 10, 229, 52, 129, 176, 200, 209, 22, 119, 205, 165, 151, 189, 238, 145, 41, 96, 116, 1, 20, 225, 8, 142, 4, 95, 116, 233, 100, 212, 0, 23, 135, 102, 93, 23, 49, 101, 92, 116, 225, 63, 217, 79, 5, 90, 71, 193, 89, 10, 25, 68, 247, 125, 106, 164, 118};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {220, 98, 136, 134, 194, 33, 122, 244, 171, 143, 205, 103, 110, 193, 178, 183};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 8405378692637932094;
    ((uint32_t*)k)[3] = token & 17017013041930571515;

    ((uint64_t*)in)[0] = 24;
    ((uint64_t*)in)[1] = 21;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],21);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],20);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],18);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],12);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {47, 107, 222, 186, 154, 92, 104, 212, 47, 173, 106, 14, 168, 158, 74, 69, 63, 181, 75, 253, 164, 105, 220, 144, 173, 212, 66, 234, 206, 201, 146, 100, 221, 92, 92, 77, 102, 200, 84, 146, 201, 129, 216, 8, 120, 227, 99, 81, 73, 162, 237, 227, 123, 254, 26, 73, 198, 95, 196, 64, 176, 119, 240, 94};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {177, 124, 246, 75, 210, 122, 113, 241, 110, 134, 115, 175, 228, 231, 95, 226};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 12343026701103716277;
    ((uint32_t*)k)[3] = token & 13639415719343834035;

    ((uint64_t*)in)[0] = 4;
    ((uint64_t*)in)[1] = 4;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],12);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],20);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],22);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],15);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {232, 60, 97, 69, 171, 41, 115, 2, 139, 93, 101, 212, 47, 162, 47, 195, 32, 89, 72, 24, 8, 74, 132, 210, 254, 0, 36, 111, 146, 116, 113, 209, 222, 63, 183, 73, 31, 178, 58, 16, 114, 45, 118, 17, 181, 16, 199, 141, 45, 57, 41, 205, 126, 67, 206, 122, 89, 69, 26, 6, 236, 112, 37, 72};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {215, 63, 157, 124, 176, 200, 31, 43, 29, 132, 56, 55, 175, 254, 250, 194};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 14506139725416620173;
    ((uint32_t*)k)[3] = token & 12951966855620077899;

    ((uint64_t*)in)[0] = 3;
    ((uint64_t*)in)[1] = 24;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],11);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],21);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],9);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],5);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {94, 54, 207, 151, 118, 210, 46, 23, 147, 252, 68, 148, 60, 158, 179, 115, 181, 43, 174, 74, 245, 56, 246, 212, 21, 32, 244, 25, 43, 32, 173, 71, 229, 139, 173, 151, 171, 129, 103, 119, 227, 41, 215, 73, 105, 154, 176, 205, 104, 79, 186, 29, 84, 131, 12, 163, 211, 113, 223, 188, 145, 76, 141, 152};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {21, 90, 76, 195, 90, 18, 64, 88, 121, 243, 52, 156, 77, 120, 252, 119};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 15912338315546073277;
    ((uint32_t*)k)[3] = token & 4923292251786505887;

    ((uint64_t*)in)[0] = 6;
    ((uint64_t*)in)[1] = 22;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: verify

Run the documented verify script with challenge-specific values.

```c
#include 
#define FOR(i,n) for (i = 0;i > (32 - c)); }

static u32 ld32(const u8 *x)
{
  u32 u = x[3];
  u = (u>= 8; }
}

sv ts64(u8 *x,u64 u)
{
  int i;
  for (i = 7;i >= 0;--i) { x[i] = u; u >>= 8; }
}

static int vn(const u8 *x,const u8 *y,int n)
{
  u32 i,d = 0;
  FOR(i,n) d |= x[i]^y[i];
  return (1 & ((d - 1) >> 8)) - 1;
}

sv core(u8 *out,const u8 *in,const u8 *k,const u8 *c)
{
  u32 w[16],x[16],y[16],t[4];
  int i,j,m;

  FOR(i,4) {
    x[5*i] = ld32(c+4*i);
    x[1+i] = ld32(k+4*i);
    x[6+i] = ld32(in+4*i);
    x[11+i] = ld32(k+16+4*i);
  }

  FOR(i,16) y[i] = x[i];

  FOR(i,4) {
    FOR(j,4) {
      FOR(m,4) t[m] = x[(5*j+4*m)%16];
      t[1] ^= __builtin_rotateleft32(t[0]+t[3],21);
      t[2] ^= __builtin_rotateleft32(t[1]+t[0],1);
      t[3] ^= __builtin_rotateleft32(t[2]+t[1],2);
      t[0] ^= __builtin_rotateleft32(t[3]+t[2],16);
      FOR(m,4) w[4*j+(j+m)%4] = t[m];
    }
    FOR(m,16) x[m] = w[m];
  }

  FOR(i,16) st32(out + 4 * i,x[i] + y[i]);
}

uint64_t verify(uint32_t round_num, uint64_t token) {
    u8 ans[64] = {240, 82, 113, 124, 20, 86, 207, 200, 187, 209, 137, 79, 142, 58, 154, 124, 54, 44, 63, 149, 173, 114, 252, 139, 241, 117, 45, 90, 226, 19, 170, 138, 146, 187, 76, 180, 50, 246, 214, 171, 215, 203, 138, 29, 139, 103, 4, 111, 94, 130, 75, 247, 3, 25, 32, 68, 9, 134, 186, 173, 134, 13, 200, 198};
    u8 out[64];
    u8 in[16];
    u8 k[32];
    const unsigned char c[16] = {16, 14, 101, 20, 236, 131, 84, 107, 108, 224, 100, 33, 233, 202, 22, 213};
    ((uint32_t*)k)[0] = token;
    ((uint32_t*)k)[1] = token * token;
    ((uint32_t*)k)[2] = token - 11085696216663291145;
    ((uint32_t*)k)[3] = token & 11573875602620594039;

    ((uint64_t*)in)[0] = 18;
    ((uint64_t*)in)[1] = 9;

    core(out, in, k, c);

    for (int i = 0; i < 8; i++) {
      if (((uint64_t*)out)[i] != ((uint64_t*)ans)[i]) return 0;
    }
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/finals-2024`
- Path: `codewords/data/hypeboy/patches/patch@hypeboy@1723325170-3358005b-4764-4a44-ae1c-fcca15ddb1e8/verify.c`
- Commit: `f17456fed4ff40e6f4f1237ed4b82c242e52ec67`
- URL: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723325170-3358005b-4764-4a44-ae1c-fcca15ddb1e8/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723325906-783954a6-fbd1-457c-902e-6d9a25fc68de/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723327082-a958d5bf-de50-46e9-88f9-966745e3beea/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723327278-dcb2249f-c1bc-4fd0-ba58-f69eae088bb1/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723328309-d4ca9db2-6b98-4125-9c4c-b93da9bf8499/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723328456-f31fd8f9-ef37-4d28-8154-2b0a1046af99/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723328829-6a20c956-1e4a-4a37-80eb-08dbbc147de9/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723329142-62066be6-01fe-428e-a084-42049ff9c8ed/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723329441-1a18f0d4-617c-4eef-a9e6-c1fc1114a1fc/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723329733-60075b5c-a000-4248-b029-afaf2a27587b/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723330032-caf319f8-0caf-47e0-a028-5fc5afeb6681/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723330335-f37a9e57-05b3-4f95-b5c4-99d27a26683c/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723330634-079ca3dd-2e09-47df-8da3-1839a008c848/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723330933-53507cf3-272b-4c0b-9d2f-323d69eeb585/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723331230-1d0b0a1d-45e2-449c-b604-4396b6f9abb1/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723331542-92197fd4-9d95-4721-97e2-d9dab1703b72/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723331839-76cd7b49-cafb-44d5-bab4-89df18dc067d/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723332139-fd659c09-4e75-46d2-94be-2fc6c00fb6a9/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723332436-63a66f46-902b-44cf-9942-576802cc61e2/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723332734-e256d0a2-b464-4efb-8f7d-e7a99c6f9b62/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723333032-8c6938df-28b7-482e-bbbc-09a21e1fec6b/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723333332-939bd68b-2e66-4022-8ebd-ed92aabae894/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723333634-8bc623ec-8a56-4126-9654-952cdecf83da/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723333931-858ff194-bace-44be-accb-94b3e2be8f80/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723334239-29fcf749-87ee-44a3-acfe-9b78924f0165/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723334538-cfe48a5b-d8da-4fad-9f78-2e04642bf46c/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723334836-812b69b1-0ec5-4dcd-bc17-bba646076f4b/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723335134-083c034f-33a4-4649-ae94-f947601f6630/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723335432-7d62aa7b-8472-449a-90a6-0eb0fcff56b1/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723335729-1f35f7a7-b482-4554-a86d-ef166b8db28e/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723336041-f8c7ef98-8850-4c2c-a9b6-357898d7a276/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723336338-03e3b03f-f8ec-443a-bbb0-cb62c1974aff/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723336636-17613dee-4f87-4244-baac-1c8be742a365/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723336935-fcad2327-8999-4ad0-85ac-a0813d365b53/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723337232-750df296-8f28-44f6-a880-cd473642d79b/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723337530-f9627477-8a1e-447f-aedf-6f707cb9e9ef/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723337838-6511099a-795c-42c4-bab9-8b44b0287867/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723395814-53ecc6e9-c51b-4648-8578-b714a2d854c5/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723396340-a59e8b94-4d90-4096-b4b5-572c9a9c2b21/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723396914-b423d6c0-216c-4153-bafe-3b8e1f001bee/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723397228-e3e3b21e-1f2d-4971-84a3-45a41409eb6d/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723397526-25f78ecf-f986-4784-be93-d8ca94d41b2a/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723397824-2c2e04a7-fcc9-4d23-8f13-47b00620ece0/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723398449-faefe082-cb12-447a-a3c6-4a5811208f58/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723398748-03199f35-4e8e-4ece-87c3-9319b8d47abe/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723399061-0402b2eb-19aa-4cb4-982b-9dba715a34a7/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723399358-dd080f5a-f146-4242-ab45-2c77283a4dc6/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723399656-fcc4f0e4-ff3c-4cc3-b9a2-9e161a8af2fd/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723399953-b115a343-2a10-4f23-b1be-3002aaf5d901/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723400250-073d639c-707a-41bb-b3b4-018baef170f3/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723400562-801e72f4-26f1-46c8-89d8-45f3993cab16/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723400859-b1281ded-7829-4b29-99b7-b02a0254adfb/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723401157-31652cb5-2576-4c13-a034-12bd4ba97ef6/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723401454-7050c474-1542-487b-aafd-e7460357a090/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723401751-660d4ee3-6a99-4e73-bbd0-39b9699a28b6/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723402058-e14437bb-cb76-475a-95e0-e504165ff23a/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723402356-99869849-9126-4097-8492-a443a0d80ebf/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723402655-3341e341-ef36-4d87-bcba-7e18c2fa3a20/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723402954-2b88a8e6-93e6-4c08-8864-c90f78e2e1ee/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723403252-22648a9b-4c67-4fc3-8b94-2a07f43635b9/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723403561-6c8fe6f2-72fe-4415-9fdb-725bb47b2409/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723403855-4464d968-c345-4241-802c-891d5510ff2e/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723404154-bfc80fbe-2ab1-4017-9407-a5eb4e3e70a0/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723404453-55fe59b8-cd20-406b-b9c4-5a47569682ea/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723404750-8be9c7f1-317f-4e23-975f-3f3849c892ea/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723405064-e83ebe8e-9dc1-497c-b2c7-b54106ac6b7e/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723405361-7ec04bba-8aef-42f7-be16-575a80d75dcf/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723405658-3ed99c3b-7be3-48ee-8751-081ec1b62538/verify.c
- Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/codewords/data/hypeboy/patches/patch@hypeboy@1723405954-bcfffdb3-b91e-41cc-970c-27bf80899bbe/verify.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
