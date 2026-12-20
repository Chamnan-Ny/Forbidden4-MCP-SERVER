# CMesS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EDB6F6BD5E5E3F67`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/CMesS/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/CMesS/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Welcome to my another writeup! In this TryHackMe CMesS room, there are tons of stuff that's worth learning! Without further ado, let's dive in.

## Concept

Welcome to my another writeup! In this TryHackMe CMesS room, there are tons of stuff that's worth learning! Without further ado, let's dive in.

## Objective

Reproduce the documented solution for CMesS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- HTTP Port:
- HTTP Port: (command 2)
- www-data to andre:
- andre to root:

## Tools

nmap, ffuf, wget, file

## Phases

### analysis: HTTP Port:

Use ffuf to fuzz the subdomain: We found dev subdomain. Add dev.cmess.thm in /etc/hosts. http://dev.cmess.thm/ content: Since we now have the andre credential, we can login to the Gila CMS admin panel with his email and password.

Documented artifact:
┌──(root💀nam)-[~/ctf/thm/ctf/CMesS]
└─# ffuf -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt -u http://cmess.thm/ -H "HOST: FUZZ.cmess.thm" -fw 522

        /'___\  /'___\           /'___\       
       /\ \__/ /\ \__/  __  __  /\ \__/       
       \ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\      
        \ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/      
         \ \_\   \ \_\  \ \____/  \ \_\       
          \/_/    \/_/   \/___/    \/_/       

       v1.5.0 Kali Exclusive <3
________________________________________________

 :: Method           : GET
 :: URL              : http://cmess.thm/
 :: Wordlist         : FUZZ: /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt
 :: Header           : Host: FUZZ.cmess.thm
 :: Follow redirects : false
 :: Calibration      : false
 :: Timeout          : 10
 :: Threads          : 40
 :: Matcher          : Response status: 200,204,301,302,307,401,403,405,500
 :: Filter           : Response words: 522
________________________________________________

dev                     [Status: 200, Size: 934, Words: 191, Lines: 31, Duration: 2924ms]
:: Progress: [4989/4989] :: Job [1/1] :: 174 req/sec :: Duration: [0:00:32] :: Errors: 0

### analysis: HTTP Port: (command 2)

Use ffuf to fuzz the subdomain: We found dev subdomain. Add dev.cmess.thm in /etc/hosts. http://dev.cmess.thm/ content: Since we now have the andre credential, we can login to the Gila CMS admin panel with his email and password.

Documented artifact:
┌──(root💀nam)-[~/ctf/thm/ctf/CMesS]
└─# nano /etc/hosts       
127.0.0.1	localhost

# The following lines are desirable for IPv6 capable hosts
::1     localhost ip6-localhost ip6-loopback
ff02::1 ip6-allnodes
ff02::2 ip6-allrouters
{target_ip} cmess.thm dev.cmess.thm

### analysis: www-data to andre:

In the "File Manager", we can also see there is a config.php file, which contains MySQL database configuration, such as user and password. We can now login into MySQL database and dump the entire database: mysqldump -uroot -p[redacted] --all-databases > /var/www/html/assets/databases.sql Now we can download the databases via wget: By looking through the database dump, we can see there is a hash for andre user: However, I found that this hash is uncrackable. By enumerating much deeper, I found a

**Expected:** ┌──(root💀nam)-[~/ctf/thm/ctf/CMesS]
└─# wget http://cmess.thm/assets/databases.sql

### analysis: andre to root:

user.txt: By doing manual enumeration, I found that there is one cronjob is running every two minutes. We can gain a root privilege is because that cronjob is running as root, and using a wildcard to tar all the files in /home/andre/backup. According to GTFObins, we can create files that will be interpreted as options for the tar command, to ultimately execute something like a reverse shell. To do so, we can write a bash reverse shell, and create two files: --checkpoint=1 and --checkpoint-action

```bash
andre@cmess:~$ cat /etc/crontab
...
# m h dom mon dow user	command
...
*/2 *   * * *   root    cd /home/andre/backup && tar -zcf /tmp/andre_backup.tar.gz *
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/CMesS/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/CMesS/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
