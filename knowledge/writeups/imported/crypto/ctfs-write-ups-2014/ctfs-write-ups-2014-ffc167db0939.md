# ASIS Cyber Security Contest Quals 2014: Censored array

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F74CF9B6F05A73F7`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-quals-2014/strange/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/strange/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Asis CTF Quals 2014
**Difficulty:** 

## Description

Note the header/file signature for a 7z compressed file: 377A BCAF 271C. Let's extract it. Another compression algorithmn, LZO. Let's extract it again. This CTF realy likes to compress, encode and archive. This time, it's UUEncoding. Let's decode it. Looks like a hexdump. Let's convert this hexdump to binary. We can't find any header/file signature that matches these first bytes of strange.bin. Let's encode it, maybe we get lucky. We had luck. As the original writeup states, the last character of the flag ASIS\_4b84151f170d07224957ea8eaea4af0 is missing and had to be reconstructed. Read more here.

## Concept

Note the header/file signature for a 7z compressed file: 377A BCAF 271C. Let's extract it. Another compression algorithmn, LZO. Let's extract it again. This CTF realy likes to compress, encode and archive. This time, it's UUEncoding. Let's decode it. Looks like a hexdump. Let's convert this hexdump to binary. We can't find any header/file signature that matches these first bytes of strange.bin. Let's encode it, maybe we get lucky. We had luck. As the original writeup states, the last character of the flag ASIS\_4b84151f170d07224957ea8eaea4af0 is missing and had to be reconstructed. Read more here.

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Quals 2014: Censored array and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, python, file

## Phases

### analysis: Write-up

Note the header/file signature for a 7z compressed file: 377A BCAF 271C. Let's extract it. Another compression algorithmn, LZO. Let's extract it again. This CTF realy likes to compress, encode and archive. This time, it's UUEncoding. Let's decode it. Looks like a hexdump. Let's convert this hexdump to binary. We can't find any header/file signature that matches these first bytes of strange.bin. Let's encode it, maybe we get lucky. We had luck. As the original writeup states, the last character o

```bash
file crypto_100_0846ec09aab1276d3f58132e9e0d9040
crypto_100_0846ec09aab1276d3f58132e9e0d9040: xz compressed data
tar xJvf crypto_100_0846ec09aab1276d3f58132e9e0d9040
x 1c2a7ff1d5cdf3d36544551ae18e30c8
file 1c2a7ff1d5cdf3d36544551ae18e30c8
1c2a7ff1d5cdf3d36544551ae18e30c8: ASCII text, with very long lines
cat 1c2a7ff1d5cdf3d36544551ae18e30c8
193783664954325860839119335839123899215102615420822972351760578005089136540425309354036361893838393003588891746622376179640815659427394332341396349623915618698881917748452642227703372088122750038977875271898725946720852004880885256474153240496403679762658175476439747881512983568010339887513815290532457778339653199840844995620334862083972129131373571189257219076954184188287439143813927696901842427070726653570329826784994939781399262722041373098152896420678252225833798975089624831218241591628711120707329895543671411906901315360684109949162093034473760905475852393975531277897806950327343042645059549958465853312789713887760614613019996408541328573908373854848160937603498857471516627134163969286531049737140365371424114198553258003189099111625628658195048410056477354418943486633764457994737288416245326617781808808365823018019007303548026276450867096742624996960312090440565297914562234479315177247633875823205403409920418528411649247750473506398553163169161650499998659753179520467576895466482641387252430718673195843748651606278144
```

### analysis: Write-up (command 2)

Note the header/file signature for a 7z compressed file: 377A BCAF 271C. Let's extract it. Another compression algorithmn, LZO. Let's extract it again. This CTF realy likes to compress, encode and archive. This time, it's UUEncoding. Let's decode it. Looks like a hexdump. Let's convert this hexdump to binary. We can't find any header/file signature that matches these first bytes of strange.bin. Let's encode it, maybe we get lucky. We had luck. As the original writeup states, the last character o

```bash
python bignum2hex.py ./1c2a7ff1d5cdf3d36544551ae18e30c8
file out.hex
out.hex: 7-zip archive data, version 0.3
xxd -l16 out.hex
0000000: 377a bcaf 271c 0003 b73b 9b2c 3f01 0000  7z..'....;.,?...
```

### analysis: Write-up (command 3)

Note the header/file signature for a 7z compressed file: 377A BCAF 271C. Let's extract it. Another compression algorithmn, LZO. Let's extract it again. This CTF realy likes to compress, encode and archive. This time, it's UUEncoding. Let's decode it. Looks like a hexdump. Let's convert this hexdump to binary. We can't find any header/file signature that matches these first bytes of strange.bin. Let's encode it, maybe we get lucky. We had luck. As the original writeup states, the last character o

```bash
7z e out.hex
7-Zip [64] 9.20  Copyright (c) 1999-2010 Igor Pavlov  2010-11-18
p7zip Version 9.20 (locale=utf8,Utf16=on,HugeFiles=on,8 CPUs)

Processing archive: out.hex

Extracting  strange

Everything is Ok

Size:       354
Compressed: 431
file strange
strange: lzop compressed data - version 1.030, LZO1X-999, os: Unix
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-quals-2014/strange/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/strange/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
