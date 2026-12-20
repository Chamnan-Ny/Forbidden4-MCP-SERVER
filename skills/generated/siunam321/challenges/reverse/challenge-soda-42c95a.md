---
id: challenge-soda-42c95a
name: soda
description: Overall difficulty for me (From 1-10 stars): ★★★★★★★★☆☆ Man, I'm parched. I sure hope this vending machine doesn't suck... Author: gsemaj Difficulty: Beginner
category: reverse
triggers: [soda, general, buckeyectf 2022]
tools: [netcat, file]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-61508ec12d62
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# soda

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-61508ec12d62.json` (`TECH-6EDF5EDD8D646CCB`)
**Source validation:** `imported`

## When to use

- soda
- general
- BuckeyeCTF 2022

## Steps

### 1. Find the flag

In this challenge, we can download a file: Since we're dealing with Java application, I'll use JD-GUI to reverse engineering it! In function printFlag(), we can see that it prints out the flag: Function retrieve(): If the drinks status is dropped, then run the printFlag() function But how do we do other things? Well, in function processCommand(), we can see a lot of options: Let's break it down: If we type help, it'll print: >> You're telling me you don't know how to use a vending machine? If we Documented artifact: ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Rev/soda] └─# file soda.jar soda.jar: Java archive data (JAR) ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Rev/soda] └─# unzip soda.jar Archive: soda.jar creating: META-INF/ inflating: META-INF/MANIFEST.MF inflating: soda$Drink$DrinkStatus.class inflating: soda$Drink.class inflating: soda$VendingMachine.class inflating: soda.class

**Expected:** ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Rev/soda] └─# jd-gui ... command> tap >> Tapping the glass is harmless, right? . >> Not sure if that helped at all... [...] command> tap >> Tapping the glass is harmless, right? . >> Not sure if that helped at all... [...] command> tap >> Tapping the glass is harmless, right? . >> Not sure if that helped at all... [...]

### 2. Find the flag (command 2)

In this challenge, we can download a file: Since we're dealing with Java application, I'll use JD-GUI to reverse engineering it! In function printFlag(), we can see that it prints out the flag: Function retrieve(): If the drinks status is dropped, then run the printFlag() function But how do we do other things? Well, in function processCommand(), we can see a lot of options: Let's break it down: If we type help, it'll print: >> You're telling me you don't know how to use a vending machine? If we Documented artifact: ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Rev/soda] └─# nc pwn.chall.pwnoh.io 13375 The prophecy states that worthy customers receive flags in their cans... ------------------------------------------- | 1 | 2 | 3 | 4 | 5 | 6 | | | __ | | | __ | __ | | | | | | | | | | | | | | | | |__| | | | |__| | |__| | | | | | | | | | 0.89 | 5.58 | 2.46 | 0.92 | 2.24 | 0.23 | ------------------------------------------- | 7 | 8 | 9 | 10 | 11 | 12 | | __ | __ | __ | __ | | __ | | | | | | | | |

**Expected:** ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Rev/soda] └─# jd-gui ... command> tap >> Tapping the glass is harmless, right? . >> Not sure if that helped at all... [...] command> tap >> Tapping the glass is harmless, right? . >> Not sure if that helped at all... [...] command> tap >> Tapping the glass is harmless, right? . >> Not sure if that helped at all... [...]

### 3. Find the flag (command 3)

In this challenge, we can download a file: Since we're dealing with Java application, I'll use JD-GUI to reverse engineering it! In function printFlag(), we can see that it prints out the flag: Function retrieve(): If the drinks status is dropped, then run the printFlag() function But how do we do other things? Well, in function processCommand(), we can see a lot of options: Let's break it down: If we type help, it'll print: >> You're telling me you don't know how to use a vending machine? If we

```bash
private static void printFlag() {  
    try {  
      BufferedReader bufferedReader = new BufferedReader(new FileReader("flag.txt"));  
      System.out.println(">> WOAH!! There's a flag in here!!");  
      String str;  
      while ((str = bufferedReader.readLine()) != null)  
        System.out.println(str);   
    } catch (Exception exception) {  
      System.out.println(">> You find a piece of paper in the can! It reads:");  
      System.out.println("\n\t\"You are not worthy\"\n");  
    }   
  }
```

**Expected:** ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Rev/soda] └─# jd-gui ... command> tap >> Tapping the glass is harmless, right? . >> Not sure if that helped at all... [...] command> tap >> Tapping the glass is harmless, right? . >> Not sure if that helped at all... [...] command> tap >> Tapping the glass is harmless, right? . >> Not sure if that helped at all... [...]

## Placeholders to review

`WOAH`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
