# One Piece

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D0B44999ED7E6515`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/One-Piece/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/One-Piece/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Welcome to my another writeup! In this TryHackMe One Piece room, you'll learn: steganography, bruteforce and more! Without further ado, let's dive in.

## Concept

Welcome to my another writeup! In this TryHackMe One Piece room, you'll learn: steganography, bruteforce and more! Without further ado, let's dive in.

## Objective

Reproduce the documented solution for One Piece and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- What is the name of the tree that contains the 1st Road Poneglyph?
- FTP on Port 21
- FTP on Port 21 (command 2)

## Tools

gobuster, dirb, curl, wget, python, strings, file, exiftool, steghide, hydra, cyberchef

## Phases

### analysis: Background

A CTF room based on the wonderful manga One Piece. Can you become the Pirate King? Overall difficulty for me: Medium Initial foothold: Medium Privilege escalation: Easy

Documented artifact:
Welcome to the One Piece room.

Your dream is to find the One Piece and hence to become the Pirate King.

Once the VM is deployed, you will be able to enter a World full of Pirates.

Please notice that pirates do not play fair. They can create rabbit holes to trap you.

This room may be a bit different to what you are used to:  
    - Required skills to perform the intended exploits are pretty basic.  
    - However, solving the (let's say) "enigmas" to know what you need to do may be trickier.  
This room is some sort of game, some sort of puzzle.  

  

> Please note that if you are currently reading/watching One Piece and if you did not finish Zou arc, you will get spoiled during this room.

### analysis: What is the name of the tree that contains the 1st Road Poneglyph?

Rustscan: According to rustscan result, we have 3 ports are opened: Open Ports | Service 21 | vsftpd 3.0.3 22 | OpenSSH 7.6p1 Ubuntu 80 | Apache 2.4.29

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# export RHOSTS={target_ip} 
                                                                                                           
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# rustscan --ulimit 5000 -t 2000 --range=1-65535 $RHOSTS -- -sC -sV -oN rustscan/rustscan.txt
[...]
PORT   STATE SERVICE REASON         VERSION
21/tcp open  ftp     syn-ack ttl 63 vsftpd 3.0.3
| ftp-anon: Anonymous FTP login allowed (FTP code 230)
|_-rw-r--r--    1 0        0             187 Jul 26  2020 welcome.txt
| ftp-syst: 
|   STAT: 
| FTP server status:
|      Connected to ::ffff:{target_ip}
|      Logged in as ftp
|      TYPE: ASCII
|      No session bandwidth limit
|      Session timeout in seconds is 300
|      Control connection is plain text
|      Data connections will be plain text
|      At session startup, client count was 2
|      vsFTPd 3.0.3 - secure, fast, stable
|_End of status
22/tcp open  ssh     syn-ack ttl 63 OpenSSH 7.6p1 Ubuntu 4ubuntu0

### analysis: FTP on Port 21

In FTP, I can login as anonymous: Let's download all the files in FTP via wget! welcome.txt: .secret_room.txt: Armed with the .secret_room.txt file, the .road_poneglyph.jpeg has something hidden inside! To extract embeded stuff inside the jpeg file, I'll use steghide to extract it: road_poneglyphe1.txt: This looks like a base32 encoded message! Let's decode that with base32 -d: And this looks like a morse code! We can decode that via CyberChef: Now this is a binary message. Again, decode it via

Documented artifact:
Inuarashi: You reached the center of the Whale, the majestic tree of Zou.
Nekomamushi: We have hidden this place for centuries.
Inuarashi: Indeed, it holds a secret.
Nekomamushi: Do you see this red stele ? This is a Road Poneglyph.
Luffy: A Road Poneglyph ??
Inuarashi: There are four Road Poneglyphs around the world. Each of them gives one of the key to reach Laugh Tale and to find the One Piece.
Luffy: The One Piece ?? That's my dream ! I will find it and I will become the Pirate King !!!
Nekomamushi: A lot have tried but only one succeeded over the centuries, Gol D Roger, the former Pirate King.
Inuarashi: It is commonly known that both Emperors, Big Mom and Kaido, own a Road Poneglyph but no one knows where is the last one.
Nekomamushi: The other issue is the power of Big Mom and Kaido, they are Emperor due to their strength, you won't be able to take them down easily.
Luffy: I will show them, there can be only one Pirate King and it will be me !!
Inuarashi: T

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# ftp $RHOSTS
Connected to {target_ip}.
220 (vsFTPd 3.0.3)
Name ({target_ip}:nam): anonymous
331 Please specify the password.
Password: 
230 Login successful.
Remote system type is UNIX.
Using binary mode to transfer files.
ftp> ls -lah
229 Entering Extended Passive Mode (|||7858|)
150 Here comes the directory listing.
drwxr-xr-x    3 0        0            4096 Jul 26  2020 .
drwxr-xr-x    3 0        0            4096 Jul 26  2020 ..
drwxr-xr-x    2 0        0            4096 Jul 26  2020 .the_whale_tree
-rw-r--r--    1 0        0             187 Jul 26  2020 welcome.txt
226 Directory send OK.
ftp> ^D
221 Goodbye.
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# wget -r ftp://anonymous:''@$RHOSTS

┌──(root🌸siunam)-[~/…/thm/ctf/One-Piece/{target_ip}]
└─# ls -lah                       
total 16K
drwxr-xr-x 3 root root 4.0K Oct  3 04:56 .
drwxr-xr-x 4 root root 4.0K Oct  3 04:56 ..
drwxr-xr-x 2 root root 4.0K Oct  3 04:56 .the_whale_tree
-rw-r--r-- 1 root root  187 Jul 26  2020 welcome.txt
...
Welcome to Zou. It is an island located on the back of a massive, millennium-old elephant named Zunesha that roams the New World.
Except this, ther

### analysis: FTP on Port 21 (command 2)

In FTP, I can login as anonymous: Let's download all the files in FTP via wget! welcome.txt: .secret_room.txt: Armed with the .secret_room.txt file, the .road_poneglyph.jpeg has something hidden inside! To extract embeded stuff inside the jpeg file, I'll use steghide to extract it: road_poneglyphe1.txt: This looks like a base32 encoded message! Let's decode that with base32 -d: And this looks like a morse code! We can decode that via CyberChef: Now this is a binary message. Again, decode it via

Documented artifact:
┌──(root🌸siunam)-[~/…/ctf/One-Piece/{target_ip}/.the_whale_tree]
└─# steghide extract -sf .road_poneglyph.jpeg 
Enter passphrase: 
wrote extracted data to "road_poneglyphe1.txt".

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# ftp $RHOSTS
Connected to {target_ip}.
220 (vsFTPd 3.0.3)
Name ({target_ip}:nam): anonymous
331 Please specify the password.
Password: 
230 Login successful.
Remote system type is UNIX.
Using binary mode to transfer files.
ftp> ls -lah
229 Entering Extended Passive Mode (|||7858|)
150 Here comes the directory listing.
drwxr-xr-x    3 0        0            4096 Jul 26  2020 .
drwxr-xr-x    3 0        0            4096 Jul 26  2020 ..
drwxr-xr-x    2 0        0            4096 Jul 26  2020 .the_whale_tree
-rw-r--r--    1 0        0             187 Jul 26  2020 welcome.txt
226 Directory send OK.
ftp> ^D
221 Goodbye.
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# wget -r ftp://anonymous:''@$RHOSTS

┌──(root🌸siunam)-[~/…/thm/ctf/One-Piece/{target_ip}]
└─# ls -lah                       
total 16K
drwxr-xr-x 3 root root 4.0K Oct  3 04:56 .
drwxr-xr-x 4 root root 4.0K Oct  3 04:56 ..
drwxr-xr-x 2 root root 4.0K Oct  3 04:56 .the_whale_tree
-rw-r--r-- 1 root root  187 Jul 26  2020 welcome.txt
...
Welcome to Zou. It is an island located on the back of a massive, millennium-old elephant named Zunesha that roams the New World.
Except this, ther

### analysis: FTP on Port 21 (command 3)

In FTP, I can login as anonymous: Let's download all the files in FTP via wget! welcome.txt: .secret_room.txt: Armed with the .secret_room.txt file, the .road_poneglyph.jpeg has something hidden inside! To extract embeded stuff inside the jpeg file, I'll use steghide to extract it: road_poneglyphe1.txt: This looks like a base32 encoded message! Let's decode that with base32 -d: And this looks like a morse code! We can decode that via CyberChef: Now this is a binary message. Again, decode it via

Documented artifact:
┌──(root🌸siunam)-[~/…/ctf/One-Piece/{target_ip}/.the_whale_tree]
└─# cat road_poneglyphe1.txt | base32 -d
----- ----- .---- .---- ----- ----- .---- .----
----- ----- .---- .---- ----- ----- .---- .----
----- ----- .---- ----- ----- ----- ----- -----
----- ----- .---- .---- ----- .---- ----- -----
----- ----- .---- .---- .---- ----- ----- -----
----- ----- .---- ----- ----- ----- ----- -----
----- ----- .---- .---- ----- .---- ----- .----
----- ----- .---- .---- ----- .---- ----- -----
----- ----- .---- ----- ----- ----- ----- -----
----- ----- .---- .---- ----- .---- ----- .----
----- ----- .---- .---- .---- ----- ----- -----
----- ----- .---- ----- ----- ----- ----- -----
----- ----- .---- .---- ----- .---- .---- -----
----- ----- .---- .---- .---- ----- ----- .----
----- ----- .---- ----- ----- ----- ----- -----
----- ----- .---- .---- ----- ----- .---- .----
----- ----- .---- .---- .---- ----- ----- .----
----- ----- .---- ----- ----- ----- ----- -----
----- --

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# ftp $RHOSTS
Connected to {target_ip}.
220 (vsFTPd 3.0.3)
Name ({target_ip}:nam): anonymous
331 Please specify the password.
Password: 
230 Login successful.
Remote system type is UNIX.
Using binary mode to transfer files.
ftp> ls -lah
229 Entering Extended Passive Mode (|||7858|)
150 Here comes the directory listing.
drwxr-xr-x    3 0        0            4096 Jul 26  2020 .
drwxr-xr-x    3 0        0            4096 Jul 26  2020 ..
drwxr-xr-x    2 0        0            4096 Jul 26  2020 .the_whale_tree
-rw-r--r--    1 0        0             187 Jul 26  2020 welcome.txt
226 Directory send OK.
ftp> ^D
221 Goodbye.
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# wget -r ftp://anonymous:''@$RHOSTS

┌──(root🌸siunam)-[~/…/thm/ctf/One-Piece/{target_ip}]
└─# ls -lah                       
total 16K
drwxr-xr-x 3 root root 4.0K Oct  3 04:56 .
drwxr-xr-x 4 root root 4.0K Oct  3 04:56 ..
drwxr-xr-x 2 root root 4.0K Oct  3 04:56 .the_whale_tree
-rw-r--r-- 1 root root  187 Jul 26  2020 welcome.txt
...
Welcome to Zou. It is an island located on the back of a massive, millennium-old elephant named Zunesha that roams the New World.
Except this, ther

### analysis: HTTP on Port 80

Let's add a domain to /etc/passwd: <REDACTED_SECRET>, but it's a good practice to do this) In the home page, we can see that there is a big blob of HTML commented base32 string! Let's decode that again! Now, let's take a step back to the home page: Find the Log Pose? Maybe it's OSINT, or Open-Source Intelligence? Then, I googled Log Pose github: This GitHub repository looks we're in scope! Let's take a look at that txt file! Is this a wordlist? We can wget that file and enumerate hidden directory on the

Documented artifact:
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# curl http://one-piece.thm/    

    New World
    
    
    

    
    
        Straw Hat Luffy and his crew are sailing in the New World. 
        They have only one thing in mind, reach the One Piece and hence become the Pirate King, that is to say the freest man in the world.
        
        Unfortunately, your navigator Nami lost the Log Pose and as you know, it is not possible to properly steer without it.
        You need to find the Log Pose to be able to reach the next island.

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# echo "$RHOSTS one-piece.thm" | tee -a /etc/hosts
...
Nami ensures there are precisely 3472 possible places where she could have lost it.
...
You need to find the Log Pose to be able to reach the next island.
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# wget https://raw.githubusercontent.com/1FreyR/LogPose/master/LogPose.txt

┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# gobuster dir -u http://one-piece.thm/ -w LogPose.txt -t 100
[...]
===============================================================
2022/10/03 06:07:54 Starting gobuster in directory enumeration mode
===============================================================
                              
===============================================================
2022/10/03 06:08:07 Finished
===============================================================
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# gobuster dir -u http://one-piece.thm/ -w LogPose.txt -t 100 -x php,html,txt,bak
[...]
/dr3ssr0s4.html       (Status: 200) [Size: 3985]
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# curl http://one-piece.thm/dr3ssr0s4.html
[...]
<img id="background" src="./images/rabb

### analysis: HTTP on Port 80 (command 2)

Let's add a domain to /etc/passwd: <REDACTED_SECRET>, but it's a good practice to do this) In the home page, we can see that there is a big blob of HTML commented base32 string! Let's decode that again! Now, let's take a step back to the home page: Find the Log Pose? Maybe it's OSINT, or Open-Source Intelligence? Then, I googled Log Pose github: This GitHub repository looks we're in scope! Let's take a look at that txt file! Is this a wordlist? We can wget that file and enumerate hidden directory on the

Documented artifact:
Straw Hat Luffy and his crew are sailing in the New World.  
They have only one thing in mind, reach the One Piece and hence become the Pirate King, that is to say the freest man in the world.  
  
Unfortunately, your navigator Nami lost the Log Pose and as you know, it is not possible to properly steer without it.  
You need to find the Log Pose to be able to reach the next island.

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# echo "$RHOSTS one-piece.thm" | tee -a /etc/hosts
...
Nami ensures there are precisely 3472 possible places where she could have lost it.
...
You need to find the Log Pose to be able to reach the next island.
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# wget https://raw.githubusercontent.com/1FreyR/LogPose/master/LogPose.txt

┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# gobuster dir -u http://one-piece.thm/ -w LogPose.txt -t 100
[...]
===============================================================
2022/10/03 06:07:54 Starting gobuster in directory enumeration mode
===============================================================
                              
===============================================================
2022/10/03 06:08:07 Finished
===============================================================
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# gobuster dir -u http://one-piece.thm/ -w LogPose.txt -t 100 -x php,html,txt,bak
[...]
/dr3ssr0s4.html       (Status: 200) [Size: 3985]
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# curl http://one-piece.thm/dr3ssr0s4.html
[...]
<img id="background" src="./images/rabb

### analysis: HTTP on Port 80 (command 3)

Let's add a domain to /etc/passwd: <REDACTED_SECRET>, but it's a good practice to do this) In the home page, we can see that there is a big blob of HTML commented base32 string! Let's decode that again! Now, let's take a step back to the home page: Find the Log Pose? Maybe it's OSINT, or Open-Source Intelligence? Then, I googled Log Pose github: This GitHub repository looks we're in scope! Let's take a look at that txt file! Is this a wordlist? We can wget that file and enumerate hidden directory on the

Documented artifact:
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# echo "J5VEKNCJKZEXEUSDJZEE2MC2M5KFGWJTJMYFMV2PNE2UMWLJGFBEUVKWNFGFKRJQKJLUS5SZJBBEOS2FON3U4U3TFNLVO2ZRJVJXARCUGFHEOS2YKVWUWVKON5HEOQLVKEZGI3S2GJFEOSKTPBRFAMCGKVJEIODQKJUWQ3KMIMYUCY3LNBGUWMCFO5IGYQTWKJ4VMRK2KRJEKWTMGRUVCMCKONQTGTJ5" | base32 -d
OjE4IVIrRCNHM0ZgTSY3K0VWOi5FYi1BJUViLUE0RWIvYHBGKEswNSs+WWk1MSpDT1NGKXUmKUNoNGAuQ2dnZ2JGISxbP0FURD8pRihmLC1AckhMK0EwPlBvRyVEZTREZl4iQ0Jsa3M= 

┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# echo "J5VEKNCJKZEXEUSDJZEE2MC2M5KFGWJTJMYFMV2PNE2UMWLJGFBEUVKWNFGFKRJQKJLUS5SZJBBEOS2FON3U4U3TFNLVO2ZRJVJXARCUGFHEOS2YKVWUWVKON5HEOQLVKEZGI3S2GJFEOSKTPBRFAMCGKVJEIODQKJUWQ3KMIMYUCY3LNBGUWMCFO5IGYQTWKJ4VMRK2KRJEKWTMGRUVCMCKONQTGTJ5" | base32 -d | base64 -d
:18!R+D#G3F`M&7+EV:.Eb-A%Eb-A4Eb/`pF(K05+>Yi51*COSF)u&)Ch4`.CgggbF!,[?ATD?)F(f,-@rHL+A0>PoG%De4Df^"CBlks

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# echo "$RHOSTS one-piece.thm" | tee -a /etc/hosts
...
Nami ensures there are precisely 3472 possible places where she could have lost it.
...
You need to find the Log Pose to be able to reach the next island.
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# wget https://raw.githubusercontent.com/1FreyR/LogPose/master/LogPose.txt

┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# gobuster dir -u http://one-piece.thm/ -w LogPose.txt -t 100
[...]
===============================================================
2022/10/03 06:07:54 Starting gobuster in directory enumeration mode
===============================================================
                              
===============================================================
2022/10/03 06:08:07 Finished
===============================================================
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# gobuster dir -u http://one-piece.thm/ -w LogPose.txt -t 100 -x php,html,txt,bak
[...]
/dr3ssr0s4.html       (Status: 200) [Size: 3985]
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# curl http://one-piece.thm/dr3ssr0s4.html
[...]
<img id="background" src="./images/rabb

### analysis: What is the name of the friend you meet navigating the Apache Sea?

/wh0l3_c4k3.php: That input box I suspected that it's vulnerable to some injections, like command injection. I tried some low hanging fruit command injection payload, but no dice. It seems like the input is being filtered. Then, I tried some bypasses, but still, no luck: Note: %0A is the newline character but URL encoded. Hmm... Maybe it just outputs I did not expect that. when I submit it?? Bruh... Let's go back. In the source page of /wh0l3_c4k3.php, I found there is a HTML comment: Also, ther

Documented artifact:
┌──(root🌸siunam)-[~/ctf/thm/ctf/One-Piece]
└─# curl -s http://one-piece.thm/wh0l3_c4k3.php -X POST -d "text_input=%0Aid" | grep 'I did'
I did not expect that.

**Expected:** Big Mom likes cakes

### analysis: What is the name of the friend you meet navigating the Apache Sea? (command 2)

/wh0l3_c4k3.php: That input box I suspected that it's vulnerable to some injections, like command injection. I tried some low hanging fruit command injection payload, but no dice. It seems like the input is being filtered. Then, I tried some bypasses, but still, no luck: Note: %0A is the newline character but URL encoded. Hmm... Maybe it just outputs I did not expect that. when I submit it?? Bruh... Let's go back. In the source page of /wh0l3_c4k3.php, I found there is a HTML comment: Also, ther

Documented artifact:

        You are on Whole Cake Island. This is the territory of Big Mom, one of the 4 Emperors, this is to say one of the 4 pirates the closest to the One Piece but also the strongest.
        Big Mom chases you and want to destroy you. It is unthinkable to fight her directly.
        You need to find a way to appease her.

**Expected:** Big Mom likes cakes

### analysis: What is the name of the 2nd Emperor you meet navigating the Apache Sea?

The Brick Breaker page brings me to a web game: Let's take a look at the javascript! brick_breaker.js: Hmm... Let's go the another game, Brain Teaser: Again, view the source page: brain_teaser.js: Ohh!! Let's go to /0n1g4sh1m4.php!

Documented artifact:

    
        
        Casse Brick

**Expected:** [...]
function collisionDetection() {
    for (var c = 0; c  b.x && x  b.y && y < b.y+brickHeight) {
                    dy = -dy;
                    b.status = 0;
                    score++;
                    if (score == brickRowCount*brickColumnCount) {
                        alert("Wait whaaaat ?? Did you cheat somehow !? Let's do another one with my other game !");
                        document.location.reload();
                        clearInterval(interval); // Needed for Chrome to end game
                    }
                }
            }
        }
    }
}
[...]

### analysis: What is the name of the 2nd Emperor you meet navigating the Apache Sea? (command 2)

The Brick Breaker page brings me to a web game: Let's take a look at the javascript! brick_breaker.js: Hmm... Let's go the another game, Brain Teaser: Again, view the source page: brain_teaser.js: Ohh!! Let's go to /0n1g4sh1m4.php!

Documented artifact:

    
        
        Cube JS

**Expected:** [...]
function collisionDetection() {
    for (var c = 0; c  b.x && x  b.y && y < b.y+brickHeight) {
                    dy = -dy;
                    b.status = 0;
                    score++;
                    if (score == brickRowCount*brickColumnCount) {
                        alert("Wait whaaaat ?? Did you cheat somehow !? Let's do another one with my other game !");
                        document.location.reload();
                        clearInterval(interval); // Needed for Chrome to end game
                    }
                }
            }
        }
    }
}
[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/One-Piece/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/One-Piece/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
