---
id: challenge-include-john-local-conf-in-local-dir-it-can-override-john-conf-john-local-conf-or-any-other-conf-file-loaded-c77875
name: include john-local.conf in local dir, it can override john.conf, john-local.conf (or any other conf file loaded)
description: This room is an introduction to the types and techniques used in password attacks. We will discuss the ways to get and generate custom password lists. The following are some of the topics we will discuss: Password profiling Password attacks techniques Online password attacks What is a password? Passwords are used as an authentication method for individuals to access computer systems or applications. Using passwords ensures the owner of the account is the only one who has access. However, if the password is shared or falls into the wrong hands, unauthorized changes to a given system could occur
category: web
triggers: [include john-local.conf in local dir it can override john.co, path_traversal, unknown, include, john-local.conf, local, dir, can, override, john.conf]
tools: [nmap, burpsuite, python, strings, file, hashcat, john, hydra, git]
artifacts: [.txt, .conf]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-b61faf4c7611
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# include john-local.conf in local dir, it can override john.conf, john-local.conf (or any other conf file loaded)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-b61faf4c7611.json` (`TECH-AB297F206279B129`)
**Source validation:** `imported`

## When to use

- include john-local.conf in local dir, it can override john.conf, john-local.conf (or any other conf file loaded)
- path_traversal
- Unknown

## Steps

### 1. Password Profiling #1 - Default, Weak, Leaked, Combined , and Username Wordlists

Having a good wordlist is critical to carrying out a successful password attack. It is important to know how you can generate username lists and password lists. In this section, we will discuss creating targeted username and password lists. We will also cover various topics, including default, weak, leaked passwords, and creating targeted wordlists. Default Passwords Before performing password attacks, it is worth trying a couple of default passwords against the targeted service. Manufacturers s

```bash
cat file1.txt file2.txt file3.txt > combined_list.txt
```

### 2. Password Profiling #1 - Default, Weak, Leaked, Combined , and Username Wordlists (command 2)

Having a good wordlist is critical to carrying out a successful password attack. It is important to know how you can generate username lists and password lists. In this section, we will discuss creating targeted username and password lists. We will also cover various topics, including default, weak, leaked passwords, and creating targeted wordlists. Default Passwords Before performing password attacks, it is worth trying a couple of default passwords against the targeted service. Manufacturers s Documented artifact: sort combined_list.txt | uniq -u > cleaned_combined_list.txt

### 3. Password Profiling #1 - Default, Weak, Leaked, Combined , and Username Wordlists (command 3)

Having a good wordlist is critical to carrying out a successful password attack. It is important to know how you can generate username lists and password lists. In this section, we will discuss creating targeted username and password lists. We will also cover various topics, including default, weak, leaked passwords, and creating targeted wordlists. Default Passwords Before performing password attacks, it is worth trying a couple of default passwords against the targeted service. Manufacturers s Documented artifact: user@thm$ cewl -w list.txt -d 5 -m 5 http://thm.labs

### 4. Password Profiling #2 - Keyspace Technique and CUPP

Keyspace Technique Another way of preparing a wordlist is by using the key-space technique. In this technique, we specify a range of characters, numbers, and symbols in our wordlist. crunch is one of many powerful tools for creating an offline wordlist. With crunch, we can specify numerous options, including min, max, and options as follows: The following example creates a wordlist containing all possible combinations of 2 characters, including 0-4 and a-d. We can use the -o argument and specify Documented artifact: crunch user@thm$ crunch -h crunch version 3.6 Crunch can create a wordlist based on the criteria you specify. The output from crunch can be sent to the screen, file, or to another program. Usage: crunch [options] where min and max are numbers Please refer to the man page for instructions and examples on how to use crunch.

**Expected:** CUPP user@thm$ python3 cupp.py ___________ cupp.py! # Common \ # User \ ,__, # Passwords \ (oo)____ # Profiler (__) )\ ||--|| * [ Muris Kurgas | j0rgan@remote-exploit.org ] [ Mebus | https://github.com/Mebus/] usage: cupp.py [-h] [-i | -w FILENAME | -l | -a | -v] [-q] Common User Passwords Profiler optional arguments: -h, --help show this help message and exit -i, --interactive Interactive questions for user password profiling -w FILENAME Use this option to improve existing dictionary, or WyD.pl

### 5. Password Profiling #2 - Keyspace Technique and CUPP (command 2)

Keyspace Technique Another way of preparing a wordlist is by using the key-space technique. In this technique, we specify a range of characters, numbers, and symbols in our wordlist. crunch is one of many powerful tools for creating an offline wordlist. With crunch, we can specify numerous options, including min, max, and options as follows: The following example creates a wordlist containing all possible combinations of 2 characters, including 0-4 and a-d. We can use the -o argument and specify Documented artifact: crunch user@thm$ crunch 2 2 01234abcd -o crunch.txt Crunch will now generate the following amount of data: 243 bytes 0 MB 0 GB 0 TB 0 PB Crunch will now generate the following number of lines: xx crunch: 100% completed generating output

**Expected:** CUPP user@thm$ python3 cupp.py ___________ cupp.py! # Common \ # User \ ,__, # Passwords \ (oo)____ # Profiler (__) )\ ||--|| * [ Muris Kurgas | j0rgan@remote-exploit.org ] [ Mebus | https://github.com/Mebus/] usage: cupp.py [-h] [-i | -w FILENAME | -l | -a | -v] [-q] Common User Passwords Profiler optional arguments: -h, --help show this help message and exit -i, --interactive Interactive questions for user password profiling -w FILENAME Use this option to improve existing dictionary, or WyD.pl

### 6. Password Profiling #2 - Keyspace Technique and CUPP (command 3)

Keyspace Technique Another way of preparing a wordlist is by using the key-space technique. In this technique, we specify a range of characters, numbers, and symbols in our wordlist. crunch is one of many powerful tools for creating an offline wordlist. With crunch, we can specify numerous options, including min, max, and options as follows: The following example creates a wordlist containing all possible combinations of 2 characters, including 0-4 and a-d. We can use the -o argument and specify Documented artifact: crunch user@thm$ cat crunch.txt 00 01 02 03 04 0a 0b 0c 0d 10 . . . cb cc cd d0 d1 d2 d3 d4 da db dc dd

**Expected:** CUPP user@thm$ python3 cupp.py ___________ cupp.py! # Common \ # User \ ,__, # Passwords \ (oo)____ # Profiler (__) )\ ||--|| * [ Muris Kurgas | j0rgan@remote-exploit.org ] [ Mebus | https://github.com/Mebus/] usage: cupp.py [-h] [-i | -w FILENAME | -l | -a | -v] [-q] Common User Passwords Profiler optional arguments: -h, --help show this help message and exit -i, --interactive Interactive questions for user password profiling -w FILENAME Use this option to improve existing dictionary, or WyD.pl

### 7. Offline Attacks - Dictionary and Brute-Force

This section discusses offline attacks, including dictionary, brute-force, and rule-based attacks. Dictionary attack A dictionary attack is a technique used to guess passwords by using well-known words or phrases. The dictionary attack relies entirely on pre-gathered wordlists that were previously generated or found. It is important to choose or create the best candidate wordlist for your target in order to succeed in this attack. Let's explore performing a dictionary attack using what you've le Documented artifact: Dictionary attack user@machine$ hashcat -a 0 -m 0 f806fc5a2a0d5ba2471600758452799c /usr/share/wordlists/rockyou.txt hashcat (v6.1.1) starting... f806fc5a2a0d5ba2471600758452799c:rockyou Session..........: hashcat Status...........: Cracked Hash.Name........: MD5 Hash.Target......: f806fc5a2a0d5ba2471600758452799c Time.Started.....: Mon Oct 11 08:20:50 2021 (0 secs) Time.Estimated...: Mon Oct 11 08:20:50 2021 (0 secs) Guess.Base.......: File (/usr/share/wordlists/rockyou.txt

**Expected:** hash-identifier 8d6e34f987851aa599257d3831a1af040886842f ######################################################################### # __ __ __ ______ _____ # # /\ \/\ \ /\ \ /\__ _\ /\ _ `\ # # \ \ \_\ \ __ ____ \ \ \___ \/_/\ \/ \ \ \/\ \ # # \ \ _ \ /'__`\ / ,__\ \ \ _ `\ \ \ \ \ \ \ \ \ # # \ \ \ \ \/\ \_\ \_/\__, `\ \ \ \ \ \ \_\ \__ \ \ \_\ \ # # \ \_\ \_\ \___ \_\/\____/ \ \_\ \_\ /\_____\ \ \____/ # # \/_/\/_/\/__/\/_/\/___/ \/_/\/_/ \/_____/ \/___/ v1.2 # # By Zion3R # # www.Blackploit.co

### 8. Offline Attacks - Dictionary and Brute-Force (command 2)

This section discusses offline attacks, including dictionary, brute-force, and rule-based attacks. Dictionary attack A dictionary attack is a technique used to guess passwords by using well-known words or phrases. The dictionary attack relies entirely on pre-gathered wordlists that were previously generated or found. It is important to choose or create the best candidate wordlist for your target in order to succeed in this attack. Let's explore performing a dictionary attack using what you've le Documented artifact: Dictionary attack user@machine$ hashcat -a 0 -m 0 F806FC5A2A0D5BA2471600758452799C /usr/share/wordlists/rockyou.txt --show f806fc5a2a0d5ba2471600758452799c:rockyou

**Expected:** hash-identifier 8d6e34f987851aa599257d3831a1af040886842f ######################################################################### # __ __ __ ______ _____ # # /\ \/\ \ /\ \ /\__ _\ /\ _ `\ # # \ \ \_\ \ __ ____ \ \ \___ \/_/\ \/ \ \ \/\ \ # # \ \ _ \ /'__`\ / ,__\ \ \ _ `\ \ \ \ \ \ \ \ \ # # \ \ \ \ \/\ \_\ \_/\__, `\ \ \ \ \ \ \_\ \__ \ \ \_\ \ # # \ \_\ \_\ \___ \_\/\____/ \ \_\ \_\ /\_____\ \ \____/ # # \/_/\/_/\/__/\/_/\/___/ \/_/\/_/ \/_____/ \/___/ v1.2 # # By Zion3R # # www.Blackploit.co

### 9. Offline Attacks - Dictionary and Brute-Force (command 3)

This section discusses offline attacks, including dictionary, brute-force, and rule-based attacks. Dictionary attack A dictionary attack is a technique used to guess passwords by using well-known words or phrases. The dictionary attack relies entirely on pre-gathered wordlists that were previously generated or found. It is important to choose or create the best candidate wordlist for your target in order to succeed in this attack. Let's explore performing a dictionary attack using what you've le Documented artifact: Brute-Force attack user@machine$ hashcat --help ? | Charset ===+========= l | abcdefghijklmnopqrstuvwxyz u | ABCDEFGHIJKLMNOPQRSTUVWXYZ d | 0123456789 h | 0123456789abcdef H | 0123456789ABCDEF s | !"#$%&'()*+,-./:;?@[\]^_`{|}~ a | ?l?u?d?s b | 0x00 - 0xff

**Expected:** hash-identifier 8d6e34f987851aa599257d3831a1af040886842f ######################################################################### # __ __ __ ______ _____ # # /\ \/\ \ /\ \ /\__ _\ /\ _ `\ # # \ \ \_\ \ __ ____ \ \ \___ \/_/\ \/ \ \ \/\ \ # # \ \ _ \ /'__`\ / ,__\ \ \ _ `\ \ \ \ \ \ \ \ \ # # \ \ \ \ \/\ \_\ \_/\__, `\ \ \ \ \ \ \_\ \__ \ \ \_\ \ # # \ \_\ \_\ \___ \_\/\____/ \ \_\ \_\ /\_____\ \ \____/ # # \/_/\/_/\/__/\/_/\/___/ \/_/\/_/ \/_____/ \/___/ v1.2 # # By Zion3R # # www.Blackploit.co

### 10. Offline Attacks - Rule-Based

Rule-Based attacks Rule-Based attacks are also known as hybrid attacks. Rule-Based attacks assume the attacker knows something about the password policy. Rules are applied to create passwords within the guidelines of the given password policy and should, in theory, only generate valid passwords. Using pre-existing wordlists may be useful when generating passwords that fit a policy — for example, manipulating or 'mangling' a password such as 'password': p@ssword, Pa$$word, Passw0rd, and so on. Fo Documented artifact: Rule-based attack user@machine$ cat /etc/john/john.conf|grep "List.Rules:" | cut -d"." -f3 | cut -d":" -f2 | cut -d"]" -f1 | awk NF JumboSingle o1 o2 i1 i2 o1 i1 o2 i2 best64 d3ad0ne dive InsidePro T0XlC rockyou-30000 specific ShiftToggle Split Single Extra OldOffice Single-Extra Wordlist ShiftToggle Multiword best64 Jumbo KoreLogic T9

**Expected:** ┌──(kali㉿kali)-[~] └─$ cat /etc/john/john.conf | grep "List.Rules" [List.Rules:None] [List.Rules:Drop] [List.Rules:JumboSingle] [List.Rules:Single] .include [List.Rules:JumboSingle] [List.Rules:Extra] [List.Rules:Wordlist] [List.Rules:NT] [List.Rules:ShiftToggle] [List.Rules:Multiword] [List.Rules:PhrasePreprocess] [List.Rules:Phrase] [List.Rules:PhraseCaseOne] [List.Rules:PhraseWrap] [List.Rules:Split] [List.Rules:OldOffice] [List.Rules:o1] [List.Rules:o2] [List.Rules:o3] [List.Rules:o] .includ

### 11. Offline Attacks - Rule-Based (command 2)

Rule-Based attacks Rule-Based attacks are also known as hybrid attacks. Rule-Based attacks assume the attacker knows something about the password policy. Rules are applied to create passwords within the guidelines of the given password policy and should, in theory, only generate valid passwords. Using pre-existing wordlists may be useful when generating passwords that fit a policy — for example, manipulating or 'mangling' a password such as 'password': p@ssword, Pa$$word, Passw0rd, and so on. Fo Documented artifact: Rule-based attack user@machine$ john --wordlist=/tmp/single-password-list.txt --rules=best64 --stdout | wc -l Using default input encoding: UTF-8 Press 'q' or Ctrl-C to abort, almost any other key for status 76p 0:00:00:00 100.00% (2021-10-11 13:42) 1266p/s pordpo 76

**Expected:** ┌──(kali㉿kali)-[~] └─$ cat /etc/john/john.conf | grep "List.Rules" [List.Rules:None] [List.Rules:Drop] [List.Rules:JumboSingle] [List.Rules:Single] .include [List.Rules:JumboSingle] [List.Rules:Extra] [List.Rules:Wordlist] [List.Rules:NT] [List.Rules:ShiftToggle] [List.Rules:Multiword] [List.Rules:PhrasePreprocess] [List.Rules:Phrase] [List.Rules:PhraseCaseOne] [List.Rules:PhraseWrap] [List.Rules:Split] [List.Rules:OldOffice] [List.Rules:o1] [List.Rules:o2] [List.Rules:o3] [List.Rules:o] .includ

### 12. Offline Attacks - Rule-Based (command 3)

Rule-Based attacks Rule-Based attacks are also known as hybrid attacks. Rule-Based attacks assume the attacker knows something about the password policy. Rules are applied to create passwords within the guidelines of the given password policy and should, in theory, only generate valid passwords. Using pre-existing wordlists may be useful when generating passwords that fit a policy — for example, manipulating or 'mangling' a password such as 'password': p@ssword, Pa$$word, Passw0rd, and so on. Fo Documented artifact: ──(kali㉿kali)-[/tmp] └─$ nano single-password-list.txt ┌──(kali㉿kali)-[/tmp] └─$ cd /home/kali/Downloads ┌──(kali㉿kali)-[~/Downloads] └─$ john --wordlist=/tmp/single-password-list.txt --rules=best64 --stdout | wc -l Using default input encoding: UTF-8 Press 'q' or Ctrl-C to abort, almost any other key for status 75p 0:00:00:00 100.00% (2022-09-10 14:03) 750.0p/s tckmet 75

**Expected:** ┌──(kali㉿kali)-[~] └─$ cat /etc/john/john.conf | grep "List.Rules" [List.Rules:None] [List.Rules:Drop] [List.Rules:JumboSingle] [List.Rules:Single] .include [List.Rules:JumboSingle] [List.Rules:Extra] [List.Rules:Wordlist] [List.Rules:NT] [List.Rules:ShiftToggle] [List.Rules:Multiword] [List.Rules:PhrasePreprocess] [List.Rules:Phrase] [List.Rules:PhraseCaseOne] [List.Rules:PhraseWrap] [List.Rules:Split] [List.Rules:OldOffice] [List.Rules:o1] [List.Rules:o2] [List.Rules:o3] [List.Rules:o] .includ

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
