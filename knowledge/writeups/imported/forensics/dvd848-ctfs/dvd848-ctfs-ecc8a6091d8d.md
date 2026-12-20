# Fly Me To The Moon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-642F00CE56C6FC98`
> Repository: Dvd848/CTFs
> Original path: 2020_Matrix/Fly_Me_To_The_Moon.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Matrix/Fly_Me_To_The_Moon.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2020 Matrix
**Difficulty:** 

## Description

Our Satellite managed to pick up some data from outer space (Aliens? wink wink). We have tried to make some sense of it for a long time, Maybe you can? Its a new year after all...

## Concept

Our Satellite managed to pick up some data from outer space (Aliens? wink wink). We have tried to make some sense of it for a long time, Maybe you can? Its a new year after all...

## Objective

Reproduce the documented solution for Fly Me To The Moon and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file

## Phases

### exploitation: Solution

Let's check the file that was attached: It has a .gz extension, but isn't a GZip file. It looks like part binary, part base64. However the base64 doesn't mean anything. We can see sort of a pattern, let's try to align the hex dump to make it clearer: What this looks like is: If we take a look at the bool_val field, we see that there's only one entry which has this set to 1: Let's run the string through base 64:

```bash
root@kali:/media/sf_CTFs/matrix/Fly_Me_To_The_Moon# cat message.gz | xxd -g 1  | head
00000000: 15 14 13 12 00 00 00 00 2b c8 e7 17 00 6e 79 6b  ........+....nyk
00000010: 72 71 45 4d 4b 77 2b 65 57 67 6b 42 45 54 71 67  rqEMKw+eWgkBETqg
00000020: 7a 42 46 30 58 75 49 68 74 53 4b 56 46 53 6d 73  zBF0XuIhtSKVFSms
00000030: 41 54 73 55 6f 51 6c 4a 38 37 49 59 6e 5a 53 39  ATsUoQlJ87IYnZS9
00000040: 6a 4a 64 31 15 14 13 12 01 00 00 00 22 50 e4 4c  jJd1........"P.L
00000050: 00 47 46 5a 79 64 39 68 62 35 5a 57 79 72 6d 48  .GFZyd9hb5ZWyrmH
00000060: 65 69 2f 6d 4c 53 47 74 56 34 62 76 6c 5a 6d 73  ei/mLSGtV4bvlZms
00000070: 54 57 6b 6f 61 49 69 39 7a 34 68 74 4a 58 63 4c  TWkoaIi9z4htJXcL
00000080: 79 42 43 78 6f 66 73 2b 15 14 13 12 02 00 00 00  yBCxofs+........
00000090: 44 be 79 53 00 2f 71 56 31 7a 6f 7a 52 4c 70 6b  D.yS./qV1zozRLpk
```

**Expected:** root@kali:/media/sf_CTFs/matrix/Fly_Me_To_The_Moon# file message.gz
message.gz: data

### exploitation: Solution (command 2)

Let's check the file that was attached: It has a .gz extension, but isn't a GZip file. It looks like part binary, part base64. However the base64 doesn't mean anything. We can see sort of a pattern, let's try to align the hex dump to make it clearer: What this looks like is: If we take a look at the bool_val field, we see that there's only one entry which has this set to 1: Let's run the string through base 64:

```bash
root@kali:/media/sf_CTFs/matrix/Fly_Me_To_The_Moon# cat message.gz | xxd -g 1 -c 68
00000000: 15 14 13 12 00 00 00 00 2b c8 e7 17 00 6e 79 6b 72 71 45 4d 4b 77 2b 65 57 67 6b 42 45 54 71 67 7a 42 46 30 58 75 49 68 74 53 4b 56 46 53 6d 73 41 54 73 55 6f 51 6c 4a 38 37 49 59 6e 5a 53 39 6a 4a 64 31  ........+....nykrqEMKw+eWgkBETqgzBF0XuIhtSKVFSmsATsUoQlJ87IYnZS9jJd1
00000044: 15 14 13 12 01 00 00 00 22 50 e4 4c 00 47 46 5a 79 64 39 68 62 35 5a 57 79 72 6d 48 65 69 2f 6d 4c 53 47 74 56 34 62 76 6c 5a 6d 73 54 57 6b 6f 61 49 69 39 7a 34 68 74 4a 58 63 4c 79 42 43 78 6f 66 73 2b  ........"P.L.GFZyd9hb5ZWyrmHei/mLSGtV4bvlZmsTWkoaIi9z4htJXcLyBCxofs+
00000088: 15 14 13 12 02 00 00 00 44 be 79 53 00 2f 71 56 31 7a 6f 7a 52 4c 70 6b 58 58 4e 61 76 44 74 44 66 4d 2f 55 2f 50 7a 39 6b 51 48 38 76 39 64 62 6b 39 48 34 32 2b 62 31 53 53 75 4a 39 57 67 66 77 52 65 41  ........D.yS./qV1zozRLpkXXNavDtDfM/U/Pz9kQH8v9dbk9H42+b1SSuJ9WgfwReA
000000cc: 15 14 13 12 03 00 00 00 d6 4b f1 24 00 57 55 6a 31 78 66 4c 31 48 42 75 4f 65 32 4f 69 61 72 45 61 4e 4e 4f 2b 43 62 48 66 65 54 2f 59 34 6d 39 4f 61 75 6f 65 4d 67 64 55 51 41 6e 70 4b 67 79 52 6c 63 5a  .........K.$.WUj1xfL1HBuOe2OiarEaNNO+CbHfeT/Y4m9OauoeMgdUQAnpKgyRlcZ
00000110: 15 14 13 12 04 00 00 00 01 ba b8 47 00 39 6a 79 59 76 5a 77 64 77 42 34 43 46 73 46 41 35 76 48 33 31 43 79 65 65 51 6b 47 45 52 49 4c 35 73 79 50 6b 64 5a 30 4a 5a 56 7a 6a 50 6c 33 45 63 79 6c 55 63 61  ...........G.9jyYvZwdwB4CFsFA5vH31CyeeQkGERIL5syPkdZ0JZVzjPl3EcylUca
00000154: 15 14 13 12 05 00 00 00 73 e4 a8 0c 00 32 6c 76 30 2f 2f 32 37 64 39 77 55 6b 70 5a 76 76 79 44 39 39 47 4f 78 53 52 6a 6c 37 62 34 4b 71 51 43 59 45 5a 46 70 4e 49 71 65 4a 36 51 59 34 51 31 7a 66 4f 64  ........s....2lv0//27d9wUkpZvvyD99GOxSRjl7b4KqQCYEZFpNIqeJ6QY4Q1zfOd
00000198: 15 14 13 12 06 00 00 00 aa d1 18 45 00 36 33 7a 6c 76 64 6a 47 59 72 6d 4b 47 57 71 70 42 43 63 30 49 71 51 50 35 36 37 54 72 75 2b 2f 33 63 34 51 68 72 41 36 38 65 57 54 2f 2b 69 55 36 37 31 55 68 6c 61  ...........E.63zlvdjGYrmKGWqpBCc0IqQP567Tru+/3c4QhrA68eWT/+iU671Uhla
000001dc: 15 14 13 12 07 00 00 00 01 80 af 48 00 61 32 45 61 36 47 67 38 4d 6c 4d 52 73 47 37 30 59 72 51 37 5a 47 4a 38 30 53 50 57 6a 49 67 65 77 71 72 35 38 67 38 41 34 6d 59 35 2f 50 4d 32 4c 70 67 61 44 30 4b  ...........H.a2Ea6Gg8MlMRsG70YrQ7ZGJ80SPWjIgewqr58g8A4mY5/PM2LpgaD0K
00000220: 15 14 13 12 08 00 00 00 95 01 48 59 00 74 4b 75 71 64 6c 62 79 4e 2f 46 34 56 42 6f 66 50 41 30 72 75 70 71 5a 49 79 36 54 79 31 58 7a 39 30 68 49 43 43 79 45 43 61 44 50 4b 75 51 45 73 70 64 79 55 46 58  ..........HY.tKuqdlbyN/F4VBofPA0rupqZIy6Ty1Xz90hICCyECaDPKuQEspdyUFX
00000264: 15 14 13 12 09 00 00 00 33 1c e8 3f 00 68 67 79 73 64 58 51 46 74 33 6f 69 45 4d 34 46 4c 4b 33 72 32 72 74 4e 67 6f 6d 31 54 43 49 4b 79 75 78 4c 75 6f 55 46 61 66 34 54 7a 43 47 58 43 6b 43 6e 75 72 48  ........3..?.hgysdXQFt3oiEM4FLK3r2rtNgom1TCIKyuxLuoUFaf4TzCGXCkCnurH
000002a8: 15 14 13 12 0a 00 00 00 e3 a7 1f 09 00 39 6c 50 49 58 4d 59 36 79
```

**Expected:** root@kali:/media/sf_CTFs/matrix/Fly_Me_To_The_Moon# file message.gz
message.gz: data

### exploitation: Solution (command 3)

Let's check the file that was attached: It has a .gz extension, but isn't a GZip file. It looks like part binary, part base64. However the base64 doesn't mean anything. We can see sort of a pattern, let's try to align the hex dump to make it clearer: What this looks like is: If we take a look at the bool_val field, we see that there's only one entry which has this set to 1: Let's run the string through base 64:

```c
typedef struct
{
   uint32_t magic;    // Equal to 0x12131415
   uint32_t id;       // Running index
   uint32_t checksum; // Maybe a checksum of an unknown format
   uint8_t  bool_val; // Unknown
   uint8_t  msg[37];  // Message
}
```

**Expected:** root@kali:/media/sf_CTFs/matrix/Fly_Me_To_The_Moon# file message.gz
message.gz: data

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Matrix/Fly_Me_To_The_Moon.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Matrix/Fly_Me_To_The_Moon.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
