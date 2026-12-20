---
id: challenge-kgb-messenger-solutions-66d1c6
name: KGB Messenger solutions
description: _MainActivity.java_ When we first open the app we see that it says only runs on Russian devices. Looking at the decompilation, we see we need to change some property. Also the user name should be in the whitelist. If we go look at User in resources, we find: The base64 decoded version of that string is: <REDACTED_FLAG>
category: misc
triggers: [kgb messenger solutions, encoding, unknown, kgb, messenger, solutions]
tools: [jadx]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-obsidian-1e2af6f88a84
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# KGB Messenger solutions

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-1e2af6f88a84.json` (`TECH-55D016FD6644474A`)
**Source validation:** `imported`

## When to use

- KGB Messenger solutions
- encoding
- Unknown

## Steps

### 1. First Flag

_MainActivity.java_ When we first open the app we see that it says only runs on Russian devices. Looking at the decompilation, we see we need to change some property. Also the user name should be in the whitelist. If we go look at User in resources, we find: The base64 decoded version of that string is: <REDACTED_FLAG> Documented artifact: String property = System.getProperty("user.home"); if (property == null || property.isEmpty() || !property.equals("Russia")) a("Integrity Error", "This app can only run on Russian devices.");

**Expected:** we see that it says only runs on Russian devices.

### 2. First Flag (command 2)

_MainActivity.java_ When we first open the app we see that it says only runs on Russian devices. Looking at the decompilation, we see we need to change some property. Also the user name should be in the whitelist. If we go look at User in resources, we find: The base64 decoded version of that string is: <REDACTED_FLAG> Documented artifact: if (str == null || str.isEmpty() || !str.equals(getResources().getString(R.string.User))) a("Integrity Error", "Must be on the user whitelist.");

**Expected:** we see that it says only runs on Russian devices.

### 3. Second Flag

_LoginActivity.java_ codenameduchess 84e343a0486ff05530df6c705c8bb4 search hash on google: "goodjob" (not working), but "guest" works. The second flag is <REDACTED_FLAG>

```bash
class second {

    static String n = "codenameduchess";
    static String o = "guest"; 

    public static void main(String args[]) {

        char[] cArr = {'(', 'W', 'D', ')', 'T', 'P', ':', '#', '?', 'T'};
        cArr[0] = (char) (cArr[0] ^ n.charAt(1));
        cArr[1] = (char) (cArr[1] ^ o.charAt(0));
        cArr[2] = (char) (cArr[2] ^ o.charAt(4));
        cArr[3] = (char) (cArr[3] ^ n.charAt(4));
        cArr[4] = (char) (cArr[4] ^ n.charAt(7));
        cArr[5] = (char) (cArr[5] ^ n.charAt(0));
        cArr[6] = (char) (cArr[6] ^ o.charAt(2));
        cArr[7] = (char) (cArr[7] ^ o.charAt(3));
        cArr[8] = (char) (cArr[8] ^ n.charAt(6));
        cArr[9] = (char) (cArr[9] ^ n.charAt(8));
        System.out.println("<REDACTED_FLAG>");

    }   
}
```

### 4. Third Flag

_MessengerActivity.java_ There were several things that needed to be reversed. I first decompiled the activity using jadx, and then reversed the code. The first method could easily be reversed, but the second method was irreversible due to an XOR that resulted in no trace of the original data being left. Therefore as you can see, I have put it up against 256 standard ASCII characters. Despite the brute force, there were letters that were completely obliterated due to an XOR with themselves (when Documented artifact: public class Third { static String p = "V@]EAASB\u0012WZF\u0012e,a$7(&am2(3.\u0003"; static String r = "\u0000dslp}oQ\u0000 dks$|M\u0000h +AYQg\u0000P*!M$gQ\u0000"; private static String a(String str) { char[] charArray = str.toCharArray(); for (int i = 0; i > (k%8)) )) { System.out.print((char) j); flag = 1; break; } } if(flag == 0) Sy

## Placeholders to review

`REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
