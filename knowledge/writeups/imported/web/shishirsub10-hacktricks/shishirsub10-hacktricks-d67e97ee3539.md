# AppArmor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-06A7FBF460CB74A8`
> Repository: shishirsub10/hacktricks
> Original path: linux-hardening/privilege-escalation/docker-security/apparmor.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/privilege-escalation/docker-security/apparmor.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

WhiteIntel is a dark-web fueled search engine that offers free functionalities to check if a company or its customers have been compromised by stealer malwares. Their primary goal of WhiteIntel is to combat account takeovers and ransomware attacks resulting from information-stealing malware. You can check their website and try their engine for free at: {% embed url="https://whiteintel.io" %}

## Concept

WhiteIntel is a dark-web fueled search engine that offers free functionalities to check if a company or its customers have been compromised by stealer malwares. Their primary goal of WhiteIntel is to combat account takeovers and ransomware attacks resulting from information-stealing malware. You can check their website and try their engine for free at: {% embed url="https://whiteintel.io" %}

## Objective

Reproduce the documented solution for AppArmor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- aa-genprof
- aa-genprof (command 2)
- aa-easyprof
- aa-easyprof (command 2)

## Tools

file, docker

## Phases

### analysis: aa-genprof

To easily start creating a profile apparmor can help you. It's possible to make apparmor inspect the actions performed by a binary and then let you decide which actions you want to allow or deny.\ You just need to run: Then, in a different console perform all the actions that the binary will usually perform: Then, in the first console press "s" and then in the recorded actions indicate if you want to ignore, allow, or whatever. When you have finished press "f" and the new profile will be created

```bash
sudo aa-genprof /path/to/binary
```

### analysis: aa-genprof (command 2)

To easily start creating a profile apparmor can help you. It's possible to make apparmor inspect the actions performed by a binary and then let you decide which actions you want to allow or deny.\ You just need to run: Then, in a different console perform all the actions that the binary will usually perform: Then, in the first console press "s" and then in the recorded actions indicate if you want to ignore, allow, or whatever. When you have finished press "f" and the new profile will be created

```bash
/path/to/binary -a dosomething
```

### analysis: aa-easyprof

You can also create a template of an apparmor profile of a binary with: {% hint style="info" %} Note that by default in a created profile nothing is allowed, so everything is denied. You will need to add lines like /etc/passwd r, to allow the binary read /etc/passwd for example. {% endhint %} You can then enforce the new profile with

```bash
sudo aa-easyprof /path/to/binary
# vim:syntax=apparmor
# AppArmor policy for binary
# ###AUTHOR###
# ###COPYRIGHT###
# ###COMMENT###

#include 

# No template variables specified

"/path/to/binary" {
  #include 

  # No abstractions specified

  # No policy groups specified

  # No read paths specified

  # No write paths specified
}
```

### analysis: aa-easyprof (command 2)

You can also create a template of an apparmor profile of a binary with: {% hint style="info" %} Note that by default in a created profile nothing is allowed, so everything is denied. You will need to add lines like /etc/passwd r, to allow the binary read /etc/passwd for example. {% endhint %} You can then enforce the new profile with

```bash
sudo apparmor_parser -a /etc/apparmor.d/path.to.binary
```

### analysis: Modifying a profile from logs

The following tool will read the logs and ask the user if he wants to permit some of the detected forbidden actions: {% hint style="info" %} Using the arrow keys you can select what you want to allow/deny/whatever {% endhint %}

```bash
sudo aa-logprof
```

### analysis: Logs

Example of AUDIT and DENIED logs from _/var/log/audit/audit.log_ of the executable service_bin: You can also get this information using:

```bash
type=AVC msg=audit(1610061880.392:286): apparmor="AUDIT" operation="getattr" profile="/bin/rcat" name="/dev/pts/1" pid=954 comm="service_bin" requested_mask="r" fsuid=1000 ouid=1000
type=AVC msg=audit(1610061880.392:287): apparmor="DENIED" operation="open" profile="/bin/rcat" name="/etc/hosts" pid=954 comm="service_bin" requested_mask="r" denied_mask="r" fsuid=1000 ouid=0
```

### analysis: Logs (command 2)

Example of AUDIT and DENIED logs from _/var/log/audit/audit.log_ of the executable service_bin: You can also get this information using:

```bash
sudo aa-notify -s 1 -v
Profile: /bin/service_bin
Operation: open
Name: /etc/passwd
Denied: r
Logfile: /var/log/audit/audit.log

Profile: /bin/service_bin
Operation: open
Name: /etc/hosts
Denied: r
Logfile: /var/log/audit/audit.log

AppArmor denials: 2 (since Wed Jan  6 23:51:08 2021)
For more information, please see: https://wiki.ubuntu.com/DebuggingApparmor
```

### analysis: Apparmor in Docker

Note how the profile docker-profile of docker is loaded by default: By default Apparmor docker-default profile is generated from https://github.com/moby/moby/tree/master/profiles/apparmor docker-default profile Summary: Access to all networking No capability is defined (However, some capabilities will come from including basic base rules i.e. #include \ ) Writing to any /proc file is not allowed Other subdirectories/files of /proc and /sys are denied read/write/lock/link/execute access Mount is

```bash
sudo aa-status
apparmor module is loaded.
50 profiles are loaded.
13 profiles are in enforce mode.
   /sbin/dhclient
   /usr/bin/lxc-start
   /usr/lib/NetworkManager/nm-dhcp-client.action
   /usr/lib/NetworkManager/nm-dhcp-helper
   /usr/lib/chromium-browser/chromium-browser//browser_java
   /usr/lib/chromium-browser/chromium-browser//browser_openjdk
   /usr/lib/chromium-browser/chromium-browser//sanitized_helper
   /usr/lib/connman/scripts/dhclient-script
   docker-default
```

**Expected:** output: Note that apparmor will even block capabilities privileges granted to the container by default.

### analysis: Apparmor in Docker (command 2)

Note how the profile docker-profile of docker is loaded by default: By default Apparmor docker-default profile is generated from https://github.com/moby/moby/tree/master/profiles/apparmor docker-default profile Summary: Access to all networking No capability is defined (However, some capabilities will come from including basic base rules i.e. #include \ ) Writing to any /proc file is not allowed Other subdirectories/files of /proc and /sys are denied read/write/lock/link/execute access Mount is

```bash
1 processes are in enforce mode.
   docker-default (825)
```

**Expected:** output: Note that apparmor will even block capabilities privileges granted to the container by default.

### analysis: Apparmor in Docker (command 3)

Note how the profile docker-profile of docker is loaded by default: By default Apparmor docker-default profile is generated from https://github.com/moby/moby/tree/master/profiles/apparmor docker-default profile Summary: Access to all networking No capability is defined (However, some capabilities will come from including basic base rules i.e. #include \ ) Writing to any /proc file is not allowed Other subdirectories/files of /proc and /sys are denied read/write/lock/link/execute access Mount is

```bash
docker run -it --cap-add SYS_ADMIN --security-opt seccomp=unconfined ubuntu /bin/bash
echo "" > /proc/stat
sh: 1: cannot create /proc/stat: Permission denied
```

**Expected:** output: Note that apparmor will even block capabilities privileges granted to the container by default.

### analysis: Example

(Example from here) To illustrate AppArmor functionality, I created a new Docker profile “mydocker” with the following line added: To activate the profile, we need to do the following: To list the profiles, we can do the following command. The command below is listing my new AppArmor profile. As shown below, we get error when trying to change “/etc/” since AppArmor profile is preventing write access to “/etc”.

```bash
docker run --rm -it --security-opt apparmor:mydocker -v ~/haproxy:/localhost busybox chmod 400 /etc/hostname
chmod: /etc/hostname: Permission denied
```

**Expected:** deny /etc/* w,   # deny write for all files directly in /etc (not in a subdir)
...
sudo apparmor_parser -r -W mydocker
...
$ sudo apparmor_status  | grep mydocker
   mydocker

### exploitation: AppArmor Docker Bypass1

You can find which apparmor profile is running a container using: Then, you can run the following line to find the exact profile being used: In the weird case you can modify the apparmor docker profile and reload it. You could remove the restrictions and "bypass" them.

```bash
docker inspect 9d622d73a614 | grep lowpriv
        "AppArmorProfile": "lowpriv",
                "apparmor=lowpriv"
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `linux-hardening/privilege-escalation/docker-security/apparmor.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/privilege-escalation/docker-security/apparmor.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
