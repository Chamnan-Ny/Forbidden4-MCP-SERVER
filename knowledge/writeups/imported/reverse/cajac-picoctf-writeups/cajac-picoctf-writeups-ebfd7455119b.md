# vault-door-4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B602382F988591E9`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Reverse_Engineering/vault-door-4.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/vault-door-4.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/71

## Concept

Challenge link: https://learn.cylabacademy.org/library/71

## Objective

Reproduce the documented solution for vault-door-4 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solutions
- Write a Python decoder
- Get the flag

## Tools

python, strings

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/71

**Expected:** Level: Medium
Tags: picoCTF 2019, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MARK E. HAASE

Description:
This vault uses ASCII encoding for the password. 

The source code for this vault is here: VaultDoor4.java

Hints:
1. Use a search engine to find an "ASCII table".
2. You will also need to know the difference between octal, decimal, and hexadecimal numbers.

### exploitation: Solutions

The java source code looks like this: In the checkPassword method we see that flag characters are specified as a combination of decimal, hexadecimal and octal ascii-values as well as character strings.

```java
import java.util.*;

class VaultDoor4 {
    public static void main(String args[]) {
        VaultDoor4 vaultDoor = new VaultDoor4();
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

    // I made myself dizzy converting all of these numbers into different bases,
    // so I just *know* that this vault will be impenetrable. This will make Dr.
    // Evil like me better than all of the other minions--especially Minion
    // #5620--I just know it!
    //
    //  .:::.   .:::.
    // :::::::.:::::::
    // :::::::::::::::
    // ':::::::::::::'
    //   ':::::::::'
    //     ':::::'
    //       ':'
    // -Minion #7781
    public boolean checkPassword(String password) {
        byte[] passBytes = password.getBytes();
        byte[] myBytes = {
            106 , 85  , 53  , 116 , 95  , 52  , 95  , 98  ,
            0x55, 0x6e, 0x43, 0x68, 0x5f, 0x30, 0x66, 0x5f,
            0142, 0131, 0164, 063 , 0163, 0137, 0143, 061 ,
            '9' , '4' , 'f' , '7' , '4' , '5' , '8' , 'e' ,
        };
        for (int i=0; i<32; i++) {
            if (passBytes[i] != myBytes[i]) {
                return false;
            }
        }
        return true;
    }
}
```

**Expected:** we see that flag characters are specified as a combination of decimal, hexadecimal and octal ascii-values as well as character strings.

### exploitation: Write a Python decoder

Python understands hexadecimal numbers out-of-the-box if they are 0x-prefixed. However, octal numbers needs to be 0o-prefixed. So the third row of the myBytes values need to be fixed. Lets write a small python script to re-create the flag

```python
#!/usr/bin/python

myBytes = [106 , 85  , 53  , 116 , 95  , 52  , 95  , 98  ,
           0x55, 0x6e, 0x43, 0x68, 0x5f, 0x30, 0x66, 0x5f,
           0o142, 0o131, 0o164, 0o63 , 0o163, 0o137, 0o143, 0o61 ,
           '9' , '4' , 'f' , '7' , '4' , '5' , '8' , 'e' ]

result = ''
for val in myBytes:
    if isinstance(val, str):
        result += val
    else:
        result += chr(val)

print(f"Flag: <REDACTED_FLAG>")
```

### flag_recovery: Get the flag

Then we run the script to get the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Vault-door-4]
└─$ ./decode.py
Flag: <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Reverse_Engineering/vault-door-4.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/vault-door-4.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
