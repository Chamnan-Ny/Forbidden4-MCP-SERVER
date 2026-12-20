---
id: challenge-cmess-f8a972
name: CMesS
description: Welcome to my another writeup! In this TryHackMe CMesS room, there are tons of stuff that's worth learning! Without further ado, let's dive in.
category: crypto
triggers: [cmess, rsa, tryhackme]
tools: [nmap, ffuf, wget, file]
artifacts: [.txt, .gz]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-b687a5aace40
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CMesS

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-b687a5aace40.json` (`TECH-EDB6F6BD5E5E3F67`)
**Source validation:** `imported`

## When to use

- CMesS
- rsa
- TryHackMe

## Steps

### 1. HTTP Port:

Use ffuf to fuzz the subdomain: We found dev subdomain. Add dev.cmess.thm in /etc/hosts. http://dev.cmess.thm/ content: Since we now have the andre credential, we can login to the Gila CMS admin panel with his email and password. Documented artifact: ┌──(root💀nam)-[~/ctf/thm/ctf/CMesS] └─# ffuf -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt -u http://cmess.thm/ -H "HOST: FUZZ.cmess.thm" -fw 522 /'___\ /'___\ /'___\ /\ \__/ /\ \__/ __ __ /\ \__/ \ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\ \ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/ \ \_\ \ \_\ \ \____/ \ \_\ \/_/ \/_/ \/___/ \/_/ v1.5.0 Kali Exclusive <3 ________________________________________________ :: Method : GET :: URL : http://cmess.thm/ :: Wordlist : FUZZ: /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt :: Header : Host: FUZZ.cmess.thm :: Follow redirects : false :: Calibration : false :: Timeout : 10 :: Threads : 40 :: Matcher : Response status: 200,204,301,302,307,401,403,405,500 :: Filter : Response words: 

### 2. HTTP Port: (command 2)

Use ffuf to fuzz the subdomain: We found dev subdomain. Add dev.cmess.thm in /etc/hosts. http://dev.cmess.thm/ content: Since we now have the andre credential, we can login to the Gila CMS admin panel with his email and password. Documented artifact: ┌──(root💀nam)-[~/ctf/thm/ctf/CMesS] └─# nano /etc/hosts 127.0.0.1 localhost # The following lines are desirable for IPv6 capable hosts ::1 localhost ip6-localhost ip6-loopback ff02::1 ip6-allnodes ff02::2 ip6-allrouters {target_ip} cmess.thm dev.cmess.thm

### 3. www-data to andre:

In the "File Manager", we can also see there is a config.php file, which contains MySQL database configuration, such as user and password. We can now login into MySQL database and dump the entire database: mysqldump -uroot -p[redacted] --all-databases > /var/www/html/assets/databases.sql Now we can download the databases via wget: By looking through the database dump, we can see there is a hash for andre user: However, I found that this hash is uncrackable. By enumerating much deeper, I found a

**Expected:** ┌──(root💀nam)-[~/ctf/thm/ctf/CMesS] └─# wget http://cmess.thm/assets/databases.sql

### 4. andre to root:

user.txt: By doing manual enumeration, I found that there is one cronjob is running every two minutes. We can gain a root privilege is because that cronjob is running as root, and using a wildcard to tar all the files in /home/andre/backup. According to GTFObins, we can create files that will be interpreted as options for the tar command, to ultimately execute something like a reverse shell. To do so, we can write a bash reverse shell, and create two files: --checkpoint=1 and --checkpoint-action

```bash
andre@cmess:~$ cat /etc/crontab
...
# m h dom mon dow user	command
...
*/2 *   * * *   root    cd /home/andre/backup && tar -zcf /tmp/andre_backup.tar.gz *
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
