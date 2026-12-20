# Cyber Security Challenge 2016: Phishing is not a crime

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3413B76B2462BA33`
> Repository: ctfs/write-ups-2016
> Original path: cyber-security-challenge-belgium-2016-qualifiers/Mobile Security/Phishing-is-not-a-crime/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Mobile%20Security/Phishing-is-not-a-crime/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Cyber Security Challenge Belgium 2016 Qualifiers
**Difficulty:** 

## Description

Category: Mobile Security Points: 50 Challenge designer: Arne Swinnen Description: Can you phish the key that the Instagram for Android mobile application APK v7.9.0 is using to sign outgoing JSON data in the signed_body POST parameter? Hint: I love my scrambled egg in the morning! Application file

## Concept

Category: Mobile Security Points: 50 Challenge designer: Arne Swinnen Description: Can you phish the key that the Instagram for Android mobile application APK v7.9.0 is using to sign outgoing JSON data in the signed_body POST parameter? Hint: I love my scrambled egg in the morning! Application file

## Objective

Reproduce the documented solution for Cyber Security Challenge 2016: Phishing is not a crime and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, strings, file, frida

## Phases

### analysis: Write-up

Visiting the author's latest blogpost highlights the method he took in the past to extract the key: https://www.arneswinnen.net/2016/02/the-tales-of-a-bug-bounty-hunter-10-interesting-vulnerabilities-in-instagram/ Unzip the APK, Dex2jar the embedded “classes.dex” file and decompile the resulting JAR back to java code: We can see the function getSignatureString(byte[]), which is implemented by a native library. Meanwhile, two native libraries are loaded by the same class, “scrambler” and “strings

```bash
unzip -d instagram_apk com.instagram.android_7.9.0-16288123_minAPI14\(armeabi-v7a\)\(nodpi\).apk
Archive:  com.instagram.android_7.9.0-16288123_minAPI14(armeabi-v7a)(nodpi).apk
    inflating: instagram_apk/META-INF/MANIFEST.MF
    inflating: instagram_apk/AndroidManifest.xml
    inflating: instagram_apk/LICENSE.txt
    inflating: instagram_apk/META-INF/CERT.RSA
    (…)
dex2jar classes.dex
    this cmd is deprecated, use the d2j-dex2jar if possible
    dex2jar version: translator-{target_ip}
    dex2jar classes.dex -> classes_dex2jar.jar
    Done.
```

**Expected:** $ adb shell
shell@mako:/ $ su
root@mako:/ # /data/local/tmp/frida-server &                                  
[1] 3354
root@mako:/ # exit
shell@mako:/ $ exit
$ python hook.py
{u'type': u'send', u'payload': u'key: 4d53d9e2da15fd018e591939cd9689a8e7bbed50841fcb35b976ce63461cb834'}

### analysis: Write-up (command 2)

Visiting the author's latest blogpost highlights the method he took in the past to extract the key: https://www.arneswinnen.net/2016/02/the-tales-of-a-bug-bounty-hunter-10-interesting-vulnerabilities-in-instagram/ Unzip the APK, Dex2jar the embedded “classes.dex” file and decompile the resulting JAR back to java code: We can see the function getSignatureString(byte[]), which is implemented by a native library. Meanwhile, two native libraries are loaded by the same class, “scrambler” and “strings

```python
import frida
import sys
 
session = frida.get_usb_device(1000000).attach("com.instagram.android")
script = session.create_script("""
fscrambler = Module.findExportByName(null,"_ZN9Scrambler9getStringESs");
Interceptor.attach(ptr(fscrambler), {
   onLeave: function (retval) {
​​send("key: " + Memory.readCString(retval));
   }
});
""")
 
def on_message(message, data):
   print(message)
   
script.on('message', on_message)
script.load()
sys.stdin.read()
```

**Expected:** $ adb shell
shell@mako:/ $ su
root@mako:/ # /data/local/tmp/frida-server &                                  
[1] 3354
root@mako:/ # exit
shell@mako:/ $ exit
$ python hook.py
{u'type': u'send', u'payload': u'key: 4d53d9e2da15fd018e591939cd9689a8e7bbed50841fcb35b976ce63461cb834'}

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `cyber-security-challenge-belgium-2016-qualifiers/Mobile Security/Phishing-is-not-a-crime/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Mobile%20Security/Phishing-is-not-a-crime/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
