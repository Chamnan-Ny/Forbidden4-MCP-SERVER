# Intro To Pwntools

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2ED463C5BFE78EBA`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Intro To Pwntools.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Intro%20To%20Pwntools.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

An introductory room for the binary exploit toolkit Pwntools.

## Concept

An introductory room for the binary exploit toolkit Pwntools.

## Objective

Reproduce the documented solution for Intro To Pwntools and recover the flag.

## Prerequisites

- Install: apt-get install python3 python3-pip python3-dev git libssl-dev libffi-dev build-essential; python3 -m pip install --upgrade pip; python3 -m pip install --upgrade pwntools

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Introduction
- Checksec
- Cyclic
- Networking

## Tools

wget, netcat, python, pwntools, gdb, checksec, file, git

## Phases

### analysis: Introduction

Start Machine Hello there, and welcome to Intro to Pwntools! My name is DiZma$ and I will be your guide through this journey of software exploitation. When I started learning binary exploitation and CTFs, I learned that many CTF players use Pwntools, but when I searched for a basic guide on how to get started, I found little on the topic. Because of this, I set out to create my own tutorial. According to the Pwntools github, "Pwntools is a CTF framework and exploit development library. Written i

Documented artifact:
┌──(witty㉿kali)-[~/Programacion]
└─$ apt-get update
apt-get install python3 python3-pip python3-dev git libssl-dev libffi-dev build-essential
python3 -m pip install --upgrade pip
python3 -m pip install --upgrade pwntools

┌──(witty㉿kali)-[~/Programacion]
└─$ export PATH="$PATH:/home/witty/.local/bin"

### analysis: Checksec

In your home directory, you should see two directories, IntroToPwntools and pwndbg. Our challenges are in IntroToPwntools. If you enter that directory, you will see a note, and another directory of the same name. When you are ready, enter the second IntroToPwntools directory to begin your adventure! Checksec tool You will find the four directories enclosed: checksec, cyclic, networking, and shellcraft. We will start with checksec. Inside the checksec directory, we will find some c code and execu

**Expected:** ┌──(witty㉿kali)-[~/Programacion]
└─$ ssh buzz@{target_ip}
The authenticity of host '{target_ip} ({target_ip})' can't be established.
ED25519 key fingerprint is SHA256:s+GTNY+6iPIeezJnDWpHuYl+mribdlz0LZbS+E58NhU.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '{target_ip}' (ED25519) to the list of known hosts.
buzz@{target_ip}'s password: 
<REDACTED_SECRET> to Ubuntu 18.04.5 LTS (GNU/Linux 4.15.0-144-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Fri Feb 17 21:40:46 UTC 2023

  System load:  0.98              Processes:           102
  Usage of /:   56.3% of 8.79GB   Users logged in:     0
  Memory usage: 20%               IP address for eth0: {target_ip}
  Swap usage:   0%

 * Super-optimized for small spaces - read how we shrank the memory
   footprint of MicroK8s

### analysis: Cyclic

Good work! Now cd out of the checksec directory. Next on our itinerary is the cyclic directory. You should find 4 files there: a text of alphabet characters, a flag file, an executable, and the code for the executable. If we try to read the flag file, we are denied permission. If only we could get somebody else to open it... Setting the stage: if you run the command: ls -l ﻿You will see that the flag file and intro2pwn3 are owned by the same user, and that the suid bit is set for intro2pwn3. Thi

**Expected:** buzz@intro2pwn:~/IntroToPwntools/IntroToPwntools/checksec$ cd ..
buzz@intro2pwn:~/IntroToPwntools/IntroToPwntools$ ls
checksec  cyclic  networking  shellcraft
buzz@intro2pwn:~/IntroToPwntools/IntroToPwntools$ cd cyclic/
buzz@intro2pwn:~/IntroToPwntools/IntroToPwntools/cyclic$ ls
alphabet  flag.txt  intro2pwn3  test_cyclic.c

buzz@intro2pwn:~/IntroToPwntools/IntroToPwntools/cyclic$ cat flag.txt
cat: flag.txt: Permission denied
buzz@intro2pwn:~/IntroToPwntools/IntroToPwntools/cyclic$ cat alphabet 
AAAABBBBCCCCDDDDEEEEFFFFGGGGHHHHIIIIJJJJKKKKLLLLMMMMNNNNOOOOPPPPQQQQRRRRSSSSTTTTUUUUVVVVWWWWXXXXYYYYZZZZ
buzz@intro2pwn:~/IntroToPwntools/IntroToPwntools/cyclic$ cat test_cyclic.c 
#include 
#include 
#include 

void print_flag() {
	printf("Getting Flag:\n");
	fflush(stdout);
	char *cat_flag[3] = {"/bin/cat", "flag.txt", NULL};
	execve("/bin/cat", cat_flag,  NULL);
	exit(0);
}

void start(){
	char name[24];
	gets(name);
}

int main(){
	printf("I run as dizmas.\n");

### analysis: Networking

﻿When you are ready to move on, please enter the networking directory. Inside, you will find a note, an executable, and more c code. In the last challenge, we manually inputted our exploit, although pwntools give us the ability send and receive data automatically. This can work both locally and over a networking port. For this challenge, we will use the networking tools, and in the next challenge, we will use the local tools. Unpacking the code The note tells us what port is serving our flag. Pl

**Expected:** buzz@intro2pwn:~/IntroToPwntools/IntroToPwntools$ cd networking/
buzz@intro2pwn:~/IntroToPwntools/IntroToPwntools/networking$ ls
note_to_buzz.txt  serve_test  test_networking.c
buzz@intro2pwn:~/IntroToPwntools/IntroToPwntools/networking$ cat test_networking.c 
//Networking C code from:
// https://www.geeksforgeeks.org/tcp-server-client-implementation-in-c/

#include 
#include 
#include 
#include 
#include 
#include 
#include 
#define MAX 32
#define PORT 1336
#define SA struct sockaddr
  
// function which handles input and output over the socket
void target_function(int sockfd)
{
    struct {
    	char buff[MAX];
    	volatile int printflag;
    } targets;

    for (;;) {
        bzero(targets.buff, MAX);
  	
	write(sockfd, "Give me deadbeef: ", 18);

        targets.printflag = 0;
        read(sockfd, targets.buff, 100);
        
        printf("From client: %s\t ", targets.buff);
        bzero(targets.buf

### exploitation: Shellcraft

It is time for our final challenge! Please navigate to the shellcraft directory. Inside, you will find four files: a note, a bash script, the executable, and the c code. If you read the note, you will see that you need to disable ASLR, which stands for address space layout randomization. This randomizes where in memory the executable is loaded each time it is run. Like PIE, it makes attacks that rely on memory layout more difficult. Please answer question 1. Please read the note and disable ASLR

**Expected:** buzz@intro2pwn:~/IntroToPwntools/IntroToPwntools/networking$ cd ../shellcraft/
buzz@intro2pwn:~/IntroToPwntools/IntroToPwntools/shellcraft$ ls
disable_aslr.sh  intro2pwnFinal  note_to_buzz_2.txt  test_shellcraft.c
buzz@intro2pwn:~/IntroToPwntools/IntroToPwntools/shellcraft$ cat note_to_buzz_2.txt 
Dear buzz,

For this last pwntools challenge, you will need to disable ASLR.
I have provided a script for you to do so, which you can run as 
sudo without a password. Just run:

sudo ./disable_aslr.sh

Good luck!

Sincerely,
dizmas
buzz@intro2pwn:~/IntroToPwntools/IntroToPwntools/shellcraft$ cat test_shellcraft.c 
#include 
#include 
#include 

void start(){
	char input[64];
	gets(input);
}

int main(){
	printf("Hello There. Do you have an input for me?\n");
	start();

}

buzz@intro2pwn:~/IntroToPwntools/IntroToPwntools/shellcraft$ ls -l
total 20
-rwxrwxr-x 1 dizmas dizmas   49 May 19  2021 disable_aslr.sh
-rwsrwxr-x 1 root   root   7236 May 19  2021 intro2pwnF

### analysis: Conclusion

I hope you have enjoyed our adventure through binary exploitation and pwntools! There's not much else to do on our box, unless you're a strange person who likes to snoop in other people's home directories. Final Words: I want to emphasize that I am not an expert in software exploitation (or any other type of hacking). I'm just a student and enthusiast, and I wanted to share something that I enjoyed with the rest of y'all. This room scratched the surface of both binary exploitation in general and

```bash
cd dizmas
ls -lah
total 72K
drwxrwx--- 5 dizmas dizmas 4.0K Jun  9  2021 .
drwxr-xr-x 4 root   root   4.0K May 19  2021 ..
-rw------- 1 dizmas dizmas 2.1K Jun 10  2021 .bash_history
-rw-r--r-- 1 dizmas dizmas  220 Apr  4  2018 .bash_logout
-rw-r--r-- 1 dizmas dizmas 3.7K Apr  4  2018 .bashrc
drwx------ 3 dizmas dizmas 4.0K Jun  9  2021 .cache
-rw-r--r-- 1 root   root     36 Jun  9  2021 .gdbinit
drwx------ 3 dizmas dizmas 4.0K May 19  2021 .gnupg
drwxrwxr-x 3 dizmas dizmas 4.0K Jun  9  2021 .local
-rw-r--r-- 1 dizmas dizmas  807 Apr  4  2018 .profile
-rw-rw-r-- 1 dizmas dizmas   66 Jun  9  2021 .selected_editor
-rw-r--r-- 1 dizmas dizmas    0 May 19  2021 .sudo_as_admin_successful
-rw------- 1 dizmas dizmas 9.4K Jun  9  2021 .viminfo
-rw-rw-r-- 1 dizmas dizmas   85 Jun  9  2021 note_to_root.txt
-rwxrwxr-x 1 dizmas dizmas 7.6K Jun  9  2021 serve_flag
-rw-rw-r-- 1 dizmas dizmas 2.4K Jun  9  2021 test_network.c
cat note_to_root.txt

Hi Friend,
You already won, why are
you snooping around my
home directory?

DiZma$

cat .bash_history
whoami
clear
ls
clear
ls
pwd
cd ..
ls
cd ~
ls
clear
sudo su
clear
ls
vim start_server.c
gcc start_server.c
clear
ls
./a.out
vim start_server.c
gcc start_server.c
clear
ls
./a.out
vim start_server.c
clear
gcc start_server.c
ls
./a.out
clear
ls
cp a.out /home/buzz/IntroToPwntools/IntroToPwntools/networking/restart_1337
sudo cp a.out /home/buzz/IntroToPwntools/IntroToPwntools/networking/restart_1337
clear
ls
clear
ls
rm start
ls
clear
ls
cat start_server.c
uname -a
system
clear
ls
crontab -e
clear
ls
crontab -e
clear
ls
nc 127.0.0.1 1337
clear
ls
nc 127.0.0.1 1337
cat /etc/crontab
clear
ls
crontab -e
clear
ls
rm a.out
clear
ls
cd /home/buzz/
cd IntroToPwntools/
ls
cd IntroToPwntools/
ls
cd networking/
ls
clear
ls
rm restart_1337
sudo rm restart_1337
clear
ls
cat note_to_buzz.txt
nc 127.0.0.1 1337
clear
ls
cat note_to_buzz.txt
python pwnnetwork.py
clear
ls
cd ..
ls
clear
ls
cd shellcraft/
ls
cd ..
ls
cd ~
cd ..
ls
cd dizmas/
clear
ls
cat start_server.c
rm start_server.c
clear
ls
nano note_to_root.txt
clear
ls
cat note_to_root.txt
ls
clear
ls
cd /home/
cd buzz/IntroToPwntools/
cd IntroToPwntools/
ls
clear
ls
cd shellcraft/
ls
clear
ls
cat note_to_buzz_2.txt
cat disable_aslr.sh
ls
clear
ls
ls -l
sudo chown root:root intro2pwnFinal
ls
ls -l
clear
sudo chmod +x intro2pwnFinal
clear
ls
./intro2pwnFinal
clear
ls
cat note_to_buzz_2.txt
ls
cat test_shellcraft.c
vim test_shellcraft.c
clear
ls
ls -l
sudo vim test_shellcraft.c
clear
ls
./intro2pwnFinal
clear
ls
cat test_shellcraft.c
clear
ls
ls -l
sudo u+s intro2pwnFinal
sudo chmod u+s intro2pwnFinal
clear
ls
ls -l
visudo
sudo visudo
clear
sudo deluser buzz sudo
whoami
ls
cat note_to_root.txt
clear
ls
cd /home/buzz/IntroToPwntools/IntroToPwntools/
ls
cd shellcraft/
ls
sudo chown dizmas:dizmas note_to_buzz_2.txt
clear
ls
clear
ls
cat note_to_buzz_2.txt
ls -l
sudo chown dizmas:dizmas disable_aslr.sh
ls
ls -l
clear
ls
cd ..
ls
cd networking/
ls
sudo chown dizmas:dizmas note_to_buzz.txt
l
```

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Intro To Pwntools.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Intro%20To%20Pwntools.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
