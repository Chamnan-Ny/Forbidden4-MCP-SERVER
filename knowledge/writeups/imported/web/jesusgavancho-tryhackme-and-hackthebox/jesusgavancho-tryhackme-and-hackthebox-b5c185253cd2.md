# Hardening Basics Part 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF419980EA1325DF`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Hardening Basics Part 1.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Hardening%20Basics%20Part%201.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to the walkthrough for Harden. In this room, we will explore the different ways to protect an Ubuntu 18.04 Server. Tasks will cover a wide range of hardening topics with challenges along the way to prove your mettle and test your knowledge. You can look forward to the following topics: User Accounts Firewall Security SSH and Encryption Mandatory Access Control There are no questions related to performing tasks on a virtual machine. However, I have provided a semi-configured Ubuntu 18.04 environment for you to play around with while you go through the different tasks. Things that have been configured at a basic level will be: Users PAM Permissions Passwords And that's it! I'll leave y

## Concept

Welcome to the walkthrough for Harden. In this room, we will explore the different ways to protect an Ubuntu 18.04 Server. Tasks will cover a wide range of hardening topics with challenges along the way to prove your mettle and test your knowledge. You can look forward to the following topics: User Accounts Firewall Security SSH and Encryption Mandatory Access Control There are no questions related to performing tasks on a virtual machine. However, I have provided a semi-configured Ubuntu 18.04 environment for you to play around with while you go through the different tasks. Things that have been configured at a basic level will be: Users PAM Permissions Passwords And that's it! I'll leave y

## Objective

Reproduce the documented solution for Hardening Basics Part 1 and recover the flag.

## Prerequisites

- Configuring Other Password Requirements ﻿In the Security world, when we talk about passwords, there's 4 important concepts that relate to passwords. They are: Password complexity Password length Password expiration Password history We already covered the first 2 in previous tasks by configuring pwquality for our server. Now let's cover the last 2. Password Expiration When we open /etc/login.defs,  Install: sudo apt install ufw

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Sudo (Part 1)
- Sudo (Part 2)
- Disabling Root Access
- Disabling Root Access (command 2)

## Tools

file

## Phases

### privilege_escalation: Sudo (Part 1)

https://xkcd.com/149/ What is sudo? sudo stands for "super-user do". Sudo allows any non-root user to run applications as root. It's as simple as that. Why is sudo Important? sudo is important to system administrators because it means they can allow certain users to perform actions with sudo while still having that user keep his/her privileges. Let's say Nick is a Junior System Administrator and he's asked by his senior to perform some tasks. He's asked to: Install a package that the team will n

Documented artifact:
# User alias specification
User_Alias     ADMINS = spooky, james
               ADMINS ALL=(ALL) ALL

**Expected:** returns back to Nick's default privileges.

### privilege_escalation: Sudo (Part 2)

Setting Up sudo for Only Certain Delegated Privileges﻿ Assigning Command Aliases ﻿In the previous task, we saw how we can add users to the sudo group, and set up a User Alias in the sudo policy file, visudo. I know I've hammered this point a lot in these two tasks, but the next method that we'll talk about here will ensure that users are assigned to the groups they belong to and only are allowed access to the programs they need to complete their daily tasks. This is how sudo aligns with the prin

Documented artifact:
# Cmnd alias specification
Cmnd_ALias SYSTEM = /usr/bin/systemctl restart , /usr/bin/systemctl restart ssh, /bin/chmod

### analysis: Disabling Root Access

Disabling Root Access Restrict Root Shell Access Generally it's a good idea to restrict root access. You can do this through several methods: Disabling the root login shell Disabling root SSH login Disabling root using PAM (Password Authentication Module) Disable Root Login Shell Disabling the root login shell is a very simple task. You need to edit the /etc/passwd file to be the following: Normally, this is set to /bin/bash but setting it to /usr/sbin/nologin will politely reject the root login

Documented artifact:
spooky@harden:/etc/ssh$ cat sshd_config
#       $OpenBSD: sshd_config,v 1.101 2017/03/14 07:19:07 djm Exp $

# This is the sshd server system-wide configuration file.  See
# sshd_config(5) for more information.

# This sshd was compiled with PATH=/usr/bin:/bin:/usr/sbin:/sbin

# The strategy used for options in the default sshd_config shipped with
# OpenSSH is to specify options with their default value where
# possible, but leave them commented.  Uncommented options override the
# default value.

#Port 22
#AddressFamily any
#ListenAddress 0.0.0.0
#ListenAddress ::

#HostKey /etc/ssh/ssh_host_rsa_key
#HostKey /etc/ssh/ssh_host_ecdsa_key
#HostKey /etc/ssh/ssh_host_ed25519_key

# Ciphers and keying
#RekeyLimit default none

# Logging
#SyslogFacility AUTH
#LogLevel INFO

# Authentication:

#LoginGraceTime 2m
PermitRootLogin yes

in this case just change yes to no
PermitRootLogin no

**Expected:** root:x:0:0:root:/root:/usr/sbin/nologin

### analysis: Disabling Root Access (command 2)

Disabling Root Access Restrict Root Shell Access Generally it's a good idea to restrict root access. You can do this through several methods: Disabling the root login shell Disabling root SSH login Disabling root using PAM (Password Authentication Module) Disable Root Login Shell Disabling the root login shell is a very simple task. You need to edit the /etc/passwd file to be the following: Normally, this is set to /bin/bash but setting it to /usr/sbin/nologin will politely reject the root login

Documented artifact:
# Custom PAM Configurations
auth    required        pam_listfile.so \
        onerr=succeed   item=user       sense=deny      file=/etc/ssh/deniedusers

root@harden:/etc/ssh# cat deniedusers 
root

**Expected:** root:x:0:0:root:/root:/usr/sbin/nologin

### analysis: Disabling Root Access (command 3)

Disabling Root Access Restrict Root Shell Access Generally it's a good idea to restrict root access. You can do this through several methods: Disabling the root login shell Disabling root SSH login Disabling root using PAM (Password Authentication Module) Disable Root Login Shell Disabling the root login shell is a very simple task. You need to edit the /etc/passwd file to be the following: Normally, this is set to /bin/bash but setting it to /usr/sbin/nologin will politely reject the root login

Documented artifact:
spooky@harden:/etc/pam.d$ sudoedit hi
spooky@harden:/etc/pam.d$ ls
atd              common-session-noninteractive  runuser
chfn             cron                           runuser-l
chpasswd         hi                             sshd
chsh             login                          su
common-account   newusers                       sudo
common-auth      other                          systemd-user
common-password  passwd                         vmtoolsd
common-session   polkit-1
spooky@harden:/etc/pam.d$ cat hi
hi

spooky@harden:/etc/pam.d$ nano hi (with nano, vim, vi cannot modified, just only with sudoedit)
spooky@harden:/etc/pam.d$ sudoedit hi
spooky@harden:/etc/pam.d$ cat hi
hi :)

**Expected:** root:x:0:0:root:/root:/usr/sbin/nologin

### analysis: Configuring Password Complexity

Pwquality ﻿Pwquality is a PAM module that allows you to configure password complexity requirements for your users. It's fairly easy to install on Ubuntu. You'll do sudo apt-get install libpam-pwquality. Once installed, it automatically adds an entry into the /etc/pam.d/common-password file. The pam.d directory is just another location where PAM adds files for basic services like ssh, basic login, etc. Remember from before how to read this? There's a few differences but let's take a look: passwor

Documented artifact:
spooky@harden:/etc/pam.d$ cat common-password | grep pwquality
password        requisite                       pam_pwquality.so retry=3,minlen=8,difok=3,lcredit=-1,ucredit=-1,dcredit=-1,ocredit=-1

**Expected:** returning with an error If we look at a few lines from the pwquality.

**Fallback:** if the the module fails, the operation is immediately terminated with a failure without invoking other modules pam_pwquality.

### analysis: Configuring Password Complexity (command 2)

Pwquality ﻿Pwquality is a PAM module that allows you to configure password complexity requirements for your users. It's fairly easy to install on Ubuntu. You'll do sudo apt-get install libpam-pwquality. Once installed, it automatically adds an entry into the /etc/pam.d/common-password file. The pam.d directory is just another location where PAM adds files for basic services like ssh, basic login, etc. Remember from before how to read this? There's a few differences but let's take a look: passwor

Documented artifact:
spooky@harden:/etc/security$ cat pwquality.conf 
# Configuration for systemwide password quality limits
# Defaults:
#
# Number of characters in the new password that must not be present in the
# old password.
# difok = 1
#
# Minimum acceptable size for the new password (plus one if
# credits are not disabled which is the default). (See pam_cracklib manual.)
# Cannot be set to lower value than 6.
# minlen = 8
#
# The maximum credit for having digits in the new password. If less than 0
# it is the minimum number of digits in the new password.
# dcredit = 0
#
# The maximum credit for having uppercase characters in the new password.
# If less than 0 it is the minimum number of uppercase characters in the new
# password.
# ucredit = 0
#
# The maximum credit for having lowercase characters in the new password.
# If less than 0 it is the minimum number of lowercase characters in the new
# password.
# lcredit = 0
#
# The maximum credit for having other characters in the

**Expected:** returning with an error If we look at a few lines from the pwquality.

**Fallback:** if the the module fails, the operation is immediately terminated with a failure without invoking other modules pam_pwquality.

### analysis: Configuring Other Password Requirements

Configuring Other Password Requirements ﻿In the Security world, when we talk about passwords, there's 4 important concepts that relate to passwords. They are: Password complexity Password length Password expiration Password history We already covered the first 2 in previous tasks by configuring pwquality for our server. Now let's cover the last 2. Password Expiration When we open /etc/login.defs, and scroll down to the "Password aging controls" section, we can set password expiration here. There

Documented artifact:
spooky@harden:/etc$ cat login.defs | grep PASS_
#       PASS_MAX_DAYS   Maximum number of days a password may be used.
#       PASS_MIN_DAYS   Minimum number of days allowed between password changes.
#       PASS_WARN_AGE   Number of days warning given before a password expires.
PASS_MAX_DAYS   99999
PASS_MIN_DAYS   0
PASS_WARN_AGE   7

### analysis: Configuring Other Password Requirements (command 2)

Configuring Other Password Requirements ﻿In the Security world, when we talk about passwords, there's 4 important concepts that relate to passwords. They are: Password complexity Password length Password expiration Password history We already covered the first 2 in previous tasks by configuring pwquality for our server. Now let's cover the last 2. Password Expiration When we open /etc/login.defs, and scroll down to the "Password aging controls" section, we can set password expiration here. There

Documented artifact:
spooky@harden:/etc/security$ sudo -s
root@harden:/etc/security# sudoedit opasswd 

# here are the per-ackage modules (the "Primary" block)
password        required        pam_pwhistory.so remember=2 retry=3
password        (success=1 default=ignore)      pam_unix.so use_authtok obscure sha512 shadow

### analysis: ~~~~~ Chapter 1 Quiz ~~~~~

Summary We've gone through quite a bit of material. And to be honest, I could have included more. There's a lot to securing user accounts in Linux. There's lots of ways to do so and lots of things to think of when preparing to secure user accounts. The material included here only accounts for some of the things you can do. But, overall I feel these are the most important things and the things you'd see on a regular basis if you were a system admin that handles Linux machines. So take some time t

```text
root@harden:/etc# cat sudoers
#
# This file MUST be edited with the 'visudo' command as root.
#
# Please consider adding local content in /etc/sudoers.d/ instead of
# directly modifying this file.
#
# See the man page for details on how to write a sudoers file.
#
Defaults        env_reset
Defaults        mail_badpass
Defaults        secure_path="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/snap/bin"

# Host alias specification

# User alias specification

# Cmnd alias specification

# User privilege specification
root    ALL=(ALL:ALL) ALL

# Members of the admin group may gain root privileges
%admin ALL=(ALL) ALL

# Allow members of group sudo to execute any command
%sudo   ALL=(ALL:ALL) ALL

# See sudoers(5) for more information on "#include" directives:

#includedir /etc/sudoers.d
# User alias specification
User_Alias     ADMINS = spooky, james
               ADMINS ALL=(ALL) ALL

or sudo visudo
```

### analysis: iptables Configuration

iptables Configuration Now that you've learned what the different Chains are for the Filter table, we can get started on configuring our empty table and add some rules. In security, these rules that are added are commonly called an Access Control List (ACL). These rules determine the traffic that is allowed in and out of our network. In our case, our ACL will only define the rules for our single host. In a real network, a much more robust Firewall would be used (possibly a network-based Firewall

Documented artifact:
root@harden:/etc# sudo iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
root@harden:/etc# sudo iptables -L
Chain INPUT (policy DROP)
target     prot opt source               destination         
ufw-before-logging-input  all  --  anywhere             anywhere            
ufw-before-input  all  --  anywhere             anywhere            
ufw-after-input  all  --  anywhere             anywhere            
ufw-after-logging-input  all  --  anywhere             anywhere            
ufw-reject-input  all  --  anywhere             anywhere            
ufw-track-input  all  --  anywhere             anywhere            
ACCEPT     all  --  anywhere             anywhere             ctstate RELATED,ESTABLISHED

Chain FORWARD (policy DROP)
target     prot opt source               destination         
ufw-before-logging-forward  all  --  anywhere             anywhere            
ufw-before-forward  all  --  anywhere             anywhere            
uf

**Expected:** sudo iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
...
sudo iptables -A INPUT -p tcp --dport ssh -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 21 -j ACCEPT
sudo iptables -A INPUT -p udp --dport 4380 -j ACCEPT
...
sudo iptables -A INPUT -p tcp --dport smb -j DROP
...
sudo iptables -A INPUT -j DROP

### analysis: Basic Uncomplicated Firewall for Ubuntu & Chapter 2 Quiz

Uncomplicated Firewall The Uncomplicated Firewall (UFW) is meant to make creating Firewall rules less complicated. It provides a friendly way to create an IPv4 (or v6) based Firewall. By default, UFW is disabled. You can check the status of UFW with sudo ufw status (UFW must be run as root). To enable UFW, you simply do sudo ufw enable. And to disable you do sudo ufw disable. Ez-pz. Allowing and Denying Ports It's actually really easy to allow and deny things with UFW. The basic format is as fol

Documented artifact:
root@harden:/etc# sudo ufw status
Status: active

To                         Action      From
--                         ------      ----
80                         DENY        Anywhere                  
22/tcp                     ALLOW       Anywhere                  
80 (v6)                    DENY        Anywhere (v6)             
22/tcp (v6)                ALLOW       Anywhere (v6)             

┌──(kali㉿kali)-[~]
└─$ ufw                               
Command 'ufw' not found, but can be installed with:
sudo apt install ufw
Do you want to install it? (N/y)y
sudo apt install ufw

┌──(kali㉿kali)-[~]
└─$ sudo ufw enable
Firewall is active and enabled on system startup
                                                                  
┌──(kali㉿kali)-[~]
└─$ sudo ufw status
Status: active

root@harden:/etc# sudo ufw allow 80
Rule updated
Rule updated (v6)
root@harden:/etc# sudo ufw status
Status: active

To                         Action      From
--

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Hardening Basics Part 1.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Hardening%20Basics%20Part%201.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
