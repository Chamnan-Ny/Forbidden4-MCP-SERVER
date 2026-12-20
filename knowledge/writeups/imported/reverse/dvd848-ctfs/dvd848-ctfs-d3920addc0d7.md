# Dungeon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3AAB6BC366F8206`
> Repository: Dvd848/CTFs
> Original path: 2024_BSidesTLV/Dungeon.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_BSidesTLV/Dungeon.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `android_reversing`
**Platform:** 2024 BSidesTLV
**Difficulty:** 

## Description

Enter the Dungeon to find the Pixelated Flag! It has been broken to 3 pieces, can you find them all? A ZIP file was attached.

## Concept

Enter the Dungeon to find the Pixelated Flag! It has been broken to 3 pieces, can you find them all? A ZIP file was attached.

## Objective

Reproduce the documented solution for Dungeon and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

strings, file

## Phases

### exploitation: Solution

We unzip the archive and find out that it's the source code for an open source game: The README gives us the original code, we can download it and compare the contents of both parent folders to see if our copy was modified. Here are the interesting diffs: In addition, items.png was modified to include the string "P4N7". We can collect the strings from items.png, SkeletonKey.java and journal.properties and combine them to create the decryption key according to the inline hint: items + journal + k

```bash
┌──(user@kali)-[/media/sf_CTFs/bsides/Dungeon]
└─$ diff -qr Dungeon shattered-pixel-dungeon-master | grep differ
Files Dungeon/build.gradle and shattered-pixel-dungeon-master/build.gradle differ
Files Dungeon/core/src/main/assets/messages/journal/journal.properties and shattered-pixel-dungeon-master/core/src/main/assets/messages/journal/journal.properties differ
Files Dungeon/core/src/main/assets/sprites/items.png and shattered-pixel-dungeon-master/core/src/main/assets/sprites/items.png differ
Files Dungeon/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/Dungeon.java and shattered-pixel-dungeon-master/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/Dungeon.java differ
Files Dungeon/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/items/keys/SkeletonKey.java and shattered-pixel-dungeon-master/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/items/keys/SkeletonKey.java differ
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/bsides/Dungeon]
└─$ cat Dungeon/README.md| head
# Shattered Pixel Dungeon

[Shattered Pixel Dungeon](https://shatteredpixel.com/shatteredpd/) is an open-source traditional roguelike dungeon crawler with randomized levels and enemies, and hundreds of items to collect and use. It's based on the [source code of Pixel Dungeon](https://github.com/00-Evan/pixel-dungeon-gradle), by [Watabou](https://www.watabou.ru).

Shattered Pixel Dungeon currently compiles for Android, iOS, and Desktop platforms.
...
┌──(user@kali)-[/media/sf_CTFs/bsides/Dungeon]
└─$ javac Dungeon.java && java Dungeon
Decrypted: c0de_pL4_r3pea7

### exploitation: Solution (command 2)

We unzip the archive and find out that it's the source code for an open source game: The README gives us the original code, we can download it and compare the contents of both parent folders to see if our copy was modified. Here are the interesting diffs: In addition, items.png was modified to include the string "P4N7". We can collect the strings from items.png, SkeletonKey.java and journal.properties and combine them to create the decryption key according to the inline hint: items + journal + k

```bash
┌──(user@kali)-[/media/sf_CTFs/bsides/Dungeon]
└─$ diff shattered-pixel-dungeon-master/core/src/main/assets/messages/journal/journal.properties Dungeon/core/src/main/assets/messages/journal/journal.properties
8,9c8,9

>
public static String customDecrypt(char[] encText, String key) {
StringBuilder result = new StringBuilder();
int keyIndex = 0;
int keyLength = key.length();
>
for (int i = 0; i 
return result.toString();
}
>
public static void main(String[] args) {
char[] encText = {'3', '', '*', 'b', '/', 'K', 'h', '\\', 'Ñ', 'b', ')', 'b', '8', 'S', '/', ''};
String ky = "items + journal + key";
>
String decryptedText = customDecrypt(encText, ky);
System.out.println("Decrypted: " + decryptedText);
}
>
>

┌──(user@kali)-[/media/sf_CTFs/bsides/Dungeon]
└─$ diff shattered-pixel-dungeon-master/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/items/keys/SkeletonKey.java Dungeon/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/items/keys/SkeletonKey.java
36c36,38

private static String k3 = "U1ci";
>
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/bsides/Dungeon]
└─$ cat Dungeon/README.md| head
# Shattered Pixel Dungeon

[Shattered Pixel Dungeon](https://shatteredpixel.com/shatteredpd/) is an open-source traditional roguelike dungeon crawler with randomized levels and enemies, and hundreds of items to collect and use. It's based on the [source code of Pixel Dungeon](https://github.com/00-Evan/pixel-dungeon-gradle), by [Watabou](https://www.watabou.ru).

Shattered Pixel Dungeon currently compiles for Android, iOS, and Desktop platforms.
...
┌──(user@kali)-[/media/sf_CTFs/bsides/Dungeon]
└─$ javac Dungeon.java && java Dungeon
Decrypted: c0de_pL4_r3pea7

### exploitation: Solution (command 3)

We unzip the archive and find out that it's the source code for an open source game: The README gives us the original code, we can download it and compare the contents of both parent folders to see if our copy was modified. Here are the interesting diffs: In addition, items.png was modified to include the string "P4N7". We can collect the strings from items.png, SkeletonKey.java and journal.properties and combine them to create the decryption key according to the inline hint: items + journal + k

```java
public class Dungeon {

    public static String customDecrypt(char[] encText, String key) {
        StringBuilder result = new StringBuilder();
        int keyIndex = 0;
        int keyLength = key.length();

        for (int i = 0; i < encText.length; i++) {
            char encChar = encText[i];
            int k = key.charAt(keyIndex);
            char decChar = (char) (((encChar - i) ^ k) - i % 256);
            result.append(decChar);
            keyIndex = (keyIndex + 1) % keyLength;
        }

        return result.toString();
    }

    public static void main(String[] args) {
        char[] encText = {'3', '', '*', 'b', '/', 'K', 'h', '\\', 'Ñ', 'b', ')', 'b', '8', 'S', '/', ''};
		String ky = "P4N7H30nU1ci";

        String decryptedText = customDecrypt(encText, ky);
        System.out.println("Decrypted: " + decryptedText);
	}
}
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/bsides/Dungeon]
└─$ cat Dungeon/README.md| head
# Shattered Pixel Dungeon

[Shattered Pixel Dungeon](https://shatteredpixel.com/shatteredpd/) is an open-source traditional roguelike dungeon crawler with randomized levels and enemies, and hundreds of items to collect and use. It's based on the [source code of Pixel Dungeon](https://github.com/00-Evan/pixel-dungeon-gradle), by [Watabou](https://www.watabou.ru).

Shattered Pixel Dungeon currently compiles for Android, iOS, and Desktop platforms.
...
┌──(user@kali)-[/media/sf_CTFs/bsides/Dungeon]
└─$ javac Dungeon.java && java Dungeon
Decrypted: c0de_pL4_r3pea7

## Source

- Repository: `Dvd848/CTFs`
- Path: `2024_BSidesTLV/Dungeon.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_BSidesTLV/Dungeon.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
