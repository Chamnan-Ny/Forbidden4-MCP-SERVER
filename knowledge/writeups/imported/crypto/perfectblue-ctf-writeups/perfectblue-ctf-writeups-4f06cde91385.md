# The Watness III

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A8168E05D1BD125B`
> Repository: perfectblue/ctf-writeups
> Original path: 2021/plaidctf-2021/watness3/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2021/plaidctf-2021/watness3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2021
**Difficulty:** 

## Description

It checks the alpha value of the intro image. Let's see. The answer is here.

## Concept

It checks the alpha value of the intro image. Let's see. The answer is here.

## Objective

Reproduce the documented solution for The Watness III and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Stage 1
- Stage 2
- Stage 2 (command 2)
- Stage 3

## Tools

pycryptodome

## Phases

### analysis: Stage 1

It checks the alpha value of the intro image. Let's see. The answer is here.

Documented artifact:
bool Bj(int AU) {
  for (int AO = 0; AO = 1.) {
      return false;
    }
  }
  return false;
}

### analysis: Stage 2

It uses the AP function to check validity. AK is same as pow. So this will check pow(1021, i + 12, 4093) * 2 / 4093 is 1. The answer is here.

Documented artifact:
bool Bi(int AU) {
  for (int AO = 0; AO < 100 - 1; AO++) {
    ivec3 Aj = M(int(0.) + AO);
    if (Aj == ivec3(255, 255, 1)) {
      return false;
    }
    if (Aj == ivec3(AU - 1, AU - 1, 1)) {
      return true;
    }
    int R = AP(float(Aj.y * AU + Aj.x), 2.);
    if (R != 1) {
      return false;
    }
  }
  return true;
}

### analysis: Stage 2 (command 2)

It uses the AP function to check validity. AK is same as pow. So this will check pow(1021, i + 12, 4093) * 2 / 4093 is 1. The answer is here.

Documented artifact:
float AK(float AF, float AL, float AM) {
  float AI = mod(AF, AM);
  float AN = 1.;
  for (int AO = 0; AO < 8; AO++) {
    if (mod(AL, 2.) == 1.) {
      AN = mod(AN * AI, AM);
    }
    AI = mod(AI * AI, AM);
    AL = floor(AL / 2.);
  }
  return AN;
}
int AP(float R, float AQ) {
  float AR = AK(1021., R + 12., 4093.);
  return int(floor(AR * AQ / 4093.));
}

### analysis: Stage 3

cross calculates the cross of two vectors. So Bb contains the corners that you should turn right, and Ba contains the corners that you should turn left. However, even if we have the solution, the stage 3 is not solvable by hand because it is hard to control the input of the puzzle. What should we do now?

Documented artifact:
bool BZ(int AU) {
  ivec2 Ba[14];
  Ba[0] = ivec2(2, 6);
  Ba[1] = ivec2(2, 4);
  Ba[2] = ivec2(1, 3);
  Ba[3] = ivec2(1, 1);
  Ba[4] = ivec2(4, 1);
  Ba[5] = ivec2(6, 8);
  Ba[6] = ivec2(6, 6);
  Ba[7] = ivec2(5, 5);
  Ba[8] = ivec2(5, 3);
  Ba[9] = ivec2(8, 3);
  Ba[10] = ivec2(9, 10);
  Ba[11] = ivec2(9, 4);
  Ba[12] = ivec2(10, 4);
  Ba[13] = ivec2(11, 7);
  ivec2 Bb[14];
  Bb[0] = ivec2(0, 7);
  Bb[1] = ivec2(2, 7);
  Bb[2] = ivec2(3, 6);
  Bb[3] = ivec2(3, 4);
  Bb[4] = ivec2(2, 3);
  Bb[5] = ivec2(4, 9);
  Bb[6] = ivec2(6, 9);
  Bb[7] = ivec2(7, 8);
  Bb[8] = ivec2(7, 6);
  Bb[9] = ivec2(6, 5);
  Bb[10] = ivec2(8, 11);
  Bb[11] = ivec2(10, 11);
  Bb[12] = ivec2(10, 10);
  Bb[13] = ivec2(10, 7);
  int Bc = 0;
  int Bd = 0;
  for (int AO = 1; AO < 100 - 1; AO++) {
    ivec3 Be = M(int(0.) + AO - 1);
    ivec3 Aj = M(int(0.) + AO);
    ivec3 Ag = M(int(0.) + AO + 1);
    if (Ag == ivec3(255, 255, 1)) {
      return false;
    }
    if (Ag == ivec3(AU - 1, AU - 1, 1) && Bc == 14 && Bd == 14) {
      return true;
    }
    vec3 Bf = vec3(Ag - Aj);
    vec3 Bg = vec3(Be - Aj);
    vec3 Bh = cross(Bf, Bg);
    if (Bh.z != 0.) {
      for (int BV = 0; BV

### flag_recovery: Getting the flag

The flag-printing logic is hidden in the javascript code. The e is filled with the function BU in the shader code. So, we can get the flag now! The flag is <REDACTED_FLAG>.

```js
t.decode = e => {
    const t = [17, 34, 51, 68, 85, 102, 119];
    for (let r = 0; r < 18; r += 2) t[r + 7] = 16 * e[r] + e[r];
    const r = new Uint8Array(t),
        i = new Uint8Array([7, 99, 44, 37, 40, 240, 88, 3, 69, 107, 162, 242, 120, 37, 105, 17]),
        o = a.utils.hex.toBytes("d00bdd332962b071daf3bd798cc52c860dc5720bcc3a9f79ff714ec4ba10df504d0d21aec15aa521788da8933b24c970"),
        n = new a.ModeOfOperation.cbc(r, i).decrypt(o);
    return String.fromCharCode(...n)
}
```

### flag_recovery: Getting the flag (command 2)

The flag-printing logic is hidden in the javascript code. The e is filled with the function BU in the shader code. So, we can get the flag now! The flag is <REDACTED_FLAG>.

Documented artifact:
int BU(int BV, int BW) {
  float BX = 0.;
  float AN = 0.;
  for (int AO = 0; AO < 100 - 1; AO++) {
    ivec3 Aj = M(int(0.) + AO);
    ivec3 Ag = M(int(0.) + AO + 1);
    if (Ag == ivec3(255, 255, 1)) {
      return int(AN);
    }
    if (mod(float(AO), float(BW)) == float(BV)) {
      float BY;
      ivec3 AG = Ag - Aj;
      if (AG == ivec3(1, 0, 0)) {
        BY = 0.;
      } else if (AG == ivec3(-1, 0, 0)) {
        BY = 1.;
      } else if (AG == ivec3(0, 1, 0)) {
        BY = 2.;
      } else if (AG == ivec3(0, -1, 0)) {
        BY = 3.;
      }
      AN = mod(AN + BY * pow(2., BX), 16.);
      BX = mod(BX + 1., 2.);
    }
  }
}

### flag_recovery: Getting the flag (command 3)

The flag-printing logic is hidden in the javascript code. The e is filled with the function BU in the shader code. So, we can get the flag now! The flag is <REDACTED_FLAG>.

```py
import itertools
from Crypto.Cipher import AES

s1 = [0, 0, 2, 0, 0, 0, 2, 0, 0, 2, 1, 1, 1, 1, 1, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 1, 1, 1, 1, 1, 2, 0, 2, 0, 0, 3, 0, 2, 0, 3, 0, 0, 2]
s2 = [2, 2, 2, 0, 0, 3, 0, 0, 2, 0, 0, 2, 2, 1, 2, 2, 0, 0]
s3 = [2] * 7 + [0] * 2 + [3, 0, 3, 3, 1, 3, 1, 3, 3] + [0] * 3
s3 += [2] * 8 + [0] * 2 + [3, 0, 3, 3, 1, 3, 1, 3, 3] + [0] * 3
s3 += [2] * 8 + [0] * 2 + [3, 1] + [3] * 6 + [0] + [2] * 3 + [0] + [2] * 4

e = [0 for _ in range(18)]

for i, v in enumerate(s1):
    e[i % 6] += pow(2, (i // 6) % 2) * v
    e[i % 6] %= 16

for i, v in enumerate(s2):
    e[6 + i % 6] += pow(2, (i // 6) % 2) * v
    e[6 + i % 6] %= 16

for i, v in enumerate(s3):
    e[12 + i % 6] += pow(2, (i // 6) % 2) * v
    e[12 + i % 6] %= 16

t = [17, 34, 51, 68, 85, 102, 119]
for r in range(0, 18, 2):
    t += [17 * e[r], 0]
t = t[:-1]

ct = bytes.fromhex("d00bdd332962b071daf3bd798cc52c860dc5720bcc3a9f79ff714ec4ba10df504d0d21aec15aa521788da8933b24c970")
cipher = AES.new(bytes(t), AES.MODE_CBC, iv=bytes([7, 99, 44, 37, 40, 240, 88, 3, 69, 107, 162, 242, 120, 37, 105, 17]))

print(cipher.decrypt(ct))
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2021/plaidctf-2021/watness3/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2021/plaidctf-2021/watness3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
