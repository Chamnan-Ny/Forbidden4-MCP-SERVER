# vault-door-3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-52F7692DD3B63E08`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Reverse_Engineering/vault-door-3.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/vault-door-3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/60

## Concept

Challenge link: https://learn.cylabacademy.org/library/60

## Objective

Reproduce the documented solution for vault-door-3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solutions
- Solutions (command 2)
- Solutions (command 3)
- Write a Python decoder
- Get the flag

## Tools

python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/60

**Expected:** Level: Medium
Tags: picoCTF 2019, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MARK E. HAASE

Description:
This vault uses for-loops and byte arrays. 

The source code for this vault is here: VaultDoor3.java

Hints:
1. Make a table that contains each value of the loop variables and the corresponding buffer index that it writes to.

### exploitation: Solutions

The source code looks like this: In the checkPassword method we see that flag characters are scrambled out of order. Let's write a small python script to re-create the flag. Then we run the script to get the flag. For additional information, please see the references below.

```java
import java.util.*;

class VaultDoor3 {
    public static void main(String args[]) {
        VaultDoor3 vaultDoor = new VaultDoor3();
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

    // Our security monitoring team has noticed some intrusions on some of the
    // less secure doors. Dr. Evil has asked me specifically to build a stronger
    // vault door to protect his Doomsday plans. I just *know* this door will
    // keep all of those nosy agents out of our business. Mwa ha!
    //
    // -Minion #2671
    public boolean checkPassword(String password) {
        if (password.length() != 32) {
            return false;
        }
        char[] buffer = new char[32];
        int i;
        for (i=0; i=17; i-=2) {
            buffer[i] = password.charAt(i);
        }
        String s = new String(buffer);
        return s.equals("jU5t_a_sna_3lpm13g34c_u_4_m3rf48");
    }
}
```

**Expected:** we see that flag characters are scrambled out of order.

### exploitation: Solutions (command 2)

The source code looks like this: In the checkPassword method we see that flag characters are scrambled out of order. Let's write a small python script to re-create the flag. Then we run the script to get the flag. For additional information, please see the references below.

```python
#!/usr/bin/python

password = <REDACTED_SECRET>"--------------------------------")
buffer = "jU5t_a_sna_3lpm13g34c_u_4_m3rf48"

for i in range(0, 8):
    password[i] = buffer[i]

for i in range(8, 16):
    password[23-i] = buffer[i]

for i in range(16, 32, 2):
    password[46-i] = buffer[i]

for i in range(31, 16, -2):
    password[i] = buffer[i]

flag = ''.join(password)
print(f"Flag: <REDACTED_FLAG>")
```

**Expected:** we see that flag characters are scrambled out of order.

### exploitation: Solutions (command 3)

The source code looks like this: In the checkPassword method we see that flag characters are scrambled out of order. Let's write a small python script to re-create the flag. Then we run the script to get the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Vault-door-3]
└─$ ./decode.py
Flag: <REDACTED_FLAG>
```

**Expected:** we see that flag characters are scrambled out of order.

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/77

**Expected:** Level: Medium
Tags: picoCTF 2019, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MARK E. HAASE

Description:
In the last challenge, you mastered octal (base 8), decimal (base 10), and hexadecimal (base 16) numbers, 
but this vault door uses a different change of base as well as URL encoding! 
 
The source code for this vault is here: VaultDoor5.java

Hints:
1. You may find an encoder/decoder tool helpful, such as https://encoding.tools/
2. Read the wikipedia articles on URL encoding and base 64 encoding to understand how they work and what the results look like.

### exploitation: Solutions

The java source code looks like this: In the checkPassword method we see that flag characters are both URL-encoded and Base64 encoded.

```java
import java.net.URLDecoder;
import java.util.*;

class VaultDoor5 {
    public static void main(String args[]) {
        VaultDoor5 vaultDoor = new VaultDoor5();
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

    // Minion #7781 used base 8 and base 16, but this is base 64, which is
    // like... eight times stronger, right? Riiigghtt? Well that's what my twin
    // brother Minion #2415 says, anyway.
    //
    // -Minion #2414
    public String base64Encode(byte[] input) {
        return Base64.getEncoder().encodeToString(input);
    }

    // URL encoding is meant for web pages, so any double agent spies who steal
    // our source code will think this is a web site or something, defintely not
    // vault door! Oh wait, should I have not said that in a source code
    // comment?
    //
    // -Minion #2415
    public String urlEncode(byte[] input) {
        StringBuffer buf = new StringBuffer();
        for (int i=0; i<input.length; i++) {
            buf.append(String.format("%%%2x", input[i]));
        }
        return buf.toString();
    }

    public boolean checkPassword(String password) {
        String urlEncoded = urlEncode(password.getBytes());
        String base64Encoded = base64Encode(urlEncoded.getBytes());
        String expected = "JTYzJTMwJTZlJTc2JTMzJTcyJTc0JTMxJTZlJTY3JTVm"
                        + "JTY2JTcyJTMwJTZkJTVmJTYyJTYxJTM1JTY1JTVmJTM2"
                        + "JTM0JTVmJTY0JTYyJTM2JTM5JTM0JTM2JTYyJTYx";
        return base64Encoded.equals(expected);
    }
}
```

**Expected:** we see that flag characters are both URL-encoded and Base64 encoded.

### exploitation: Write a Python decoder

Let's write a small python script to re-create the flag.

```python
#!/usr/bin/python

from base64 import b64decode
from urllib.parse import unquote

expected = "JTYzJTMwJTZlJTc2JTMzJTcyJTc0JTMxJTZlJTY3JTVm" + "JTY2JTcyJTMwJTZkJTVmJTYyJTYxJTM1JTY1JTVmJTM2" + "JTM0JTVmJTY0JTYyJTM2JTM5JTM0JTM2JTYyJTYx"

result = unquote(b64decode(expected).decode())

print(f"Flag: <REDACTED_FLAG>")
```

### flag_recovery: Get the flag

Then we run the script to get the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Vault-door-5]
└─$ ./decode.py
Flag: <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Reverse_Engineering/vault-door-3.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/vault-door-3.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/vault-door-5.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
