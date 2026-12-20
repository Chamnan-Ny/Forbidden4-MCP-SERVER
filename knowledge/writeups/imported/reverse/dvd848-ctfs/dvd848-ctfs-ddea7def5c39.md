# Shop

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE7899A4EAC9225C`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/Shop.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Shop.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Best Stuff - Cheap Stuff, Buy Buy Buy... A binary file was attached.

## Concept

Best Stuff - Cheap Stuff, Buy Buy Buy... A binary file was attached.

## Objective

Reproduce the documented solution for Shop and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python, file

## Phases

### exploitation: Solution

Let's run the attached file: This is a market simulator where we can buy and sell things. It's implemented in Go so we'll skip the analysis and just play around with it a bit. We can safely assume that we want to buy a flag, but we don't have enough money: We can buy other things though: Now we can sell it. Let's buy something again, but try to enter a negative number when trying to sell it: Something weird happened and we got a negative amount of coins. The program probably isn't checking for n

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Shop]
└─$ ./source
Welcome to the market!
=====================
You have 40 coins
        Item            Price   Count
(0) Quiet Quiches       10      12
(1) Average Apple       15      8
(2) Fruitful Flag       100     1
(3) Sell an Item
(4) Exit
Choose an option:
```

### exploitation: Solution (command 2)

Let's run the attached file: This is a market simulator where we can buy and sell things. It's implemented in Go so we'll skip the analysis and just play around with it a bit. We can safely assume that we want to buy a flag, but we don't have enough money: We can buy other things though: Now we can sell it. Let's buy something again, but try to enter a negative number when trying to sell it: Something weird happened and we got a negative amount of coins. The program probably isn't checking for n

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Shop]
└─$ file ./source
./source: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), statically linked, Go BuildID=PjavkptB2tPNbBJewQBD/KlDP1g_fpBnKyhti11wQ/JIWBEgtPAt3YPE6g8qd7/pWlMkjZuAYGqbSv46xuR, with debug_info, not stripped
```

### exploitation: Solution (command 3)

Let's run the attached file: This is a market simulator where we can buy and sell things. It's implemented in Go so we'll skip the analysis and just play around with it a bit. We can safely assume that we want to buy a flag, but we don't have enough money: We can buy other things though: Now we can sell it. Let's buy something again, but try to enter a negative number when trying to sell it: Something weird happened and we got a negative amount of coins. The program probably isn't checking for n

Documented artifact:
Choose an option:
2
How many do you want to buy?
1
Not enough money.
You have 40 coins

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/Shop.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Shop.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
