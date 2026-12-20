# forensic 250 puzzleng

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49DEFDA7F63B68DB`
> Repository: p4-team/ctf
> Original path: 2015-10-18-hitcon/forensic_250_puzzleng/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-18-hitcon/forensic_250_puzzleng/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2015 10 18 Hitcon
**Difficulty:** 

## Description

Next Generation of Puzzle! puzzleng-edb16f6134bafb9e8b856b441480c117.tgz

## Concept

Next Generation of Puzzle! puzzleng-edb16f6134bafb9e8b856b441480c117.tgz

## Objective

Reproduce the documented solution for forensic 250 puzzleng and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL
- PL (command 2)
- PL (command 3)
- ENG version

## Tools

python, file

## Phases

### analysis: PL

ENG Z dołączonego do zadania pliku tgz wypakowujemy dwa kolejne - encrypt (to binarka, elf) oraz flag.puzzle (nieznany typ pliku). Łatwo domyślić się że jeden to kod którym zostały zaszyfrowane dane, a drugi to same zaszyfrowane dane. Przepisujemy kod szyfrujący do C żeby móc go dokładniej przeanalizować: Jak widać działanie jest bardzo proste - dzieli plik wejściowy na 20 bloków, i każdy z nich xoruje z innym bajtem. Bajty z którymi szyfruje są losowe (wynik SHA1) więc ich nie zgadniemy. Ale wy

```c
int main(int argc, char *argv[]) {
    char hash[20];
    assert(argc == 3);
    int password_len = strlen(argv[1]);
    SHA1(argv[1], password_len, hash);
    stream = fopen(argv[2], "r");
    assert(stream);
    fseek(stream, 0LL, 2);
    int data_len = ftell(stream);
    rewind(stream);
    for (int i = 0; i <= 19; ++i) {
        for (int j = 0; j < (data_len + 19) / 20; ++j) {
            int chr = fgetc(stream);
            if (chr == -1) break;
            putchar(chr ^ hash[i]);
        }
    }
}
```

### analysis: PL (command 2)

ENG Z dołączonego do zadania pliku tgz wypakowujemy dwa kolejne - encrypt (to binarka, elf) oraz flag.puzzle (nieznany typ pliku). Łatwo domyślić się że jeden to kod którym zostały zaszyfrowane dane, a drugi to same zaszyfrowane dane. Przepisujemy kod szyfrujący do C żeby móc go dokładniej przeanalizować: Jak widać działanie jest bardzo proste - dzieli plik wejściowy na 20 bloków, i każdy z nich xoruje z innym bajtem. Bajty z którymi szyfruje są losowe (wynik SHA1) więc ich nie zgadniemy. Ale wy

```python
s = open('flag.puzzle', 'rb').read()

chunk_len = (1135+19)/20
chunks = [s[chunk_len*i:chunk_len*(i+1)] for i in range(20)]

def xor(a, b):
    return ''.join(chr(ord(ac) ^ ord(bc)) for ac, bc in zip(a, b))

for i in range(len(chunks)):
    c = chunks[i]
    for b in range(256):
        xx = xor(c, chr(b)*10000)
        if 'IHDR' in xx:
            print i, b, xx, xx.encode('hex')
```

### analysis: PL (command 3)

ENG Z dołączonego do zadania pliku tgz wypakowujemy dwa kolejne - encrypt (to binarka, elf) oraz flag.puzzle (nieznany typ pliku). Łatwo domyślić się że jeden to kod którym zostały zaszyfrowane dane, a drugi to same zaszyfrowane dane. Przepisujemy kod szyfrujący do C żeby móc go dokładniej przeanalizować: Jak widać działanie jest bardzo proste - dzieli plik wejściowy na 20 bloków, i każdy z nich xoruje z innym bajtem. Bajty z którymi szyfruje są losowe (wynik SHA1) więc ich nie zgadniemy. Ale wy

```python
start = '789CEDCF418AE4300C05D0DCFFD2358BC6485F76'.decode('hex')
```

### analysis: ENG version

We unpacked two files from tgz attached to task: encrypt (elf binary) and flag.puzzle (unknown file). It was obvious to us that first file is binary used to encrypt some data, and second file is result of that encryption. We disassembled and rewritten binary to C to simplify analysis: Encryption method is really simple - program splits input file to 20 blocks of equal length, than xors each of them with another byte. At this moment challenge seems to be very easy, almost trivial - after all xori

```c
int main(int argc, char *argv[]) {
    char hash[20];
    assert(argc == 3);
    int password_len = strlen(argv[1]);
    SHA1(argv[1], password_len, hash);
    stream = fopen(argv[2], "r");
    assert(stream);
    fseek(stream, 0LL, 2);
    int data_len = ftell(stream);
    rewind(stream);
    for (int i = 0; i <= 19; ++i) {
        for (int j = 0; j < (data_len + 19) / 20; ++j) {
            int chr = fgetc(stream);
            if (chr == -1) break;
            putchar(chr ^ hash[i]);
        }
    }
}
```

### analysis: ENG version (command 2)

We unpacked two files from tgz attached to task: encrypt (elf binary) and flag.puzzle (unknown file). It was obvious to us that first file is binary used to encrypt some data, and second file is result of that encryption. We disassembled and rewritten binary to C to simplify analysis: Encryption method is really simple - program splits input file to 20 blocks of equal length, than xors each of them with another byte. At this moment challenge seems to be very easy, almost trivial - after all xori

```python
s = open('flag.puzzle', 'rb').read()

chunk_len = (1135+19)/20
chunks = [s[chunk_len*i:chunk_len*(i+1)] for i in range(20)]

def xor(a, b):
    return ''.join(chr(ord(ac) ^ ord(bc)) for ac, bc in zip(a, b))

for i in range(len(chunks)):
    c = chunks[i]
    for b in range(256):
        xx = xor(c, chr(b)*10000)
        if 'IHDR' in xx:
            print i, b, xx, xx.encode('hex')
```

### analysis: ENG version (command 3)

We unpacked two files from tgz attached to task: encrypt (elf binary) and flag.puzzle (unknown file). It was obvious to us that first file is binary used to encrypt some data, and second file is result of that encryption. We disassembled and rewritten binary to C to simplify analysis: Encryption method is really simple - program splits input file to 20 blocks of equal length, than xors each of them with another byte. At this moment challenge seems to be very easy, almost trivial - after all xori

```python
start = '789CEDCF418AE4300C05D0DCFFD2358BC6485F76'.decode('hex')
```

## Source

- Repository: `p4-team/ctf`
- Path: `2015-10-18-hitcon/forensic_250_puzzleng/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-18-hitcon/forensic_250_puzzleng/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
