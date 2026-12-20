# SneakyMailer - Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-01579ED65150C708`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/SneakyMailer/sneakymailer-HTB-WU-noraj.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/SneakyMailer/sneakymailer-HTB-WU-noraj.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for SneakyMailer - Write-up.

## Concept

Public write-up for SneakyMailer - Write-up.

## Objective

Reproduce the documented solution for SneakyMailer - Write-up and recover the flag.

## Prerequisites

- Install: pip install --index-url http://pypi.sneakycorp.htb/simple/ PACKAGE [PACKAGE2...]

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- :
- Now we can try to find some sub-domains:
- Let’s connect to the SMTP server and try to verify some email addresses:
- script for that too but it didn’t work in my case:

## Tools

nmap, ffuf, python, file, john, git

## Phases

### analysis: :

→ , , → , → , → → ,

```bash
Nmap scan report for {target_ip}
Host is up (0.022s latency).
Not shown: 65528 closed ports
PORT
STATE SERVICE VERSION
21/tcp
open ftp
vsftpd 3.0.3
22/tcp
open ssh
OpenSSH 7.9p1 Debian 10+deb10u2 (protocol 2.0)
| ssh-hostkey:
|
2048 57:c9:00:35:36:56:e6:6f:f6:de:86:40:b2:ee:3e:fd (RSA)
|
256 d8:21:23:28:1d:b8:30:46:e2:67:2d:59:65:f0:0a:05 (ECDSA)
|_ 256 5e:4f:23:4e:d4:90:8e:e9:5e:89:74:b3:19:0c:fc:1a (ED25519)
25/tcp
open smtp
Postfix smtpd
|_smtp-commands: debian, PIPELINING, SIZE 10240000, VRFY, ETRN, STARTTLS, ENHANCEDSTATUSCODES,
8BITMIME, DSN, SMTPUTF8, CHUNKING,
```

**Expected:** # Nmap 7.80 scan initiated Sun Nov 8 16:50:55 2020 as: nmap -sSVC -p- -oA nmap_full -v
{target_ip}
...
80/tcp
open http
nginx 1.14.2
| http-methods:
|_ Supported Methods: GET HEAD POST OPTIONS
|_http-server-header: nginx/1.14.2
|_http-title: Did not follow redirect to http://sneakycorp.htb
143/tcp open imap
Courier Imapd (released 2018)
|_imap-capabilities: THREAD=ORDEREDSUBJECT IMAP4rev1 IDLE THREAD=REFERENCES SORT ENABLE
ACL2=UNION UIDPLUS STARTTLS completed ACL CHILDREN UTF8=ACCEPTA0001 NAMESPACE OK QUOTA
...
CAPABILITY
...
| ssl-cert: Subject: commonName=localhost/organizationName=Courier Mail
Server/stateOrProvinceName=NY/countryName=US
...
| Subject Alternative Name: email:postmaster@example.com

### analysis: Now we can try to find some sub-domains:

→ , → , , →

**Expected:** $ ffuf -u http://sneakycorp.htb/ -c -w
~/CTF/tools/SecLists/Discovery/Web-Content/raft-small-words-lowercase.txt -H 'Host:
...
FUZZ.sneakycorp.htb' -ac
...
/'___\ /'___\
/'___\
/\ \__/ /\ \__/ __ __ /\ \__/
\ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\
\ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/
\ \_\
\ \_\ \ \____/ \ \_\
\/_/
\/_/
\/___/
\/_/
...
v1.2.0-git
________________________________________________
...
:: Method
: GET
:: URL
: http://sneakycorp.htb/
:: Wordlist
: FUZZ:
/home/noraj/CTF/tools/SecLists/Discovery/Web-Content/raft-small-words-lowercase.txt
...
:: Header
: Host: FUZZ.sneakycorp.htb
:: Follow redirects : false
:: Calibration
: true
:: Timeout
: 10
:: Threads
: 40
:: Matcher
: Response status: 200,204,301,302,307,401,403
:: Filter
: Response size: 185
:: Filter
: Response words: 6
:: Filter
: Response lines: 8
________________________________________________

### analysis: Let’s connect to the SMTP server and try to verify some email addresses:

, →

**Expected:** $ ncat sneakycorp.htb 25
220 debian ESMTP Postfix (Debian/GNU)
vrfy noraj@sneakymailer.htb
550 5.1.1 : Recipient address rejected: User unknown in virtual
mailbox table
...
vrfy airisatou@sneakymailer.htb
252 2.0.0 airisatou@sneakymailer.htb

### analysis: script for that too but it didn’t work in my case:

→ ,

**Expected:** $ nmap --script smtp-enum-users.nse --script-args
smtp-enum-users.methods={VRFY},userdb=$(pwd)/emails.txt -p 25 sneakycorp.htb

### analysis: We can use another script to very available commands:

→ ,

```bash
Nmap done: 1 IP address (1 host up) scanned in 10.36 seconds
```

**Expected:** $ nmap --script smtp-commands.nse -pT:25 sneakycorp.htb
Starting Nmap 7.80 ( https://nmap.org ) at 2020-11-08 19:03 CET
Nmap scan report for sneakycorp.htb ({target_ip})
Host is up (0.022s latency).
...
PORT
STATE SERVICE
25/tcp open smtp
|_smtp-commands: debian, PIPELINING, SIZE 10240000, VRFY, ETRN, STARTTLS, ENHANCEDSTATUSCODES,
8BITMIME, DSN, SMTPUTF8, CHUNKING,

### recon: test target nmap.scanme.org by default).

→ ,

```bash
Nmap done: 1 IP address (1 host up) scanned in 29.45 seconds
```

**Expected:** $ nmap --script smtp-open-relay.nse -p 25 sneakycorp.htb --script-args
smtp-open-relay.to=tigernixon@sneakymailer.htb,smtp-open-relay.from=noraj@sneakymailer.htb
...
Starting Nmap 7.80 ( https://nmap.org ) at 2020-11-08 19:09 CET
Nmap scan report for sneakycorp.htb ({target_ip})
Host is up (0.023s latency).
...
PORT
STATE SERVICE
25/tcp open smtp
|_smtp-open-relay: Server doesn't seem to be an open relay, all tests failed

### exploitation: Let’s URL decode the POST body:

→ ,

**Expected:** $ irb
irb(main):
001
:
0
require
'cgi'
>
true
=>
irb(main):
002
:
0
puts
>
.unescape
(
'firstName=Paul&lastName=Byrd&email=paulbyrd%40sneakymailer.htb&password=<REDACTED_SECRET>
CGI
...
%40SkFv2%5B%25KhIxKk%28Ju%60hqcHl%3C%3AHt&rpassword=%5E%28%23J%40SkFv2%5B%25KhIxKk%28Ju%60hqcHl%3C%3AHt'
)

### analysis: It seems that the username is not the full email address:

, → → , → , → , → ,

**Expected:** $ ncat sneakycorp.htb 143
* OK [CAPABILITY IMAP4rev1 UIDPLUS CHILDREN NAMESPACE THREAD=ORDEREDSUBJECT THREAD=REFERENCES
SORT QUOTA IDLE ACL ACL2=UNION STARTTLS ENABLE UTF8=ACCEPT] Courier-IMAP ready. Copyright
...
1998-2018 Double Precision, Inc. See COPYING for distribution information.
...
A1 LOGIN "paulbyrd@sneakymailer.htb" "ˆ(#J@SkFv2[%KhIxKk(Ju
...
hqcHl<:Ht"
A1 NO Login failed.
ˆC
...
$ ncat sneakycorp.htb 143
* OK [CAPABILITY IMAP4rev1 UIDPLUS CHILDREN NAMESPACE THREAD=ORDEREDSUBJECT THREAD=REFERENCES
SORT QUOTA IDLE ACL ACL2=UNION STARTTLS ENABLE UTF8=ACCEPT] Courier-IMAP ready. Copyright
...
1998-2018 Double Precision, Inc. See COPYING for distribution information.
...
A1 LOGIN "paulbyrd" "ˆ(#J@SkFv2[%KhIxKk(Ju
...
hqcHl<:Ht"
* OK [ALERT] Filesystem notification initialization error -- contact your mail administrator
(check for configuration errors with the FAM/Gamin library)
...
A1 OK LOGIN Ok.
A1 LIST "" *
* LIST (\Unmarked \HasChildren) "." "INBOX"
* LIST (\HasNoChildren) "." "INBOX.Trash"
* LIST (\HasNoChildren) "." "INBOX.Sent"
* LIST (\HasNoChildren) "." "INBOX.Deleted Items"
* LIST (\HasNoChildren) "." "INBOX.Queue"
* LIST (\HasNoChildren) "." "INBOX.Sent Items"
*

### analysis: 2020-11-28

→ , → , → , → , , → , → , →

**Expected:** * 2 FETCH (FLAGS (\Seen) INTERNALDATE "23-Jun-2020 09:27:08 -0400" RFC822.SIZE 585 ENVELOPE
("Wed, 27 May 2020 13:28:58 -0400" "Module testing" (("Paul Byrd" NIL "paulbyrd"
...
"sneakymailer.htb")) (("Paul Byrd" NIL "paulbyrd" "sneakymailer.htb")) (("Paul Byrd" NIL
...
"paulbyrd" "sneakymailer.htb")) ((NIL NIL "low" "debian")) NIL NIL NIL
...
""))
...
A1 OK FETCH completed.
A1 FETCH 1 all
* 1 FETCH (FLAGS (\Seen) INTERNALDATE "27-May-2020 13:43:07 -0400" RFC822.SIZE 2167 ENVELOPE
("Fri, 15 May 2020 13:03:37 -0500" "Password reset" (("Paul Byrd" NIL "paulbyrd"
...
"sneakymailer.htb")) (("Paul Byrd" NIL "paulbyrd" "sneakymailer.htb")) (("Paul Byrd" NIL
...
"paulbyrd" "sneakymailer.htb")) (("root" NIL "root" "debian")) NIL NIL NIL NIL))
...
A1 OK FETCH completed.
A1 FETCH 2 body[text]
* 2 FETCH (BODY[TEXT] {166}
Hello low
...
Your current task is to install, test and then erase every python module you
find in our PyPI service, let me know if you have any inconvenience.
...
)
A1 OK FETCH completed.
A1 FETCH 1 body[text]
* 1 FETCH (BODY[TEXT] {1888}
--_21F4C0AC-AA5F-47F8-9F7F-7CB64B1169AD_
Content-Transfer-Encoding: quoted-printable

### exploitation: Here we got a shell as low:

, →

**Expected:** $ low@sneakymailer:~$ id
uid=1000(low) gid=1000(low)
groups=1000(low),24(cdrom),25(floppy),29(audio),30(dip),44(video),46(plugdev),109(netdev)
...
,111(bluetooth),119(pypi-pkg)
...
low@sneakymailer:~$ cat user.txt
70ac4f2e6be3aece2eed49ecb6f80d7d

### analysis: Let’s look for low hanging fruits:

, →

**Expected:** low@sneakymailer:~$ sudo -l
sudo: unable to resolve host sneakymailer: Temporary failure in name resolution
Matching Defaults entries for low on sneakymailer:
env_reset, mail_badpass,
secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin
...
User low may run the following commands on sneakymailer:
(root) NOPASSWD: /usr/bin/pip

## Failed Approaches / Negative Results

- → ,

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/SneakyMailer/sneakymailer-HTB-WU-noraj.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/SneakyMailer/sneakymailer-HTB-WU-noraj.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
