# CONFidence CTF Teaser Quine

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6376F063A917174A`
> Repository: ctfs/write-ups-2015
> Original path: confidence-ctf-teaser-2015/pwning/quine-400/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/confidence-ctf-teaser-2015/pwning/quine-400/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Confidence CTF Teaser 2015
**Difficulty:** 

## Description

by evgenymartynov You are provided with a binary that implements decompression-as-a-service with a simple custom data format. The decompression appends data to the output buffer either by taking a literal byte from the input stream, or reusing a slice of the output buffer. As far as protection goes, we have ASLR and NX, but no PIE. We also have system()@plt in the binary, which helps. There are two vulnerabilities that lead to a working exploit, both of which are in the decoder: Output buffer size is never checked -- it's trivial to cause an overflow; Reusing the slice of output allows for negative offsets, copying data backwards into the array. Decompiled function is as follows: In the call

## Concept

by evgenymartynov You are provided with a binary that implements decompression-as-a-service with a simple custom data format. The decompression appends data to the output buffer either by taking a literal byte from the input stream, or reusing a slice of the output buffer. As far as protection goes, we have ASLR and NX, but no PIE. We also have system()@plt in the binary, which helps. There are two vulnerabilities that lead to a working exploit, both of which are in the decoder: Output buffer size is never checked -- it's trivial to cause an overflow; Reusing the slice of output allows for negative offsets, copying data backwards into the array. Decompiled function is as follows: In the call

## Objective

Reproduce the documented solution for CONFidence CTF Teaser Quine and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python

## Phases

### analysis: Write-up

by evgenymartynov You are provided with a binary that implements decompression-as-a-service with a simple custom data format. The decompression appends data to the output buffer either by taking a literal byte from the input stream, or reusing a slice of the output buffer. As far as protection goes, we have ASLR and NX, but no PIE. We also have system()@plt in the binary, which helps. There are two vulnerabilities that lead to a working exploit, both of which are in the decoder: Output buffer si

```c
size_t __cdecl decode_buf(char *res, int reslim /* BUG: never used */, char *inp, int inplim) {
  size_t i; // [sp+14h] [bp-24h]@1
  int back_idx; // [sp+1Ch] [bp-1Ch]@9
  int copy_len; // [sp+20h] [bp-18h]@9
  bitstream input; // [sp+24h] [bp-14h]@1

  bitstream_constructor(&input, inp, inplim);
  i = 0;
  while ( num_bits_left(&input) != 0 ) {
    if ( extract_bits(&input, 1u) )  {
      if ( num_bits_left(&input)  i )
        die("Invalid input buffer");
      memcpy(&res[i], &res[i - back_idx - 1], copy_len);  // BUG: back_idx can be negative
      i += copy_len;
    }
  }
  return i;
}
```

**Expected:** output buffer either by taking a literal byte from the input stream, or reusing a slice of the output buffer.

### analysis: Write-up (command 2)

by evgenymartynov You are provided with a binary that implements decompression-as-a-service with a simple custom data format. The decompression appends data to the output buffer either by taking a literal byte from the input stream, or reusing a slice of the output buffer. As far as protection goes, we have ASLR and NX, but no PIE. We also have system()@plt in the binary, which helps. There are two vulnerabilities that lead to a working exploit, both of which are in the decoder: Output buffer si

```c
char output_smashable[2048]; // [sp+2Bh] [bp-2005h]@7
  char input_stream[1024]; // [sp+82Bh] [bp-1805h]@7
  char __unused__[2049]; // [sp+102Bh] [bp-1005h]@3
  int canary; // [sp+202Ch] [bp-4h]@1
```

**Expected:** output buffer either by taking a literal byte from the input stream, or reusing a slice of the output buffer.

### analysis: Write-up (command 3)

by evgenymartynov You are provided with a binary that implements decompression-as-a-service with a simple custom data format. The decompression appends data to the output buffer either by taking a literal byte from the input stream, or reusing a slice of the output buffer. As far as protection goes, we have ASLR and NX, but no PIE. We also have system()@plt in the binary, which helps. There are two vulnerabilities that lead to a working exploit, both of which are in the decoder: Output buffer si

```python
for c in ROP + CODE:                                                             
  literal(ord(c))                                                                
literal(0)                                                                       
for i in xrange(11):                                                             
  i = 2**i                                                                       
  copy(i-1, i)                                                                   
                                                                                 
for i in xrange(3):                                                              
  literal(0x41)                                                                  
copy(255, 80)
```

**Expected:** output buffer either by taking a literal byte from the input stream, or reusing a slice of the output buffer.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `confidence-ctf-teaser-2015/pwning/quine-400/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/confidence-ctf-teaser-2015/pwning/quine-400/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
