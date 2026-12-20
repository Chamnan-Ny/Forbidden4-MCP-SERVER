# for1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DD4D4C215CD4B6FB`
> Repository: jesusgavancho/writeups
> Original path: cct2019/for1/README.md
> Source: https://github.com/jesusgavancho/writeups/blob/fe9a270b46baf7ba2b5065c8942a5ab1c2997a7c/cct2019/for1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Cct 2019
**Difficulty:** 

## Description

Right off the start we can see we got an image with a long name so lets rename that, I changed it to for1.png. When doing steg challenges, my favourite way to start is exiftool -> stegoveritas -> manual. This is what we get when running stegoveritas on the image (cut some out for space), we can see there a zip and a JPEG image embedded which I renamed to for1.jpg, even more interesting are the colour tweaks, that reveal a string. Let's look at all we have so far! so far we have XXX0n_XX_XXfu5cXXi0n and JUSTAWARMUPRIGHT?. Now let's focus on the zip, we have 2 possible passwords (don't forget hint 1), let's just try them! Boom! New file revealed! Let's see what it says: We get another password

## Concept

Right off the start we can see we got an image with a long name so lets rename that, I changed it to for1.png. When doing steg challenges, my favourite way to start is exiftool -> stegoveritas -> manual. This is what we get when running stegoveritas on the image (cut some out for space), we can see there a zip and a JPEG image embedded which I renamed to for1.jpg, even more interesting are the colour tweaks, that reveal a string. Let's look at all we have so far! so far we have XXX0n_XX_XXfu5cXXi0n and JUSTAWARMUPRIGHT?. Now let's focus on the zip, we have 2 possible passwords (don't forget hint 1), let's just try them! Boom! New file revealed! Let's see what it says: We get another password

## Objective

Reproduce the documented solution for for1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file, exiftool, steghide

## Phases

### exploitation: Solution

Right off the start we can see we got an image with a long name so lets rename that, I changed it to for1.png. When doing steg challenges, my favourite way to start is exiftool -> stegoveritas -> manual. This is what we get when running stegoveritas on the image (cut some out for space), we can see there a zip and a JPEG image embedded which I renamed to for1.jpg, even more interesting are the colour tweaks, that reveal a string. Let's look at all we have so far! so far we have XXX0n_XX_XXfu5cXX

Documented artifact:
UPDATE: There was a bug found in cryptii that has now been fixed, but will cause issues on the final step of the challenge. For now, when you find the the cipher text FSXL PXTH EKYT DJXS PYMO JLAY VPRP VO, replace it with this cipher text instead: JHSL PGLW YSQO DQVL PFAO TPCY KPUD TF. Everything else at that step, e.g., the configuration file can remain as-is. I intend to update the challenge file to correct this issue, but this will serve as a temporary fix until that time.

HINT1: if you're not sure if a password is upper- or lower-case, try all lower-case.

HINT2: There are many steps that can be done concurrently in this challenge. If you find you need something, you may have not found the key to unlock it yet. If you have something useful and you're not sure where to use it, it's possible the file you need is still hidden somewhere.

HINT3: https://cryptii.com/ - Cool website, bro

HINT4: the flag will follow the format CCT{.*}

**Expected:** ~~> unzip 7212.zip                                        
Archive:  7212.zip
[7212.zip] fakeflag.txt password: <REDACTED_SECRET>
   skipping: fakeflag.txt            incorrect password

~~> unzip 7212.zip 
Archive:  7212.zip
[7212.zip] fakeflag.txt password: <REDACTED_SECRET>
  inflating: fakeflag.txt
...
~~> unzip archive.zip 
Archive:  archive.zip
[archive.zip] cipher.txt password: <REDACTED_SECRET>
 extracting: cipher.txt              
  inflating: config.txt              
 extracting: flag.zip
...
JHSL PGLW YSQO DQVL PFAO TPCY KPUD TF
...
C G. VI. VII. VIII. XXXX XXXX XX BY XX DR XX FX XX IV XX KU XX QT XX

### exploitation: Solution (command 2)

Right off the start we can see we got an image with a long name so lets rename that, I changed it to for1.png. When doing steg challenges, my favourite way to start is exiftool -> stegoveritas -> manual. This is what we get when running stegoveritas on the image (cut some out for space), we can see there a zip and a JPEG image embedded which I renamed to for1.jpg, even more interesting are the colour tweaks, that reveal a string. Let's look at all we have so far! so far we have XXX0n_XX_XXfu5cXX

```bash
ExifTool Version Number         : 12.42
File Name                       : for1.png
Directory                       : .
File Size                       : 30 kB
File Modification Date/Time     : 2022:07:11 06:44:37-04:00
File Access Date/Time           : 2022:07:11 06:46:56-04:00
File Inode Change Date/Time     : 2022:07:11 06:46:55-04:00
File Permissions                : -rw-r--r--
File Type                       : JPEG
File Type Extension             : jpg
MIME Type                       : image/jpeg
JFIF Version                    : 1.01
Exif Byte Order                 : Big-endian (Motorola, MM)
X Resolution                    : 96
Y Resolution                    : 96
Resolution Unit                 : inches
Artist                          : Ed
Y Cb Cr Positioning             : Centered
Copyright                       : CCT 2019
XMP Toolkit                     : Image::ExifTool 11.16
Description                     : .--- ..- ... - .- .-- .- .-. -- ..- .--. .-. .. --. .... - ..--..
Author                          : Ed
Image Width                     : 514
Image Height                    : 480
Encoding Process                : Baseline DCT, Huffman coding
Bits Per Sample                 : 8
Color Components                : 3
Y Cb Cr Sub Sampling            : YCbCr4:2:0 (2 2)
Image Size                      : 514x480
Megapixels                      : 0.247
```

**Expected:** ~~> unzip 7212.zip                                        
Archive:  7212.zip
[7212.zip] fakeflag.txt password: <REDACTED_SECRET>
   skipping: fakeflag.txt            incorrect password

~~> unzip 7212.zip 
Archive:  7212.zip
[7212.zip] fakeflag.txt password: <REDACTED_SECRET>
  inflating: fakeflag.txt
...
~~> unzip archive.zip 
Archive:  archive.zip
[archive.zip] cipher.txt password: <REDACTED_SECRET>
 extracting: cipher.txt              
  inflating: config.txt              
 extracting: flag.zip
...
JHSL PGLW YSQO DQVL PFAO TPCY KPUD TF
...
C G. VI. VII. VIII. XXXX XXXX XX BY XX DR XX FX XX IV XX KU XX QT XX

### exploitation: Solution (command 3)

Right off the start we can see we got an image with a long name so lets rename that, I changed it to for1.png. When doing steg challenges, my favourite way to start is exiftool -> stegoveritas -> manual. This is what we get when running stegoveritas on the image (cut some out for space), we can see there a zip and a JPEG image embedded which I renamed to for1.jpg, even more interesting are the colour tweaks, that reveal a string. Let's look at all we have so far! so far we have XXX0n_XX_XXfu5cXX

Documented artifact:
Trailing Data Discovered... Saving
b'PK\x03\x04\x14\x00\t\x00\x08\x00\x91e\xe6N\x0c8H]\x9f\x00\x00\x00\xbd\x00\x00\x00\x0c\x00\x1c\x00fakeflag.txtUT\t\x00\x03\xf2\xcf ]\x16\xd0 ]ux\x0b\x00\x01\x04\x00\x00\x00\x00\x04\x00\x00\x00\x00B\xd1b=s\xdb\xff\xf6&\xe6 A\x83\x10\xc3\xf1\xa4\xb9\x0c,\xdacb\xd3G\xe99\xcd\xc5\xee\xbd\xd7\xf7\xe7D*\xc3\x8eG\xf2"\x1b)\r\xc5\xd8\xf7)\xff\xabJn\x1d\xdd\xd4QR\x11A\xf2Ne\x87{pyu\x91\x18H\xd3m=\x96h[l\x85WW6d\x84\xcd\xd7ox\xcf`\xeb\x05\xe7\xd2\x06K\xc8\xf1JX\x96;\xbf$u\x1a@&\x84\r\xed\xd0{\xd7q\xda\x1c\xf59&\x1e \xdf\x0b"\rqV\x1d\xea\xa1?\x86\x8e\x08G\x9a\xd0\xb1i\x85\x85?[\x1d\xa7\xd7\xe2.\xa1w\x84\x07\n3\x84\xc1\xbfgkPK\x07\x08\x0c8H]\x9f\x00\x00\x00\xbd\x00\x00\x00PK\x01\x02\x1e\x03\x14\x00\t\x00\x08\x00\x91e\xe6N\x0c8H]\x9f\x00\x00\x00\xbd\x00\x00\x00\x0c\x00\x18\x00\x00\x00\x00\x00\x01\x00\x00\x00\xa4\x81\x00\x00\x00\x00fakeflag.txtUT\x05\x00\x03\xf2\xcf ]ux\x0b\x00\x01\x04\x00\x00\x00\x00\x04\x00\x00\x00\x00PK\x05\x06\x00\x00\x0

**Expected:** ~~> unzip 7212.zip                                        
Archive:  7212.zip
[7212.zip] fakeflag.txt password: <REDACTED_SECRET>
   skipping: fakeflag.txt            incorrect password

~~> unzip 7212.zip 
Archive:  7212.zip
[7212.zip] fakeflag.txt password: <REDACTED_SECRET>
  inflating: fakeflag.txt
...
~~> unzip archive.zip 
Archive:  archive.zip
[archive.zip] cipher.txt password: <REDACTED_SECRET>
 extracting: cipher.txt              
  inflating: config.txt              
 extracting: flag.zip
...
JHSL PGLW YSQO DQVL PFAO TPCY KPUD TF
...
C G. VI. VII. VIII. XXXX XXXX XX BY XX DR XX FX XX IV XX KU XX QT XX

## Source

- Repository: `jesusgavancho/writeups`
- Path: `cct2019/for1/README.md`
- Commit: `fe9a270b46baf7ba2b5065c8942a5ab1c2997a7c`
- URL: https://github.com/jesusgavancho/writeups/blob/fe9a270b46baf7ba2b5065c8942a5ab1c2997a7c/cct2019/for1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
