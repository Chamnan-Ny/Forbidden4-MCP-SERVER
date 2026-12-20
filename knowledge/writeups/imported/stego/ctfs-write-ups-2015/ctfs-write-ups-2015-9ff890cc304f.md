# VolgaCTF Quals CTF 2015: captcha

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A9E9A8DD5B749B8B`
> Repository: ctfs/write-ups-2015
> Original path: volgactf-quals-2015/stego/captcha/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/volgactf-quals-2015/stego/captcha/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `image_steganography`
**Platform:** Volgactf Quals 2015
**Difficulty:** 

## Description

by polym We are given a big PNG file and apply pngcheck on it to find that it produces an error: We can either use a hex editor of our choice or binwalk to find that this PNG contains several other PNGs that we then can extract using foremost. All in all, we get around 1900 PNGs, each containing a single character like this one: Looking at the last PNG, which is a =, we are sure that this is a base64 encoded string - the flag. Before we can apply OCR to get the characters inside each PNG, we might consider hashing all files to reduce the number of possible mistakes by OCR tools: Looks like we just need to get characters of 65 unique files :). Using this python script, we first a sample PNG f

## Concept

by polym We are given a big PNG file and apply pngcheck on it to find that it produces an error: We can either use a hex editor of our choice or binwalk to find that this PNG contains several other PNGs that we then can extract using foremost. All in all, we get around 1900 PNGs, each containing a single character like this one: Looking at the last PNG, which is a =, we are sure that this is a base64 encoded string - the flag. Before we can apply OCR to get the characters inside each PNG, we might consider hashing all files to reduce the number of possible mistakes by OCR tools: Looks like we just need to get characters of 65 unique files :). Using this python script, we first a sample PNG f

## Objective

Reproduce the documented solution for VolgaCTF Quals CTF 2015: captcha and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file, binwalk, foremost, pngcheck

## Phases

### analysis: Write-up

by polym We are given a big PNG file and apply pngcheck on it to find that it produces an error: We can either use a hex editor of our choice or binwalk to find that this PNG contains several other PNGs that we then can extract using foremost. All in all, we get around 1900 PNGs, each containing a single character like this one: Looking at the last PNG, which is a =, we are sure that this is a base64 encoded string - the flag. Before we can apply OCR to get the characters inside each PNG, we mig

```bash
+bash-4.3$ pngcheck capthca.png
capthca.png  additional data after IEND chunk
ERROR: capthca.png
```

**Expected:** output to ocr.

### analysis: Write-up (command 2)

by polym We are given a big PNG file and apply pngcheck on it to find that it produces an error: We can either use a hex editor of our choice or binwalk to find that this PNG contains several other PNGs that we then can extract using foremost. All in all, we get around 1900 PNGs, each containing a single character like this one: Looking at the last PNG, which is a =, we are sure that this is a base64 encoded string - the flag. Before we can apply OCR to get the characters inside each PNG, we mig

```bash
+bash-4.3$ md5 -r * | awk '{print $1}' | sort | uniq -c | sort -n
   1 bdbd14948b0daa296ee4cf65e31ade15
   6 66e198735f47802c681c2151ee1090a4
  10 364c1666e2a89a5a64abe2d8e4b69580
  11 e2a7e99259104faabdfa2d26fef87586
  12 633200dd07b7e6197fc256a5fe571fc3
  12 69dc95333d32482337e7ef3c5097f4a3
  12 740d93829104827612a6a65eadb51f8e
  13 c107ea1ce43ef945145fb3f3790efeba
  14 a30d78a371704616a79c59ce20254cb6
  14 ec9e74a5f18847ddf04afe3d4064d22f
  15 20a02330b64a6ac42d84409e7867ff7c
  15 a8d6a8ac9e446affeb4261989a0baf50
  16 75471ca31da82c6f29fc5ec52dcf933f
  17 59a2345aae9ca2dd964ed1b61b0d460f
  18 609f644c2a044c364d5b9d743771de5e
  18 788e99506baca3d86eaad8c70cb84b36
  18 83cd79335ab3a759c99c84951b438838
  18 8d04f1fab0dddf0078a6d484d07f02a0
  18 d2013375b9f3ce21eb7a976e318167fb
  19 471e55d2cc16b3fe059e5ac9db0b31a1
  19 4d54b9e8c5618e1a0a027a35e7e0da3a
  20 18dc10da8f69c7f820964ca96c0831e1
  20 3faed2c01fad265ff59ab4791191b71a
  20 e9036e10c51334f8029929346dad5247
  21 49628fa64b0def5091e08cdd3bf92466
  21 c3214d0a5ab8ebc9f8f5f0416aea3b0d
  21 eb895ce9ad684a436665455f2db6e75d
  21 fde17b9751ca0fd02d103665ee806f24
  22 0757d43ab407cf09795ec741c4baca9c
  22 462b1bf11e61e1b1332e2f8e1c865489
  22 4a0648e7fc1c581fe19b90be6980110e
  22 4c518e3aa75477e98233e6b53e22a6ea
  22 54476bec9c688b7ddd1adc4dd177a30b
  23 0a8d1c7c7a1a3c2fa6570466305f0fd5
  23 2e691ba6943d759011a26c1de27fe70a
  23 644abdaaf808e4a2c75e2f2bcc347d3b
  24 28116c5219fdfe8233c26b5d9a6ba365
  24 7f7dd718aeceb6611edd34be8ee7a764
  24 b9d3f5b5889d10dae01c6f0ba8b5bb81
  25 1d06709d39b274054c8d7c778efaf9d7
  25 553cda794ad7557f8df76e1267c2bf4e
  25 75c2eb65189cbb54e437e139babf9788
  25 861dafbdd50792dc0648224639ce3963
  27 0872c31957efbd5587cdd8f0f3604b06
  28 ab8eec8c6d11e0ae0ae4848977d33c00
  28 df752942d48f765581979acae753ecf7
  29 90852d860e5058ed680ecf4fe3169c30
  29 a9684435587bc1ed84f8de134699b839
  30 0a6a19465a6a764cbea3b3276479db63
  30 8b7ce96904721935d677bc49a698d02e
  30 b33a799e16ead448c784b3fd4b6714b1
  31 52e387013dc79eb6a4f2557a099cd8a0
  32 34446e948f180db5bf8986c5f29a8599
  33 fb98f9311224624c8c36fc7ccfd558c7
  34 83175ff226605efce6dbc3878cee6418
  34 886a6a17d8c57bbc1ed119ea142600f8
  35 4ab6fe2ac42ca0f36a6bf00b291c331c
  37 86817e1c3e6b700f10495c58fcc90f0f
  37 b8c6e1ca952a11cd10096eff68dfdd22
  57 de3b40428ae92e6e76f0e4eb55bb90c4
  59 77c1999c75eacb9fee0b1e9b38a6d2b2
  89 fcb15452ffc5301b316b2ca78b9c3e72
  92 191a934656f747af98996dc86ff7c18f
 116 ca9f9515e27151a05ff3c0ca5c20a1a1
 184 5270cbd314b24e11cec0f03a86d1bf41
+bash-4.3$ md5 -r * | awk '{print $1}' | sort | uniq -c | sort -n | wc
      65     130    2470
```

**Expected:** output to ocr.

### analysis: Write-up (command 3)

by polym We are given a big PNG file and apply pngcheck on it to find that it produces an error: We can either use a hex editor of our choice or binwalk to find that this PNG contains several other PNGs that we then can extract using foremost. All in all, we get around 1900 PNGs, each containing a single character like this one: Looking at the last PNG, which is a =, we are sure that this is a base64 encoded string - the flag. Before we can apply OCR to get the characters inside each PNG, we mig

```bash
+bash-4.3$ python2.7 uniques.py output/png/ > uniques.txt
```

**Expected:** output to ocr.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `volgactf-quals-2015/stego/captcha/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/volgactf-quals-2015/stego/captcha/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
