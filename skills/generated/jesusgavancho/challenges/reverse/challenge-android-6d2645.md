---
id: challenge-android-6d2645
name: android
description: Attack surface: Look at the manifest for any exported activities. Storage: Look into resources.asrc/res/strings.xml, /res/raw, /assets. Tokens: Grep for embedded secrets and find out where and how they are being used and whether they should be disclosed or not (using the official documentation of the library, framework, etc) - keywords (firebase io, CONFIG, SECRET, API\_KEY, HMAC, private, strings.xml). XSS: grep for instances of loadUrl and evaluateJavascript in your project directory. Check if the source of input can be controlled by you. Search for "deeplinks" and their schemas. Intent Redi
category: reverse
triggers: [android, decompilation, unknown]
tools: [burpsuite, wget, netcat, strings, file, wireshark, tcpdump, openssl, radare2, jadx, frida]
artifacts: [.xml, .png, .pem]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-obsidian-cd0415519f7c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# android

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-cd0415519f7c.json` (`TECH-6F7605817E2F7AAA`)
**Source validation:** `imported`

## When to use

- android
- decompilation
- Unknown

## Steps

### 1. adb

Connect your Android device in debug mode (or use Genymotion). Installing an app adb install asdf.apk _Sometimes installing an app might not work because of permissions_ Uninstalling an app adb uninstall com.abhay.asdf View logs adb logcat Copy files to device adb push /machine /mobile List all packages on device adb shell pm list packages Copy files from device adb pull /data/app/asdf.apk /machine Some useful adb commands Capturing network traffic First install tcpdump on your phone (see here). Documented artifact: $ adb push /path/in/phone $ adb pull /file/from/phone $ adb logcat # for multiple devices $ adb devices $ adb install level13.apk $ adb shell pm list packages $ adb uninstall com.hacker101.level13 # if only a single emulator and a single physical device is connected $ adb -e install level13.apk $ adb -d install level13.apk # screenshot through adb $ adb shell screencap /sdcard/image.png $ adb pull /sdcard/image.png

### 2. adb (command 2)

Connect your Android device in debug mode (or use Genymotion). Installing an app adb install asdf.apk _Sometimes installing an app might not work because of permissions_ Uninstalling an app adb uninstall com.abhay.asdf View logs adb logcat Copy files to device adb push /machine /mobile List all packages on device adb shell pm list packages Copy files from device adb pull /data/app/asdf.apk /machine Some useful adb commands Capturing network traffic First install tcpdump on your phone (see here).

```bash
# tcpdump -i wlan0 -s0 -w - | nc -l -p 11111
adb forward tcp:11111 tcp:11111
nc localhost 11111 | wireshark -k -S -i -
```

### 3. apktool

Disassemble an app apktool d Build a disassembled file apktool b Sign the built app using the following commands or uber-apk-signer. Patching apps Decompilation helps you understand the code, but sometimes you need to modify the smali code. Things to keep in mind: Don't try to add certificates to apks which already have a certificate. If you are having trouble installing app, uninstall the previous version from your phone. Sometimes you might have to go to the settings and uninstall it for all u Documented artifact: # this will create a folder with name three in the same directory $ apktool d three.apk # once you are done modifying the smali code you can build it back to an apk # the build apk will be found in ./three/dist $ apktool b three # you can either sign and run the apk on your physical device keytool -genkey -v -keystore my-release-key.keystore -alias alias\_name -keyalg RSA -keysize 2048 -validity 10000 jarsigner -verbose -sigalg SHA1withRSA -digestalg SHA1 -keystore my-relea

**Expected:** $ keytool -genkey -v -keystore my-release-key.keystore -alias alias\_name -keyalg RSA -keysize 2048 -validity 10000 $ jarsigner -verbose -sigalg SHA1withRSA -digestalg SHA1 -keystore my-release-key.keystore my\_application.apk alias\_name

### 4. frida

Setting up frida for dynamic analysis Remember to disable Magisk Hide in case you have it. First download frida client for your PC: Then download the frida-server for your device. It can be found here. To know your own ABI issue the following command: If you're using an AVD, download one which doesn't have the "Play Services" icon (required for root). Rooting is important for frida injection, emulators are mostly rooted by default. Useful frida commands myscript.js

```bash
pip install frida-tools
frida --version
12.8.11
```

**Expected:** $ adb shell getprop ro.product.cpu.abi ... # get your Android version [Android Emulator 5554::com.twitter.android.lite]-> Java.androidVersion "9" # list all classes [Android Emulator 5554::com.twitter.android.lite]-> Java.perform(function(){ Java.enumerateLoadedClasses({ "onMatch":function(className){ console.log(className) },"onComplete":function(){} }) })

### 5. frida (command 2)

Setting up frida for dynamic analysis Remember to disable Magisk Hide in case you have it. First download frida client for your PC: Then download the frida-server for your device. It can be found here. To know your own ABI issue the following command: If you're using an AVD, download one which doesn't have the "Play Services" icon (required for root). Rooting is important for frida injection, emulators are mostly rooted by default. Useful frida commands myscript.js Documented artifact: # rooting emulated device $ adb root # in case you have a physical device and rooted through Magisk # go into Magisk Manager and grant access to shell after trying # su command through adb once, also disable Magisk Hide. # push frida-server binary into the phone and run: $ adb push frida\_server /data/local/tmp $ adb shell /data/local/tmp/frida\_server

**Expected:** $ adb shell getprop ro.product.cpu.abi ... # get your Android version [Android Emulator 5554::com.twitter.android.lite]-> Java.androidVersion "9" # list all classes [Android Emulator 5554::com.twitter.android.lite]-> Java.perform(function(){ Java.enumerateLoadedClasses({ "onMatch":function(className){ console.log(className) },"onComplete":function(){} }) })

### 6. frida (command 3)

Setting up frida for dynamic analysis Remember to disable Magisk Hide in case you have it. First download frida client for your PC: Then download the frida-server for your device. It can be found here. To know your own ABI issue the following command: If you're using an AVD, download one which doesn't have the "Play Services" icon (required for root). Rooting is important for frida injection, emulators are mostly rooted by default. Useful frida commands myscript.js

```bash
frida-ps -U  # list of running processes (-U) use connected USB devices or emulator
frida-ps -Uai # get all apps (-a) currently installed (-i)

# once you have started the app, type %resume to start the main thread
frida-trace -U com.android.chrome -i "open" # start tracing low-level library calls (in this case, open)
frida -U com.android.chrome # hooks into a process and gives you a command line interface
frida -U -l myscript.js com.android.chrome # load scripts, gets called when you reopen app
```

**Expected:** $ adb shell getprop ro.product.cpu.abi ... # get your Android version [Android Emulator 5554::com.twitter.android.lite]-> Java.androidVersion "9" # list all classes [Android Emulator 5554::com.twitter.android.lite]-> Java.perform(function(){ Java.enumerateLoadedClasses({ "onMatch":function(className){ console.log(className) },"onComplete":function(){} }) })

### 7. objection

Wrapper on frida for ease of use. It can be run without having to patch. I tried patching an app but it didn't run (maybe it was tamper-proof). You first need to be rooted, then transfer the frida-server binary to your android device and run it. Then on your PC: Some useful objection commands: Documented artifact: $ objection --gadget='com.example.app' explore`

### 8. objection (command 2)

Wrapper on frida for ease of use. It can be run without having to patch. I tried patching an app but it didn't run (maybe it was tamper-proof). You first need to be rooted, then transfer the frida-server binary to your android device and run it. Then on your PC: Some useful objection commands: Documented artifact: # basic commands com.example.app on (motorola: 10) [usb] # env com.example.app on (motorola: 10) [usb] # cd /data/app/com.example.app com.example.app on (motorola: 10) [usb] # ls com.example.app on (motorola: 10) [usb] # file download base.apk com.example.app on (motorola: 10) [usb] # android keystore list com.example.app on (motorola: 10) [usb] # android sslpinning disable com.example.app on (motorola: 10) [usb] # android root disable # scripts and jobs com.example.app on (motorola: 10) [usb] # import {{script.js}} com.example.app on (motorola: 10) [usb] # jobs list com.example.app on (motorola: 10) [usb] # jobs kill {{UUID}} # activities com.example.app on (motorola: 10) [u

### 9. Burp system-wide CA

In order to intercept HTTPS as well, we need a system-wide CA: link, link. First download the Burp CA and start the emulator as writable (always): Even after getting a system-wide CA, we might not be able to intercept all traffic due to SSL pinning. In case neither of the above methods work, you can patch the app to make only HTTP requests, and then convert them into HTTPS requests while by intercepting them through a proxy. Documented artifact: # convert burp CA to work with Android $ openssl x509 -inform DER -in cacert.der -out cacert.pem $ openssl x509 -inform PEM -subject\_hash\_old -in cacert.pem |head -1 $ mv cacert.pem 9a5ba575.0 # starting and applying the CA to emulator $ ./emulator -avd Nexus\_S\_API\_28 -writable-system $ adb root $ adb remount # if remounting does not work, look into android2.html # you have to remount / instead of /system through su $ adb push 9a5ba575.0 /sdcard 9a5ba575.0: 1 file pushed. 0.0 MB/s (1375 bytes in 0.028s) $ adb shell generic\_x86\_arm:/ # mv

### 10. Pulling and decompiling

You can either pull apps that you have installed on your phone or get them from various websites. Once we have the apk we can decompile and see it using jadx-gui. Things to keep in mind: You can control click on most things to see their definitions. It is a good practice to save projects in jadx-gui. One of the useful features within the interface is the search functionality which you can use to check certain keywords in code. To find other places a method is used, right-click > Find Usage. If j Documented artifact: $ adb shell pm list packages | grep evernote $ adb shell pm path com.evernote $ adb pull /data/app/com.evernote-p3FsCe99KNBxtacyNxmFfw==/base.apk

### 11. Pulling and decompiling (command 2)

You can either pull apps that you have installed on your phone or get them from various websites. Once we have the apk we can decompile and see it using jadx-gui. Things to keep in mind: You can control click on most things to see their definitions. It is a good practice to save projects in jadx-gui. One of the useful features within the interface is the search functionality which you can use to check certain keywords in code. To find other places a method is used, right-click > Find Usage. If j

```bash
jadx-gui --deobf --deobf-min 3 base.apk
```

### 12. Pulling and decompiling (command 3)

You can either pull apps that you have installed on your phone or get them from various websites. Once we have the apk we can decompile and see it using jadx-gui. Things to keep in mind: You can control click on most things to see their definitions. It is a good practice to save projects in jadx-gui. One of the useful features within the interface is the search functionality which you can use to check certain keywords in code. To find other places a method is used, right-click > Find Usage. If j

```bash
unzip myapp.apk
sh d2j-dex2jar.sh classes.dex
java -jar cfr-0.149.jar classes-dex2jar.jar > out

# or use jadx
jadx myapp.apk -d out
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
