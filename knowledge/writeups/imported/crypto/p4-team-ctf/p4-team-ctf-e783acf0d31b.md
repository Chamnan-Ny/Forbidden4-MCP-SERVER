# Shall we play a game (re 113p, 111 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-55619BE46D0BB27F`
> Repository: p4-team/ctf
> Original path: 2018-06-23-google-ctf/re_shallweplay/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-23-google-ctf/re_shallweplay/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2018 06 23 Google CTF
**Difficulty:** 

## Description

Public 2018 06 23 google ctf write-up for Shall we play a game (re 113p, 111 solved).

## Concept

Public 2018 06 23 google ctf write-up for Shall we play a game (re 113p, 111 solved).

## Objective

Reproduce the documented solution for Shall we play a game (re 113p, 111 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```java
Object f2329n = C0644N.m3217_(Integer.valueOf(3), C0644N.f2341h, Long.valueOf((((((((1416127776 + 1869507705) + 544696686) + 1852403303) + 544042870) + 1696622963) + 544108404) + 544501536) + 1886151033));
    int winCounter;
    boolean gameEnd;
    byte[] f2332q = new byte[32];
    byte[] f2333r = new byte[]{(byte) -61, (byte) 15, (byte) 25, (byte) -115, (byte) -46, (byte) -11, (byte) 65, (byte) -3, (byte) 34, (byte) 93, (byte) -39, (byte) 98, (byte) 123, (byte) 17, (byte) 42, (byte) -121, (byte) 60, (byte) 40, (byte) -60, (byte) -112, (byte) 77, (byte) 111, (byte) 34, (byte) 14, (byte) -31, (byte) -4, (byte) -7, (byte) 66, (byte) 116, (byte) 108, (byte) 114, (byte) -122};

    public GameActivity() {
        C0644N.m3217_(Integer.valueOf(3), C0644N.f2342i, this.f2329n, this.f2332q);
        this.winCounter = 0;
        this.gameEnd = false;
    }

    void showFlag() {
        Object _ = C0644N.m3217_(Integer.valueOf(0), C0644N.f2334a, Integer.valueOf(0));
        Object _2 = C0644N.m3217_(Integer.valueOf(1), C0644N.f2335b, this.f2332q, Integer.valueOf(1));
        C0644N.m3217_(Integer.valueOf(0), C0644N.f2336c, _, Integer.valueOf(2), _2);
        ((TextView) findViewById(R.id.score)).setText(new String((byte[]) C0644N.m3217_(Integer.valueOf(0), C0644N.f2337d, _, this.f2333r)));
        endTheGame();
    }

    void finishRound() {
        for (int i = 0; i < 3; i++) {
            for (int i2 = 0; i2 < 3; i2++) {
                this.f2327l[i2][i].m3222a(C0648a.EMPTY, 25);
            }
        }
        animateSomething();
        this.winCounter++;
        Object _ = C0644N.m3217_(Integer.valueOf(2), C0644N.f2338e, Integer.valueOf(2));
        C0644N.m3217_(Integer.valueOf(2), C0644N.f2339f, _, this.f2332q);
        this.f2332q = (byte[]) C0644N.m3217_(Integer.valueOf(2), C0644N.f2340g, _);
        if (this.winCounter == 1000000) {
            showFlag();
            return;
        }
        ((TextView) findViewById(R.id.score)).setText(String.format("%d / %d", new Object[]{Integer.valueOf(this.winCounter), Integer.valueOf(1000000)}));
    }
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```java
Cipher cipher = Cipher.getInstance("AES/ECB/NoPadding");
//            Cipher cipher = (Cipher) N.callNativeFun(0, N.f2334a, 0);
            SecretKeySpec key = new SecretKeySpec(this.keyBuffer, "AES");
//            Object key = N.callNativeFun(1, N.f2335b, this.keyBuffer, 1);
            cipher.init(Cipher.DECRYPT_MODE, key);
//            N.callNativeFun(0, N.f2336c, cipher, 2, key);
            Object decryptedFlag = cipher.doFinal(this.encryptedFlag);
//            Object decryptedFlag = N.callNativeFun(0, N.f2337d, cipher, this.encryptedFlag);
            String flag = new String((byte[]) decryptedFlag);
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```java
void finishRound() {
        this.winCounter++;
        try {
            MessageDigest messageDigestDelegate = MessageDigest.getInstance("SHA-256");
//            Object messageDigestDelegate = N.callNativeFun(2, N.f2338e, 2);
            messageDigestDelegate.update(this.keyBuffer);
//            N.callNativeFun(2, N.f2339f, messageDigestDelegate, this.keyBuffer);
            this.keyBuffer = messageDigestDelegate.digest();
//            this.keyBuffer = (byte[]) N.callNativeFun(2, N.f2340g, messageDigestDelegate);
        } catch (NoSuchAlgorithmException e) {
            e.printStackTrace();
        }
    }
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```java
for (int i = 0; i < 1000000; i++) {
            finishRound();
        }
        showFlag();
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
import hashlib

from Crypto.Cipher import AES

def main():
    ct = # initial value
    key = # initial value
    for i in range(1000000):
        key = hashlib.sha256(key).digest()
    encrypt = AES.new(key, AES.MODE_ECB)
    decrypted = encrypt.decrypt(ct)
    print(key.encode("hex"), decrypted.encode("hex"), decrypted)

main()
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** apktool d app.apk

## Source

- Repository: `p4-team/ctf`
- Path: `2018-06-23-google-ctf/re_shallweplay/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-23-google-ctf/re_shallweplay/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
