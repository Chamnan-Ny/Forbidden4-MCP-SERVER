# Minotaur's Labyrinth

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8AF6F0482F090997`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/Minotaur's-Labyrinth/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Minotaur's-Labyrinth/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Welcome to my another writeup! In this TryHackMe Minotaur's Labyrinth room, there are tons of stuff that's worth learning! Without further ado, let's dive in.

## Concept

Welcome to my another writeup! In this TryHackMe Minotaur's Labyrinth room, there are tons of stuff that's worth learning! Without further ado, let's dive in.

## Objective

Reproduce the documented solution for Minotaur's Labyrinth and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- FTP on Port 21
- FTP on Port 21 (command 2)
- FTP on Port 21 (command 3)

## Tools

nikto, curl, wget, netcat, socat, python, strings, file, john, openssl

## Phases

### analysis: Background

The Minotaur threw a fit and captured some people in the Labyrinth. Are you able to help Daedalus free them? Difficulty: Medium Overall difficulty for me: Medium Initial foothold: Medium Privilege Escalation: Easy

**Expected:** Hi, it's me, Daedalus, the creator of the Labyrinth. I was able to implement some backdoors, but Minotaur was able to (partially) fix them (that's a secret, so don't tell anyone). But let's get back to your task, root this machine and give Minotaur a lesson.

### analysis: FTP on Port 21

We can login as anonymous! Let's download all the files via wget! message.txt: keep_in_mind.txt: Flag1:

Documented artifact:
┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# ftp $RHOSTS
Connected to {target_ip}.
220 ProFTPD Server (ProFTPD) [::ffff:{target_ip}]
Name ({target_ip}:nam): anonymous
331 Anonymous login ok, send your complete email address as your password
Password: 
230 Anonymous access granted, restrictions apply

**Expected:** ftp> ls -lah
drwxr-xr-x   3 nobody   nogroup      4.0k Jun 15  2021 pub

ftp> ls -lah
drwxr-xr-x   2 root     root         4.0k Jun 15  2021 .secret
-rw-r--r--   1 root     root          141 Jun 15  2021 message.txt
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# wget -r ftp://anonymous:''@$RHOSTS/

### analysis: FTP on Port 21 (command 2)

We can login as anonymous! Let's download all the files via wget! message.txt: keep_in_mind.txt: Flag1:

Documented artifact:
ftp> cd .secret

ftp> ls -lah
-rw-r--r--   1 root     root           30 Jun 15  2021 flag.txt
-rw-r--r--   1 root     root          114 Jun 15  2021 keep_in_mind.txt

**Expected:** ftp> ls -lah
drwxr-xr-x   3 nobody   nogroup      4.0k Jun 15  2021 pub

ftp> ls -lah
drwxr-xr-x   2 root     root         4.0k Jun 15  2021 .secret
-rw-r--r--   1 root     root          141 Jun 15  2021 message.txt
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# wget -r ftp://anonymous:''@$RHOSTS/

### analysis: FTP on Port 21 (command 3)

We can login as anonymous! Let's download all the files via wget! message.txt: keep_in_mind.txt: Flag1:

Documented artifact:
┌──(root🌸siunam)-[~/…/ctf/Minotaur's_Labyrinth/{target_ip}/pub]
└─# cat message.txt 
Daedalus is a clumsy person, he forgets a lot of things arount the labyrinth, have a look around, maybe you'll find something :)
-- Minotaur

**Expected:** ftp> ls -lah
drwxr-xr-x   3 nobody   nogroup      4.0k Jun 15  2021 pub

ftp> ls -lah
drwxr-xr-x   2 root     root         4.0k Jun 15  2021 .secret
-rw-r--r--   1 root     root          141 Jun 15  2021 message.txt
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# wget -r ftp://anonymous:''@$RHOSTS/

### analysis: HTTP on Port 80

Nikto: Found login.html. View-Source: Login form: Seems nothing here. Let's enumerate again. I tried to GET the robots.txt, but it redirects me to login.html: In the login.html, we can also see there is a login.js in the View-Source: /js/login.js: Ohh! We might find the password for user daedalus! Instead of reverse engineering this in a web browser's console, we can automate this process via writing a simple python script: Output: We now can login to the web server in login.html as user daedalu

Documented artifact:

                    
                        
                            
                            Forgot Password?
                        
                    
                    
                        
                        Click here for root flag

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# nikto -h $RHOSTS
[...]
+ Root page / redirects to: login.html
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# curl -vv http://$RHOSTS/robots.txt

        
        Welcome to the begin of my Labyrinth
        -- Minotaur
    

    
        
            
                
                    Choose table:
                    
                        People
                        Creatures
                    
                    
                    namePeople/nameCreature:
                    <!-- Minotaur!!! Told you not to keep permissions in the same shelf as all the others especially if th
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# python3 pwdge

### analysis: HTTP on Port 80 (command 2)

Nikto: Found login.html. View-Source: Login form: Seems nothing here. Let's enumerate again. I tried to GET the robots.txt, but it redirects me to login.html: In the login.html, we can also see there is a login.js in the View-Source: /js/login.js: Ohh! We might find the password for user daedalus! Instead of reverse engineering this in a web browser's console, we can automate this process via writing a simple python script: Output: We now can login to the web server in login.html as user daedalu

Documented artifact:

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# nikto -h $RHOSTS
[...]
+ Root page / redirects to: login.html
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# curl -vv http://$RHOSTS/robots.txt

        
        Welcome to the begin of my Labyrinth
        -- Minotaur
    

    
        
            
                
                    Choose table:
                    
                        People
                        Creatures
                    
                    
                    namePeople/nameCreature:
                    <!-- Minotaur!!! Told you not to keep permissions in the same shelf as all the others especially if th
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# python3 pwdge

### analysis: HTTP on Port 80 (command 3)

Nikto: Found login.html. View-Source: Login form: Seems nothing here. Let's enumerate again. I tried to GET the robots.txt, but it redirects me to login.html: In the login.html, we can also see there is a login.js in the View-Source: /js/login.js: Ohh! We might find the password for user daedalus! Instead of reverse engineering this in a web browser's console, we can automate this process via writing a simple python script: Output: We now can login to the web server in login.html as user daedalu

Documented artifact:

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# nikto -h $RHOSTS
[...]
+ Root page / redirects to: login.html
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# curl -vv http://$RHOSTS/robots.txt

        
        Welcome to the begin of my Labyrinth
        -- Minotaur
    

    
        
            
                
                    Choose table:
                    
                        People
                        Creatures
                    
                    
                    namePeople/nameCreature:
                    <!-- Minotaur!!! Told you not to keep permissions in the same shelf as all the others especially if th
...
┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# python3 pwdge

### analysis: daemon to root

/opt/lampp/htdocs/dbConnect.php: Found MySQL credentials! In minotaur's pictures directory, there are some screenshots: Let's transfer them! Screenshot from 2021-09-13 21-20-37.png: Screenshot from 2021-09-13 21-46-44.png: Screenshot from 2021-09-22 12-46-44.png: Screenshot from 2021-10-26 15-41-08.png: /opt/lampp/htdocs/logs/post/post_log.log: Nothing useful in post_log.log. The Screenshot from 2021-09-22 12-46-44.png looks like user minotaur has some sudo permission which could be abused to es

```php
setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);

        
    } catch (PDOException $e) {     
        die();
    }

?>
```

**Expected:** daemon@labyrinth:/home/minotaur/Pictures$ ls -lah
[...]
-rw-rw-r--  1 minotaur minotaur 131K szept 13  2021 'Screenshot from 2021-09-13 21-20-37.png'
-rw-rw-r--  1 minotaur minotaur 149K szept 13  2021 'Screenshot from 2021-09-13 21-46-44.png'
-rw-rw-r--  1 minotaur minotaur  86K szept 22  2021 'Screenshot from 2021-09-22 12-46-44.png'
-rw-rw-r--  1 minotaur minotaur  67K okt   26  2021 'Screenshot from 2021-10-26 15-41-08.png'
...
daemon@labyrinth:/opt/lampp/htdocs$ cat .htaccess
[...]

[...]

daemon@labyrinth:/opt/lampp/htdocs$ ls -lah logs/
[...]
drwxr-xr-x 2 root root 4,0K okt   11  2021 post

daemon@labyrinth:/opt/lampp/htdocs$ ls -lah logs/post/
[...]
-rw-r--r-- 1 root root  760 okt   11  2021 post_log.log
...
daemon@labyrinth:/opt/lampp/htdocs$ cat logs/post/post_log.log 
POST /minotaur/minotaur-box/login.php HTTP/1.1
[...]
Cookie: PHPSESSID=8co2rbqdli7itj8f566c61nkhv
Connection: close

email=Daedalus&password=<REDACTED_SECRET>
...
daemon@labyrinth:/$ ls -lah
[...]
drwxr-xr-x   2 root root 4,0K jún   15  2021 reminders
[...]
drwxrwxrwx   2 root root 4,0K jún   15  2021 timers

daemon@labyrinth:/reminders$ ls -lah
[...]
-rw-r--r--  1 root roo

### analysis: daemon to root (command 2)

/opt/lampp/htdocs/dbConnect.php: Found MySQL credentials! In minotaur's pictures directory, there are some screenshots: Let's transfer them! Screenshot from 2021-09-13 21-20-37.png: Screenshot from 2021-09-13 21-46-44.png: Screenshot from 2021-09-22 12-46-44.png: Screenshot from 2021-10-26 15-41-08.png: /opt/lampp/htdocs/logs/post/post_log.log: Nothing useful in post_log.log. The Screenshot from 2021-09-22 12-46-44.png looks like user minotaur has some sudo permission which could be abused to es

Documented artifact:
daemon@labyrinth:/home/minotaur/Pictures$ python3 -m http.server 8000
Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...

┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# wget http://$RHOSTS:8000/'Screenshot from 2021-09-13 21-20-37.png'

┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# wget http://$RHOSTS:8000/'Screenshot from 2021-09-13 21-46-44.png'

┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# wget http://$RHOSTS:8000/'Screenshot from 2021-09-22 12-46-44.png'

┌──(root🌸siunam)-[~/ctf/thm/ctf/Minotaur's_Labyrinth]
└─# wget http://$RHOSTS:8000/'Screenshot from 2021-10-26 15-41-08.png'

**Expected:** daemon@labyrinth:/home/minotaur/Pictures$ ls -lah
[...]
-rw-rw-r--  1 minotaur minotaur 131K szept 13  2021 'Screenshot from 2021-09-13 21-20-37.png'
-rw-rw-r--  1 minotaur minotaur 149K szept 13  2021 'Screenshot from 2021-09-13 21-46-44.png'
-rw-rw-r--  1 minotaur minotaur  86K szept 22  2021 'Screenshot from 2021-09-22 12-46-44.png'
-rw-rw-r--  1 minotaur minotaur  67K okt   26  2021 'Screenshot from 2021-10-26 15-41-08.png'
...
daemon@labyrinth:/opt/lampp/htdocs$ cat .htaccess
[...]

[...]

daemon@labyrinth:/opt/lampp/htdocs$ ls -lah logs/
[...]
drwxr-xr-x 2 root root 4,0K okt   11  2021 post

daemon@labyrinth:/opt/lampp/htdocs$ ls -lah logs/post/
[...]
-rw-r--r-- 1 root root  760 okt   11  2021 post_log.log
...
daemon@labyrinth:/opt/lampp/htdocs$ cat logs/post/post_log.log 
POST /minotaur/minotaur-box/login.php HTTP/1.1
[...]
Cookie: PHPSESSID=8co2rbqdli7itj8f566c61nkhv
Connection: close

email=Daedalus&password=<REDACTED_SECRET>
...
daemon@labyrinth:/$ ls -lah
[...]
drwxr-xr-x   2 root root 4,0K jún   15  2021 reminders
[...]
drwxrwxrwx   2 root root 4,0K jún   15  2021 timers

daemon@labyrinth:/reminders$ ls -lah
[...]
-rw-r--r--  1 root roo

### analysis: daemon to root (command 3)

/opt/lampp/htdocs/dbConnect.php: Found MySQL credentials! In minotaur's pictures directory, there are some screenshots: Let's transfer them! Screenshot from 2021-09-13 21-20-37.png: Screenshot from 2021-09-13 21-46-44.png: Screenshot from 2021-09-22 12-46-44.png: Screenshot from 2021-10-26 15-41-08.png: /opt/lampp/htdocs/logs/post/post_log.log: Nothing useful in post_log.log. The Screenshot from 2021-09-22 12-46-44.png looks like user minotaur has some sudo permission which could be abused to es

```bash
#!/bin/bash
echo "dont fo...forge...ttt" >> /reminders/dontforget.txt
```

**Expected:** daemon@labyrinth:/home/minotaur/Pictures$ ls -lah
[...]
-rw-rw-r--  1 minotaur minotaur 131K szept 13  2021 'Screenshot from 2021-09-13 21-20-37.png'
-rw-rw-r--  1 minotaur minotaur 149K szept 13  2021 'Screenshot from 2021-09-13 21-46-44.png'
-rw-rw-r--  1 minotaur minotaur  86K szept 22  2021 'Screenshot from 2021-09-22 12-46-44.png'
-rw-rw-r--  1 minotaur minotaur  67K okt   26  2021 'Screenshot from 2021-10-26 15-41-08.png'
...
daemon@labyrinth:/opt/lampp/htdocs$ cat .htaccess
[...]

[...]

daemon@labyrinth:/opt/lampp/htdocs$ ls -lah logs/
[...]
drwxr-xr-x 2 root root 4,0K okt   11  2021 post

daemon@labyrinth:/opt/lampp/htdocs$ ls -lah logs/post/
[...]
-rw-r--r-- 1 root root  760 okt   11  2021 post_log.log
...
daemon@labyrinth:/opt/lampp/htdocs$ cat logs/post/post_log.log 
POST /minotaur/minotaur-box/login.php HTTP/1.1
[...]
Cookie: PHPSESSID=8co2rbqdli7itj8f566c61nkhv
Connection: close

email=Daedalus&password=<REDACTED_SECRET>
...
daemon@labyrinth:/$ ls -lah
[...]
drwxr-xr-x   2 root root 4,0K jún   15  2021 reminders
[...]
drwxrwxrwx   2 root root 4,0K jún   15  2021 timers

daemon@labyrinth:/reminders$ ls -lah
[...]
-rw-r--r--  1 root roo

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/Minotaur's-Labyrinth/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Minotaur's-Labyrinth/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
