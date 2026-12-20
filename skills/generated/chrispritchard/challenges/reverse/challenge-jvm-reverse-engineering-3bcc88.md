---
id: challenge-jvm-reverse-engineering-3bcc88
name: JVM Reverse Engineering (e963f7)
description: 'BasicStringObfuscation' is the name of the jar file, even though the task is named Advanced String Obfuscation. This jar file will open with jd-gui, but has obviously been heavily obfuscated: for example, the first line starts with if (paramArrayOfString.length >= ((int)1506594314L ^ 0x59CCCE0B)) {, checking if there is 1 parameter, and it all goes down hill from there. I tried a few de-obfuscation tools, without luck, so knuckled down. What I saw what there were strings stored within that were scrambled, unscrambled by a method named 1.a which took two parameters: the first was an index into
category: reverse
triggers: [jvm reverse engineering, decompilation, tryhackme, jvm, reverse, engineering]
tools: [python, strings, file, binwalk]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: chrispritchard-ctf-writeups-1ad42bf56335
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# JVM Reverse Engineering

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-1ad42bf56335.json` (`TECH-F8D70E4141AF5E10`)
**Source validation:** `imported`

## When to use

- JVM Reverse Engineering
- decompilation
- TryHackMe

## Steps

### 1. Task 6 - Advanced String Obfuscation

'BasicStringObfuscation' is the name of the jar file, even though the task is named Advanced String Obfuscation. This jar file will open with jd-gui, but has obviously been heavily obfuscated: for example, the first line starts with if (paramArrayOfString.length >= ((int)1506594314L ^ 0x59CCCE0B)) {, checking if there is 1 parameter, and it all goes down hill from there. I tried a few de-obfuscation tools, without luck, so knuckled down. What I saw what there were strings stored within that were Documented artifact: L85: iconst_1 L86: bipush 95 L88: invokestatic [15] L91: invokevirtual [48]

**Expected:** L72: iconst_3 L73: bipush 38 L75: invokestatic [15]

### 2. Task 6 - Advanced String Obfuscation (command 2)

'BasicStringObfuscation' is the name of the jar file, even though the task is named Advanced String Obfuscation. This jar file will open with jd-gui, but has obviously been heavily obfuscated: for example, the first line starts with if (paramArrayOfString.length >= ((int)1506594314L ^ 0x59CCCE0B)) {, checking if there is 1 parameter, and it all goes down hill from there. I tried a few de-obfuscation tools, without luck, so knuckled down. What I saw what there were strings stored within that were Documented artifact: L85: iconst_1 L86: bipush 95 L88: invokestatic [15] L89: invokestatic [30] L91: invokevirtual [48]

**Expected:** L72: iconst_3 L73: bipush 38 L75: invokestatic [15]

### 3. Task 7 - Extreme Obf

This one was a bit trickier, and stumped me for a bit. Basically because opening it with jd-gui would result in obviously only partially parsed java files (perhaps entirely false java files, placed to confound jd-gui), and Krakatau would crash trying to decompile the jar file. In fact, jar files being just zip files, in theory I should have been able to abstract 'BasicStringObfuscation.jar' (yes it had the same name again) with just 7zip or what have you, but this would fail too: it was a corrup Documented artifact: L324: iconst_3 L325: bipush 95 L327: goto L331 .stack stack_1 Object java/lang/Throwable L330: athrow .stack full locals Object [Ljava/lang/String; Object java/lang/String stack Object java/io/PrintStream Integer Integer .end stack L331: invokestatic Method '1' a (II)Ljava/lang/String; L334: goto L338 .stack stack_1 Object java/lang/Throwable L337: athrow .stack full locals Object [Ljava/lang/String; Object java/lang/String stack Object java/io/PrintStream Object java/lang/

**Expected:** L162: iconst_1 L163: bipush 77 L165: goto L169 ... L169: invokestatic Method '1' a (II)Ljava/lang/String; L172: goto L176 ... L220: goto L224 ... L224: invokestatic Method '0' c (Ljava/lang/String;)Ljava/lang/String; L227: goto L231 ... L353: iconst_1 L354: bipush 77 L356: goto L360 ... L360: invokestatic Method '1' a (II)Ljava/lang/String; L363: goto L367 ... L360: invokestatic Method '1' a (II)Ljava/lang/String; L361: invokestatic Method '0' c (Ljava/lang/String;)Ljava/lang/String; L363: goto 

### 4. Task 7 - Extreme Obf (command 2)

This one was a bit trickier, and stumped me for a bit. Basically because opening it with jd-gui would result in obviously only partially parsed java files (perhaps entirely false java files, placed to confound jd-gui), and Krakatau would crash trying to decompile the jar file. In fact, jar files being just zip files, in theory I should have been able to abstract 'BasicStringObfuscation.jar' (yes it had the same name again) with just 7zip or what have you, but this would fail too: it was a corrup Documented artifact: L176: getstatic Field c '1' I L179: ifle L187 L182: ldc 730770734 L184: goto L189

**Expected:** L162: iconst_1 L163: bipush 77 L165: goto L169 ... L169: invokestatic Method '1' a (II)Ljava/lang/String; L172: goto L176 ... L220: goto L224 ... L224: invokestatic Method '0' c (Ljava/lang/String;)Ljava/lang/String; L227: goto L231 ... L353: iconst_1 L354: bipush 77 L356: goto L360 ... L360: invokestatic Method '1' a (II)Ljava/lang/String; L363: goto L367 ... L360: invokestatic Method '1' a (II)Ljava/lang/String; L361: invokestatic Method '0' c (Ljava/lang/String;)Ljava/lang/String; L363: goto 

### 5. Task 7 - Extreme Obf (command 3)

This one was a bit trickier, and stumped me for a bit. Basically because opening it with jd-gui would result in obviously only partially parsed java files (perhaps entirely false java files, placed to confound jd-gui), and Krakatau would crash trying to decompile the jar file. In fact, jar files being just zip files, in theory I should have been able to abstract 'BasicStringObfuscation.jar' (yes it had the same name again) with just 7zip or what have you, but this would fail too: it was a corrup

```bash
L189:   ldc -1822908253 
L191:   ixor 
L192:   lookupswitch 
            -1193931379 : L187 
            -225155977 : L220 
            default : L426
```

**Expected:** L162: iconst_1 L163: bipush 77 L165: goto L169 ... L169: invokestatic Method '1' a (II)Ljava/lang/String; L172: goto L176 ... L220: goto L224 ... L224: invokestatic Method '0' c (Ljava/lang/String;)Ljava/lang/String; L227: goto L231 ... L353: iconst_1 L354: bipush 77 L356: goto L360 ... L360: invokestatic Method '1' a (II)Ljava/lang/String; L363: goto L367 ... L360: invokestatic Method '1' a (II)Ljava/lang/String; L361: invokestatic Method '0' c (Ljava/lang/String;)Ljava/lang/String; L363: goto 

## Placeholders to review

`L189`, `L191`, `L192`, `L187`, `L220`, `L426`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
