# Cyber Security Challenge 2016: Bxlb0yz

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A18D0D8A7A9C0DD1`
> Repository: ctfs/write-ups-2016
> Original path: cyber-security-challenge-belgium-2016-qualifiers/OSINT/bxlb0yz/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/OSINT/bxlb0yz/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `domain_investigation`
**Platform:** Cyber Security Challenge Belgium 2016 Qualifiers
**Difficulty:** 

## Description

Category: OSINT Points: 100 Challenge designer: Adriaan Dens Description: There seems to be a new gang of youngsters in BXL city, selling pharmaceuticals and designer drugs. Being a young hipster gang, not a moment goes by without them checking their smartphone and updating their online profiles. Sadly, as an old police officer, I cannot follow their every move on all these social things online. So I need you to go online and crack the case for me. There are donuts at the end! Hint: 32-bit Write-up Note: The tweets you see in this writeup will probably be different as the feed remains active until just before the challenge. We also tried to keep a low profile in the months before the competition, such that the Twitter account would not be found. As such, the number of likes, followers etc. will be higher when you solved it as to when this write-up was written.

## Concept

Category: OSINT Points: 100 Challenge designer: Adriaan Dens Description: There seems to be a new gang of youngsters in BXL city, selling pharmaceuticals and designer drugs. Being a young hipster gang, not a moment goes by without them checking their smartphone and updating their online profiles. Sadly, as an old police officer, I cannot follow their every move on all these social things online. So I need you to go online and crack the case for me. There are donuts at the end! Hint: 32-bit Write-up Note: The tweets you see in this writeup will probably be different as the feed remains active until just before the challenge. We also tried to keep a low profile in the months before the competition, such that the Twitter account would not be found. As such, the number of likes, followers etc. will be higher when you solved it as to when this write-up was written.

## Objective

Reproduce the documented solution for Cyber Security Challenge 2016: Bxlb0yz and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writing an implementation of the DGA
- Writing an implementation of the DGA (command 2)
- Getting the file from the bot
- Getting the file from the bot (command 2)

## Tools

python, file

## Phases

### analysis: Writing an implementation of the DGA

Using the link provided (http://blog.fortinet.com/post/a-closer-look-at-cryptolocker-s-dga), we implement the DGA: Note that we do not have to implement the iteration of a thousand domains, since the bxlb0yz use the first one. And we get:

```c
#include
#include
#include

uint32_t generate_key(uint32_t);
char* generate_hashtag(uint32_t, uint32_t, uint32_t, uint32_t);

int main() {
	uint32_t initial_seed = 0;
	uint32_t key = generate_key(initial_seed);
	uint32_t year = 2016;
    for(uint32_t month = 1; month > 6) * 0xFFFFFC18) + key;

    /* Current day */
    uint32_t day_key = (day > 6)) >> 8)) >> 5)) >> 6) & 3) + 0xC;

    /* Generating the name */
    uint32_t index = 0;
    char* servername = calloc(string_length+1, sizeof(char));
    servername[string_length] = '\x00';
    do {
        day_key = (day_key >> 0x13) ^ ((day_key >> 6) ^ (day_key > 0x19) ^ 0x10 * (month_key & 0xFFFFFFF8);
        year_key = ((year_key ^ 8 * year_key) >> 0xB) ^((year_key & 0xFFFFFFF0) > 0x1E) ^ previous_seed) * 0x6c078965) + i;
        seed_array[i] = current_seed;
    }
    
    /* Stage 3: Processing the array of seeds */
    int i = 0;
    while(i > 1) ^ consta[0+(temp_a & 1)]) ^ seed_array[0x18C+i];

        seed_array[i - 1] = temp_a;
    }

    /* Stage 4: Computing the DWORD value */
    uint32_t temp_b = seed_array[1];
    temp_b = ((((temp_b >> 0xB) ^ temp_b) & 0xFF3A58AD) > 0xB) ^ temp_b;
    uint32_t temp_c = ((temp_b & 0xFFFFDF8C) > 0x12);

    return key;
}
```

### analysis: Writing an implementation of the DGA (command 2)

Using the link provided (http://blog.fortinet.com/post/a-closer-look-at-cryptolocker-s-dga), we implement the DGA: Note that we do not have to implement the iteration of a thousand domains, since the bxlb0yz use the first one. And we get:

```bash
gcc -std=c99 -o bxlb0yz_DGA bxlb0yz_DGA.c
./bxlb0yz_DGA
1/1/2016: #htigwhmqwphp
2/1/2016: #ugmjynldrgbh
3/1/2016: #anaihgipbdbu
4/1/2016: #grkqejcphtvc
5/1/2016: #lyxpmcyupmyv
6/1/2016: #ylcsoixsotql
7/1/2016: #esprwbufayuj
8/1/2016: #xxnbadraiyysp
9/1/2016: #dgwajeiuavyro
10/1/2016: #qrcpmyohkauoq
11/1/2016: #valovafuyktjp
12/1/2016: #cddkpxebmlifh
13/1/2016: #hlmjyyuvgqmov
14/1/2016: #uwryctbtulgji
15/1/2016: #afbxlurhlejow
16/1/2016: #paqtlblmhphgqo
17/1/2016: #uhesttirnagpnd
18/1/2016: #ivqvxqlqftcpwq
19/1/2016: #ndeugjidoqcdtw
20/1/2016: #tfaefpakmcsdxp
21/1/2016: #ymndniwpuuvwkt
22/1/2016: #mbagrfadehleef
23/1/2016: #rinfaxwppmpcqb
24/1/2016: #lljnwpnbyhpofcp
25/1/2016: #qtsmgqevqepneup
26/1/2016: #ehgclcouxlnsdbi
27/1/2016: #jppbudfimvmnccp
28/1/2016: #pqsxqecvrrwcmei
29/1/2016: #uycwafsqlwblbsv
30/1/2016: #impmfqdekwsxkqd
31/1/2016: #nuylortrbpvdynx
1/2/2016: #ikvbakhjcjcf
2/2/2016: #vienjusowhys
3/2/2016: #bprmsnpkgavg
4/2/2016: #hpeesewudpmt
5/2/2016: #mwrdcwtjldsn
6/2/2016: #auaplhfakthy
7/2/2016: #fcnouacvvuow
8/2/2016: #yobhdwnsuiwlc
9/2/2016: #ewkglxeembtky
10/2/2016: #rttfxwxcwmsdn
11/2/2016: #wcdegxoglroxk
12/2/2016: #dbwjfjappvyat
13/2/2016: #ijginkqbjwgjg
14/2/2016: #vgphajkkxbwaf
15/2/2016: #boygikbooodfr
16/2/2016: #qqelpljxbnjslf
17/2/2016: #vxrkyegmhsfcks
18/2/2016: #jxiwgfvayvexha
19/2/2016: #ofvvpxsvioblgf
20/2/2016: #udtovrxrwyvrsh
21/2/2016: #akhnfkugfmclhk
22/2/2016: #nkxamlkiogooop
23/2/2016: #srlyveheahvmdk
24/2/2016: #mcwqcqmvaprxnkv
25/2/2016: #rkgpkrdhriowkej
26/2/2016: #fjxouhbnyypxeqw
27/2/2016: #krhndirrnelsbsr
28/2/2016: #qomtiwbmjdanunb
29/2/2016: #vwvsqxrxdehwhdb
30/2/2016: #jvnrbnpsclvflhn
31/2/2016: #oewqjogwsyckxfu
1/3/2016: #jbrlpurtrosu
2/3/2016: #wyvotbdamvmi
3/3/2016: #cgjnctauvgmv
4/3/2016: #iyaojohkcehh
5/3/2016: #ngnnrhexkjkb
6/3/2016: #berqvnppjhcm
7/3/2016: #glfpegmkuagk
8/3/2016: #afwgsqjdkvkxk
9/3/2016: #fngfcrapcgkwj
```

### analysis: Getting the file from the bot

If you know XDCC bots on IRC then you are essentially done at this point. If not, you might had to troubleshoot a bit by talking to the bot or research available bot software. Open file: Start downloading the files... Looking at the files, we find a particulary interesting one...

```bash
/msg bxlbot xdcc send -1
```

### analysis: Getting the file from the bot (command 2)

If you know XDCC bots on IRC then you are essentially done at this point. If not, you might had to troubleshoot a bit by talking to the bot or research available bot software. Open file: Start downloading the files... Looking at the files, we find a particulary interesting one...

```bash
/msg bxlbot xdcc send 1
/msg bxlbot xdcc send 2
/msg bxlbot xdcc send 3
...
/msg bxlbot xdcc send 18
```

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `cyber-security-challenge-belgium-2016-qualifiers/OSINT/bxlb0yz/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/OSINT/bxlb0yz/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
