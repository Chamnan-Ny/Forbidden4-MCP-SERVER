# Hacker kid: 1.0.1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD6C58381A4DA69C`
> Repository: siunam321/CTF-Writeups
> Original path: VulnHub/Hacker-kid:1.0.1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/VulnHub/Hacker-kid:1.0.1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** easy

## Description

Welcome to my another writeup! In this VulnHub Hacker kid: 1.0.1 box, you'll learn: Fuzzing GET parameter via ffuf, DNS zone transfer, exploiting XXE injection, exploiting RCE via SSTI in Tornado template engine, privilege escalation via misconfigurated python2.7 with CAP_SYS_PTRACE capability, and more! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this VulnHub Hacker kid: 1.0.1 box, you'll learn: Fuzzing GET parameter via ffuf, DNS zone transfer, exploiting XXE injection, exploiting RCE via SSTI in Tornado template engine, privilege escalation via misconfigurated python2.7 with CAP_SYS_PTRACE capability, and more! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Hacker kid: 1.0.1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Service Enumeration
- DNS on TCP/UDP port 53
- HTTP on TCP port 80
- Initial Foothold

## Tools

nmap, gobuster, ffuf, burpsuite, wget, netcat, socat, python, file, dig

## Phases

### enumeration: Service Enumeration

Host discovery: Target machine IP address: {target_ip} Attacker machine IP address: {target_ip} Create 2 environment variables for future use: As usual, scan the machine for open ports via rustscan and nmap! Rustscan: nmap UDP port scan: According to rustscan and nmap result, the target machine has 3 ports are opened:

```bash
┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|16:19:08(HKT)]
└> export RHOSTS={target_ip}
┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|16:19:10(HKT)]
└> export LHOST=`ifconfig eth0 | grep -E 'inet [0-9]+\.[0-9]+\.[0-9]+\.[0-9]' | cut -d' ' -f10`
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|16:18:07(HKT)]
└> sudo netdiscover -r {target_ip}/24
[...]
 4 Captured ARP Req/Rep packets, from 4 hosts.   Total size: 240                                          
 _____________________________________________________________________________
   IP            At MAC Address     Count     Len  MAC Vendor / Hostname      
 -----------------------------------------------------------------------------
 {target_ip}      00:50:56:c0:00:08      1      60  VMware, Inc.                                           
 {target_ip}      00:50:56:ef:bb:e8      1      60  VMware, Inc.                                           
 {target_ip}     00:0c:29:63:51:02      1      60  VMware, Inc.                                           
 {target_ip}    00:50:56:f4:38:15      1      60  VMware, Inc.
...
┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|16:19:15(HKT)]
└> mkdir scanning; rustscan --ulimit 5000 -b 4500 -t 2000 --range 1-65535 $RHOSTS -- -sC -sV -oN scanning/rustscan.txt
[...]
Open {target_ip}:53
Open {target_ip}:80
Open {target_ip}:9999
[...]
PORT     STATE SERVICE REASON  VERSION
53/tcp   open  domain  syn-ack ISC

### analysis: DNS on TCP/UDP port 53

Check for all records in the DNS server: No records for the target IP address.

```bash
┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|16:20:19(HKT)]
└> dig -t ANY $RHOSTS

; > DiG 9.18.16-1-Debian > -t ANY {target_ip}
;; global options: +cmd
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NXDOMAIN, id: 41574
;; flags: qr rd ra ad; QUERY: 1, ANSWER: 0, AUTHORITY: 1, ADDITIONAL: 1

;; OPT PSEUDOSECTION:
; EDNS: version: 0, flags:; udp: 512
;; QUESTION SECTION:
;{target_ip}.			IN	ANY

;; AUTHORITY SECTION:
.			86393	IN	SOA	a.root-servers.net. nstld.verisign-grs.com. 2023081700 1800 900 604800 86400

;; Query time: 3 msec
;; SERVER: {target_ip}#53({target_ip}) (TCP)
;; WHEN: Thu Aug 17 16:20:19 HKT 2023
;; MSG SIZE  rcvd: 115
```

### analysis: HTTP on TCP port 80

Home page: Hmm... Looks like the server already been hacked. View source page: We found an HTML comment: When we provide GET parameter page_no, it'll append a message: No sure what's it. I also tried SQL injection, IDOR (Insecure Direct Object Reference), but nothing weird. I then fuzzed that GET parameter, and I found value 21 has a different response size: Oh! We found a domain! Domain: blackhat.local

**Expected:** [...]

  Thanks
 TO DO: Use a GET parameter page_no  to view pages.
-->
    
    
[...]
...
TO DO: Use a GET parameter page_no  to view pages
...
┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|17:10:46(HKT)]
└> ffuf -w /usr/share/seclists/Discovery/Web-Content/raft-large-words.txt -u http://$RHOSTS/index.php?page_no=FUZZ -fs 3654 
[...]
[Status: 200, Size: 3849, Words: 639, Lines: 117, Duration: 4ms]
    * FUZZ: 21

### exploitation: Initial Foothold

Let's take a step back. Since we found a domain via the page_no GET parameter, and a hint "DIG" in the index page of TCP port 80, we can try to query records from the DNS server. To do so, we can use a tool called dig: Oh! We found some DNS records! Try DNS zone transfer: DNS zone transfer is a vulnerability that allows attackers to query enumerate the entire domain's DNS records. Nice! Let's add those subdomains to /etc/hosts: hacker.blackhat.local: This subdomain points to the first web applic

```bash
┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|17:16:51(HKT)]
└> echo "$RHOSTS blackhat.local hacker.blackhat.local hackerkid.blackhat.local" | sudo tee -a /etc/hosts
{target_ip} blackhat.local hacker.blackhat.local hackerkid.blackhat.local
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|17:13:22(HKT)]
└> dig -t ANY blackhat.local @$RHOSTS
[...]
;; ANSWER SECTION:
blackhat.local.		10800	IN	SOA	blackhat.local. hackerkid.blackhat.local. 1 10800 3600 604800 3600
blackhat.local.		10800	IN	NS	ns1.blackhat.local.
blackhat.local.		10800	IN	MX	10 mail.blackhat.local.
blackhat.local.		10800	IN	A	{target_ip}

;; ADDITIONAL SECTION:
ns1.blackhat.local.	10800	IN	A	{target_ip}
mail.blackhat.local.	10800	IN	A	{target_ip}
[...]
...
┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|17:15:03(HKT)]
└> dig -t AXFR blackhat.local @$RHOSTS
[...]
blackhat.local.		10800	IN	SOA	blackhat.local. hackerkid.blackhat.local. 1 10800 3600 604800 3600
blackhat.local.		10800	IN	NS	ns1.blackhat.local.
blackhat.local.		10800	IN	MX	10 mail.blackhat.local.
blackhat.local.		10800	IN	A	{target_ip}
ftp.blackhat.local.	10800	IN	CNAME	blackhat.local.
hacker.blackhat.local.	10800	IN	CNAME	hacker.blackhat.local.blackhat.local.
mail.blackhat.local.	10800	IN	A	{target_ip}
ns1.blackhat.local.	10800	IN	A	{target_ip}
ns2.blackhat.local.	10800	IN	A	{target_ip}
www.blackhat.local.	10800	IN	CNAME	blackhat.local.
blackhat

### exploitation: Initial Foothold (command 2)

Let's take a step back. Since we found a domain via the page_no GET parameter, and a hint "DIG" in the index page of TCP port 80, we can try to query records from the DNS server. To do so, we can use a tool called dig: Oh! We found some DNS records! Try DNS zone transfer: DNS zone transfer is a vulnerability that allows attackers to query enumerate the entire domain's DNS records. Nice! Let's add those subdomains to /etc/hosts: hacker.blackhat.local: This subdomain points to the first web applic

Documented artifact:

]>

    siunam
    123456789
    &xxe;
    password

**Expected:** ┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|17:13:22(HKT)]
└> dig -t ANY blackhat.local @$RHOSTS
[...]
;; ANSWER SECTION:
blackhat.local.		10800	IN	SOA	blackhat.local. hackerkid.blackhat.local. 1 10800 3600 604800 3600
blackhat.local.		10800	IN	NS	ns1.blackhat.local.
blackhat.local.		10800	IN	MX	10 mail.blackhat.local.
blackhat.local.		10800	IN	A	{target_ip}

;; ADDITIONAL SECTION:
ns1.blackhat.local.	10800	IN	A	{target_ip}
mail.blackhat.local.	10800	IN	A	{target_ip}
[...]
...
┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|17:15:03(HKT)]
└> dig -t AXFR blackhat.local @$RHOSTS
[...]
blackhat.local.		10800	IN	SOA	blackhat.local. hackerkid.blackhat.local. 1 10800 3600 604800 3600
blackhat.local.		10800	IN	NS	ns1.blackhat.local.
blackhat.local.		10800	IN	MX	10 mail.blackhat.local.
blackhat.local.		10800	IN	A	{target_ip}
ftp.blackhat.local.	10800	IN	CNAME	blackhat.local.
hacker.blackhat.local.	10800	IN	CNAME	hacker.blackhat.local.blackhat.local.
mail.blackhat.local.	10800	IN	A	{target_ip}
ns1.blackhat.local.	10800	IN	A	{target_ip}
ns2.blackhat.local.	10800	IN	A	{target_ip}
www.blackhat.local.	10800	IN	CNAME	blackhat.local.
blackhat

### exploitation: Initial Foothold (command 3)

Let's take a step back. Since we found a domain via the page_no GET parameter, and a hint "DIG" in the index page of TCP port 80, we can try to query records from the DNS server. To do so, we can use a tool called dig: Oh! We found some DNS records! Try DNS zone transfer: DNS zone transfer is a vulnerability that allows attackers to query enumerate the entire domain's DNS records. Nice! Let's add those subdomains to /etc/hosts: hacker.blackhat.local: This subdomain points to the first web applic

Documented artifact:

]>

    siunam
    123456789
    &xxe;
    password

**Expected:** ┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|17:13:22(HKT)]
└> dig -t ANY blackhat.local @$RHOSTS
[...]
;; ANSWER SECTION:
blackhat.local.		10800	IN	SOA	blackhat.local. hackerkid.blackhat.local. 1 10800 3600 604800 3600
blackhat.local.		10800	IN	NS	ns1.blackhat.local.
blackhat.local.		10800	IN	MX	10 mail.blackhat.local.
blackhat.local.		10800	IN	A	{target_ip}

;; ADDITIONAL SECTION:
ns1.blackhat.local.	10800	IN	A	{target_ip}
mail.blackhat.local.	10800	IN	A	{target_ip}
[...]
...
┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|17:15:03(HKT)]
└> dig -t AXFR blackhat.local @$RHOSTS
[...]
blackhat.local.		10800	IN	SOA	blackhat.local. hackerkid.blackhat.local. 1 10800 3600 604800 3600
blackhat.local.		10800	IN	NS	ns1.blackhat.local.
blackhat.local.		10800	IN	MX	10 mail.blackhat.local.
blackhat.local.		10800	IN	A	{target_ip}
ftp.blackhat.local.	10800	IN	CNAME	blackhat.local.
hacker.blackhat.local.	10800	IN	CNAME	hacker.blackhat.local.blackhat.local.
mail.blackhat.local.	10800	IN	A	{target_ip}
ns1.blackhat.local.	10800	IN	A	{target_ip}
ns2.blackhat.local.	10800	IN	A	{target_ip}
www.blackhat.local.	10800	IN	CNAME	blackhat.local.
blackhat

### analysis: saket to root

After gaining initial foothold on a target machine, we need to escalate our privilege. To do so, we need to enumerate the system. Sudo permission: I also tried password reuse from the Python web application, but no luck. SUID binaries: All were default SUID binaries. Firefox profile: Maybe we can decrypt some passwords from the profile? Bash history: What's that SaketApp.apk?? No clue what it is. Capabilities: Oh! We can see /usr/bin/python2.7 has cap_sys_ptrace capability! According to HackTric

```bash
saket@ubuntu:~$ find / -name "SaketApp.apk" 2>/dev/null
/home/saket/.cache/vmware/drag_and_drop/GILjfk/SaketApp.apk
```

**Expected:** saket@ubuntu:~$ sudo -l
[sudo] password for saket: 
Sorry, try again.
...
saket@ubuntu:~$ find / -perm -4000 2>/dev/null
[...]
/usr/bin/passwd
/usr/bin/fusermount
/usr/bin/newgrp
/usr/bin/su
/usr/bin/umount
/usr/bin/vmware-user-suid-wrapper
/usr/bin/gpasswd
/usr/bin/chfn
/usr/bin/sudo
/usr/bin/mount
/usr/bin/pkexec
/usr/bin/chsh
/usr/sbin/pppd
/usr/lib/snapd/snap-confine
/usr/lib/policykit-1/polkit-agent-helper-1
/usr/lib/xorg/Xorg.wrap
/usr/lib/dbus-1.0/dbus-daemon-launch-helper
/usr/lib/eject/dmcrypt-get-device
/usr/lib/openssh/ssh-keysign
...
saket@ubuntu:~$ ls -lah .mozilla/firefox/28lxu8q7.default-release/
total 13M
drwx------ 15 saket saket 4.0K Jun 28  2021 .
drwx------  6 saket saket 4.0K Jun 26  2021 ..
-rw-rw-r--  1 saket saket 2.0K Jun 27  2021 addons.json
-rw-------  1 saket saket 3.5K Jun 28  2021 addonStartup.json.lz4
[...]
...
saket@ubuntu:~$ cat .bash_history 
[...]
nautilus .
zip -p superman zipped_apk.zip SaketApp.apk 
zip -p superman zipped_apk.zip ../.debug/
nautilus .
sudo su
nc 127.0.0.1 5600
[...]
python2.7 inject.py 405
nc 127.0.0.1 5600
ps -eax|grep root
ps -eaf|grep root
python2.7 inject.py 735
nc 127.0.0.1 5600
ls
rm -rf inject.py 
sudo su
...
saket@ubunt

### analysis: saket to root (command 2)

After gaining initial foothold on a target machine, we need to escalate our privilege. To do so, we need to enumerate the system. Sudo permission: I also tried password reuse from the Python web application, but no luck. SUID binaries: All were default SUID binaries. Firefox profile: Maybe we can decrypt some passwords from the profile? Bash history: What's that SaketApp.apk?? No clue what it is. Capabilities: Oh! We can see /usr/bin/python2.7 has cap_sys_ptrace capability! According to HackTric

```bash
saket@ubuntu:~$ /usr/sbin/getcap -r / 2>/dev/null
/snap/core22/858/usr/bin/ping = cap_net_raw+ep
/usr/bin/python2.7 = cap_sys_ptrace+ep
/usr/bin/traceroute6.iputils = cap_net_raw+ep
/usr/bin/ping = cap_net_raw+ep
/usr/bin/gnome-keyring-daemon = cap_ipc_lock+ep
/usr/bin/mtr-packet = cap_net_raw+ep
/usr/lib/x86_64-linux-gnu/gstreamer1.0/gstreamer-1.0/gst-ptp-helper = cap_net_bind_service,cap_net_admin+ep
```

**Expected:** saket@ubuntu:~$ sudo -l
[sudo] password for saket: 
Sorry, try again.
...
saket@ubuntu:~$ find / -perm -4000 2>/dev/null
[...]
/usr/bin/passwd
/usr/bin/fusermount
/usr/bin/newgrp
/usr/bin/su
/usr/bin/umount
/usr/bin/vmware-user-suid-wrapper
/usr/bin/gpasswd
/usr/bin/chfn
/usr/bin/sudo
/usr/bin/mount
/usr/bin/pkexec
/usr/bin/chsh
/usr/sbin/pppd
/usr/lib/snapd/snap-confine
/usr/lib/policykit-1/polkit-agent-helper-1
/usr/lib/xorg/Xorg.wrap
/usr/lib/dbus-1.0/dbus-daemon-launch-helper
/usr/lib/eject/dmcrypt-get-device
/usr/lib/openssh/ssh-keysign
...
saket@ubuntu:~$ ls -lah .mozilla/firefox/28lxu8q7.default-release/
total 13M
drwx------ 15 saket saket 4.0K Jun 28  2021 .
drwx------  6 saket saket 4.0K Jun 26  2021 ..
-rw-rw-r--  1 saket saket 2.0K Jun 27  2021 addons.json
-rw-------  1 saket saket 3.5K Jun 28  2021 addonStartup.json.lz4
[...]
...
saket@ubuntu:~$ cat .bash_history 
[...]
nautilus .
zip -p superman zipped_apk.zip SaketApp.apk 
zip -p superman zipped_apk.zip ../.debug/
nautilus .
sudo su
nc 127.0.0.1 5600
[...]
python2.7 inject.py 405
nc 127.0.0.1 5600
ps -eax|grep root
ps -eaf|grep root
python2.7 inject.py 735
nc 127.0.0.1 5600
ls
rm -rf inject.py 
sudo su
...
saket@ubunt

### analysis: saket to root (command 3)

After gaining initial foothold on a target machine, we need to escalate our privilege. To do so, we need to enumerate the system. Sudo permission: I also tried password reuse from the Python web application, but no luck. SUID binaries: All were default SUID binaries. Firefox profile: Maybe we can decrypt some passwords from the profile? Bash history: What's that SaketApp.apk?? No clue what it is. Capabilities: Oh! We can see /usr/bin/python2.7 has cap_sys_ptrace capability! According to HackTric

```bash
saket@ubuntu:~$ arch
x86_64
```

**Expected:** saket@ubuntu:~$ sudo -l
[sudo] password for saket: 
Sorry, try again.
...
saket@ubuntu:~$ find / -perm -4000 2>/dev/null
[...]
/usr/bin/passwd
/usr/bin/fusermount
/usr/bin/newgrp
/usr/bin/su
/usr/bin/umount
/usr/bin/vmware-user-suid-wrapper
/usr/bin/gpasswd
/usr/bin/chfn
/usr/bin/sudo
/usr/bin/mount
/usr/bin/pkexec
/usr/bin/chsh
/usr/sbin/pppd
/usr/lib/snapd/snap-confine
/usr/lib/policykit-1/polkit-agent-helper-1
/usr/lib/xorg/Xorg.wrap
/usr/lib/dbus-1.0/dbus-daemon-launch-helper
/usr/lib/eject/dmcrypt-get-device
/usr/lib/openssh/ssh-keysign
...
saket@ubuntu:~$ ls -lah .mozilla/firefox/28lxu8q7.default-release/
total 13M
drwx------ 15 saket saket 4.0K Jun 28  2021 .
drwx------  6 saket saket 4.0K Jun 26  2021 ..
-rw-rw-r--  1 saket saket 2.0K Jun 27  2021 addons.json
-rw-------  1 saket saket 3.5K Jun 28  2021 addonStartup.json.lz4
[...]
...
saket@ubuntu:~$ cat .bash_history 
[...]
nautilus .
zip -p superman zipped_apk.zip SaketApp.apk 
zip -p superman zipped_apk.zip ../.debug/
nautilus .
sudo su
nc 127.0.0.1 5600
[...]
python2.7 inject.py 405
nc 127.0.0.1 5600
ps -eax|grep root
ps -eaf|grep root
python2.7 inject.py 735
nc 127.0.0.1 5600
ls
rm -rf inject.py 
sudo su
...
saket@ubunt

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `VulnHub/Hacker-kid:1.0.1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/VulnHub/Hacker-kid:1.0.1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
