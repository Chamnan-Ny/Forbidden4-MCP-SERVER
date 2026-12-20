---
id: challenge-hacker-kid-1-0-1-21a369
name: Hacker kid: 1.0.1
description: Welcome to my another writeup! In this VulnHub Hacker kid: 1.0.1 box, you'll learn: Fuzzing GET parameter via ffuf, DNS zone transfer, exploiting XXE injection, exploiting RCE via SSTI in Tornado template engine, privilege escalation via misconfigurated python2.7 with CAP_SYS_PTRACE capability, and more! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆
category: web
triggers: [hacker kid 1.0.1, sql_injection, unknown, hacker, kid]
tools: [nmap, gobuster, ffuf, burpsuite, wget, netcat, socat, python, file, dig]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-79ef9d008ab5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Hacker kid: 1.0.1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-79ef9d008ab5.json` (`TECH-CD6C58381A4DA69C`)
**Source validation:** `imported`

## When to use

- Hacker kid: 1.0.1
- sql_injection
- Unknown

## Steps

### 1. Service Enumeration

Host discovery: Target machine IP address: {target_ip} Attacker machine IP address: {target_ip} Create 2 environment variables for future use: As usual, scan the machine for open ports via rustscan and nmap! Rustscan: nmap UDP port scan: According to rustscan and nmap result, the target machine has 3 ports are opened:

```bash
┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|16:19:08(HKT)]
└> export RHOSTS={target_ip}
┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|16:19:10(HKT)]
└> export LHOST=`ifconfig eth0 | grep -E 'inet [0-9]+\.[0-9]+\.[0-9]+\.[0-9]' | cut -d' ' -f10`
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|16:18:07(HKT)] └> sudo netdiscover -r {target_ip}/24 [...] 4 Captured ARP Req/Rep packets, from 4 hosts. Total size: 240 _____________________________________________________________________________ IP At MAC Address Count Len MAC Vendor / Hostname ----------------------------------------------------------------------------- {target_ip} 00:50:56:c0:00:08 1 60 VMware, Inc. {target_ip} 00:50:56:ef:bb:e8 1 60 VMware, Inc. {target_ip} 00

### 2. DNS on TCP/UDP port 53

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

### 3. HTTP on TCP port 80

Home page: Hmm... Looks like the server already been hacked. View source page: We found an HTML comment: When we provide GET parameter page_no, it'll append a message: No sure what's it. I also tried SQL injection, IDOR (Insecure Direct Object Reference), but nothing weird. I then fuzzed that GET parameter, and I found value 21 has a different response size: Oh! We found a domain! Domain: blackhat.local

**Expected:** [...] Thanks TO DO: Use a GET parameter page_no to view pages. --> [...] ... TO DO: Use a GET parameter page_no to view pages ... ┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|17:10:46(HKT)] └> ffuf -w /usr/share/seclists/Discovery/Web-Content/raft-large-words.txt -u http://$RHOSTS/index.php?page_no=FUZZ -fs 3654 [...] [Status: 200, Size: 3849, Words: 639, Lines: 117, Duration: 4ms] * FUZZ: 21

### 4. Initial Foothold

Let's take a step back. Since we found a domain via the page_no GET parameter, and a hint "DIG" in the index page of TCP port 80, we can try to query records from the DNS server. To do so, we can use a tool called dig: Oh! We found some DNS records! Try DNS zone transfer: DNS zone transfer is a vulnerability that allows attackers to query enumerate the entire domain's DNS records. Nice! Let's add those subdomains to /etc/hosts: hacker.blackhat.local: This subdomain points to the first web applic

```bash
┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|17:16:51(HKT)]
└> echo "$RHOSTS blackhat.local hacker.blackhat.local hackerkid.blackhat.local" | sudo tee -a /etc/hosts
{target_ip} blackhat.local hacker.blackhat.local hackerkid.blackhat.local
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|17:13:22(HKT)] └> dig -t ANY blackhat.local @$RHOSTS [...] ;; ANSWER SECTION: blackhat.local. 10800 IN SOA blackhat.local. hackerkid.blackhat.local. 1 10800 3600 604800 3600 blackhat.local. 10800 IN NS ns1.blackhat.local. blackhat.local. 10800 IN MX 10 mail.blackhat.local. blackhat.local. 10800 IN A {target_ip} ;; ADDITIONAL SECTION: ns1.blackhat.local. 10800 IN A {target_ip} mail.blackhat.local. 10800 IN A {target_ip} [...] ... ┌[si

### 5. Initial Foothold (command 2)

Let's take a step back. Since we found a domain via the page_no GET parameter, and a hint "DIG" in the index page of TCP port 80, we can try to query records from the DNS server. To do so, we can use a tool called dig: Oh! We found some DNS records! Try DNS zone transfer: DNS zone transfer is a vulnerability that allows attackers to query enumerate the entire domain's DNS records. Nice! Let's add those subdomains to /etc/hosts: hacker.blackhat.local: This subdomain points to the first web applic Documented artifact: ]> siunam 123456789 &xxe; password

**Expected:** ┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|17:13:22(HKT)] └> dig -t ANY blackhat.local @$RHOSTS [...] ;; ANSWER SECTION: blackhat.local. 10800 IN SOA blackhat.local. hackerkid.blackhat.local. 1 10800 3600 604800 3600 blackhat.local. 10800 IN NS ns1.blackhat.local. blackhat.local. 10800 IN MX 10 mail.blackhat.local. blackhat.local. 10800 IN A {target_ip} ;; ADDITIONAL SECTION: ns1.blackhat.local. 10800 IN A {target_ip} mail.blackhat.local. 10800 IN A {target_ip} [...] ... ┌[si

### 6. Initial Foothold (command 3)

Let's take a step back. Since we found a domain via the page_no GET parameter, and a hint "DIG" in the index page of TCP port 80, we can try to query records from the DNS server. To do so, we can use a tool called dig: Oh! We found some DNS records! Try DNS zone transfer: DNS zone transfer is a vulnerability that allows attackers to query enumerate the entire domain's DNS records. Nice! Let's add those subdomains to /etc/hosts: hacker.blackhat.local: This subdomain points to the first web applic Documented artifact: ]> siunam 123456789 &xxe; password

**Expected:** ┌[siunam♥Mercury]-(~/ctf/VulnHub/Hacker-kid:1.0.1)-[2023.08.17|17:13:22(HKT)] └> dig -t ANY blackhat.local @$RHOSTS [...] ;; ANSWER SECTION: blackhat.local. 10800 IN SOA blackhat.local. hackerkid.blackhat.local. 1 10800 3600 604800 3600 blackhat.local. 10800 IN NS ns1.blackhat.local. blackhat.local. 10800 IN MX 10 mail.blackhat.local. blackhat.local. 10800 IN A {target_ip} ;; ADDITIONAL SECTION: ns1.blackhat.local. 10800 IN A {target_ip} mail.blackhat.local. 10800 IN A {target_ip} [...] ... ┌[si

### 7. saket to root

After gaining initial foothold on a target machine, we need to escalate our privilege. To do so, we need to enumerate the system. Sudo permission: I also tried password reuse from the Python web application, but no luck. SUID binaries: All were default SUID binaries. Firefox profile: Maybe we can decrypt some passwords from the profile? Bash history: What's that SaketApp.apk?? No clue what it is. Capabilities: Oh! We can see /usr/bin/python2.7 has cap_sys_ptrace capability! According to HackTric

```bash
saket@ubuntu:~$ find / -name "SaketApp.apk" 2>/dev/null
/home/saket/.cache/vmware/drag_and_drop/GILjfk/SaketApp.apk
```

**Expected:** saket@ubuntu:~$ sudo -l [sudo] password for saket: Sorry, try again. ... saket@ubuntu:~$ find / -perm -4000 2>/dev/null [...] /usr/bin/passwd /usr/bin/fusermount /usr/bin/newgrp /usr/bin/su /usr/bin/umount /usr/bin/vmware-user-suid-wrapper /usr/bin/gpasswd /usr/bin/chfn /usr/bin/sudo /usr/bin/mount /usr/bin/pkexec /usr/bin/chsh /usr/sbin/pppd /usr/lib/snapd/snap-confine /usr/lib/policykit-1/polkit-agent-helper-1 /usr/lib/xorg/Xorg.wrap /usr/lib/dbus-1.0/dbus-daemon-launch-helper /usr/lib/eject/d

### 8. saket to root (command 2)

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

**Expected:** saket@ubuntu:~$ sudo -l [sudo] password for saket: Sorry, try again. ... saket@ubuntu:~$ find / -perm -4000 2>/dev/null [...] /usr/bin/passwd /usr/bin/fusermount /usr/bin/newgrp /usr/bin/su /usr/bin/umount /usr/bin/vmware-user-suid-wrapper /usr/bin/gpasswd /usr/bin/chfn /usr/bin/sudo /usr/bin/mount /usr/bin/pkexec /usr/bin/chsh /usr/sbin/pppd /usr/lib/snapd/snap-confine /usr/lib/policykit-1/polkit-agent-helper-1 /usr/lib/xorg/Xorg.wrap /usr/lib/dbus-1.0/dbus-daemon-launch-helper /usr/lib/eject/d

### 9. saket to root (command 3)

After gaining initial foothold on a target machine, we need to escalate our privilege. To do so, we need to enumerate the system. Sudo permission: I also tried password reuse from the Python web application, but no luck. SUID binaries: All were default SUID binaries. Firefox profile: Maybe we can decrypt some passwords from the profile? Bash history: What's that SaketApp.apk?? No clue what it is. Capabilities: Oh! We can see /usr/bin/python2.7 has cap_sys_ptrace capability! According to HackTric

```bash
saket@ubuntu:~$ arch
x86_64
```

**Expected:** saket@ubuntu:~$ sudo -l [sudo] password for saket: Sorry, try again. ... saket@ubuntu:~$ find / -perm -4000 2>/dev/null [...] /usr/bin/passwd /usr/bin/fusermount /usr/bin/newgrp /usr/bin/su /usr/bin/umount /usr/bin/vmware-user-suid-wrapper /usr/bin/gpasswd /usr/bin/chfn /usr/bin/sudo /usr/bin/mount /usr/bin/pkexec /usr/bin/chsh /usr/sbin/pppd /usr/lib/snapd/snap-confine /usr/lib/policykit-1/polkit-agent-helper-1 /usr/lib/xorg/Xorg.wrap /usr/lib/dbus-1.0/dbus-daemon-launch-helper /usr/lib/eject/d

## Placeholders to review

`HKT`, `RHOSTS`, `LHOST`, `ANY`, `HEADER`, `QUERY`, `NXDOMAIN`, `ANSWER`, `AUTHORITY`, `ADDITIONAL`, `OPT`, `PSEUDOSECTION`, `EDNS`, `QUESTION`, `SECTION`, `SOA`, `SERVER`, `WHEN`, `MSG`, `SIZE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
