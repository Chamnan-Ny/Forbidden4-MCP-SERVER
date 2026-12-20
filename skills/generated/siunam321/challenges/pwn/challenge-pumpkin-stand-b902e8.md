---
id: challenge-pumpkin-stand-b902e8
name: Pumpkin Stand
description: This time of the year, we host our big festival and the one who craves the pumpkin faster and make it as scary as possible, gets an amazing prize! Be fast and try to crave this hard pumpkin! Difficulty: Easy Overall difficulty for me: Easy In this challenge, we can spawn a docker instance and download a file! After unziping, we can see pumpkin_stand file, which is an 64-bit LSB executable, a fake flag for local testing, and a libc library. pumpkin_stand: Let's use ghidra to reverse engineering it! In the main() function, we see something interesting: Looks like we need to buy the laser in orde
category: pwn
triggers: [pumpkin stand, mitigations, unknown, pumpkin, stand]
tools: [netcat, python, file, docker]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-a1fa89491ffb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# Pumpkin Stand

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-a1fa89491ffb.json` (`TECH-AD04A9E197888DBE`)
**Source validation:** `imported`

## When to use

- Pumpkin Stand
- mitigations
- Unknown

## Steps

### 1. Background

This time of the year, we host our big festival and the one who craves the pumpkin faster and make it as scary as possible, gets an amazing prize! Be fast and try to crave this hard pumpkin! Difficulty: Easy Overall difficulty for me: Easy In this challenge, we can spawn a docker instance and download a file! After unziping, we can see pumpkin_stand file, which is an 64-bit LSB executable, a fake flag for local testing, and a libc library. pumpkin_stand: Let's use ghidra to reverse engineering i

```bash
void main(void)

{
  long in_FS_OFFSET;
  short local_54;
  short local_52;
  FILE *local_50;
  undefined8 local_48;
  undefined8 local_40;
  undefined8 local_38;
  undefined8 local_30;
  undefined8 local_28;
  undefined8 local_20;
  undefined8 local_10;
  
  local_10 = *(undefined8 *)(in_FS_OFFSET + 0x28);
  setup();
  banner();
  local_54 = 0;
  local_52 = 0;
  while( true ) {
    while( true ) {
      while( true ) {
        while( true ) {
          menu();
          __isoc99_scanf(&DAT_0010132b,&local_54);
          printf("\nHow many do you want?\n\n>> ");
          __isoc99_scanf(&DAT_0010132b,&local_52);
          if (0 < local_52) break;
          printf("%s\n[-] You cannot buy less than 1!\n",&DAT_0010134a);
        }
        pumpcoins = pumpcoins -
                    local_52 * (short)*(undefined4 *)((long)&values + (long)(int)local_54 * 4);
        if (-1 < pumpcoins) break;
        printf("\nCurrent pumpcoins: [%s%d%s]\n\n",&DAT_00100e80,(ulong)(uint)(int)pumpcoins);
        printf("%s\n[-] Not enough pumpcoins for this!\n\n%s",&DAT_0010134a,&DAT_00100e78);
      }
      if (local_54 != 1) break;
      printf("\nCurrent pumpcoins: [%s%d%s]\n\n",&DAT_00100e80,(ulong)(uint)(int)pumpcoins);
      puts("\nGood luck crafting this huge pumpkin with a shovel!\n");
    }
    if (0x270e < pumpcoins) break;
    printf("%s\n[-] Not enough pumpcoins for this!\n\n%s",&DAT_0010134a,&DAT_00100e78);
  }
  local_48 = 0;
  local_40 = 0;
  local_38 = 0;
  local_30 = 0;
  local_28 = 0;
  local_20 = 0;
  local_50 = fopen("./flag.txt","rb");
  if (local_50 != (FILE *)0x0) {
    fgets((char *)&local_48,0x30,local_50);
    printf("%s\nCongratulations, here is the code to get your laser:\n\n%s\n\n",&DAT_00100ee3,
           &local_48);
                    /* WARNING: Subroutine does not return */
    exit(0x16);
  }
  puts("Error opening flag.txt, please contact an Administrator!\n");
                    /* WARNING: Subroutine does not return */
  exit(1);
}
```

**Expected:** ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Pwn/Pumpkin-Stand] └─# unzip pwn_pumpkin_stand.zip Archive: pwn_pumpkin_stand.zip creating: challenge/ inflating: challenge/pumpkin_stand creating: challenge/glibc/ inflating: challenge/glibc/libc.so.6 inflating: challenge/glibc/ld-linux-x86-64.so.2 extracting: challenge/flag.txt ┌──(root🌸siunam)-[~/…/HackTheBoo/Pwn/Pumpkin-Stand/challenge] └─# file pumpkin_stand pumpkin_stand: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpr

### 2. Background (command 2)

This time of the year, we host our big festival and the one who craves the pumpkin faster and make it as scary as possible, gets an amazing prize! Be fast and try to crave this hard pumpkin! Difficulty: Easy Overall difficulty for me: Easy In this challenge, we can spawn a docker instance and download a file! After unziping, we can see pumpkin_stand file, which is an 64-bit LSB executable, a fake flag for local testing, and a libc library. pumpkin_stand: Let's use ghidra to reverse engineering i

```bash
if (0x270e < pumpcoins) break;
  printf("%s\n[-] Not enough pumpcoins for this!\n\n%s",&DAT_0010134a,&DAT_00100e78);
```

**Expected:** ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Pwn/Pumpkin-Stand] └─# unzip pwn_pumpkin_stand.zip Archive: pwn_pumpkin_stand.zip creating: challenge/ inflating: challenge/pumpkin_stand creating: challenge/glibc/ inflating: challenge/glibc/libc.so.6 inflating: challenge/glibc/ld-linux-x86-64.so.2 extracting: challenge/flag.txt ┌──(root🌸siunam)-[~/…/HackTheBoo/Pwn/Pumpkin-Stand/challenge] └─# file pumpkin_stand pumpkin_stand: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpr

### 3. Background (command 3)

This time of the year, we host our big festival and the one who craves the pumpkin faster and make it as scary as possible, gets an amazing prize! Be fast and try to crave this hard pumpkin! Difficulty: Easy Overall difficulty for me: Easy In this challenge, we can spawn a docker instance and download a file! After unziping, we can see pumpkin_stand file, which is an 64-bit LSB executable, a fake flag for local testing, and a libc library. pumpkin_stand: Let's use ghidra to reverse engineering i Documented artifact: ┌──(root🌸siunam)-[~/…/HackTheBoo/Pwn/Pumpkin-Stand/challenge] └─# ./pumpkin_stand ##& (#&& ##&& ,*. #%%& .*, .&@@@@#@@@&@@@@@@@@@@@@&@@&@#@@@@@@( /@@@@&@&@@@@@@@@@&&&&&&&@@@@@@@@@@@&@@@@, @@@@@@@@@@@@@&@&&&&&&&&&&&&&@&@@@@@@&@@@@@@ #&@@@@@@@@@@@@@@&&&&&&&&&&&&&&&#@@@@@@@@@@@@@@, .@@@@@#@@@@@@@@#&&&&&&&&&&&&&&&&&#@@@@@@@@@@@@@& &@@@@@@@@@@@@@@&&&&&&&&&&&&&&&&&&&@@@@@@@@@@@@@@@ @@@@@@@@@@@@@@&&&&&&&&&&&&&&&&&&&&@@@@@@@@@&@@@@@ @@@@@@@@@@@@@@@&&&&&&&&&&&&&&&&&&&@@@@@@@@@@@@@@@

**Expected:** ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Pwn/Pumpkin-Stand] └─# unzip pwn_pumpkin_stand.zip Archive: pwn_pumpkin_stand.zip creating: challenge/ inflating: challenge/pumpkin_stand creating: challenge/glibc/ inflating: challenge/glibc/libc.so.6 inflating: challenge/glibc/ld-linux-x86-64.so.2 extracting: challenge/flag.txt ┌──(root🌸siunam)-[~/…/HackTheBoo/Pwn/Pumpkin-Stand/challenge] └─# file pumpkin_stand pumpkin_stand: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpr

## Placeholders to review

`FILE`, `WARNING`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
