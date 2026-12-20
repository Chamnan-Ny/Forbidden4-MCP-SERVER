# NIS Linux Part I

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-72314C5DDBB2D50B`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: NIS - Linux Part I.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/NIS%20-%20Linux%20Part%20I.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

In this task, we will be looking back at Linux Fundamentals and a few other topics that seem to cause some trouble around beginners. A requirement for this room is to finish the Linux Fundamentals rooms. As it covers all the basic requirements and this is just a follow up to it in order to strengthen the understanding you gained throughout the room. In order to do so. Below I will be asking a few questions related to that room, so please, make sure to complete it first :). If you didn't feel free to go through the tasks and come back to this once you finished the room. The commands you are allowed to use in this room are: cat tac head tail xxd base64 find grep echo xargs hexeditor tar gzip 7zip binwalk Bear in mind, commands such as cd are not allowed. The SSH credentials are chad:Infinity121 * What is the user you are logged in to in the first room of Linux Fundamentals Part 1? TryHackM

## Concept

In this task, we will be looking back at Linux Fundamentals and a few other topics that seem to cause some trouble around beginners. A requirement for this room is to finish the Linux Fundamentals rooms. As it covers all the basic requirements and this is just a follow up to it in order to strengthen the understanding you gained throughout the room. In order to do so. Below I will be asking a few questions related to that room, so please, make sure to complete it first :). If you didn't feel free to go through the tasks and come back to this once you finished the room. The commands you are allowed to use in this room are: cat tac head tail xxd base64 find grep echo xargs hexeditor tar gzip 7zip binwalk Bear in mind, commands such as cd are not allowed. The SSH credentials are chad:Infinity121 * What is the user you are logged in to in the first room of Linux Fundamentals Part 1? TryHackM

## Objective

Reproduce the documented solution for NIS Linux Part I and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ls
- cat
- cat (command 2)
- find

## Tools

curl, wget, strings, file, binwalk

## Phases

### analysis: ls

This task should give you a better understanding of the command ls and a few of the switches that the command can take and what are some of the more efficient ones. Below is a screenshot of the help menu, however, feel free to use the man. Hopefully, the above screenshot should help you go through a few of the tasks below, however further research is required. A good thing to know is that ls supports multiple ways of chaining switches. Such as: ls -x -y -z ls -xyz In some cases, you would need t

Documented artifact:
┌──(kali㉿kali)-[~/Downloads]
└─$ ssh chad@{target_ip}
The authenticity of host '{target_ip} ({target_ip})' can't be established.
ED25519 key fingerprint is SHA256:uROxrJRt+adg6DuvXJOOtIMDLbXwhBdDlqZ49uxWfuw.
This key is not known by any other names
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '{target_ip}' (ED25519) to the list of known hosts.
chad@{target_ip}'s password: 
<REDACTED_SECRET> to Ubuntu 18.04.4 LTS (GNU/Linux 4.15.0-112-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Mon Sep 26 21:59:40 UTC 2022

  System load:  0.0                Processes:           84
  Usage of /:   33.0% of 19.56GB   Users logged in:     0
  Memory usage: 13%                IP address for eth0: {target_ip}
  Swap usage:   0%

0 packages can be updated.
0 updates are security updates.

La

**Expected:** show the current directory and the previous directory in the output? (almost everything) ls -A* How do you show the information in a long listing format using ls? ls -l* How do you show the size in readable format? e.

### analysis: cat

The cat command is one of the most common Linux commands that people use, however, in some instances, the cat command cannot be used as it's removed. Below is a screenshot of the cat command's help menu. But, as we are professionals we know about a few alternatives of going around it: The first command we are going to learn about is tac. Yes, cat spelt backwards. It is similar to the command, with the downside of less functionality. Thus being a good tool to add to your toolbelt when you are lim

Documented artifact:
┌──(kali㉿kali)-[~]
└─$ tac ftp_flag.txt 
<REDACTED_FLAG>
                                                                                                         
┌──(kali㉿kali)-[~]
└─$ head ftp_flag.txt 
<REDACTED_FLAG>
                                                                                                         
┌──(kali㉿kali)-[~]
└─$ tail ftp_flag.txt          
<REDACTED_FLAG>
                                                                                                         
┌──(kali㉿kali)-[~]
└─$ xxd ftp_flag.txt 
00000000: 5448 4d7b 3332 3134 3532 3636 3730 3938  <REDACTED_FLAG>.
                                                                                                         
┌──(kali㉿kali)-[~]
└─$ base64 ftp_flag.txt| base64 --decode
<REDACTED_FLAG>

### analysis: cat (command 2)

The cat command is one of the most common Linux commands that people use, however, in some instances, the cat command cannot be used as it's removed. Below is a screenshot of the cat command's help menu. But, as we are professionals we know about a few alternatives of going around it: The first command we are going to learn about is tac. Yes, cat spelt backwards. It is similar to the command, with the downside of less functionality. Thus being a good tool to add to your toolbelt when you are lim

Documented artifact:
chad@flamenco:~$ tac cat.txt
<REDACTED_FLAG>
chad@flamenco:~$ cat cat.txt
<REDACTED_FLAG>

chad@flamenco:~$ tac tac.txt
<REDACTED_FLAG>

chad@flamenco:~$ head head.txt
<REDACTED_FLAG>

chad@flamenco:~$ tail tail.txt
<REDACTED_FLAG>

chad@flamenco:~$ xxd xxd.txt
00000000: 5448 4d7b 6661 6331 6161 6232 3130 6436  <REDACTED_FLAG>.

chad@flamenco:~$ base64 base64.txt | base64 --decode
<REDACTED_FLAG>

### analysis: find

The find command is one of the most useful commands on a Linux operating system. This command can help us find specific files that match a pattern like: find . -name *.txt Or we can use it to find files that have a specific extension: find / -type f -name "*.bak" This simple command will start browsing the machine directory, finding all the files with extension .bak (backup). But we can also use it to find files that have the SUID or SGID bit set like so: find / -type f \( -perm -4000 -o -perm -

Documented artifact:
chad@flamenco:~$ find . -type f -name "*.txt"
./head.txt
./grep.txt
./base64.txt
./tac.txt
./tail.txt
./cat.txt
./grep1.txt
./xxd.txt

chad@flamenco:~$ find . -type f \( -perm -4000 \) -exec ls -l {} \;

chad@flamenco:~$ find . -perm -4000

### analysis: grep

grep is a really useful command to grab text from files. Let's read through a few examples of grep commands and see how we can use them for our own benefit in a scenario. grep "word" file Grep not only allows us to check if a certain word exists in the file but also outputs us the context in which the word had appeared. As you can see on the screenshot above, we were able to find an exact match to the word 'if' in the file script.py. We can also compare two files with similar names using. grep "

Documented artifact:
chad@flamenco:~$ grep "hacker" grep* -o 
grep1.txt:hacker
grep1.txt:hacker
grep1.txt:hacker
grep1.txt:hacker
grep1.txt:hacker
grep1.txt:hacker
grep1.txt:hacker
grep1.txt:hacker
grep1.txt:hacker
grep1.txt:hacker
grep.txt:hacker
grep.txt:hacker
grep.txt:hacker
grep.txt:hacker
grep.txt:hacker

**Expected:** outputs us the context in which the word had appeared.

### privilege_escalation: sudo

sudo command allows certain users to execute a command as another user, according to settings in the /etc/sudoers file. By default, sudo requires that users authenticate themselves with a password of another user. In the real-life scenario, sudo is mostly used to switch to root account and gain an ability to fully interact with the system. sudo -l appears to be the most commonly used switch. It can always tell you which commands are you allowed to run as another user on the following system, and

**Expected:** chad@flamenco:~$ sudo -l
-rbash: /usr/lib/command-not-found: restricted: cannot specify `/' in command names

### analysis: echo

echo is the most fundamental command found in most operating systems. It used to prints text to standard output, for example, terminal. It is mostly used in bash scripts in order to display output directly to user's console. echo can also be used to interact with other system commands and pass some value to them. echo also has a small trick which allows to print out any command output to console. echo "$( [command] )" What command would you use to echo the word "Hackerman" ? echo "Hackerman"*

**Expected:** chad@flamenco:~$ echo "Hackerman"
Hackerman

### analysis: xargs

xargs command builds and executes command lines from standard input. It allows you to run the same command on a large number of files. xargs is often used with the find command, in order to easily interact with its input. Let's take a look at the given command: find /tmp -name test -type f -print | xargs /bin/rm -f On the left side, we can see a command which should technically display all files under a name 'test'. xargs command on the left allows us to execute rm (remove) on those files and ea

```bash
find / -name *.bak -type f -print | xargs /bin/cat
```

### analysis: curl

The curl command transfers data to or from a network server, using one of the supported protocols (HTTP, HTTPS, FTP, FTPS, SCP, SFTP, TFTP, DICT, TELNET, LDAP or FILE). It is designed to work without any user interaction, so could be ideally used in a shell script. curl is a huge tool with a lot of switches and possibilities. Let's take a look at some of the most important ones. curl http://www.ismycomputeron.com/ The most basic command. Fetches data from the website using the HTTP protocol, and

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/share]
└─$ curl -I -s https://tryhackme.com                             
HTTP/2 200 
date: Tue, 27 Sep 2022 01:16:34 GMT
content-type: text/html; charset=utf-8
set-cookie: AWSALB=WSWfgs7HxXokOt/PntZwQSjgAFWLM4io984Vl5hnUc5q3iAGc+HW/ElKdtC/dITJ5JxAIed8pWQwKMwHiEHsNOu8AxICrE07ShU4nh3UOxbOz9XD8OwW2cN3pU5i; Expires=Tue, 04 Oct 2022 01:16:34 GMT; Path=/
set-cookie: AWSALBCORS=WSWfgs7HxXokOt/PntZwQSjgAFWLM4io984Vl5hnUc5q3iAGc+HW/ElKdtC/dITJ5JxAIed8pWQwKMwHiEHsNOu8AxICrE07ShU4nh3UOxbOz9XD8OwW2cN3pU5i; Expires=Tue, 04 Oct 2022 01:16:34 GMT; Path=/; SameSite=None
set-cookie: _csrf=hhhahdada; Path=/
set-cookie: connect.sid=s%3A5pqisyi7sIeY1tsaQtjc_u08oCXdpxbr.APIb755O7Ttk6S5CCrICIgCuF90FykqLsZzfpeFrw%2BU; Path=/; Expires=Tue, 04 Oct 2022 01:16:34 GMT; HttpOnly
x-powered-by: Express
cf-cache-status: DYNAMIC
server: cloudflare
cf-ray: 7510650a2f1c56b2-LIM

┌──(kali㉿kali)-[~/Downloads/share]
└─$ curl -I -s https://tryhackme.com | grep HTTP
HTTP/2 2

**Expected:** output to a file using either: o to save the file under a different name curl -o loginpage.

### analysis: wget

The wget command downloads files from HTTP, HTTPS, or FTP connection a network. wget http://somewebsite.com/files/images.zip Adding a -b switch will allow us to run wget in the background and return the terminal to its initial state. wget -b http://www.example.org/files/images.zip What command would you run to get the flag.txt from https://tryhackme.com/ ? wget https://tryhackme.com/flag.txt* What command would you run to download recursively up to level 5 from https://tryhackme.com ? wget -r -l

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/share]
└─$ wget -r -l =5 https://tryhackme.com
--2022-09-26 21:23:28--  https://tryhackme.com/
Resolving tryhackme.com (tryhackme.com)... {target_ip}, {target_ip}, {target_ip}, ...
Connecting to tryhackme.com (tryhackme.com)|{target_ip}|:443... connected.
HTTP request sent, awaiting response... 200 OK
Length: unspecified [text/html]
Saving to: ‘tryhackme.com/index.html’

tryhackme.com/index.html       [                                   ]  35.34K   202KB/s    in 0.2s    

2022-09-26 21:23:29 (202 KB/s) - ‘tryhackme.com/index.html’ saved [36190]

Loading robots.txt; please ignore errors.
--2022-09-26 21:23:29--  https://tryhackme.com/robots.txt
Reusing existing connection to tryhackme.com:443.
HTTP request sent, awaiting response... 200 OK
Length: 69 [text/plain]
Saving to: ‘tryhackme.com/robots.txt’

tryhackme.com/robots.txt   100%[=====================================>]      69  --.-KB/s    in 0s      

2022-09-26 21:23:29 (50.2 MB/s)

**Expected:** return the terminal to its initial state.

### analysis: tar

tar is a command that allows creating, maintain, modify, and extracts files that are archived in the tar format. The most common example for tar extraction would be: tar -xf archive.tar x tells tar to extract files from an archive. f tells tar that the next argument will be the name of the archive to operate on. What is the flag from the tar file? <REDACTED_FLAG>*

Documented artifact:
chad@flamenco:~$ ls
base64.txt  binwalk.png  grep1.txt  gzip.txt.gz  tac.txt   tarball.tar  zip.7z
bin         cat.txt      grep.txt   head.txt     tail.txt  xxd.txt
chad@flamenco:~$ tar -xf tarball.tar
chad@flamenco:~$ ls
base64.txt   cat.txt    grep.txt     nothing1.txt  tac.txt      xxd.txt
bin          flag.txt   gzip.txt.gz  nothing2.txt  tail.txt     zip.7z
binwalk.png  grep1.txt  head.txt     nothing3.txt  tarball.tar
chad@flamenco:~$ cat flag.txt
<REDACTED_FLAG>

### analysis: gzip

gzip - a file format and a software application used for file compression and decompression. gzip-compressed files have .gz extension. A gzip file can be decompressed using a simple gzip -d file.gz command, where -d stands for decompress. What is the content of gzip.txt? <REDACTED_FLAG>*

Documented artifact:
chad@flamenco:~$ gzip -d gzip.txt.gz
chad@flamenco:~$ ls
base64.txt  binwalk.png  flag.txt   grep.txt  head.txt      nothing2.txt  tac.txt   tarball.tar  zip.7z
bin         cat.txt      grep1.txt  gzip.txt  nothing1.txt  nothing3.txt  tail.txt  xxd.txt
chad@flamenco:~$ cat gzip.txt
<REDACTED_FLAG>

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `NIS - Linux Part I.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/NIS%20-%20Linux%20Part%20I.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
