---
id: challenge-jvm-reverse-engineering-8d46a7
name: JVM Reverse Engineering
description: When java applications are compiled, they are turned into an intermediary form of machine code, known as bytecode. While java source code is designed to be easy for humans to read, bytecode is designed to be easy for machines to read. When you execute a compiled java application the class file is read and interpreted by a Java Virtual Machine. This is like a custom virtual CPU that runs inside your existing CPU and follows a different instruction set, the JVM instruction set. Java Bytecode is a stack based language. This means that temporary variables are stored in the stack, rather than how x
category: reverse
triggers: [jvm reverse engineering, decompilation, tryhackme, jvm, reverse, engineering]
tools: [python, strings, file, binwalk]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-1e0df2443ce6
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

**Source:** `siunam321-ctf-writeups-1e0df2443ce6.json` (`TECH-28F24F1802C15254`)
**Source validation:** `imported`

## When to use

- JVM Reverse Engineering
- decompilation
- TryHackMe

## Steps

### 1. Task 1 - Introduction

When java applications are compiled, they are turned into an intermediary form of machine code, known as bytecode. While java source code is designed to be easy for humans to read, bytecode is designed to be easy for machines to read. When you execute a compiled java application the class file is read and interpreted by a Java Virtual Machine. This is like a custom virtual CPU that runs inside your existing CPU and follows a different instruction set, the JVM instruction set. Java Bytecode is a

```bash
getstatic java/lang/System.out:Ljava/io/PrintStream; // Retrieve the static variable "out" in the System class and store it on the stack
```

**Expected:** shown below: For more information on the JVM instruction set I highly recommend https://en.

### 2. Task 1 - Introduction (command 2)

When java applications are compiled, they are turned into an intermediary form of machine code, known as bytecode. While java source code is designed to be easy for humans to read, bytecode is designed to be easy for machines to read. When you execute a compiled java application the class file is read and interpreted by a Java Virtual Machine. This is like a custom virtual CPU that runs inside your existing CPU and follows a different instruction set, the JVM instruction set. Java Bytecode is a

```bash
ldc "Hello World" // Load the string "Hello World" onto the stack
```

**Expected:** shown below: For more information on the JVM instruction set I highly recommend https://en.

### 3. Task 1 - Introduction (command 3)

When java applications are compiled, they are turned into an intermediary form of machine code, known as bytecode. While java source code is designed to be easy for humans to read, bytecode is designed to be easy for machines to read. When you execute a compiled java application the class file is read and interpreted by a Java Virtual Machine. This is like a custom virtual CPU that runs inside your existing CPU and follows a different instruction set, the JVM instruction set. Java Bytecode is a

```bash
invokevirtual java/io/PrintStream.println:(Ljava/lang/String;)V // Invoke the "println" function on the System.out variable using the string at the top of the stack as an argument
```

**Expected:** shown below: For more information on the JVM instruction set I highly recommend https://en.

### 4. Question 1 - Which value is now at the top of the stack?

Consider the following bytecode: According to JVM intruction set, we can find the value: LDC: Push a constant #index from a constant pool (String, int, float, Class, java.lang.invoke.MethodType, java.lang.invoke.MethodHandle, or a dynamically-computed constant) onto the stack SWAP: Swaps two top words on the stack (note that value1 and value2 must not be double or long) POP: Discard the top value on the stack INEG: Negate int Armed with above information, we can put all the puzzles together: LDC

```bash
LDC 0
LDC 3
SWAP
POP
INEG
```

### 5. Task 2 - Simple Hello World

Complete the follow challenges. In this task, we can download a file:

```bash
┌[siunam♥earth]-(~/ctf/thm/ctf/JVM-Reverse-Engineering/Task2)-[2023.01.29|15:01:42(HKT)]
└> file Main.class
Main.class: compiled Java class data, version 52.0 (Java 1.8)
```

### 6. Question 1 - Find the name of the file that this class was compiled from (AKA Source File)

To find it, we can use javap: Answer: SecretSourceFile.java

**Expected:** ┌[siunam♥earth]-(~/ctf/thm/ctf/JVM-Reverse-Engineering/Task2)-[2023.01.29|15:01:20(HKT)] └> javap -v -p Main.class Picked up _JAVA_OPTIONS: -Dawt.useSystemAAFontSettings=on -Dswing.aatext=true Classfile /home/siunam/ctf/thm/ctf/JVM-Reverse-Engineering/Task2/Main.class Last modified Jan 29, 2023; size 438 bytes SHA-256 checksum 0cbf8b75eb0083b8929cd20b5544791be35321ec707655fa036b149be55a49cd Compiled from "SecretSourceFile.java" class Main [...]

### 7. Question 2 - What is the super class of the Main class? (Using internal name format, i.e. /)

Again, javap can help us: Answer: java/lang/Object

**Expected:** [...] class Main minor version: 0 major version: 52 flags: (0x0020) ACC_SUPER this_class: #5 // Main super_class: #6 // java/lang/Object [...]

### 8. Question 3 - What is the value of the local variable in slot 1 when the method returns? (In decimal format)

In javap's output, we see all instructions: As you can see, the locals is equals to 2. Answer: 2

```bash
public static void main(java.lang.String[]);
descriptor: ([Ljava/lang/String;)V
flags: (0x0009) ACC_PUBLIC, ACC_STATIC
Code:
  stack=2, locals=2, args_size=1
     0: iconst_0
     1: istore_1
     2: getstatic     #2                  // Field java/lang/System.out:Ljava/io/PrintStream;
     5: ldc           #3                  // String Hello World
     7: invokevirtual #4                  // Method java/io/PrintStream.println:(Ljava/lang/String;)V
    10: iinc          1, 2
    13: return
  LineNumberTable:
    line 5: 0
    line 6: 2
    line 7: 10
    line 8: 13
```

**Expected:** output, we see all instructions: As you can see, the locals is equals to 2.

### 9. Question 1 - What is the correct password

In this task, we can download a file: In this task's description, the class file takes a password as a parameter. We can use java to run that file: When we supplied an incorrect password, it outputs "You guessed the wrong password". Now, we can use javap to reverse engineer that compiled Java class file: In the main() function, we see that the stack has added a value (Instruction ldc) from constant pool #2. Then, the invokevirtual instruction invoked method java/lang/String.equals, which is a me

```bash
┌[siunam♥earth]-(~/ctf/thm/ctf/JVM-Reverse-Engineering/Task3)-[2023.02.03|19:27:03(HKT)]
└> file PasswordProtectedApplication.class
PasswordProtectedApplication.class: compiled Java class data, version 52.0 (Java 1.8)
```

**Expected:** ┌[siunam♥earth]-(~/ctf/thm/ctf/JVM-Reverse-Engineering/Task3)-[2023.02.03|19:27:38(HKT)] └> javap -v -p PasswordProtectedApplication [...] public class PasswordProtectedApplication minor version: 0 major version: 52 flags: (0x0021) ACC_PUBLIC, ACC_SUPER this_class: #9 // PasswordProtectedApplication super_class: #10 // java/lang/Object interfaces: 0, fields: 0, methods: 2, attributes: 1 Constant pool: #1 = Methodref #10.#21 // java/lang/Object."":()V #2 = String #22 // {Redacted} #3 = Methodref 

### 10. Question 1 - What is the correct password (command 2)

In this task, we can download a file: In this task's description, the class file takes a password as a parameter. We can use java to run that file: When we supplied an incorrect password, it outputs "You guessed the wrong password". Now, we can use javap to reverse engineer that compiled Java class file: In the main() function, we see that the stack has added a value (Instruction ldc) from constant pool #2. Then, the invokevirtual instruction invoked method java/lang/String.equals, which is a me

```bash
┌[siunam♥earth]-(~/ctf/thm/ctf/JVM-Reverse-Engineering/Task3)-[2023.02.03|19:27:36(HKT)]
└> java PasswordProtectedApplication test
Picked up _JAVA_OPTIONS: -Dawt.useSystemAAFontSettings=on -Dswing.aatext=true
You guessed the wrong password
```

**Expected:** ┌[siunam♥earth]-(~/ctf/thm/ctf/JVM-Reverse-Engineering/Task3)-[2023.02.03|19:27:38(HKT)] └> javap -v -p PasswordProtectedApplication [...] public class PasswordProtectedApplication minor version: 0 major version: 52 flags: (0x0021) ACC_PUBLIC, ACC_SUPER this_class: #9 // PasswordProtectedApplication super_class: #10 // java/lang/Object interfaces: 0, fields: 0, methods: 2, attributes: 1 Constant pool: #1 = Methodref #10.#21 // java/lang/Object."":()V #2 = String #22 // {Redacted} #3 = Methodref 

### 11. Question 1 - What is the correct password (command 3)

In this task, we can download a file: In this task's description, the class file takes a password as a parameter. We can use java to run that file: When we supplied an incorrect password, it outputs "You guessed the wrong password". Now, we can use javap to reverse engineer that compiled Java class file: In the main() function, we see that the stack has added a value (Instruction ldc) from constant pool #2. Then, the invokevirtual instruction invoked method java/lang/String.equals, which is a me

```bash
public PasswordProtectedApplication();
descriptor: ()V
flags: (0x0001) ACC_PUBLIC
Code:
  stack=1, locals=1, args_size=1
     0: aload_0
     1: invokespecial #1                  // Method java/lang/Object."":()V
     4: return
  LineNumberTable:
    line 1: 0

public static void main(java.lang.String[]);
descriptor: ([Ljava/lang/String;)V
flags: (0x0009) ACC_PUBLIC, ACC_STATIC
Code:
  stack=2, locals=2, args_size=1
     0: aload_0
     1: arraylength
     2: iconst_1
     3: if_icmplt     37
     6: aload_0
     7: iconst_0
     8: aaload
     9: astore_1
    10: aload_1
    11: ldc           #2                  // String {Redacted}
    13: invokevirtual #3                  // Method java/lang/String.equals:(Ljava/lang/Object;)Z
    16: ifeq          28
    19: getstatic     #4                  // Field java/lang/System.out:Ljava/io/PrintStream;
    22: ldc           #5                  // String You guessed the correct password
    24: invokevirtual #6                  // Method java/io/PrintStream.println:(Ljava/lang/String;)V
    27: return
    28: getstatic     #4                  // Field java/lang/System.out:Ljava/io/PrintStream;
    31: ldc           #7                  // String You guessed the wrong password
    33: invokevirtual #6                  // Method java/io/PrintStream.println:(Ljava/lang/String;)V
    36: return
    37: getstatic     #4                  // Field java/lang/System.out:Ljava/io/PrintStream;
    40: ldc           #8                  // String Please supply a password
    42: invokevirtual #6                  // Method java/io/PrintStream.println:(Ljava/lang/String;)V
    45: return
  LineNumberTable:
    line 3: 0
    line 4: 6
    line 6: 10
    line 7: 19
    line 8: 27
    line 10: 28
    line 11: 36
    line 14: 37
    line 15: 45
  StackMapTable: number_of_entries = 2
    frame_type = 252 /* append */
      offset_delta = 28
      locals = [ class java/lang/String ]
    frame_type = 250 /* chop */
      offset_delta = 8
```

**Expected:** ┌[siunam♥earth]-(~/ctf/thm/ctf/JVM-Reverse-Engineering/Task3)-[2023.02.03|19:27:38(HKT)] └> javap -v -p PasswordProtectedApplication [...] public class PasswordProtectedApplication minor version: 0 major version: 52 flags: (0x0021) ACC_PUBLIC, ACC_SUPER this_class: #9 // PasswordProtectedApplication super_class: #10 // java/lang/Object interfaces: 0, fields: 0, methods: 2, attributes: 1 Constant pool: #1 = Methodref #10.#21 // java/lang/Object."":()V #2 = String #22 // {Redacted} #3 = Methodref 

### 12. Question 1 - Find the correct password

In this task, we can download a file: As you can see, it's a JAR file, which compresses class and metadata file into a JAR file. We can try to provide an incorrect password via java -jar: Again, decompile it via jd-gui: However, this time it's heavily obfuscated. 0.class: 1.class: c.class: In the 0.class, we see this: It first check the parameter length is greter or equal to 1 ( ${1506594314} \oplus {0x59CCCE0B} = {1}$ ). Then, str looks like is the correct password from class 1 method a? (1.a(0

```bash
┌[siunam♥earth]-(~/ctf/thm/ctf/JVM-Reverse-Engineering/Task6)-[2023.02.03|20:01:27(HKT)]
└> file BasicStringObfuscation-obf.jar
BasicStringObfuscation-obf.jar: Java archive data (JAR)
```

**Expected:** ┌[siunam♥earth]-(~/ctf/thm/ctf/JVM-Reverse-Engineering/Task6)-[2023.02.08|15:47:02(HKT)] └> python2 /opt/Krakatau/disassemble.py -out disassembled.zip -roundtrip BasicStringObfuscation-obf.jar [...] ┌[siunam♥earth]-(~/ctf/thm/ctf/JVM-Reverse-Engineering/Task6)-[2023.02.08|15:55:17(HKT)] └> mkdir disassembled ┌[siunam♥earth]-(~/ctf/thm/ctf/JVM-Reverse-Engineering/Task6)-[2023.02.08|15:55:43(HKT)] └> unzip disassembled.zip -d disassembled Archive: disassembled.zip extracting: disassembled/0.j extr

## Placeholders to review

`LDC`, `SWAP`, `POP`, `INEG`, `JVM`, `HKT`, `ACC_PUBLIC`, `ACC_STATIC`, `JAR`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
