# KGB Messenger solutions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-55D016FD6644474A`
> Repository: jesusgavancho/obsidian
> Original path: labs/mobile/kgb.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/kgb.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

_MainActivity.java_ When we first open the app we see that it says only runs on Russian devices. Looking at the decompilation, we see we need to change some property. Also the user name should be in the whitelist. If we go look at User in resources, we find: The base64 decoded version of that string is: <REDACTED_FLAG>

## Concept

_MainActivity.java_ When we first open the app we see that it says only runs on Russian devices. Looking at the decompilation, we see we need to change some property. Also the user name should be in the whitelist. If we go look at User in resources, we find: The base64 decoded version of that string is: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for KGB Messenger solutions and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- First Flag
- First Flag (command 2)
- Second Flag
- Third Flag

## Tools

jadx

## Phases

### flag_recovery: First Flag

_MainActivity.java_ When we first open the app we see that it says only runs on Russian devices. Looking at the decompilation, we see we need to change some property. Also the user name should be in the whitelist. If we go look at User in resources, we find: The base64 decoded version of that string is: <REDACTED_FLAG>

Documented artifact:
String property = System.getProperty("user.home");
if (property == null || property.isEmpty() || !property.equals("Russia"))
    a("Integrity Error", "This app can only run on Russian devices.");

**Expected:** we see that it says only runs on Russian devices.

### flag_recovery: First Flag (command 2)

_MainActivity.java_ When we first open the app we see that it says only runs on Russian devices. Looking at the decompilation, we see we need to change some property. Also the user name should be in the whitelist. If we go look at User in resources, we find: The base64 decoded version of that string is: <REDACTED_FLAG>

Documented artifact:
if (str == null || str.isEmpty() || !str.equals(getResources().getString(R.string.User)))
    a("Integrity Error", "Must be on the user whitelist.");

**Expected:** we see that it says only runs on Russian devices.

### flag_recovery: Second Flag

_LoginActivity.java_ codenameduchess 84e343a0486ff05530df6c705c8bb4 search hash on google: "goodjob" (not working), but "guest" works. The second flag is <REDACTED_FLAG>

```text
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

### flag_recovery: Third Flag

_MessengerActivity.java_ There were several things that needed to be reversed. I first decompiled the activity using jadx, and then reversed the code. The first method could easily be reversed, but the second method was irreversible due to an XOR that resulted in no trace of the original data being left. Therefore as you can see, I have put it up against 256 standard ASCII characters. Despite the brute force, there were letters that were completely obliterated due to an XOR with themselves (when

Documented artifact:
public class Third {

	static String p = "V@]EAASB\u0012WZF\u0012e,a$7(&am2(3.\u0003";
	static String r = "\u0000dslp}oQ\u0000 dks$|M\u0000h +AYQg\u0000P*!M$gQ\u0000";

	private static String a(String str) {
        
		char[] charArray = str.toCharArray();
        
		for (int i = 0; i > (k%8))  )) {
					System.out.print((char) j);
					flag = 1;
					break;
				}

			}
			
			if(flag == 0) Sy

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `labs/mobile/kgb.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/kgb.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
