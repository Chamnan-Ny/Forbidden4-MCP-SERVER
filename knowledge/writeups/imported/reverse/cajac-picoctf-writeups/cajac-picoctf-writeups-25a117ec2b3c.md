# vault-door-1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D2A127586C9841C6`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Reverse_Engineering/vault-door-1.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/vault-door-1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/12

## Concept

Challenge link: https://learn.cylabacademy.org/library/12

## Objective

Reproduce the documented solution for vault-door-1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solutions
- Solutions (command 2)
- Solutions (command 3)

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/12

**Expected:** Level: Medium
Tags: picoCTF 2019, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MARK E. HAASE

Description:
This vault uses some complicated arrays! I hope you can make sense of it, special agent. 

The source code for this vault is here: VaultDoor1.java

Hints:
1. Look up the charAt() method online.

### exploitation: Solutions

The source code looks like this: In the checkPassword method we see a lot of charAt checks. The && is the logical AND operator. We want to extract the characters and append them in a sorted order. We need to use a number of commandline tools to achieve this. First we grep all the lines with charAt. Next we use cut with a delimmiter of '('. Then we sort numerically. Next we cut again but with a delimiter of "'". Finally, we remove newlines with tr. To get the flag we need to add '<REDACTED_FLAG>' in the

```java
import java.util.*;

class VaultDoor1 {
    public static void main(String args[]) {
        VaultDoor1 vaultDoor = new VaultDoor1();
        Scanner scanner = new Scanner(System.in);
        System.out.print("Enter vault password: ");
    String userInput = scanner.next();
    String input = userInput.substring("<REDACTED_FLAG>".length(),userInput.length()-1);
    if (vaultDoor.checkPassword(input)) {
        System.out.println("Access granted.");
    } else {
        System.out.println("Access denied!");
    }
    }

    // I came up with a more secure way to check the password without putting
    // the password itself in the source code. I think this is going to be
    // UNHACKABLE!! I hope Dr. Evil agrees...
    //
    // -Minion #8728
    public boolean checkPassword(String password) {
        return password.length() == 32 &&
               password.charAt(0)  == 'd' &&
               password.charAt(29) == '3' &&
               password.charAt(4)  == 'r' &&
               password.charAt(2)  == '5' &&
               password.charAt(23) == 'r' &&
               password.charAt(3)  == 'c' &&
               password.charAt(17) == '4' &&
               password.charAt(1)  == '3' &&
               password.charAt(7)  == 'b' &&
               password.charAt(10) == '_' &&
               password.charAt(5)  == '4' &&
               password.charAt(9)  == '3' &&
               password.charAt(11) == 't' &&
               password.charAt(15) == 'c' &&
               password.charAt(8)  == 'l' &&
               password.charAt(12) == 'H' &&
               password.charAt(20) == 'c' &&
               password.charAt(14) == '_' &&
               password.charAt(6)  == 'm' &&
               password.charAt(24) == '5' &&
               password.charAt(18) == 'r' &&
               password.charAt(13) == '3' &&
               password.charAt(19) == '4' &&
               password.charAt(21) == 'T' &&
               password.charAt(16) == 'H' &&
               password.charAt(27) == 'f' &&
               password.charAt(30) == 'b' &&
               password.charAt(25) == '_' &&
               password.charAt(22) == '3' &&
               password.charAt(28) == '6' &&
               password.charAt(26) == 'f' &&
               password.charAt(31) == '0';
    }
}
```

**Expected:** we see a lot of charAt checks.

### exploitation: Solutions (command 2)

The source code looks like this: In the checkPassword method we see a lot of charAt checks. The && is the logical AND operator. We want to extract the characters and append them in a sorted order. We need to use a number of commandline tools to achieve this. First we grep all the lines with charAt. Next we use cut with a delimmiter of '('. Then we sort numerically. Next we cut again but with a delimiter of "'". Finally, we remove newlines with tr. To get the flag we need to add '<REDACTED_FLAG>' in the

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Vault-door-1]
└─$ grep charAt VaultDoor1.java
               password.charAt(0)  == 'd' &&
               password.charAt(29) == '3' &&
               password.charAt(4)  == 'r' &&
               password.charAt(2)  == '5' &&
               password.charAt(23) == 'r' &&
               password.charAt(3)  == 'c' &&
               password.charAt(17) == '4' &&
               password.charAt(1)  == '3' &&
               password.charAt(7)  == 'b' &&
               password.charAt(10) == '_' &&
               password.charAt(5)  == '4' &&
               password.charAt(9)  == '3' &&
               password.charAt(11) == 't' &&
               password.charAt(15) == 'c' &&
               password.charAt(8)  == 'l' &&
               password.charAt(12) == 'H' &&
               password.charAt(20) == 'c' &&
               password.charAt(14) == '_' &&
               password.charAt(6)  == 'm' &&
               password.charAt(24) == '5' &&
               password.charAt(18) == 'r' &&
               password.charAt(13) == '3' &&
               password.charAt(19) == '4' &&
               password.charAt(21) == 'T' &&
               password.charAt(16) == 'H' &&
               password.charAt(27) == 'f' &&
               password.charAt(30) == 'b' &&
               password.charAt(25) == '_' &&
               password.charAt(22) == '3' &&
               password.charAt(28) == '6' &&
               password.charAt(26) == 'f' &&
               password.charAt(31) == '0';
```

**Expected:** we see a lot of charAt checks.

### exploitation: Solutions (command 3)

The source code looks like this: In the checkPassword method we see a lot of charAt checks. The && is the logical AND operator. We want to extract the characters and append them in a sorted order. We need to use a number of commandline tools to achieve this. First we grep all the lines with charAt. Next we use cut with a delimmiter of '('. Then we sort numerically. Next we cut again but with a delimiter of "'". Finally, we remove newlines with tr. To get the flag we need to add '<REDACTED_FLAG>' in the

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Vault-door-1]
└─$ grep charAt VaultDoor1.java | cut -d '(' -f2
0)  == 'd' &&
29) == '3' &&
4)  == 'r' &&
2)  == '5' &&
23) == 'r' &&
3)  == 'c' &&
17) == '4' &&
1)  == '3' &&
7)  == 'b' &&
10) == '_' &&
5)  == '4' &&
9)  == '3' &&
11) == 't' &&
15) == 'c' &&
8)  == 'l' &&
12) == 'H' &&
20) == 'c' &&
14) == '_' &&
6)  == 'm' &&
24) == '5' &&
18) == 'r' &&
13) == '3' &&
19) == '4' &&
21) == 'T' &&
16) == 'H' &&
27) == 'f' &&
30) == 'b' &&
25) == '_' &&
22) == '3' &&
28) == '6' &&
26) == 'f' &&
31) == '0';
```

**Expected:** we see a lot of charAt checks.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Reverse_Engineering/vault-door-1.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/vault-door-1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
