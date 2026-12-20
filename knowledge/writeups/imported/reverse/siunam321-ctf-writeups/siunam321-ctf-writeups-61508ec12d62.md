# soda

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6EDF5EDD8D646CCB`
> Repository: siunam321/CTF-Writeups
> Original path: BuckeyeCTF-2022/Rev/soda/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Rev/soda/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** BuckeyeCTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★★★★☆☆ Man, I'm parched. I sure hope this vending machine doesn't suck... Author: gsemaj Difficulty: Beginner

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★★★★☆☆ Man, I'm parched. I sure hope this vending machine doesn't suck... Author: gsemaj Difficulty: Beginner

## Objective

Reproduce the documented solution for soda and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

netcat, file

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: Since we're dealing with Java application, I'll use JD-GUI to reverse engineering it! In function printFlag(), we can see that it prints out the flag: Function retrieve(): If the drinks status is dropped, then run the printFlag() function But how do we do other things? Well, in function processCommand(), we can see a lot of options: Let's break it down: If we type help, it'll print: >> You're telling me you don't know how to use a vending machine? If we

Documented artifact:
┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Rev/soda]
└─# file soda.jar 
soda.jar: Java archive data (JAR)
                                                                                                           
┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Rev/soda]
└─# unzip soda.jar   
Archive:  soda.jar
   creating: META-INF/
  inflating: META-INF/MANIFEST.MF    
  inflating: soda$Drink$DrinkStatus.class  
  inflating: soda$Drink.class        
  inflating: soda$VendingMachine.class  
  inflating: soda.class

**Expected:** ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Rev/soda]
└─# jd-gui
...
command> tap
>> Tapping the glass is harmless, right?
. 
>> Not sure if that helped at all...
[...]
command> tap
>> Tapping the glass is harmless, right?
. 
>> Not sure if that helped at all...
[...]
command> tap
>> Tapping the glass is harmless, right?
. 
>> Not sure if that helped at all...
[...]

**Fallback:** If we type wait and nothing else supplied, prints >> Not sure what you mean.

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: Since we're dealing with Java application, I'll use JD-GUI to reverse engineering it! In function printFlag(), we can see that it prints out the flag: Function retrieve(): If the drinks status is dropped, then run the printFlag() function But how do we do other things? Well, in function processCommand(), we can see a lot of options: Let's break it down: If we type help, it'll print: >> You're telling me you don't know how to use a vending machine? If we

Documented artifact:
┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Rev/soda]
└─# nc pwn.chall.pwnoh.io 13375

The prophecy states that worthy customers receive flags in their cans...

-------------------------------------------
| 1    | 2    | 3    | 4    | 5    | 6    |
|      |  __  |      |      |  __  |  __  |
|      | |  | |      |      | |  | | |  | |
|      | |__| |      |      | |__| | |__| |
|      |      |      |      |      |      |
| 0.89 | 5.58 | 2.46 | 0.92 | 2.24 | 0.23 |
-------------------------------------------
| 7    | 8    | 9    | 10   | 11   | 12   |
|  __  |  __  |  __  |  __  |      |  __  |
| |  | | |  | | |  | | |  | |      | |  | |
| |__| | |__| | |__| | |__| |      | |__| |
|      |      |      |      |      |      |
| 2.18 | 0.17 | 5.96 | 3.91 | 5.38 | 3.69 |
-------------------------------------------

I have $5.00 in my wallet
command>

**Expected:** ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Rev/soda]
└─# jd-gui
...
command> tap
>> Tapping the glass is harmless, right?
. 
>> Not sure if that helped at all...
[...]
command> tap
>> Tapping the glass is harmless, right?
. 
>> Not sure if that helped at all...
[...]
command> tap
>> Tapping the glass is harmless, right?
. 
>> Not sure if that helped at all...
[...]

**Fallback:** If we type wait and nothing else supplied, prints >> Not sure what you mean.

### flag_recovery: Find the flag (command 3)

In this challenge, we can download a file: Since we're dealing with Java application, I'll use JD-GUI to reverse engineering it! In function printFlag(), we can see that it prints out the flag: Function retrieve(): If the drinks status is dropped, then run the printFlag() function But how do we do other things? Well, in function processCommand(), we can see a lot of options: Let's break it down: If we type help, it'll print: >> You're telling me you don't know how to use a vending machine? If we

```java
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

**Expected:** ┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Rev/soda]
└─# jd-gui
...
command> tap
>> Tapping the glass is harmless, right?
. 
>> Not sure if that helped at all...
[...]
command> tap
>> Tapping the glass is harmless, right?
. 
>> Not sure if that helped at all...
[...]
command> tap
>> Tapping the glass is harmless, right?
. 
>> Not sure if that helped at all...
[...]

**Fallback:** If we type wait and nothing else supplied, prints >> Not sure what you mean.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `BuckeyeCTF-2022/Rev/soda/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Rev/soda/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
