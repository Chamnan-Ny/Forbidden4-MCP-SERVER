---
id: challenge-vulnnet-9aaa54
name: VulnNet
description: Welcome to my another writeup! In this TryHackMe VulnNet room, there are tons of stuff that's worth learning! Without further ado, let's dive in.
category: web
triggers: [vulnnet, sql_injection, tryhackme]
tools: [nmap, ffuf, curl, netcat, file, john]
artifacts: [.tgz]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-086530d5630a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# VulnNet

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-086530d5630a.json` (`TECH-7EC7DBF35FB53EC8`)
**Source validation:** `imported`

## When to use

- VulnNet
- sql_injection
- TryHackMe

## Steps

### 1. HTTP On Port 80:

Fuzzing subdomain with ffuf: Add broadcast into /etc/hosts file: In http://vulnnet.thm/js/index7ed54732.js, this JavaScript revealed the subdomain that we just found via ffuf: In http://vulnnet.thm/js/indexd8338055.js, this JavaScript revealed the index.php accept referer GET parameter: In the broadcast subdomain, it'll prompt for a basic authentication, which is not useful at the moment: However in the referer GET parameter, it appears to be vulnerable to LFI, or Local File Inclusion. http://vu Documented artifact: ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# cat /etc/hosts 127.0.0.1 localhost # The following lines are desirable for IPv6 capable hosts ::1 localhost ip6-localhost ip6-loopback ff02::1 ip6-allnodes ff02::2 ip6-allrouters {target_ip} vulnnet.thm broadcast.vulnnet.thm

**Expected:** ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# ffuf -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt -u http://vulnnet.thm/ -H "HOST: FUZZ.vulnnet.thm" -fw 1689 [...] ________________________________________________ :: Method : GET :: URL : http://vulnnet.thm/ :: Wordlist : FUZZ: /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt :: Header : Host: FUZZ.vulnnet.thm :: Follow redirects : false :: Calibration : false :: Timeout : 10 :: Threads : 40 :: Matcher : Respons

### 2. HTTP On Port 80: (command 2)

Fuzzing subdomain with ffuf: Add broadcast into /etc/hosts file: In http://vulnnet.thm/js/index7ed54732.js, this JavaScript revealed the subdomain that we just found via ffuf: In http://vulnnet.thm/js/indexd8338055.js, this JavaScript revealed the index.php accept referer GET parameter: In the broadcast subdomain, it'll prompt for a basic authentication, which is not useful at the moment: However in the referer GET parameter, it appears to be vulnerable to LFI, or Local File Inclusion. http://vu

```bash
t.p="http://broadcast.vulnnet.thm",t(t.s=0)
```

**Expected:** ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# ffuf -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt -u http://vulnnet.thm/ -H "HOST: FUZZ.vulnnet.thm" -fw 1689 [...] ________________________________________________ :: Method : GET :: URL : http://vulnnet.thm/ :: Wordlist : FUZZ: /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt :: Header : Host: FUZZ.vulnnet.thm :: Follow redirects : false :: Calibration : false :: Timeout : 10 :: Threads : 40 :: Matcher : Respons

### 3. HTTP On Port 80: (command 3)

Fuzzing subdomain with ffuf: Add broadcast into /etc/hosts file: In http://vulnnet.thm/js/index7ed54732.js, this JavaScript revealed the subdomain that we just found via ffuf: In http://vulnnet.thm/js/indexd8338055.js, this JavaScript revealed the index.php accept referer GET parameter: In the broadcast subdomain, it'll prompt for a basic authentication, which is not useful at the moment: However in the referer GET parameter, it appears to be vulnerable to LFI, or Local File Inclusion. http://vu

```bash
n.p="http://vulnnet.thm/index.php?referer=",n(n.s=0)
```

**Expected:** ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# ffuf -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt -u http://vulnnet.thm/ -H "HOST: FUZZ.vulnnet.thm" -fw 1689 [...] ________________________________________________ :: Method : GET :: URL : http://vulnnet.thm/ :: Wordlist : FUZZ: /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt :: Header : Host: FUZZ.vulnnet.thm :: Follow redirects : false :: Calibration : false :: Timeout : 10 :: Threads : 40 :: Matcher : Respons

### 4. www-data to server-management:

Since the initial shell is www-data, our final goal is to escalate to root. In the /etc/passwd file, there are 2 users that are interesting: root, server-management Cronjob: We also saw there is a cronjob that might escalate to root: backupsrv.sh Looks like it's backuping user server-management Documents files. However, www-data can't read server-management user's file. Hence, we need to escalate to server-management first. First, let's find any files that are interesting for us of user server-m

```bash
cat /etc/passwd

root:x:0:0:root:/root:/bin/bash
[...]
server-management:x:1000:1000:server-management,,,:/home/server-management:/bin/bash
[...]
```

**Expected:** ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# curl -u developers:[Redacted] http://broadcast.vulnnet.thm/actions/CB_BEATS_UPLOAD_DIR/ssh-backup.tar.gz -o ssh-backup.tar.gz ... ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# gunzip ssh-backup.tar.gz ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# tar -xf ssh-backup.tar ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# ls -lah [...] -rw------- 1 nam nam 1.8K Jan 24 2021 id_rsa -rw-r--r-- 1 root root 3.5K Jul 11 03:53 ssh-backup.tar ... ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNe

### 5. www-data to server-management: (command 2)

Since the initial shell is www-data, our final goal is to escalate to root. In the /etc/passwd file, there are 2 users that are interesting: root, server-management Cronjob: We also saw there is a cronjob that might escalate to root: backupsrv.sh Looks like it's backuping user server-management Documents files. However, www-data can't read server-management user's file. Hence, we need to escalate to server-management first. First, let's find any files that are interesting for us of user server-m

```bash
cat /etc/crontab
[...]
# m h dom mon dow user	command
*/2   * * * *	root	/var/opt/backupsrv.sh
```

**Expected:** ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# curl -u developers:[Redacted] http://broadcast.vulnnet.thm/actions/CB_BEATS_UPLOAD_DIR/ssh-backup.tar.gz -o ssh-backup.tar.gz ... ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# gunzip ssh-backup.tar.gz ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# tar -xf ssh-backup.tar ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# ls -lah [...] -rw------- 1 nam nam 1.8K Jan 24 2021 id_rsa -rw-r--r-- 1 root root 3.5K Jul 11 03:53 ssh-backup.tar ... ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNe

### 6. www-data to server-management: (command 3)

Since the initial shell is www-data, our final goal is to escalate to root. In the /etc/passwd file, there are 2 users that are interesting: root, server-management Cronjob: We also saw there is a cronjob that might escalate to root: backupsrv.sh Looks like it's backuping user server-management Documents files. However, www-data can't read server-management user's file. Hence, we need to escalate to server-management first. First, let's find any files that are interesting for us of user server-m

```bash
cat /var/opt/backupsrv.sh
#!/bin/bash

# Where to backup to.
dest="/var/backups"

# What to backup.
cd /home/server-management/Documents
backup_files="*"

# Create archive filename.
day=$(date +%A)
hostname=$(hostname -s)
archive_file="$hostname-$day.tgz"

# Print start status message.
echo "Backing up $backup_files to $dest/$archive_file"
date
echo

# Backup the files using tar.
tar czf $dest/$archive_file $backup_files

# Print end status message.
echo
echo "Backup finished"
date

# Long listing of files in $dest to check file sizes.
ls -lh $dest
```

**Expected:** ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# curl -u developers:[Redacted] http://broadcast.vulnnet.thm/actions/CB_BEATS_UPLOAD_DIR/ssh-backup.tar.gz -o ssh-backup.tar.gz ... ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# gunzip ssh-backup.tar.gz ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# tar -xf ssh-backup.tar ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNet] └─# ls -lah [...] -rw------- 1 nam nam 1.8K Jan 24 2021 id_rsa -rw-r--r-- 1 root root 3.5K Jul 11 03:53 ssh-backup.tar ... ┌──(root💀nam)-[~/ctf/thm/ctf/VulnNe

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
