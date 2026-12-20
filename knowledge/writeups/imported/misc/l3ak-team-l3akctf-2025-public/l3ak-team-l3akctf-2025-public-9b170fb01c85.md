# root detection bypass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F5C760D7E599C83F`
> Repository: L3AK-TEAM/L3akCTF-2025-public
> Original path: mobile/Androbro/solution/writeup.md
> Source: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/mobile/Androbro/solution/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** L 3 AkCTF 2025 Public
**Difficulty:** 

## Description

Public l 3 akctf 2025 public write-up for root detection bypass.

## Concept

Public l 3 akctf 2025 public write-up for root detection bypass.

## Objective

Reproduce the documented solution for root detection bypass and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

frida

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
apktool d Androbro.apk --use-aapt2
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
.method public static isRooted()Z
    .locals 6

    const/4 v0, 0x0

    return v0
.end method

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
adb shell am broadcast -a THE_TRIGER
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
adb shell am broadcast -a THE_UNLOCKER --es key 6a209693a9acaf10dcd2e425bab62a5e48698b7fc3
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
frida-dexdump -U -f com.defensys.androbro
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```java
public class FlagChecker {
    private static final String BASE64_ENCRYPTED_FLAG = "LbkzN+Zr+k6klBtEh0jWnGX6zjTPXXTCztliM8++ENqdkWdyT5nkPn3yQ2YCXh9oBpvd9ab7AKS2JJ2i5YBj+Q==";
    private static final String BASE64_IV = "Z4drGE7JIeRhwjFxxw4kcA==";
    private static final String BASE64_KEY = "QZrwuDw4+lFrKFRvznVl3A==";

    private static String decryptFlag() {
        try {
            byte[] decode = Base64.decode(BASE64_KEY, 0);
            byte[] decode2 = Base64.decode(BASE64_IV, 0);
            byte[] decode3 = Base64.decode(BASE64_ENCRYPTED_FLAG, 0);
            Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
            cipher.init(2, new SecretKeySpec(decode, "AES"), new IvParameterSpec(decode2));
            return new String(cipher.doFinal(decode3), StandardCharsets.UTF_8);
        } catch (Exception e) {
            e.printStackTrace();
            return null;
        }
    }

    public static boolean checkFlag(String str) {
        String decryptFlag = decryptFlag();
        return decryptFlag != null && decryptFlag.equals(str);
    }
}
```

## Source

- Repository: `L3AK-TEAM/L3akCTF-2025-public`
- Path: `mobile/Androbro/solution/writeup.md`
- Commit: `74f9e7c5868af009e76839ef874aa7746c4d145d`
- URL: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/mobile/Androbro/solution/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
