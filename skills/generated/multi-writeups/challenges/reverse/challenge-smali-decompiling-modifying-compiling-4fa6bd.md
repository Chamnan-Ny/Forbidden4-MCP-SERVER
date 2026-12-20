---
id: challenge-smali-decompiling-modifying-compiling-4fa6bd
name: Smali - Decompiling/\[Modifying]/Compiling
description: Using Visual Studio Code and the APKLab extension, you can automatically decompile, modify, recompile, sign & install the application without executing any command. Another script that facilitates this task a lot is https://github.com/ax/apk.sh
category: reverse
triggers: [smali - decompiling modifying compiling, decompilation, unknown, smali, decompiling, modifying, compiling]
tools: [strings, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-4309b9e7caa6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Smali - Decompiling/\[Modifying]/Compiling

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-4309b9e7caa6.json` (`TECH-DB070BE316D3014A`)
**Source validation:** `imported`

## When to use

- Smali - Decompiling/\[Modifying]/Compiling
- decompilation
- Unknown

## Steps

### 1. Decompile the APK

Using APKTool you can access to the smali code and resources: If apktool gives you any error, try installing the latest version Some interesting files you should look are: _res/values/strings.xml_ (and all xmls inside res/values/\*) _AndroidManifest.xml_ Any file with extension _.sqlite_ or _.db_ If apktool has problems decoding the application take a look to https://ibotpeaches.github.io/Apktool/documentation/#framework-files or try using the argument -r (Do not decode resources). Then, if the

```bash
apktool d APP.apk
```

### 2. Recompile the APK

After modifying the code you can recompile the code using: It will compile the new APK inside the _dist_ folder. If apktool throws an error, try installing the latest version

```bash
apktool b . #In the folder generated when you decompiled the application
```

### 3. **Sign the new APK**

Then, you need to generate a key (you will be asked for a password and for some information that you can fill randomly): Finally, sign the new APK:

```bash
keytool -genkey -v -keystore key.jks -keyalg RSA -keysize 2048 -validity 10000 -alias
```

### 4. **Sign the new APK** (command 2)

Then, you need to generate a key (you will be asked for a password and for some information that you can fill randomly): Finally, sign the new APK:

```bash
jarsigner -keystore key.jks path/to/dist/*
```

### 5. Optimize new application

zipalign is an archive alignment tool that provides important optimisation to Android application (APK) files. More information here.

```bash
zipalign [-f] [-v]  infile.apk outfile.apk
zipalign -v 4 infile.apk
```

### 6. **Sign the new APK (again?)**

If you prefer to use apksigner instead of jarsigner, you should sing the apk after applying the optimization with zipaling. BUT NOTICE THAT YOU ONLY HAVE TO SIGN THE APPLCIATION ONCE WITH jarsigner (before zipalign) OR WITH aspsigner (after zipaling).

```bash
apksigner sign --ks key.jks ./dist/mycompiled.apk
```

### 7. Modifying Smali

For the following Hello World Java code: The Smali code would be: The Smali instruction set is available here.

```bash
public static void printHelloWorld() {
    System.out.println("Hello World")
}
```

### 8. Modifying Smali (command 2)

For the following Hello World Java code: The Smali code would be: The Smali instruction set is available here.

```bash
.method public static printHelloWorld()V
    .registers 2
    sget-object v0, Ljava/lang/System;->out:Ljava/io/PrintStream;
    const-string v1, "Hello World"
    invoke-virtual {v0,v1}, Ljava/io/PrintStream;->println(Ljava/lang/String;)V
    return-void
.end method
```

### 9. Modify initial values of a variable inside a function

Some variables are defined at the beginning of the function using the opcode _const_, you can modify its values, or you can define new ones:

```bash
#Number
const v9, 0xf4240
const/4 v8, 0x1
#Strings
const-string v5, "wins"
```

### 10. Logging

Recommendations: If you are going to use declared variables inside the function (declared v0,v1,v2...) put these lines between the _.local \_ and the declarations of the variables (_const v0, 0x1_) If you want to put the logging code in the middle of the code of a function: Add 2 to the number of declared variables: Ex: from _.locals 10_ to _.locals 12_ The new variables should be the next numbers of the already declared variables (in this example should be _v10_ and _v11_, remember that it star

```bash
#Log win: 
iget v5, p0, Lcom/google/ctf/shallweplayagame/GameActivity;->o:I #Get this.o inside v5
invoke-static {v5}, Ljava/lang/String;->valueOf(I)Ljava/lang/String; #Transform number to String
move-result-object v1 #Move to v1
const-string v5, "wins" #Save "win" inside v5
invoke-static {v5, v1}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I #Logging "Wins: "
```

### 11. Toasting

Remember to add 3 to the number of _.locals_ at the beginning of the function. This code is prepared to be inserted in the middle of a function (change the number of the variables as necessary). It will take the value of this.o, transform it to String and them make a toast with its value. Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check t

```bash
const/4 v10, 0x1
const/4 v11, 0x1
const/4 v12, 0x1
iget v10, p0, Lcom/google/ctf/shallweplayagame/GameActivity;->o:I
invoke-static {v10}, Ljava/lang/String;->valueOf(I)Ljava/lang/String;
move-result-object v11
invoke-static {p0, v11, v12}, Landroid/widget/Toast;->makeText(Landroid/content/Context;Ljava/lang/CharSequence;I)Landroid/widget/Toast;
move-result-object v12
invoke-virtual {v12}, Landroid/widget/Toast;->show()V
```

## Placeholders to review

`APP`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
