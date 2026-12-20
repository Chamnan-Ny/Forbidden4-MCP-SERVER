# Surveillance of Sus

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FBE04F143107E9DC`
> Repository: kossiitkgp/ctf-writeups
> Original path: WaniCTF_2024/forensics/Surveilance_of_sus/README.md
> Source: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/WaniCTF_2024/forensics/Surveilance_of_sus/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** WaniCTF 2024
**Difficulty:** 

## Description

In this challenge we were given the Cache_chal.bin file. For a very long time I thought this challenge was about memory dumps, so I went ahead with struggling to setup volatility3. However when that didn't work I finally turned to other approaches. I finally searched up what a .bin file even is and it was simply a file of binary data. I remembered that files often have a header for their data type, so I ran this gave me We can immediately notice the RDP8bmp at the top. I ddged this. That told me that I can install a tool called bmc-tools to extract the information. I did this and got the flag. However before I share the flag I would like to share a bit more about RDP and bitmaps and caches s

## Concept

In this challenge we were given the Cache_chal.bin file. For a very long time I thought this challenge was about memory dumps, so I went ahead with struggling to setup volatility3. However when that didn't work I finally turned to other approaches. I finally searched up what a .bin file even is and it was simply a file of binary data. I remembered that files often have a header for their data type, so I ran this gave me We can immediately notice the RDP8bmp at the top. I ddged this. That told me that I can install a tool called bmc-tools to extract the information. I did this and got the flag. However before I share the flag I would like to share a bit more about RDP and bitmaps and caches s

## Objective

Reproduce the documented solution for Surveillance of Sus and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach
- Approach (command 2)
- Approach (command 3)

## Tools

python, strings, file, volatility, git

## Phases

### analysis: Approach

In this challenge we were given the Cache_chal.bin file. For a very long time I thought this challenge was about memory dumps, so I went ahead with struggling to setup volatility3. However when that didn't work I finally turned to other approaches. I finally searched up what a .bin file even is and it was simply a file of binary data. I remembered that files often have a header for their data type, so I ran this gave me We can immediately notice the RDP8bmp at the top. I ddged this. That told me

```bash
strings Cache_chal.bin
```

**Expected:** [subzcuber@hpelitebook] :) {1012}$ strings Cache_chal.bin
RDP8bmp
i2\@
kaSDr@
:kQ@
{b`R
.Nw@
*kj: # and more ...

### analysis: Approach (command 2)

In this challenge we were given the Cache_chal.bin file. For a very long time I thought this challenge was about memory dumps, so I went ahead with struggling to setup volatility3. However when that didn't work I finally turned to other approaches. I finally searched up what a .bin file even is and it was simply a file of binary data. I remembered that files often have a header for their data type, so I ran this gave me We can immediately notice the RDP8bmp at the top. I ddged this. That told me

```bash
git clone https://github.com/ANSSI-FR/bmc-tools.git
```

**Expected:** [subzcuber@hpelitebook] :) {1012}$ strings Cache_chal.bin
RDP8bmp
i2\@
kaSDr@
:kQ@
{b`R
.Nw@
*kj: # and more ...

### analysis: Approach (command 3)

In this challenge we were given the Cache_chal.bin file. For a very long time I thought this challenge was about memory dumps, so I went ahead with struggling to setup volatility3. However when that didn't work I finally turned to other approaches. I finally searched up what a .bin file even is and it was simply a file of binary data. I remembered that files often have a header for their data type, so I ran this gave me We can immediately notice the RDP8bmp at the top. I ddged this. That told me

```bash
python ./bmc-tools/bmc-tools.py -s Cache_chal.bin -d . -b
```

**Expected:** [subzcuber@hpelitebook] :) {1012}$ strings Cache_chal.bin
RDP8bmp
i2\@
kaSDr@
:kQ@
{b`R
.Nw@
*kj: # and more ...

## Source

- Repository: `kossiitkgp/ctf-writeups`
- Path: `WaniCTF_2024/forensics/Surveilance_of_sus/README.md`
- Commit: `6bf2baabd59a04a140692ba724ae05ba08198d00`
- URL: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/WaniCTF_2024/forensics/Surveilance_of_sus/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
