# sudhackar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F318BC1F11AE7DD1`
> Repository: ByteBandits/writeups
> Original path: whitehat-grand-prix-quals-2015/reversing/dong wan/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/whitehat-grand-prix-quals-2015/reversing/dong%20wan/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Whitehat Grand Prix Quals 2015
**Difficulty:** 

## Description

Public whitehat grand prix quals 2015 write-up for sudhackar.

## Concept

Reproduce the documented solution for sudhackar and recover the flag.

## Objective

Reproduce the documented solution for sudhackar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/2 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

gdb, strings, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
file Re100
Re100: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 2.6.24, BuildID[sha1]=6c7c0504ab2f342427f59846298e97f9e4fbb98f, not stripped

./Re100
Input your secret: AAAA
Too bad :(
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
strings ./Re100
.
.

stoull
%llu
ELF8n0BKxOCbj/WU9mwle4cG6hytqD+P3kZ7AzYsag2NufopRSIVQHMXJri51Tdv
0000
Input your secret:

Good boy! Submit your flag :)
Too bad :(
.
.
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
#include 
#include 

char b64[] = "ELF8n0BKxOCbj/WU9mwle4cG6hytqD+P3kZ7AzYsag2NufopRSIVQHMXJri51Tdv";

void decodeblock(unsigned char in[], char *clrstr) {
  unsigned char out[4];
  out[0] = in[0] > 4;
  out[1] = in[1] > 2;
  out[2] = in[2] > 0;
  out[3] = '\0';
  strncat(clrstr, out, sizeof(out));
}

void b64_decode(char *b64src, char *clrdst) {
  int c, phase, i;
  unsigned char in[4];
  char *p;

  clrdst[0] = '\0';
  phase = 0; i=0;
  while(b64src[i]) {
    c = (int) b64src[i];
    if(c == '=') {
      decodeblock(in, clrdst); 
      break;
    }
    p = strchr(b64, c);
    if(p) {
      in[phase] = p - b64;
      phase = (phase + 1) % 4;
      if(phase == 0) {
        decodeblock(in, clrdst);
        in[0]=in[1]=in[2]=in[3]=0;
      }
    }
    i++;
  }
}

int main() {
  char myb64[] = "ms4otszPhcr7tMmzGMkHyFn=";
  char mydst[1024] = "";

  b64_decode(myb64, mydst);
  printf("%s",mydst);

  return 0;
}
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `whitehat-grand-prix-quals-2015/reversing/dong wan/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/whitehat-grand-prix-quals-2015/reversing/dong%20wan/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
