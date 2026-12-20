# Tony the Tiger

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BC9FCDBD7527880C`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Tony the Tiger.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Tony%20the%20Tiger.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Start Machine Firstly, ensure you are connected to the TryHackMe network via either the VPN Service or Kali Instance (subscribed members only). If you are not using the Kali Instance, you can verify connectivity to the THM network on the "access" page. Or if you are new, you can learn how to connect by visiting the OpenVPN Room. Please allow up towards five minutes for this instance to fully boot - even as a subscribed member. This is not a TryHackMe or AWS bottleneck, rather Java being Java and the web application taking time to fully initialise after boot. Your Instance IP Address: MACHINE_IP Deploying now and proceeding with the material below should allow for plenty of time for the insta

## Concept

Start Machine Firstly, ensure you are connected to the TryHackMe network via either the VPN Service or Kali Instance (subscribed members only). If you are not using the Kali Instance, you can verify connectivity to the THM network on the "access" page. Or if you are new, you can learn how to connect by visiting the OpenVPN Room. Please allow up towards five minutes for this instance to fully boot - even as a subscribed member. This is not a TryHackMe or AWS bottleneck, rather Java being Java and the web application taking time to fully initialise after boot. Your Instance IP Address: MACHINE_IP Deploying now and proceeding with the material below should allow for plenty of time for the insta

## Objective

Reproduce the documented solution for Tony the Tiger and recover the flag.

## Prerequisites

- Install: pip install -r requires.txt; sudo apt-get install screen wget curl; sudo apt-get install openjdk-7-jre

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Find Tony's Flag!
- Exploit!
- Find User JBoss' flag!

## Tools

nmap, curl, wget, netcat, python, strings, file, hashcat, john, git

## Phases

### recon: Reconnaissance

Your first reaction to being presented with an instance should be information gathering. Answer the questions below What service is running on port "8080" Apache Tomcat/Coyote JSP engine 1.1* What is the name of the front-end application running on "8080"? JBoss*

**Expected:** ┌──(kali㉿kali)-[/]
└─$ rustscan -a {target_ip} --ulimit 5500 -b 65535 -- -A
.----. .-. .-. .----..---.  .----. .---.   .--.  .-. .-.
| {}  }| { } |{ {__ {_   _}{ {__  /  ___} / {} \ |  `| |
| .-. \| {_} |.-._} } | |  .-._} }\     }/  /\  \| |\  |
`-' `-'`-----'`----'  `-'  `----'  `---' `-'  `-'`-' `-'
The Modern Day Port Scanner.
________________________________________
: https://discord.gg/GFrQsGy           :
: https://github.com/RustScan/RustScan :
 --------------------------------------
Real hackers hack time ⌛

[~] The config file is expected to be at "/home/kali/.rustscan.toml"
[~] Automatically increasing ulimit value to 5500.
[!] File limit is lower than default batch size. Consider upping with --ulimit. May cause harm to sensitive servers
Open {target_ip}:22
Open {target_ip}:80
Open {target_ip}:1090
Open {target_ip}:1091
Open {target_ip}:1098
Open {target_ip}:1099
Open {target_ip}:3873
Open {target_ip}:4446
Open {target_ip}:4713
Open {target_ip}:4712
Open {target_ip}

### flag_recovery: Find Tony's Flag!

Tony has started a _totally_ unbiased blog about taste-testing various cereals! He'd love for you to have a read... Answer the questions below This flag will have the formatting of "<REDACTED_FLAG>" <REDACTED_FLAG>*

Documented artifact:
┌──(kali㉿kali)-[/]
└─$ curl -s http://{target_ip}/posts/frosted-flakes/ | grep img
  

    

┌──(kali㉿kali)-[~]
└─$ wget https://i.imgur.com/be2sOV9.jpg
--2022-12-28 13:45:09--  https://i.imgur.com/be2sOV9.jpg
Resolving i.imgur.com (i.imgur.com)... {target_ip}
Connecting to i.imgur.com (i.imgur.com)|{target_ip}|:443... connected.
HTTP request sent, awaiting response... 200 OK
Length: 84746 (83K) [image/jpeg]
Saving to: ‘be2sOV9.jpg’

be2sOV9.jpg                 100%[=========================================>]  82.76K  --.-KB/s    in 0.1s    

2022-12-28 13:45:10 (823 KB/s) - ‘be2sOV9.jpg’ saved [84746/84746]

┌──(kali㉿kali)-[~]
└─$ strings be2sOV9.jpg | grep THM 
}<REDACTED_FLAG>
'<REDACTED_FLAG>(dQ

### exploitation: Exploit!

Download the attached resources (48.3MB~) to this task by pressing the "Download" icon within this task. FILE NAME: jboss.zip (48.3MB~) MD5 CHECKSUM: ED2B009552080A4E0615451DB0769F8B The attached resources are compiled together to ensure that everyone is able to complete the exploit, these resources are not my own creations (although have been very slightly modified for compatibility) and all credit is retained to the respective authors listed within "credits.txt" as well as the end of the room.

**Expected:** https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/CVE%20Exploits/JBoss%20CVE-2015-7501.py

https://github.com/byt3bl33d3r/java-deserialization-exploits/blob/master/JBoss/jboss.py

┌──(kali㉿kali)-[~/tony_tiger/jboss]
└─$ ls
credits.txt  exploit.py  ysoserial.jar
                                                                                                              
┌──(kali㉿kali)-[~/tony_tiger/jboss]
└─$ cat credits.txt  

----------------------------
DISCLAIMER:
----------------------------

I (CMNatic) do not claim any credit for the following code provided, I have merely gathered it together for use on THM for educational purposes.

All accredition is to the respective authors. 

----------------------------
(CVE-2015-7501 - exploit.py)
----------------------------
For the PoC Exploit written in Python (exploit.py): 

Author: @byt3bl33d3r
Website: https://github.com/byt3bl33d3r
Available at: https://github.com/byt3bl33d3r/java-deserialization-exploits/blob/master

### flag_recovery: Find User JBoss' flag!

Knowledge of the Linux (specifically Ubuntu/Debian)'s file system structure & permissions is expected. If you are struggling, I strongly advise checking out the Linux Fundamentals module. Answer the questions below This flag has the formatting of "<REDACTED_FLAG>" <REDACTED_FLAG>*

Documented artifact:
cmnatic@thm-java-deserial:/$ find / -type f -name user.txt 2>/dev/null

cmnatic@thm-java-deserial:/$ grep -R "<REDACTED_FLAG>" 2>/dev/null

home/jboss/.jboss.txt:<REDACTED_FLAG>
home/jboss/.bash_history:echo "<REDACTED_FLAG>" > jboss.txt

### privilege_escalation: Escalation!

Normal boot-to-root expectations apply here! It is located in /root/root.txt. Get cracking :) Answer the questions below The final flag does not have the formatting of "<REDACTED_FLAG>" We will, we will Rock You... zxcvbnm123456789*

**Expected:** cmnatic@thm-java-deserial:/home/jboss$ ls -lah
total 36K
drwxr-xr-x 3 jboss   jboss   4.0K Mar  7  2020 .
drwxr-xr-x 5 root    root    4.0K Mar  6  2020 ..
-rwxrwxrwx 1 jboss   jboss    181 Mar  7  2020 .bash_history
-rw-r--r-- 1 jboss   jboss    220 Mar  6  2020 .bash_logout
-rw-r--r-- 1 jboss   jboss   3.6K Mar  6  2020 .bashrc
drwx------ 2 jboss   jboss   4.0K Mar  7  2020 .cache
-rw-rw-r-- 1 cmnatic cmnatic   38 Mar  6  2020 .jboss.txt
-rw-r--r-- 1 jboss   jboss    675 Mar  6  2020 .profile
-rw-r--r-- 1 cmnatic cmnatic  368 Mar  6  2020 note
cmnatic@thm-java-deserial:/home/jboss$ cat .jboss.txt
<REDACTED_FLAG>
cmnatic@thm-java-deserial:/home/jboss$ cat .bash_history
touch jboss.txt
echo "<REDACTED_FLAG>" > jboss.txt
mv jboss.txt .jboss.txt
exit
sudo -l
exit
ls
ls -lah
nano .bash_history
ls
cd ~
ls
nano .bash_history 
exit
cmnatic@thm-java-deserial:/home/jboss$ cat note
Hey JBoss!

Following your email, I have tried to replicate the issues

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Tony the Tiger.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Tony%20the%20Tiger.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
