# Safe Opener

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2071CA4EA2ECBB6D`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Reverse_Engineering/Safe_Opener.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/Safe_Opener.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/294

## Concept

Challenge link: https://learn.cylabacademy.org/library/294

## Objective

Reproduce the documented solution for Safe Opener and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)

## Tools

cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/294

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MUBARAK MIKAIL

Description:
Can you open this safe?

I forgot the key to my safe but this program is supposed to help me with retrieving the lost key. 
Can you help me unlock my safe?

Put the password you recover into the picoCTF flag format like:
<REDACTED_FLAG>

Hints:
(None)

### exploitation: Solution

Let's start by looking at the Java source code In the main function we see a Base64.Encoder initialized and in the OpenSafe function we see an encodedkey that looks like a base64 encoded password: <REDACTED_SECRET> I used CyberChef's 'From Base64' recipe) to decode the password. If you prefer a commandline tool instead of CyberChef, we can decode with base64 -d Finally, follow the instructions in the challenge description to create the flag. For additional information, please

```java
import java.io.*;
import java.util.*;  
public class SafeOpener {
    public static void main(String args[]) throws IOException {
        BufferedReader keyboard = new BufferedReader(new InputStreamReader(System.in));
        Base64.Encoder encoder = Base64.getEncoder();
        String encodedkey = "";
        String key = "";
        int i = 0;
        boolean isOpen;
        

        while (i < 3) {
            System.out.print("Enter password for the safe: ");
            key = keyboard.readLine();

            encodedkey = encoder.encodeToString(key.getBytes());
            System.out.println(encodedkey);
              
            isOpen = openSafe(encodedkey);
            if (!isOpen) {
                System.out.println("You have  " + (2 - i) + " attempt(s) left");
                i++;
                continue;
            }
            break;
        }
    }
    
    public static boolean openSafe(String password) {
        String encodedkey = "cGwzYXMzX2wzdF9tM18xbnQwX3RoM19zYWYz";
        
        if (password.equals(encodedkey)) {
            System.out.println("Sesame open");
            return true;
        }
        else {
            System.out.println("Password is incorrect\n");
            return false;
        }
    }
}
```

**Expected:** we see a Base64.

### exploitation: Solution (command 2)

Let's start by looking at the Java source code In the main function we see a Base64.Encoder initialized and in the OpenSafe function we see an encodedkey that looks like a base64 encoded password: <REDACTED_SECRET> I used CyberChef's 'From Base64' recipe) to decode the password. If you prefer a commandline tool instead of CyberChef, we can decode with base64 -d Finally, follow the instructions in the challenge description to create the flag. For additional information, please

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Reverse_Engineering/Safe_Opener]
└─$ echo 'cGwzYXMzX2wzdF9tM18xbnQwX3RoM19zYWYz' | base64 -d
plf3
```

**Expected:** we see a Base64.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Reverse_Engineering/Safe_Opener.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/Safe_Opener.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
