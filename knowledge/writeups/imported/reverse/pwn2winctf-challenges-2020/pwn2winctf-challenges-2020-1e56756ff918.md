# Stolen Backdoor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F3FAEB887C0A3B96`
> Repository: pwn2winctf/challenges-2020
> Original path: pwn-Stolen Backdoor/README.md
> Source: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/pwn-Stolen%20Backdoor/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Challenges 2020
**Difficulty:** 

## Description

Public challenges 2020 write-up for Stolen Backdoor.

## Concept

Lets decompile the encoder it with ghidra It looks like that the \"encription\" being used its just converting ascii characters to emojis. Decompiling the function printTranslate reveals: There's also a function that returns a pointer to the libemoji array: So the program is basically using each letter of the flag to access one emoji and print that emoji. each one of the emojis have 4 bytes in size. A common type for unicode characters in C with 4 bytes size is wchar_t. So the printTranslate function selets one unicode character as: wchar_t emojilib={....} printed_char = emojilib[(flag[i] - '-')\*multiplier]; where multiplier is known as 160 (0xa0) note that there is a spacing of 160\*4 = 64

## Objective

Reproduce the documented solution for Stolen Backdoor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

checksec, ghidra

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** root@esoj:/tmp/writeup/attachments/src# checksec encoder
[*] '/tmp/writeup/attachments/src/encoder'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled
    PIE:      PIE enabled
    
root@esoj:/tmp/writeup/attachments/src# checksec libemojinet.so
[*] '/tmp/writeup/attachments/src/libemojinet.so'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled
    PIE:      PIE enabled

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
void FUN_00101165_MAIN(void)

{
  int i;
  int j;
  
  do {
    i = 0;
    while ("CTF-<REDACTED_FLAG>"[i] != '\0') {
      printTranslate((ulong)(uint)(int)"CTF-<REDACTED_FLAG>"[i],0xa0);
      usleep(10);
      i = i + 1;
    }
    putchar(10);
    j = 0;
    while (j < 0x1e) {
      putchar(0x2d);
      j = j + 1;
    }
    printf(" End of transmission ");
    j = 0;
    while (j < 0x1e) {
      putchar(0x2d);
      j = j + 1;
    }
    putchar(10);
    usleep(5000);
  } while( true );
}

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
root@esoj:/tmp/writeup/attachments/src# LD_LIBRARY_PATH=./ ./encoder 
🏼⚕🤓‍️🧙🤽🧙🏻🤷🏿🏼⚕🏻🤷☞🧙🏻🤷🏿🏼⚕🏻🤷☞🧙🏻🤷🏿🏼⚕🏻🤷☞🧙🏻🤷🏿🏼🏽
------------------------------ End of transmission ------------------------------
🏼⚕🤓‍️🧙🤽🧙🏻🤷🏿🏼⚕🏻🤷☞🧙🏻🤷🏿🏼⚕🏻🤷☞🧙🏻🤷🏿🏼⚕🏻🤷☞🧙🏻🤷🏿🏼🏽
------------------------------ End of transmission ------------------------------
🏼⚕🤓‍️🧙🤽🧙🏻🤷🏿🏼⚕🏻🤷☞🧙🏻🤷🏿🏼⚕🏻🤷☞🧙🏻🤷🏿🏼⚕🏻🤷☞🧙🏻🤷🏿🏼🏽
------------------------------ End of transmission ------------------------------
🏼⚕🤓‍️🧙🤽🧙🏻🤷🏿🏼⚕🏻🤷☞🧙🏻🤷🏿🏼⚕🏻🤷☞🧙🏻🤷🏿🏼⚕🏻🤷☞🧙🏻🤷🏿🏼🏽
------------------------------ End of transmission ------------------------------

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
undefined8 printTranslate(char flag_char,int granularity)

{
  undefined8 int;
  int wchar_t_emoji;
  
  if ((flag_char < '-') || ('}' < flag_char)) {
    int = 0xffffffff;
  }
  else {
    if ((uint)(((int)flag_char + -0x2d) * granularity) < 0x33d1) {
      wchar_t_emoji = emojiLib[(uint)(((int)flag_char + -0x2d) * granularity)];
      setlocale(6,"en_US.utf8");
      printf("%lc",(ulong)(uint)wchar_t_emoji);
      int = 0;
    }
    else {
      int = 0xfffffffe;
    }
  }
  return int;
}

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
undefined1 * getEmojis(void)

{
  return emojiLib;
}

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
unsigned long probe_timing(char *adrs) {
    volatile unsigned long time;

    asm volatile(
        "    mfence             \n"
        "    lfence             \n"
        "    rdtsc              \n"
        "    lfence             \n"
        "    movl %%eax, %%esi  \n"
        "    movl (%1), %%eax   \n"
        "    lfence             \n"
        "    rdtsc              \n"
        "    subl %%esi, %%eax  \n"
        "    clflush 0(%1)      \n"
        : "=a" (time)
        : "c" (adrs)
        : "%esi", "%edx"
    );
    return time;
}

## Source

- Repository: `pwn2winctf/challenges-2020`
- Path: `pwn-Stolen Backdoor/README.md`
- Commit: `7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c`
- URL: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/pwn-Stolen%20Backdoor/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
