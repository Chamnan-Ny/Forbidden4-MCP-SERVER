# CryptoMessenger

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-81B7B4C0377900FD`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: mobile/crypto-messenger/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/mobile/crypto-messenger/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

A suspicious Android messaging app has been intercepted. It uses custom encryption for its communications. Reverse engineer the APK to recover the hidden flag.

## Concept

A suspicious Android messaging app has been intercepted. It uses custom encryption for its communications. Reverse engineer the APK to recover the hidden flag.

## Objective

Reproduce the documented solution for CryptoMessenger and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1.1 APK ni decompile qilish
- 1.2 AndroidManifest.xml ni tahlil qilish
- 1.3 SecretChatActivity source codini o'qish
- 1.4 API Key ni topish

## Tools

python, strings, ghidra, ida, jadx

## Phases

### analysis: 1.1 APK ni decompile qilish

Birinchi qadam — APK ni decompile qilib, source kodini o'qish. Buning uchun JADX toolidan foydalanamiz:

```bash
jadx CryptoMessenger.apk -d output/
```

### analysis: 1.2 AndroidManifest.xml ni tahlil qilish

Har doim birinchi qarab chiqadigan fayl — AndroidManifest.xml. Bu faylda ilovaning barcha komponentlari ro'yxatga olingan. [!IMPORTANT] SecretChatActivity exported="true" va deep link qabul qiladi: msgr://chat/secret. Bu juda qiziqarli!

Documented artifact:

### exploitation: 1.3 SecretChatActivity source codini o'qish

JADX orqali SecretChatActivity.java ni ochsak, quyidagilarni ko'ramiz: Xulosa: Deep link k parametr talab qiladi. Bu parametr native c() funksiyasi orqali tekshiriladi. To'g'ri key bilan b() funksiyasi maxfiy xabarni qaytaradi.

```java
public class SecretChatActivity extends AppCompatActivity {
    public native String a(byte[] d);
    public native byte[] b();
    public native int c(String k);

    protected void onCreate(Bundle savedInstanceState) {
        // ...
        Uri uri = getIntent().getData();
        String k = uri.getQueryParameter("k");
        
        int r = c(k);    // "k" parametrni tekshiradi
        if (r != 1) {
            // Access Denied
            return;
        }
        
        byte[] enc = b();      // Shifrlangan data oladi
        String decoded = a(enc); // Decode qiladi
        // Base64 ga encode qilib ko'rsatadi
    }
}
```

### analysis: 1.4 API Key ni topish

Endi savollar: bu k parametrga qanday qiymat berish kerak? strings.xml faylini ko'rib chiqamiz: build_id — oddiy ko'rinishda build identifikatori, lekin aslida Base64 ga o'xshaydi! Decode qilib ko'ramiz: Natija: Bu bizning API key!

Documented artifact:
Y1I3bVg5cEwya1E0

**Expected:** cR7mX9pL2kQ4

### analysis: 1.4 API Key ni topish (command 2)

Endi savollar: bu k parametrga qanday qiymat berish kerak? strings.xml faylini ko'rib chiqamiz: build_id — oddiy ko'rinishda build identifikatori, lekin aslida Base64 ga o'xshaydi! Decode qilib ko'ramiz: Natija: Bu bizning API key!

```bash
echo "Y1I3bVg5cEwya1E0" | base64 -d
```

**Expected:** cR7mX9pL2kQ4

### analysis: 2.2 Natija

Agar API key to'g'ri bo'lsa, ekranda "Channel Unlocked" yozuvi va quyidagi Base64 string chiqadi: Bu Base64 encoded flag! Decode qilamiz: Natija:

Documented artifact:
Q0hDe2QzM3BfbDFua19jaDQxbl90MF9uNHQxdjNfcjN2M3JzM30=

### analysis: 2.2 Natija (command 2)

Agar API key to'g'ri bo'lsa, ekranda "Channel Unlocked" yozuvi va quyidagi Base64 string chiqadi: Bu Base64 encoded flag! Decode qilamiz: Natija:

```bash
echo "Q0hDe2QzM3BfbDFua19jaDQxbl90MF9uNHQxdjNfcjN2M3JzM30=" | base64 -d
```

### analysis: 2.2 Natija (command 3)

Agar API key to'g'ri bo'lsa, ekranda "Channel Unlocked" yozuvi va quyidagi Base64 string chiqadi: Bu Base64 encoded flag! Decode qilamiz: Natija:

Documented artifact:
<REDACTED_FLAG>

### analysis: 3.3 XOR kalitlarini topish

Ghidra da .rodata seksiyasidan quyidagi ma'lumotlarni topamiz: Shifrlangan segmentlar:

Documented artifact:
_x0 = [0x9a, 0x3c, 0x71, 0xf2, 0x58, 0xe1, 0x0b, 0xd7]  (8 bytes)
_x1 = [0xab, 0x0f, 0x42, 0xc1, 0x6b, 0xd2, 0x38, 0xe4]  (8 bytes)

### analysis: 3.3 XOR kalitlarini topish (command 2)

Ghidra da .rodata seksiyasidan quyidagi ma'lumotlarni topamiz: Shifrlangan segmentlar:

Documented artifact:
_d0 = [0xd9, 0x74, 0x32, 0x89]  →  XOR _x0[0:4]
_d1 = [0x3c, 0xd2, 0x38, 0xa7]  →  XOR _x0[4:8]
_d2 = [0xf4, 0x63, 0x73, 0xaf]  →  XOR _x1[0:4]
...va hokazo

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `mobile/crypto-messenger/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/mobile/crypto-messenger/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
