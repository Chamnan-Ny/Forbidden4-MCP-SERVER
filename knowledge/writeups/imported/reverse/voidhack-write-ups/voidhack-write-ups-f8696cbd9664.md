# Kaspersky Industrial CTF Quals 2017.

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A52885C726CBFC7F`
> Repository: VoidHack/write-ups
> Original path: Kaspersky 2017/reverse/web keygen/README.md
> Source: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/Kaspersky%202017/reverse/web%20keygen/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Kaspersky 2017
**Difficulty:** 

## Description

Category: | Points: | Writeup Author Reverse | 700 | merrychap Description: crackme! http://{target_ip}/vmctf.html

## Concept

Category: | Points: | Writeup Author Reverse | 700 | merrychap Description: crackme! http://{target_ip}/vmctf.html

## Objective

Reproduce the documented solution for Kaspersky Industrial CTF Quals 2017. and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reversing the code
- Reversing the code (command 2)
- What this hashing does
- After comparison

## Tools

python, strings

## Phases

### analysis: Reversing the code

Now, we can look at the name of the html. VMctf. Virtual Machine? Let's look at the code from this perspective. There is a while loop that compares buffer.counter with 0xffffffff. This buffer.counter looks exactly like IP register. And this a56() function executes a command depending on the instruction opcode (big case statement). Now, let's look at the BufferClass construction: Okay, here dataViewBuffer is the memory with .text section and the empty stack. counter is IP register and numberDV is

```javascript
a56() {
    var byte = this.getNextByte();
    switch (byte) {
        case 1:  ...
        case 2:  ...
        case 3:  ...
        ...
        case 18: ...
    }

...

while (buffer.counter != 0xFFFFFFFF) {
    buffer.a56();
}
```

**Expected:** we see what is going on: The program waits for a string with 8-byte length.

### analysis: Reversing the code (command 2)

Now, we can look at the name of the html. VMctf. Virtual Machine? Let's look at the code from this perspective. There is a while loop that compares buffer.counter with 0xffffffff. This buffer.counter looks exactly like IP register. And this a56() function executes a command depending on the instruction opcode (big case statement). Now, let's look at the BufferClass construction: Okay, here dataViewBuffer is the memory with .text section and the empty stack. counter is IP register and numberDV is

```javascript
constructor(bufferNumbers) {
    this.dataViewBuffer = new DataView(bufferNumbers.buffer);
    this.counter = 0;
    this.numberDV = new DataView(new ArrayBuffer(32));
    var bufferLen = bufferNumbers.length;
    this.numberDV.setInt32(16,bufferLen);
```

**Expected:** we see what is going on: The program waits for a string with 8-byte length.

### analysis: What this hashing does

The hash function looks like this: blocks = [0x77073096,0xee0e612c, 0x990951ba, ...] hash = 0xedcba987 def hash(input): for i in range(len(input)): r8 = (ord(input[i]) ^ hex2int(ciphr)) & 255 index = ((0xfffffbf8 + 11220 + r8 * 4) & 0xffffffff) // 4 block = blocks[index] hash = (hash >> 8) ^ block All hex numbers is signed. blocks are statically generated list of signed numbers. So, hashing algorithm is not that hard. After all operations are executed, a hash is compared with 0x33e5ae40. Knowing

```python
alph = ascii_letters + digits

def cracking(hash):
    for iter in range(8):
      for block in blocks:
          c = hash ^ block
          for byte in range(256):
              nhash = c + byte # pseudocoded sum here is like strings: 0x123456 + 0x78 = 0x12345678
              for symb in alph:
                  r8 = (symb ^ nhash) & 255
                  index = ((0xfffffbf8 + 11220 + r8 * 4) & 0xffffffff) // 4
                  if blocks[index] == block:
                      hash = nhash
```

### analysis: After comparison

If a hash of our input is equal to 0x33e5ae40, then program compute statically list of numbers. Further, all numbers are xored with input. Usual block cipher. And in the end, program prints exactly RESULTING LIST OF NUMBERS joined in a string. We know the flag format. It is KLCTF..... So, it all means that we can use the certain password that will give us exactly "KLCTF" after xoring. This password is 8XcCD... But it's just 5 bytes. We should use another 3. Let's just brute them. After we do it,

```python
numbers = [115, 20, 32, 23, 2, 98, 42, 119, 121, 29, 33, 113, 112, 103, 94, 6, 0, 30, 91, 113, 125, 103, 95, 113, 123, 111, 80, 2, 119, 103, 90, 115, 9, 25, 39, 1, 5]
password = <REDACTED_SECRET>'

index, flag = 0, ''
for i, num in enumerate(numbers):
    flag += chr(num ^ ord(password[i % 8]))
print(flag)
```

**Expected:** | INPUT | INPUT | INPUT | ... |
| LIST OF NUMBERS ....        |
| RESULTING LIST OF NUMBERS   |

## Source

- Repository: `VoidHack/write-ups`
- Path: `Kaspersky 2017/reverse/web keygen/README.md`
- Commit: `d9f8d0114ebdbc43f7b8eb2a367d39aad396faba`
- URL: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/Kaspersky%202017/reverse/web%20keygen/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
