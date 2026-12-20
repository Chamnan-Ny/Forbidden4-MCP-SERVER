# Yara

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DC5589792EE642CD`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Yara.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Yara.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Introduction This room will expect you to understand basic Linux familiarity, such as installing software and commands for general navigation of the system. Moreso, this room isn't designed to test your knowledge or for point-scoring. It is here to encourage you to follow along and experiment with what you have learned here. As always, I hope you take a few things away from this room, namely, the wonder that Yara (Yet Another Ridiculous Acronym) is and its importance in infosec today. Yara was developed by Victor M. Alvarez (@plusvic) and @VirusTotal. Check the GitHub repo here.

## Concept

Introduction This room will expect you to understand basic Linux familiarity, such as installing software and commands for general navigation of the system. Moreso, this room isn't designed to test your knowledge or for point-scoring. It is here to encourage you to follow along and experiment with what you have learned here. As always, I hope you take a few things away from this room, namely, the wonder that Yara (Yet Another Ridiculous Acronym) is and its importance in infosec today. Yara was developed by Victor M. Alvarez (@plusvic) and @VirusTotal. Check the GitHub repo here.

## Objective

Reproduce the documented solution for Yara and recover the flag.

## Prerequisites

- Install: sudo apt install yara

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Deploy
- Introduction to Yara Rules
- Introduction to Yara Rules (command 2)
- Introduction to Yara Rules (command 3)

## Tools

curl, wget, python, strings, file, autopsy, git, sage

## Phases

### analysis: Deploy

This room deploys an Instance with the tools being showcased already installed for you. Press the "Start Machine" button and wait for an IP address to be displayed and connect in one of two ways: In-Browser (No VPN required) Deploy your own instance by pressing the green "Start Machine" button and scroll up to the top of the room and await the timer. The machine will start in a split-screen view. In case the VM is not visible, use the blue "Show Split View" button at the top-right of the page. U

Documented artifact:
┌──(kali㉿kali)-[~]
└─$ ssh cmnatic@{target_ip}      
The authenticity of host '{target_ip} ({target_ip})' can't be established.
ED25519 key fingerprint is SHA256:RieZYTsQ1UtM4KeZPtl6iqUw/0na+7ckuREypwHYLjI.
This key is not known by any other names
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '{target_ip}' (ED25519) to the list of known hosts.
cmnatic@{target_ip}'s password: 
<REDACTED_SECRET> to Ubuntu 18.04.6 LTS (GNU/Linux 4.15.0-163-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Sun Nov 27 16:00:48 UTC 2022

  System load:  0.65              Processes:           116
  Usage of /:   85.2% of 8.79GB   Users logged in:     0
  Memory usage: 5%                IP address for eth0: {target_ip}
  Swap usage:   0%

  => / is using 85.2% of 8.79GB

 * Super-optimized for small

**Expected:** showcased already installed for you.

### analysis: Introduction to Yara Rules

Your First Yara Rule The proprietary language that Yara uses for rules is fairly trivial to pick up, but hard to master. This is because your rule is only as effective as your understanding of the patterns you want to search for. Using a Yara rule is simple. Every yara command requires two arguments to be valid, these are: 1) The rule file we create 2) Name of file, directory, or process ID to use the rule for. Every rule must have a name and condition. For example, if we wanted to use "myrule.y

Documented artifact:
Creating a file named somefile

           
cmnatic@thm:~$ touch somefile

Creating a file named myfirstrule.yar

           
cmnatic@thm touch myfirstrule.yar

**Expected:** ┌──(kali㉿kali)-[~]
└─$ mkdir yara     
                                                                                       
┌──(kali㉿kali)-[~]
└─$ cd yaraa               
cd: no such file or directory: yaraa
                                                                                       
┌──(kali㉿kali)-[~]
└─$ cd yara 
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ touch somefile             
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ touch myfirstrule.yar
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ nano myfirstrule.yar      
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ yara myfirstrule.yar somefile 
Command 'yara' not found, but can be installed with:
sudo apt install yara
Do you want to install

### analysis: Introduction to Yara Rules (command 2)

Your First Yara Rule The proprietary language that Yara uses for rules is fairly trivial to pick up, but hard to master. This is because your rule is only as effective as your understanding of the patterns you want to search for. Using a Yara rule is simple. Every yara command requires two arguments to be valid, these are: 1) The rule file we create 2) Name of file, directory, or process ID to use the rule for. Every rule must have a name and condition. For example, if we wanted to use "myrule.y

Documented artifact:
Inputting our first snippet into "myfirstrule.yar" using nano

           
cmnatic@thm nano myfirstrule.yar   GNU nano 4.8 myfirstrule.yar Modified
rule examplerule {
        condition: true
}

**Expected:** ┌──(kali㉿kali)-[~]
└─$ mkdir yara     
                                                                                       
┌──(kali㉿kali)-[~]
└─$ cd yaraa               
cd: no such file or directory: yaraa
                                                                                       
┌──(kali㉿kali)-[~]
└─$ cd yara 
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ touch somefile             
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ touch myfirstrule.yar
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ nano myfirstrule.yar      
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ yara myfirstrule.yar somefile 
Command 'yara' not found, but can be installed with:
sudo apt install yara
Do you want to install

### analysis: Introduction to Yara Rules (command 3)

Your First Yara Rule The proprietary language that Yara uses for rules is fairly trivial to pick up, but hard to master. This is because your rule is only as effective as your understanding of the patterns you want to search for. Using a Yara rule is simple. Every yara command requires two arguments to be valid, these are: 1) The rule file we create 2) Name of file, directory, or process ID to use the rule for. Every rule must have a name and condition. For example, if we wanted to use "myrule.y

Documented artifact:
Verifying our the examplerule is correct

           
cmnatic@thm:~$ yara myfirstrule.yar somefile 
examplerule somefile

**Expected:** ┌──(kali㉿kali)-[~]
└─$ mkdir yara     
                                                                                       
┌──(kali㉿kali)-[~]
└─$ cd yaraa               
cd: no such file or directory: yaraa
                                                                                       
┌──(kali㉿kali)-[~]
└─$ cd yara 
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ touch somefile             
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ touch myfirstrule.yar
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ nano myfirstrule.yar      
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ yara myfirstrule.yar somefile 
Command 'yara' not found, but can be installed with:
sudo apt install yara
Do you want to install

### analysis: Expanding on Yara Rules

Yara Conditions Continued... Checking whether or not a file exists isn't all that helpful. After all, we can figure that out for ourselves...Using much better tools for the job. Yara has a few conditions, which I encourage you to read here at your own leisure. However, I'll detail a few below and explain their purpose. Keyword Desc Meta Strings Conditions Weight Meta This section of a Yara rule is reserved for descriptive information by the author of the rule. For example, you can use desc, shor

Documented artifact:
rule helloworld_checker{
	strings:
		$hello_world = "Hello World!"
}

**Expected:** https://www.ibm.com/docs/es/qsip/7.4?topic=administration-managing-suspicious-content
┌──(kali㉿kali)-[~/yara]
└─$ ls
hello_world.yar  myfirstrule.yar  somefile
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ cat hello_world.yar 
rule hello_world{
        meta:
                author = "WittyAle"
                description = "learning"
        strings:
                $hello_world = "Hello World!"
        condition:
                $hello_world
}
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ cat somefile                 
Hello World!
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ yara hello_world.yar somefile
hello_world somefile
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ yara hello_world.yar somefile11
error s

### analysis: Expanding on Yara Rules (command 2)

Yara Conditions Continued... Checking whether or not a file exists isn't all that helpful. After all, we can figure that out for ourselves...Using much better tools for the job. Yara has a few conditions, which I encourage you to read here at your own leisure. However, I'll detail a few below and explain their purpose. Keyword Desc Meta Strings Conditions Weight Meta This section of a Yara rule is reserved for descriptive information by the author of the rule. For example, you can use desc, shor

Documented artifact:
rule helloworld_checker{
	strings:
		$hello_world = "Hello World!"

	condition:
		$hello_world
}

**Expected:** https://www.ibm.com/docs/es/qsip/7.4?topic=administration-managing-suspicious-content
┌──(kali㉿kali)-[~/yara]
└─$ ls
hello_world.yar  myfirstrule.yar  somefile
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ cat hello_world.yar 
rule hello_world{
        meta:
                author = "WittyAle"
                description = "learning"
        strings:
                $hello_world = "Hello World!"
        condition:
                $hello_world
}
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ cat somefile                 
Hello World!
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ yara hello_world.yar somefile
hello_world somefile
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ yara hello_world.yar somefile11
error s

### analysis: Expanding on Yara Rules (command 3)

Yara Conditions Continued... Checking whether or not a file exists isn't all that helpful. After all, we can figure that out for ourselves...Using much better tools for the job. Yara has a few conditions, which I encourage you to read here at your own leisure. However, I'll detail a few below and explain their purpose. Keyword Desc Meta Strings Conditions Weight Meta This section of a Yara rule is reserved for descriptive information by the author of the rule. For example, you can use desc, shor

Documented artifact:
rule helloworld_checker{
	strings:
		$hello_world = "Hello World!"
		$hello_world_lowercase = "hello world"
		$hello_world_uppercase = "HELLO WORLD"

	condition:
		any of them
}

**Expected:** https://www.ibm.com/docs/es/qsip/7.4?topic=administration-managing-suspicious-content
┌──(kali㉿kali)-[~/yara]
└─$ ls
hello_world.yar  myfirstrule.yar  somefile
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ cat hello_world.yar 
rule hello_world{
        meta:
                author = "WittyAle"
                description = "learning"
        strings:
                $hello_world = "Hello World!"
        condition:
                $hello_world
}
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ cat somefile                 
Hello World!
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ yara hello_world.yar somefile
hello_world somefile
                                                                                       
┌──(kali㉿kali)-[~/yara]
└─$ yara hello_world.yar somefile11
error s

### analysis: Other tools and Yara

Yara Tools Knowing how to create custom Yara rules is useful, but luckily you don't have to create many rules from scratch to begin using Yara to search for evil. There are plenty of GitHub resources and open-source tools (along with commercial products) that can be utilized to leverage Yara in hunt operations and/or incident response engagements. LOKI (What, not who, is Loki?) LOKI is a free open-source IOC (Indicator of Compromise) scanner created/written by Florian Roth. Based on the GitHub p

Documented artifact:
Displaying Thor Lite's help menu

           
cmnatic@thm:~$ ./thor-lite-linux-64 -h
Thor Lite
APT Scanner
Version 10.7.3 (2022-07-27 07:33:47)
cc) Nextron Systems GmbH
Lite Version

> Scan Options
  -t, --template string      Process default scan parameters from this YAML file
  -p, --path strings         Scan a specific file path. Define multiple paths by specifying this option multiple times. Append ':NOWALK' to the path for non-recursive scanning (default: only the system drive) (default [])
      --allhds               (Windows Only) Scan all local hard drives (default: only the system drive)
      --max_file_size uint   Max. file size to check (larger files are ignored). Increasing this limit will also increase memory usage of THOR. (default 30MB)

> Scan Modes
      --quick     Activate a number of flags to speed up the scan at cost of some detection.
                  This is equivalent to: --noeventlog --nofirewall --noprofiles --nowebdirscan --nologscan

**Expected:** Displaying Loki's help menu

           
cmnatic@thm:~/Loki$ python3 loki.py -h
usage: loki.py [-h] [-p path] [-s kilobyte] [-l log-file] [-r remote-loghost]
               [-t remote-syslog-port] [-a alert-level] [-w warning-level]
               [-n notice-level] [--allhds] [--alldrives] [--printall]
               [--allreasons] [--noprocscan] [--nofilescan] [--vulnchecks]
               [--nolevcheck] [--scriptanalysis] [--rootkit] [--noindicator]
               [--dontwait] [--intense] [--csv] [--onlyrelevant] [--nolog]
               [--update] [--debug] [--maxworkingset MAXWORKINGSET]
               [--syslogtcp] [--logfolder log-folder] [--nopesieve]
               [--pesieveshellc] [--python PYTHON] [--nolisten]
               [--excludeprocess EXCLUDEPROCESS] [--force]

Loki - Simple IOC Scanner

optional arguments:
  -h, --help            show this help message and exit

### analysis: Other tools and Yara (command 2)

Yara Tools Knowing how to create custom Yara rules is useful, but luckily you don't have to create many rules from scratch to begin using Yara to search for evil. There are plenty of GitHub resources and open-source tools (along with commercial products) that can be utilized to leverage Yara in hunt operations and/or incident response engagements. LOKI (What, not who, is Loki?) LOKI is a free open-source IOC (Indicator of Compromise) scanner created/written by Florian Roth. Based on the GitHub p

Documented artifact:
Running Fenrir

           
cmnatic@thm-yara:~/tools$ ./fenrir.sh
##############################################################
    ____             _
   / __/__ ___  ____(_)___
  / _// -_) _ \/ __/ / __/
 /_/  \__/_//_/_/ /_/_/
 v0.9.0-log4shell

 Simple Bash IOC Checker
 Florian Roth, Dec 2021
##############################################################

**Expected:** Displaying Loki's help menu

           
cmnatic@thm:~/Loki$ python3 loki.py -h
usage: loki.py [-h] [-p path] [-s kilobyte] [-l log-file] [-r remote-loghost]
               [-t remote-syslog-port] [-a alert-level] [-w warning-level]
               [-n notice-level] [--allhds] [--alldrives] [--printall]
               [--allreasons] [--noprocscan] [--nofilescan] [--vulnchecks]
               [--nolevcheck] [--scriptanalysis] [--rootkit] [--noindicator]
               [--dontwait] [--intense] [--csv] [--onlyrelevant] [--nolog]
               [--update] [--debug] [--maxworkingset MAXWORKINGSET]
               [--syslogtcp] [--logfolder log-folder] [--nopesieve]
               [--pesieveshellc] [--python PYTHON] [--nolisten]
               [--excludeprocess EXCLUDEPROCESS] [--force]

Loki - Simple IOC Scanner

optional arguments:
  -h, --help            show this help message and exit

### analysis: Other tools and Yara (command 3)

Yara Tools Knowing how to create custom Yara rules is useful, but luckily you don't have to create many rules from scratch to begin using Yara to search for evil. There are plenty of GitHub resources and open-source tools (along with commercial products) that can be utilized to leverage Yara in hunt operations and/or incident response engagements. LOKI (What, not who, is Loki?) LOKI is a free open-source IOC (Indicator of Compromise) scanner created/written by Florian Roth. Based on the GitHub p

Documented artifact:
Running YAYA

           
cmnatic@thm-yara:~/tools$ yaya
YAYA - Yet Another Yara Automaton
Usage:
yaya [-h]  
    -h print this help screen
Commands:
   update - update rulesets
   edit - ban or remove rulesets
   add - add a custom ruleset, located at 
   scan - perform a yara scan on the directory at

**Expected:** Displaying Loki's help menu

           
cmnatic@thm:~/Loki$ python3 loki.py -h
usage: loki.py [-h] [-p path] [-s kilobyte] [-l log-file] [-r remote-loghost]
               [-t remote-syslog-port] [-a alert-level] [-w warning-level]
               [-n notice-level] [--allhds] [--alldrives] [--printall]
               [--allreasons] [--noprocscan] [--nofilescan] [--vulnchecks]
               [--nolevcheck] [--scriptanalysis] [--rootkit] [--noindicator]
               [--dontwait] [--intense] [--csv] [--onlyrelevant] [--nolog]
               [--update] [--debug] [--maxworkingset MAXWORKINGSET]
               [--syslogtcp] [--logfolder log-folder] [--nopesieve]
               [--pesieveshellc] [--python PYTHON] [--nolisten]
               [--excludeprocess EXCLUDEPROCESS] [--force]

Loki - Simple IOC Scanner

optional arguments:
  -h, --help            show this help message and exit

### analysis: Using LOKI and its Yara rule set

Using LOKI As a security analyst, you may need to research various threat intelligence reports, blog postings, etc. and gather information on the latest tactics and techniques used in the wild, past or present. Typically in these readings, IOCs (hashes, IP addresses, domain names, etc.) will be shared so rules can be created to detect these threats in your environment, along with Yara rules. On the flip side, you might find yourself in a situation where you've encountered something unknown, that

Documented artifact:
Listing the tools directory

           
cmnatic@thm-yara:~/tools$ ls
Loki  yarGen

**Expected:** installing and updating

┌──(kali㉿kali)-[~/Downloads]
└─$ mv Loki-0.45.0.tar.gz loki            
                                                                                       
┌──(kali㉿kali)-[~/Downloads]
└─$ cd loki 
                                                                                       
┌──(kali㉿kali)-[~/Downloads/loki]
└─$ ls
Loki-0.45.0.tar.gz
                                                                                       
┌──(kali㉿kali)-[~/Downloads/loki]
└─$ tar xvzf Loki-0.45.0.tar.gz 
Loki-0.45.0/
Loki-0.45.0/.github/
Loki-0.45.0/.github/workflows/
Loki-0.45.0/.github/workflows/lint_python.yml
Loki-0.45.0/.gitignore
Loki-0.45.0/.gitmodules
Loki-0.45.0/.travis.yml
Loki-0.45.0/LICENSE
Loki-0.45.0/Pipfile
Loki-0.45.0/README.md
Loki-0.45.0/build.bat
Loki-0.45.0/build_sfx.bat
Loki-0.45.0/config/
Loki-0.45.0/config/excludes.cfg
Loki-0.45.0/docs/
Loki-0.45.0/docs/LICENSE-PE-Sieve
Loki-0.45.0/docs/LICENSE-doublepulsarcheck
Loki-0.45.0/lib/
Loki-0.45.0/li

### analysis: Using LOKI and its Yara rule set (command 2)

Using LOKI As a security analyst, you may need to research various threat intelligence reports, blog postings, etc. and gather information on the latest tactics and techniques used in the wild, past or present. Typically in these readings, IOCs (hashes, IP addresses, domain names, etc.) will be shared so rules can be created to detect these threats in your environment, along with Yara rules. On the flip side, you might find yourself in a situation where you've encountered something unknown, that

Documented artifact:
Listing Loki signature-base directory

           
cmnatic@thm-yara:~/tools/Loki/signature-base$ ls
iocs  misc  yara

**Expected:** installing and updating

┌──(kali㉿kali)-[~/Downloads]
└─$ mv Loki-0.45.0.tar.gz loki            
                                                                                       
┌──(kali㉿kali)-[~/Downloads]
└─$ cd loki 
                                                                                       
┌──(kali㉿kali)-[~/Downloads/loki]
└─$ ls
Loki-0.45.0.tar.gz
                                                                                       
┌──(kali㉿kali)-[~/Downloads/loki]
└─$ tar xvzf Loki-0.45.0.tar.gz 
Loki-0.45.0/
Loki-0.45.0/.github/
Loki-0.45.0/.github/workflows/
Loki-0.45.0/.github/workflows/lint_python.yml
Loki-0.45.0/.gitignore
Loki-0.45.0/.gitmodules
Loki-0.45.0/.travis.yml
Loki-0.45.0/LICENSE
Loki-0.45.0/Pipfile
Loki-0.45.0/README.md
Loki-0.45.0/build.bat
Loki-0.45.0/build_sfx.bat
Loki-0.45.0/config/
Loki-0.45.0/config/excludes.cfg
Loki-0.45.0/docs/
Loki-0.45.0/docs/LICENSE-PE-Sieve
Loki-0.45.0/docs/LICENSE-doublepulsarcheck
Loki-0.45.0/lib/
Loki-0.45.0/li

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Yara.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Yara.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
