# vault-door-training

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-322D1021C0350433`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Reverse_Engineering/vault-door-training.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/vault-door-training.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/7

## Concept

Challenge link: https://learn.cylabacademy.org/library/7

## Objective

Reproduce the documented solution for vault-door-training and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solutions

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/7

**Expected:** Level: Easy
Tags: picoCTF 2019, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MARK E. HAASE

Description:
Your mission is to enter Dr. Evil's laboratory and retrieve the blueprints for his Doomsday Project. 
The laboratory is protected by a series of locked vault doors. Each door is controlled by a computer 
and requires a password to open. Unfortunately, our undercover agents have not been able to obtain 
the secret passwords for the vault doors, but one of our junior agents obtained the source code for 
each vault's computer! You will need to read the source code for each level to figure out what the 
password is for that vault door. As a warmup, we have created a replica vault in our training facility. 

The source code for the training vault is here: VaultDoorTraining.java

Hints:
1. The password is revealed in the program's source code.

### exploitation: Solutions

The source code looks like this: We see that a substring of the userInput is extracted and later compared with the password using equals in the checkPassword method where most of the flag is visible in plain text. All we need to do is to add <REDACTED_FLAG> to the password string shown. For additional information, please see the references below.

```java
import java.util.*;

class VaultDoorTraining {
    public static void main(String args[]) {
        VaultDoorTraining vaultDoor = new VaultDoorTraining();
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

    // The password is below. Is it safe to put the password in the source code?
    // What if somebody stole our source code? Then they would know what our
    // password is. Hmm... I will think of some ways to improve the security
    // on the other doors.
    //
    // -Minion #9567
    public boolean checkPassword(String password) {
        return password.equals("w4rm1ng_Up_w1tH_jAv4_eec0716b713");
    }
}
```

**Expected:** We see that a substring of the userInput is extracted and later compared with the password using equals in the checkPassword method where most of the flag is visible in plain text.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Reverse_Engineering/vault-door-training.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/vault-door-training.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
