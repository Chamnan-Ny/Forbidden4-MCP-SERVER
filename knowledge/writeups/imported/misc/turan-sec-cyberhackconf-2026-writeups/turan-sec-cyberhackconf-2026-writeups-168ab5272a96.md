# PingPong

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-31DE11B242876BBF`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: mobile/pingpong/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/mobile/pingpong/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

A suspicious Android application called PingPong has been intercepted. It appears to communicate with a remote server, but all credentials and endpoints are hidden inside the app. Reverse engineer the application, uncover the hidden secrets, and exploit the backend API to retrieve the flag. Server: http://:8080

## Concept

A suspicious Android application called PingPong has been intercepted. It appears to communicate with a remote server, but all credentials and endpoints are hidden inside the app. Reverse engineer the application, uncover the hidden secrets, and exploit the backend API to retrieve the flag. Server: http://:8080

## Objective

Reproduce the documented solution for PingPong and recover the flag.

## Prerequisites

- Install: sudo apt install jadx apktool adb sqlite3 python3; pip3 install requests

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Challenge Overview
- 3.1 Unpack the APK
- 3.1 Unpack the APK (command 2)
- 3.1 Unpack the APK (command 3)

## Tools

burpsuite, curl, python, strings, file, ghidra, jadx

## Phases

### analysis: 1. Challenge Overview

Players receive: PingPong.apk — Android application (142 KB) Server address: http://:8080 The flag is split in two: Part 1 — hidden inside the APK, encrypted in assets/chain.dat, decrypted by the native library at runtime Part 2 — served by the backend API admin-only endpoint, path hidden in the native library The intended solution chains four independent discoveries from APK RE into three web vulnerabilities:

**Expected:** RE .so → pubkey → JWT Confusion → SQLi → IDOR → admin login → flag

### analysis: 3.1 Unpack the APK

An APK is a ZIP archive. Unpack it to inspect raw contents: Key files found: Check chain.dat: Check splash.png:

```bash
unzip PingPong.apk -d pingpong_raw
ls -lR pingpong_raw/
```

### analysis: 3.1 Unpack the APK (command 2)

An APK is a ZIP archive. Unpack it to inspect raw contents: Key files found: Check chain.dat: Check splash.png:

Documented artifact:
pingpong_raw/
├── AndroidManifest.xml
├── classes.dex                          ← compiled Java bytecode
├── assets/
│   ├── chain.dat                        ← 91-byte encrypted blob  ★
│   └── splash.png                       ← 256×256 PNG, suspicious  ★
├── lib/
│   ├── arm64-v8a/libpingpong.so         ← native library  ★
│   ├── armeabi-v7a/libpingpong.so
│   └── x86_64/libpingpong.so
└── res/
    └── ...

### analysis: 3.1 Unpack the APK (command 3)

An APK is a ZIP archive. Unpack it to inspect raw contents: Key files found: Check chain.dat: Check splash.png:

```bash
file assets/chain.dat
# assets/chain.dat: data   ← encrypted, not plaintext
xxd assets/chain.dat | head -4
# 00000000: 7bef b0f8 0caa b3c7 4f7e 5584 ...  ← random bytes
wc -c assets/chain.dat
# 91 assets/chain.dat
```

### analysis: 3.2 Java Decompilation — jadx

Output structure: Note on obfuscation: The APK contains ~50 Java classes spread across crypto/, net/, auth/, store/, and util/ packages. Most are dummy decoys. Focus on the classes listed with ★.

```bash
jadx PingPong.apk -d pingpong_jadx
ls pingpong_jadx/sources/com/chc/pingpong/
```

**Expected:** Output structure: Note on obfuscation: The APK contains ~50 Java classes spread across crypto/, net/, auth/, store/, and util/ packages.

### analysis: 3.2 Java Decompilation — jadx (command 2)

Output structure: Note on obfuscation: The APK contains ~50 Java classes spread across crypto/, net/, auth/, store/, and util/ packages. Most are dummy decoys. Focus on the classes listed with ★.

Documented artifact:
com/chc/pingpong/
├── MainActivity.java
├── SettingsActivity.java
├── config/
│   ├── AuthPolicy.java         ★
│   ├── ChainConfig.java        ★
│   └── ... (many dummy classes)
├── crypto/
│   ├── FlagDecryptor.java      ← DECOY (returns troll message)
│   └── ...
├── db/
│   └── DatabaseHelper.java     ★
├── engine/
│   └── ChainManager.java       ★
└── ... (~50 total Java files, most are dummies)

**Expected:** Output structure: Note on obfuscation: The APK contains ~50 Java classes spread across crypto/, net/, auth/, store/, and util/ packages.

### analysis: DatabaseHelper.java (decompiled)

The password is deliberately split. Look at the two referenced classes:

```java
package com.chc.pingpong.db;

import android.database.sqlite.SQLiteDatabase;
import android.database.sqlite.SQLiteOpenHelper;
import com.chc.pingpong.config.AuthPolicy;
import com.chc.pingpong.config.ChainConfig;
import java.security.SecureRandom;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.PBEKeySpec;

public class DatabaseHelper extends SQLiteOpenHelper {
    private static final String DB_NAME = "users.db";
    private static final int DB_VERSION = 1;

    @Override
    public void onCreate(SQLiteDatabase db) {
        db.execSQL("CREATE TABLE users (" +
                   "id INTEGER PRIMARY KEY, " +
                   "username TEXT NOT NULL, " +
                   "password TEXT, " +
                   "role TEXT NOT NULL)");

        // Guest password assembled from two separate classes
        String guestPlain = ChainConfig.getApiPrefix() + AuthPolicy.getApiSuffix();
        String guestHash  = hashPassword(guestPlain);

        db.execSQL("INSERT INTO users VALUES (1, 'guest', '" + guestHash + "', 'guest')");
        db.execSQL("INSERT INTO users VALUES (2, 'flag',  NULL, 'user')");   // ← role=user
        db.execSQL("INSERT INTO users VALUES (3, 'admin', NULL, 'admin')");  // ← role=admin
    }

    private static String hashPassword(String password) {
        try {
            byte[] salt = new byte[32];
            new SecureRandom().nextBytes(salt);
            PBEKeySpec spec = new PBEKeySpec(password.toCharArray(), salt, 600000, 512);
            SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256");
            byte[] hash = skf.generateSecret(spec).getEncoded();
            // format: "pbkdf2:600000::"
            ...
        }
    }
}
```

### analysis: AuthPolicy.java (decompiled)

Concatenate: This is the guest password for the backend API.

```java
package com.chc.pingpong.config;

public class AuthPolicy {
    public static String getApiSuffix() {
        return "@2024!";
    }
    // ... other methods (decoys)
}
```

### analysis: AuthPolicy.java (decompiled) (command 2)

Concatenate: This is the guest password for the backend API.

Documented artifact:
"Gu3st" + "@2024!" = "Gu3st@2024!"

### analysis: 4.1 Loading libpingpong.so in Ghidra

JNI exports visible in the Symbol Tree:

Documented artifact:
1. Open Ghidra → New Project → Import File → lib/arm64-v8a/libpingpong.so
2. Language: AARCH64:LE:64:v8A
3. Auto-analyze: YES (accept defaults)
4. Window → Defined Strings  → look for anything interesting
5. Window → Symbol Tree → Functions → start at JNI exports

### analysis: 4.1 Loading libpingpong.so in Ghidra (command 2)

JNI exports visible in the Symbol Tree:

Documented artifact:
Java_com_chc_pingpong_engine_ChainManager_nativePing
Java_com_chc_pingpong_engine_ChainManager_nativePong
Java_com_chc_pingpong_engine_ChainManager_startChainWithState
Java_com_chc_pingpong_engine_ChainManager_nativeGetSeed
... (7 total JNI functions)

### analysis: 4.2 Finding XOR-Encoded Blobs in .rodata

In the .rodata section (read-only data), search for suspicious byte patterns. Method 1 — Ghidra String Search Search → For Strings with minimum length 4. Nothing obvious is in plaintext — but notice repetitive bytes like 0x8E 0x8E 0x8E 0x8E 0x8E — this looks like a XOR-encoded string where the same character is encoded repeatedly. Method 2 — Binary search 0x8E ^ 0xA3 = 0x2D = '-' which appears 5 times at the start of -----BEGIN PUBLIC KEY-----. This is the give-away. Similarly for api_path_enc:

```bash
# From command line
python3 -c "
import sys
data = open('lib/arm64-v8a/libpingpong.so', 'rb').read()
# Find 5 consecutive 0x8E bytes (XOR 0xA3 = '-----')
needle = bytes([0x8E]*5)
pos = data.find(needle)
print(f'Found at offset <REDACTED_FLAG>')
# Decode 30 bytes to confirm
print(bytes(b ^ 0xA3 for b in data[pos:pos+30]))
"
# Found at offset 0xb38
# b'-----BEGIN PUBLIC KEY-----\nMIIBI'
```

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `mobile/pingpong/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/mobile/pingpong/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
