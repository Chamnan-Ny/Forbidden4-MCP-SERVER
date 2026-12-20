# Blunder - Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-67C4F782599F9EF6`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Dyplesher/dyplesher-HTB-WU-noraj.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Dyplesher/dyplesher-HTB-WU-noraj.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

→ , → , → , → , , → , → , → , → , → , → , → → , → ,

## Concept

→ , → , → , → , , → , → , → , → , → , → , → → , → ,

## Objective

Reproduce the documented solution for Blunder - Write-up and recover the flag.

## Prerequisites

- , →

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Install tools used in this WU on BlackArch Linux:
- scan:
- :
- contains bundle files.

## Tools

nmap, ffuf, wget, netcat, python, strings, file, wireshark, tshark, john, radare2, git, sage

## Phases

### analysis: Install tools used in this WU on BlackArch Linux:

, →

**Expected:** $ pacman -S nmap ffuf gittools ruby haiti john git dbeaver intellij-idea-community-edition
ruby-ctf-party radare2 vim gtfoblookup

### recon: scan:

→ ,

```bash
Nmap scan report for {target_ip}
Host is up (0.023s latency).
Not shown: 65525 filtered ports
PORT
STATE SERVICE
VERSION
22/tcp
open
ssh
OpenSSH 8.0p1 Ubuntu 6build1 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey:
|
3072 7e:ca:81:78:ec:27:8f:50:60:db:79:cf:97:f7:05:c0 (RSA)
|
256 e0:d7:c7:9f:f2:7f:64:0d:40:29:18:e1:a1:a0:37:5e (ECDSA)
|_ 256 9f:b2:4c:5c:de:44:09:14:ce:4f:57:62:0b:f9:71:81 (ED25519)
80/tcp
open
http
Apache httpd 2.4.41 ((Ubuntu))
|_http-favicon: Unknown favicon MD5: D41D8CD98F00B204E9800998ECF8427E
| http-methods:
|_ Supported Methods: GET HEAD OPTIONS
|_http-server-header: Apache/2.4.41 (Ubuntu)
|_http-title: Dyplesher
3000/tcp open
ppp?
| fingerprint-strings:
|
GenericLines, Help:
|
HTTP/1.1 400 Bad Request
|
Content-Type: text/plain; charset=utf-8
|
Connection: close
```

**Expected:** # Nmap 7.80 scan initiated Mon Sep 21 21:58:37 2020 as: nmap -sSVC -p- -oA nmap_full -v
{target_ip}

### analysis: :

→ , , →

**Expected:** $ ffuf -u http://test.dyplesher.htb/FUZZ -c -w
~/CTF/tools/SecLists/Discovery/Web-Content/raft-small-words-lowercase.txt -fc 403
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
: http://test.dyplesher.htb/FUZZ
:: Wordlist
: FUZZ:
/home/noraj/CTF/tools/SecLists/Discovery/Web-Content/raft-small-words-lowercase.txt
...
:: Follow redirects : false
:: Calibration
: false
:: Timeout
: 10
:: Threads
: 40
:: Matcher
: Response status: 200,204,301,302,307,401,403
:: Filter
: Response status: 403
________________________________________________
...
.
[Status: 200, Size: 239, Words: 16, Lines: 15]
.git
[Status: 301, Size: 323, Words: 20, Lines: 10]
:: Progress: [38267/38267] :: Job [1/1] :: 1843 req/sec :: Duration: [0:00:21] :: Errors: 0 ::

### analysis: contains bundle files.

→ , → ,

**Expected:** $ unzip -t repo.zip
Archive: repo.zip
testing: repositories/
OK
testing: repositories/@hashed/
OK
testing: repositories/@hashed/4b/
OK
testing: repositories/@hashed/4b/22/
OK
testing: reposito-
ries/@hashed/4b/22/4b227777d4dd1fc61c6f884f48641d02b4d121d3fd328cb08b5531fcacdabf8a.bundle
...
OK

### analysis: 2020-10-26

→ , → , , → , → , → , → , → , →

**Expected:** testing: repositories/@hashed/4e/
OK
testing: repositories/@hashed/4e/07/
OK
testing: reposito-
ries/@hashed/4e/07/4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce/
...
OK
...
testing: reposito-
ries/@hashed/4e/07/4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce.bundle
...
OK
...
testing: repositories/@hashed/6b/
OK
testing: repositories/@hashed/6b/86/
OK
testing: reposito-
ries/@hashed/6b/86/6b86b273ff34fce19d6b804eff5a3f5747ada4eaa22f1d49c01e52ddb7875b4b.bundle
...
OK
...
testing: repositories/@hashed/d4/
OK
testing: repositories/@hashed/d4/73/
OK
testing: reposito-
ries/@hashed/d4/73/d4735e3a265e16eee03f59718b9b5d03019c07d8b6c51f90da3a666eec13ab35.bundle
...
OK
...
No errors detected in compressed data of repo.zip.
...
$ unzip repo.zip

### analysis: Let’s see which bundle could be promising:

, →

**Expected:** $
in
$(
ls
-1 repositories/@hashed/**/*.bundle
)
git
bundle list-heads
$bundle
for
bundle
; do
;
echo
; done
...
refs/heads/master
4eb2a109f5acbcfc4eae0056a40840b2e46299c6
HEAD
4eb2a109f5acbcfc4eae0056a40840b2e46299c6
...
refs/heads/master
16a1182b900906b761b69ee32b4be9bb98db5f08
refs/remotes/origin/master
16a1182b900906b761b69ee32b4be9bb98db5f08
HEAD
16a1182b900906b761b69ee32b4be9bb98db5f08
...
refs/heads/master
bf3e5912762e787b8672ae4d681b23c001e2b03e
HEAD
bf3e5912762e787b8672ae4d681b23c001e2b03e
...
refs/heads/master
f8b5890a6e8ef14090e8609e0a01e664e71ff848
refs/tags/0.1
e5f6c3040ce94750eff4f0a5a343ea67694cb412
HEAD
f8b5890a6e8ef14090e8609e0a01e664e71ff848

### enumeration: Earlier we enumerated http://test.dyplesher.htb/ but not http://dyplesher.htb/, so let’s do it now:

, → → ,

**Expected:** $ ffuf -u http://dyplesher.htb/FUZZ -c -w
~/CTF/tools/SecLists/Discovery/Web-Content/raft-small-words-lowercase.txt -fc 403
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
: http://dyplesher.htb/FUZZ
:: Wordlist
: FUZZ:
/home/noraj/CTF/tools/SecLists/Discovery/Web-Content/raft-small-words-lowercase.txt
...
:: Follow redirects : false
:: Calibration
: false
:: Timeout
: 10
:: Threads
: 40
:: Matcher
: Response status: 200,204,301,302,307,401,403
:: Filter
: Response status: 403
________________________________________________
...
js
[Status: 301, Size: 311, Words: 20, Lines: 10]
register
[Status: 302, Size: 350, Words: 60, Lines: 12]
css
[Status: 301, Size: 312, Words: 20, Lines: 10]
login
[Status: 200, Size: 4188, Words: 1222, Lines: 84]
img
[Status: 301, Size: 312, Words: 20, Lines: 10]
home
[Status: 302, Size: 350, Words: 60, Lines: 12]
fonts
[Status: 301, Size: 314, Words: 20, Lines: 10]
staff
[Status: 200, Size: 4389, Words: 1534, Lines: 103]
:: Progress: [38267/38267

### analysis: AMQP (Advanced Message Queuing Protocol) listening on port 5672.

→ , → , → , → , , → , → , → , → , → , → , → → , → ,

**Expected:** $ ss -nlpt
State
Recv-Q
Send-Q
Local Address:Port
Peer Address:Port
...
LISTEN
0
128
0.0.0.0:25672
0.0.0.0:*
...
LISTEN
0
128
127.0.0.1:3306
0.0.0.0:*
...
LISTEN
0
128
127.0.0.1:41717
0.0.0.0:*
...
LISTEN
0
128
{target_ip}%lo:53
0.0.0.0:*
...
LISTEN
0
128
0.0.0.0:22
0.0.0.0:*
...
LISTEN
0
0
*:25565
*:*
...
users:(("Cuberite",pid=1018,fd=23))
...
LISTEN
0
70
*:33060
*:*
...
LISTEN
0
128
*:5672
*:*
...
LISTEN
0
128
*:11211
*:*
...
LISTEN
0
128
*:80
*:*
...
LISTEN
0
128
*:4369
*:*

### analysis: The loopback address is named lo:

→ , → , , → , →

**Expected:** $ ip link show
1: lo:  mtu 65536 qdisc noqueue state UNKNOWN mode DEFAULT group default
qlen 1000
...
link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
2: ens33:  mtu 1500 qdisc fq_codel state UP mode DEFAULT
group default qlen 1000
...
link/ether 00:50:56:b9:f6:b9 brd ff:ff:ff:ff:ff:ff
3: docker0:  mtu 1500 qdisc noqueue state UP mode DEFAULT
group default
...
link/ether 02:42:93:96:cf:54 brd ff:ff:ff:ff:ff:ff
5: veth0da0d0f@if4:  mtu 1500 qdisc noqueue master docker0
state UP mode DEFAULT group default
...
link/ether 9a:1f:9b:50:bd:97 brd ff:ff:ff:ff:ff:ff link-netnsid 0

### analysis: unique lines too.

, →

**Expected:** $ tshark -r /tmp/noraj.pcap -Y 'amqp' -T fields -e amqp.payload | awk 'NF > 0' | sort -u | xxd
-r -p
...
{"name":"Anita Romaguera","email":"harry53@marquardt.net","address":"46067 Cyrus
Drive\nPetestad, AZ 93194","password":"UQc3l0pYLBMi","subscribed":true}{"name":
"Carol Cronin","email":"peyton29@gmail.com","address":"9051 Morton Via\nWest Rei
d, VT 76209","password":"DS3Tgljvn4Eu","subscribed":true}{"name":"Clemmie Bradtk
e","email":"aratke@gmail.com","address":"5495 Mohr Lights Suite 889\nEast Emilia
no, AZ 59769","password":"U3aWxNj9Cvnz","subscribed":true}{"name":"Damon Daugher
ty","email":"abbott.rubye@hotmail.com","address":"84310 Huel Turnpike Apt. 388\n
Lake Wilfred, CA 04957","password":"WVXsGShbMH8q","subscribed":true}{"name":"Dan
e Hauck I","email":"monte.morissette@cronin.net","address":"2471 Reichert Isle S
uite 158\nPort Buckmouth, MT 15530","password":"UQc3l0pYLBMi","subscribed":true}
{"name":"Darrion Grimes","email":"ernest.stracke@gmail.com","address":"45096 Win
theiser Lock\nErinmouth, VT 47589-2467","password":"UQc3l0pYLBMi","subscribed":t
rue}{"name":"Denis Keeling","

### analysis: We already listened to AMQP server but we have even more clues that we need to continue that way.

→ , → , → , → , → , , → , → , → , → , →

```bash
echo 'Hey yuntao, Please publish all cuberite plugins created by players on plugin_data
"Exchange" and "Queue". Just send url to download plugins and our new code will review it
```

**Expected:** felamos@dyplesher:~$ cat yuntao/send.sh
#!/bin/bash
...
and working plugins will be added to the server.' > /dev/pts/{}
...
felamos@dyplesher:~$ ps -ef f | grep mq
rabbitmq
901
1 0 06:47 ?
Ss
0:00 /bin/sh /usr/sbin/rabbitmq-server
rabbitmq 1003
901 0 06:47 ?
Sl
1:45 \_
/usr/lib/erlang/erts-10.4.4/bin/beam.smp -W w -A 64 -MBas ageffcbf -MHas ageffcbf -MBlmbcs
...
512 -MHlmbcs 512 -MMmcs 30 -P 1048576 -t 5000000 -stbt db -zdbbl 128000 -K true -- -root
...
/usr/lib/erlang -progname erl -- -home /var/lib/rabbitmq -- -pa
...
/usr/lib/rabbitmq/lib/rabbitmq_server-3.7.8/ebin -noshell -noinput -s rabbit boot -sname
...
rabbit@dyplesher -boot start_sasl -kernel inet_default_connect_options [{nodelay,true}]
...
-sasl errlog_type error -sasl sasl_error_logger false -rabbit lager_log_root
...
"/var/log/rabbitmq" -rabbit lager_default_file "/var/log/rabbitmq/rabbit@dyplesher.log"
...
-rabbit lager_upgrade_file "/var/log/rabbitmq/rabbit@dyplesher_upgrade.log" -rabbit

### analysis: 21

, → , → , → , → , → , →

**Expected:** enabled_plugins_file "/etc/rabbitmq/enabled_plugins" -rabbit plugins_dir
...
"/usr/lib/rabbitmq/plugins:/usr/lib/rabbitmq/lib/rabbitmq_server-3.7.8/plugins" -rabbit
...
plugins_expand_dir "/var/lib/rabbitmq/mnesia/rabbit@dyplesher-plugins-expand" -os_mon
...
start_cpu_sup false -os_mon start_disksup false -os_mon start_memsup false -mnesia dir
...
"/var/lib/rabbitmq/mnesia/rabbit@dyplesher" -kernel inet_dist_listen_min 25672 -kernel
...
inet_dist_listen_max 25672

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Dyplesher/dyplesher-HTB-WU-noraj.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Dyplesher/dyplesher-HTB-WU-noraj.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
