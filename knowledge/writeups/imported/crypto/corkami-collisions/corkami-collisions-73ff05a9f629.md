# Hash collisions and exploitations

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-263D5E689A030A1B`
> Repository: corkami/collisions
> Original path: README.html
> Source: https://github.com/corkami/collisions/blob/e3c2088246bdb2ce377e77fdd4742fc6adea0276/README.html
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

Q: Is it possible to make a file get an arbitrary MD2/MD4/MD5/MD6/SHA1/SHA2/SHA3, or the same hash as another file? A: No. Q: Can one create 2 different files with the same hash? A: With MD5, in a few seconds on a standard computer. With SHA1, it's possible but not practical for end-users (Complexity: 2^61.2 Price: $11k). Q: Can one make 2 different files get the same hash by appending stuff? A: With MD5, in a few hours on a standard computer. With SHA1, it's possible but not practical for end-users (Complexity: 2^63.4 Price: $45K) Q: Will the 2 files remain valid? A: In general, yes, as most file formats tolerate appended data. OTOH files signatures will be likely broken. Q: Can one make 2

## Concept

Q: Is it possible to make a file get an arbitrary MD2/MD4/MD5/MD6/SHA1/SHA2/SHA3, or the same hash as another file? A: No. Q: Can one create 2 different files with the same hash? A: With MD5, in a few seconds on a standard computer. With SHA1, it's possible but not practical for end-users (Complexity: 2^61.2 Price: $11k). Q: Can one make 2 different files get the same hash by appending stuff? A: With MD5, in a few hours on a standard computer. With SHA1, it's possible but not practical for end-users (Complexity: 2^63.4 Price: $45K) Q: Will the 2 files remain valid? A: In general, yes, as most file formats tolerate appended data. OTOH files signatures will be likely broken. Q: Can one make 2

## Objective

Reproduce the documented solution for Hash collisions and exploitations and recover the flag.

## Prerequisites

- two or more prefixes one or more file types (polyglots work without problems) an XML root file with fixed filename, file length and CRC: this info is present twice, before and after the collision blocks contents are arbitrary XML padding is possible, even via XML comment, to reach the same length. CRC can be set (via CrcHack) on each content. both set of files co-exist in the suffix, likely in dif

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Status
- Attacks
- [UniColl](unicoll.md) (MD5)
- [Shattered](http://shattered.io) (SHA1)

## Tools

python, file

## Phases

### analysis: Status

Current status of known attacks: get a file to get another file's hash or a given hash: impossible it's still even not practical with MD2 or MD4. works for simpler hashes(*) Thanks Sven! it's still even not practical with MD2 or MD4. works for simpler hashes(*) Thanks Sven! get two different files with the same MD5: instant examples: 1 ⟷ 2 examples: 1 ⟷ 2 make two arbitrary files get the same MD5: a few hours (72 hours.core) examples: 1 ⟷ 2 examples: 1 ⟷ 2 make two arbitrary files of specific fi

```python
>>> import crypt
>>> crypt.crypt("5dUD&66", "br")
'brokenOz4KxMc'
>>> crypt.crypt("O!>',%$", "br")
'brokenOz4KxMc'
```

### exploitation: Attacks

MD5 and SHA1 work with blocks of 64 bytes. If two contents A & B have the same hash, then appending the same contents C to both will keep the same hash. Collisions work by inserting at a block boundary a number of computed collision blocks that depends on what came before in the file. These collision blocks are very random-looking with some minor differences (that follow a specific pattern for each attack) and they will introduce tiny differences while eventually getting hashes the same value af

**Expected:** hash(A) = hash(B) -> hash(A + C) = hash(B + C)

### analysis: [UniColl](unicoll.md) (MD5)

Documented in 2012, implemented in 2017 UniColl lets you control a few bytes in the collision blocks, before and after the first difference, which makes it an identical-prefix collision with some controllable differences, almost like a chosen-prefix collision. This is very handy, and even better the difference can be very predictable: in the case of m2+= 2^8 (a.k.a. N=1 / m2 9 in HashClash poc_no.sh script), the difference is +1 on the 9th byte, which makes it very exploitable, as you can even t

**Expected:** 00:  55 6E 69 43-6F 6C 6C 20-31 20 70 72-65 66 69 78  UniColl 1 prefix
10:  20 32 30 62-F5 48 34 B9-3B 1C 01 9F-C8 6B E6 44   20b⌡H4╣;∟☺ƒ╚kµD
20:  FE F6 31 3A-63 DB 99 3E-77 4D C7 5A-6E B0 A6 88  ■÷1:c█Ö>wM╟Zn░ªê
30:  04 05 FB 39-33 21 64 BF-0D A4 FE E2-A6 9D 83 36  ♦♣√93!d┐♪ñ■Γª¥â6  \
40:  4B 14 D7 F2-47 53 84 BA-12 2D 4F BB-83 78 6C 70  K¶╫≥GSä║↕-O╗âxlp
50:  C6 EB 21 F2-F6 59 9A 85-14 73 04 DD-57 5F 40 3C  ╞δ!≥÷YÜà¶s♦▌W_@<    .........X......
60:  E1 3F B0 DB-E8 B4 AA B0-D5 56 22 AF-B9 04 26 FC  ß?░█Φ┤¬░╒V"»╣♦&ⁿ    ................
70:  9F D2 0C 00-86 C8 ED DE-85 7F 03 7B-05 28 D7 0F  ƒ╥♀ å╚φ▐à⌂♥{♣(╫☼    ................
                                                                          ................
                                                                          .........X......
00:  55 6E 69 43-6F 6C 6C 20-31 21 70 72-65 66 69 78  UniColl 1!prefix    ................
10:  20 32 30 62-F5 48 34 B9-3B 1C 01 9F-C8 6B E6 44   20b⌡H4╣;∟☺ƒ╚kµD    ................
20:

### analysis: [Shattered](http://shattered.io) (SHA1)

Documented in 2013, computed in 2017. time: 6500 years.CPU and 110 year.GPU space: two blocks differences: .. .. .. DD ?? ?? ?? ?? or ?? ?? ?? DD .. .. .. .. exploitation: medium. The differences are right at the start and at the end of the collision blocks. So no control before and after a length in the prefix/in the suffix: PNG stores its length before the chunk type, so it won't work. However it will work with JP2 files when they use the JFIF form (the same as JPG), and likely MP4 and other a

**Expected:** 0C 00 00 02 C0 00 00 10 B4 00 00 1C 3C 00 00 04
BC 00 00 1A 20 00 00 10 24 00 00 1C EC 00 00 14
0C 00 00 02 C0 00 00 10 B4 00 00 1C 2C 00 00 04
BC 00 00 18 B0 00 00 10 00 00 00 0C B8 00 00 10

### analysis: [HashClash](https://github.com/cr-marcstevens/hashclash) (MD5)

Final version in 2009. Examples: let's collide yes and no. It took three hours on 24 cores. Here is a log of the whole operation.

**Expected:** 'yes' prefix:
000:  79 65 73 0A-3D 62 84 11-01 75 D3 4D-EB 80 93 DE  yes◙=bä◄☺u╙MδÇô▐   - Prefix, padding
010:  31 C1 D9 30-45 FB BE 1E-71 F0 0A 63-75 A8 30 AA  1┴┘0E√╛▲q≡◙cu¿0¬
020:  98 17 CA E3-A2 6B 8E 3D-44 A9 8F F2-0E 67 96 48  ÿ↨╩πókÄ=D⌐Å≥♫gûH
030:  97 25 A6 FB-00 00 00 00-49 08 09 33-F0 62 C4 E8  ù%ª√    I◘○3≡b─Φ

040:  D5 F1 54 CD-CA A1 42 90-7F 9D 3D 9A-67 C4 1B 0F  ╒±T═╩íBÉ⌂¥=Üg─←☼  - Collision blocks start
050:  04 9F 19 E8-92 C3 AA 19-43 31 1A DB-DA 96 01 54  ♦ƒ↓ΦÆ├¬↓C1→█┌û☺T
060:  85 B5 9A 88-D8 A5 0E FB-CD 66 9A DA-4F 20 8A AA  à╡Üê╪Ñ♫√═fÜ┌O è¬
070:  BA E3 9C F0-78 31 8F D1-14 5F 3E B9-0F 9F 3E 19  ║π£≡x1Å╤¶_>╣☼ƒ>↓

080:  09 9C BB A9-45 89 BA A8-03 E6 C0 31-A0 54 D6 26  ○£╗⌐Eë║¿♥µ└1áT╓&
090:  3F 80 4C 06-0F C7 D9 19-09 D3 DA 14-FD CB 39 84  ?ÇL♠☼╟┘↓○╙┌¶²╦9ä
0A0:  1F 0D 77 5F-55 AA 7A 07-4C 24 8B 13-0A 54 A2 BC  ▼♪w_U¬z•L$ï‼◙Tó╝
0B0:  C5 12 7D 4F-E0 5E F2 23-C5 07 61 E4-80 91 B2 13  ┼↕}Oα^≥#┼•aΣÇæ▓‼

0C0:  E7 79 07 2A-CF 1B 66 39-8C F0 8E 7E-75 25 22 1D  τy•*╧←f9î≡Ä~u%"↔
0

### analysis: [Shambles](https://sha-mbles.github.io/) (SHA-1)

Shambles is a very expensive chosen-prefix collision that uses 9 blocks. Each block has the same xor pattern as Shattered: But even if Shattered is much easier to exploit than FastColl, the constraints of the differences in the collision blocks are irrelevant since Shambles is a Chosen Prefix Collision.

**Expected:** 0C 00 00 02 C0 00 00 10 B4 00 00 1C 3C 00 00 04
BC 00 00 1A 20 00 00 10 24 00 00 1C EC 00 00 14
0C 00 00 02 C0 00 00 10 B4 00 00 1C 2C 00 00 04
BC 00 00 18 B0 00 00 10 00 00 00 0C B8 00 00 10

### analysis: JPG

Theoretical limitations and workarounds: the *Application* segment should in theory right after the *Start of Image* marker. In practice, this is not necessary, so our collision can be generic: the only limitation is the size of the smallest image. a comment's length is stored on two bytes, so the amount it can store is limited to it's limited to 65536 bytes (roughly the size of a 400x400 photo) rather than jumping over a complete JPG file, one can split that file in its segments, and add jump t

**Expected:** 21:07:35.65>jpg.py Ange.jpg Marc.jpg

21:07:35.75>

### recon: custom scans

2 MD5-colliding JPGs* Here's an example of *JPEGTran* scans definition to turn a 1944x2508 RGB image into a 100% JPG with 20 scans in which they all fit in 64kb. Result: a 1944x2508 RGB image as a 100% JPG with 20 scans*

**Expected:** // : -, , ;

// 0=luma
0: 0-0, 0, 0;
0: 1-1, 0, 0;
0: 2-6, 0, 0;
0: 7-10, 0, 0;
0: 11-13, 0, 0;
0: 14-20, 0, 0;
0: 21-26, 0, 0;
0: 27-32, 0, 0;
0: 33-40, 0, 0;
0: 41-48, 0, 0;
0: 49-54, 0, 0;
0: 55-63, 0, 0;

// 1=blueness
1: 0-0, 0, 0;
1: 1-16, 0, 0;
1: 17-32, 0, 0;
1: 33-63, 0, 0;

// 2=redness
2: 0-0, 0, 0;
2: 1-16, 0, 0;
2: 17-32, 0, 0;
2: 33-63, 0, 0;

### analysis: PNG

Theoretical limitations and workarounds: PNG uses CRC32 at the end of its chunks, but in practice they're ignored. They can be correct but it's not required. the image meta data (dimensions, color space...) are stored in the IHDR chunk, which should in theory be right after the signature (ie, before any potential comment), so it would mean that we can only precompute collisions of images with the same meta data. However, that chunk can actually be after a comment block (in the vast majority of r

**Expected:** 19:27:04.79>png.py nintendo.png sega.png

19:27:04.87>

### analysis: PDF

about Shattered Shattered exploitation was not a PDF trick, but a JPG trick in a PDF. It only enabled a PDF to contain a JPG-compressed object that could have two different contents. Both PDFs needed to be totally identical beside. Note that the documents can be totally normal, and can just clip the collision JPG and display it in difference places, such as multi-page documents. Examples: the Shattered paper, modified ⟷ the Shattered paper, original the Shattered paper using a colliding JPG in t

**Expected:** %PDF-1.
1 0 obj>endobj
2 0 obj>endobj
3 0 obj>endobj
trailer >
...
%PDF-1.
11 0 obj>endobj
12 0 obj>endobj
13 0 obj>endobj
trailer >
...
V                      V
  Now he hash MD5,       Now he hath MD5,
  No enemy cares!        No enemy dares!
   Only he gave           Only he have
   the shards.            the shares.
  Can’t be owned &       Can’t be pwned &
  his true gold,         his true hold,
  like One Frail,        like One Grail,
  sound as fold.         sound as gold.
           ^                      ^
...
% set PDF version low to prevent stream XREF

\pdfminorversion
=3

\begingroup

  
% disable compression to keep alignments

  
\pdfcompresslevel
=0
\relax

  
\immediate

  
\pdfobj
{<<

    /Type /Catalog

    
% cool alignment padding

    /MD5_is /REALLY_dead_now__

    
% the first reference number should be on offset 0x49,

    
% so the '2' object number will be changed to '3' by UniColl

    /Pages 2 0 R

    
% now padding so that the collision blocks (ends at 0xC0) are covered

    /0123456789ABCDEF0123456789ABCDEF01234

### analysis: ZIP

TL;DR There's no generic re-usable collision for ZIP, but there is for ZIP-based format. It should be possible to collide two files in 2h.core (36 times faster than chosen-prefix) ZIP archives are a sandwich of 3 layers (at least). First comes the files' content (sequence of Local File Header structures, one per archived file or directory), then some index (again, a sequence of Central Directory), then a single structure that points to this index (End Of Central Directory). The order of these la

**Expected:** 00: 504b 0506 0000 0000 0000 0000 0000 0000  PK..............
10: 0000 0000 0000                           ......
...
00: 504b 0506 0000 0000 0000 0000 0000 0000  PK..............
10: 0000 0000 0000 2121 eb66 cf9d db01 83bb  ......!!.f......
20: 2888 4c41 e345 7d07 1634 5d4a 3b61 89a0  (.LA.E}..4]J;a..
30: 0029 94af 4168 2517 0bbc b841 cbf2 9587  .)..Ah%....A....
40: e438 0043 6390 279d 7c9e a01e e476 4c36  .8.Cc.'.|....vL6
50: 527f b1f4 653e d866 f98d 7278 5324 0bd5  R...e>.f..rxS$..
60: b31d ef6d d5d6 1163 5a2e a8a5 21bf eab4  ...m...cZ...!...
70: c59c 028e a913 f6b7 0036 c93f 5092 a628  .........6.?P..(
...
00: 504b 0586 0000 0000 0000 0000 0000 0000  PK..............
10: 0000 0000 0000 2121 eb66 cf1d db01 83bb  ......!!.f......
20: 2888 4c41 e345 7d07 1634 5d4a 3b61 89a0  (.LA.E}..4]J;a..
30: 0029 94af 4168 251f 0bbc b841 cbf2 9587  .)..Ah%....A....
40: e438 00c3 6390 279d 7c9e a01e e476 4c36  .8..c.'.|....vL6
50: 527f b1f4 653e d866 f98d 72f8 5324 0bd5  R...e>.f..r.S$..
60: b31d ef6d d5d6 1163 5a2e a8a5 21bf eab4  ...m...cZ...!...
70: c59c 028e a913 f6af 0036 c93f 5092 a628  .........6.?P..(
...
real 12m23.993s
user 112m24.072s
sys 2m0.194s

### analysis: Zip-based formats

Even if the Zip format itself can't be generically exploited like Gzip, some formats relying on Zip *can* be generically exploited inside Zip archives with a pre-defined structure. Some precautions have to be taken to make the Zip collision generic. Some formats are multi-files stored in a Zip archive, and rely on a root file with a fixed filename that points to other files in the archive. Many of them are using XML or text for the root file, and storing other files as-is. Idea : make 2 files se

**Expected:** [Root file] (with constant CRC32)

[Dummy file] (with collision blocks in the extra field)

[...] <- rest of the archive, with 2 documents merged

## Source

- Repository: `corkami/collisions`
- Path: `README.html`
- Commit: `e3c2088246bdb2ce377e77fdd4742fc6adea0276`
- URL: https://github.com/corkami/collisions/blob/e3c2088246bdb2ce377e77fdd4742fc6adea0276/README.html

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
