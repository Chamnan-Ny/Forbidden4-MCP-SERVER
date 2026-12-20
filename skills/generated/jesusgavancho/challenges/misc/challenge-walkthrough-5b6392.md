---
id: challenge-walkthrough-5b6392
name: Walkthrough (ee5de8)
description: 1,Recon Port scan 53/tcp dns Simple DNS Plus 88/tcp kerberos-sec 389/tcp ldap Microsoft Windows Active Directory LDAP 445/tcp SMB 3269/tcp tcpwrapped 5985/tcp http Microsoft HTTPAPI httpd 2.0 9389/tcp mc-nmf .NET Message Framing 47001/tcp http Service check port 53 dns: for port 445 SMB: Very sadly, we did not find anything. I can try to check over RPC to enumerate users. rpcclient -U "" -N {target_ip} Then we can crack it s3rvice and we can use evil-winrm to connect it. 3,shell as SYSTEM With my shell, I’ll run SharpHound to collect data for BloodHound. I’ve got a copy of Bloodhound on my mac
category: misc
triggers: [walkthrough, networking, ctf 11]
tools: [wget, python, git, smbclient, evil-winrm, dig]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-2774272cf896
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [impacket, bloodhound]
---
# Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-2774272cf896.json` (`TECH-F0EB4A3BB15FF435`)
**Source validation:** `imported`

## When to use

- Walkthrough
- networking
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
dig  @{target_ip} htb.local

; > DiG 9.11.5-P4-5.1+b1-Debian > @{target_ip} htb.local
; (1 server found)
;; global options: +cmd
;; Got answer:
;; WARNING: .local is reserved for Multicast DNS
;; You are currently testing what happens when an mDNS query is leaked to DNS
;; ->>HEADER> DiG 9.11.5-P4-5.1+b1-Debian > @{target_ip} forest.htb.local
; (1 server found)
;; global options: +cmd
;; Got answer:
;; WARNING: .local is reserved for Multicast DNS
;; You are currently testing what happens when an mDNS query is leaked to DNS
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 12842
;; flags: qr aa rd ra; QUERY: 1, ANSWER: 1, AUTHORITY: 0, ADDITIONAL: 1

;; OPT PSEUDOSECTION:
; EDNS: version: 0, flags:; udp: 4000
; COOKIE: ca9fa59dce2451be (echoed)
;; QUESTION SECTION:
;forest.htb.local.              IN      A

;; ANSWER SECTION:
forest.htb.local.       3600    IN      A       {target_ip}
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
smbclient -N -L //{target_ip}
Anonymous login successful

        Sharename       Type      Comment
        ---------       ----      -------
Reconnecting with SMB1 for workgroup listing.
do_connect: Connection to {target_ip} failed (Error NT_STATUS_RESOURCE_NAME_NOT_FOUND)
Unable to connect with SMB1 -- no workgroup available

smbmap -H {target_ip}
[+] Finding open SMB ports....
[+] User SMB session establishd on {target_ip}...
[+] IP: {target_ip}:445        Name: {target_ip}
        Disk                                                    Permissions
        ----                                                    -----------
```

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: rpcclient $> enumdomusers user:[Administrator] rid:[0x1f4] user:[Guest] rid:[0x1f5] user:[krbtgt] rid:[0x1f6] user:[DefaultAccount] rid:[0x1f7] user:[$331000-VK4ADACQNUCA] rid:[0x463] user:[SM_2c8eef0a09b545acb] rid:[0x464] user:[SM_ca8c2ed5bdab4dc9b] rid:[0x465] user:[SM_75a538d3025e4db9a] rid:[0x466] user:[SM_681f53d4942840e18] rid:[0x467] user:[SM_1b41c9286325456bb] rid:[0x468] user:[SM_9b69f1b9d2cc45549] rid:[0x469] user:[SM_7c96b981967141ebb] rid:[0x46a] user:[SM_c75ee099d0a64c91b] rid:[0x46b] user:[SM_1ffab36a2f5f479cb] rid:[0x46c] user:[HealthMailboxc3d7722] rid:[0x46e] user:[HealthMailboxfc9daad] rid:[0x46f] user:[HealthMailboxc0a90c9] rid:[0x470] user:[HealthMailbox670628e] rid:[0x471] user:[HealthMailbox968e74d] rid:[0x472] user:[HealthMailbox6ded678] rid:[0x473] user:[HealthMailbox83d6781] rid:[0x474] user:[HealthMailboxfd87238] rid:[0x475] user:[HealthMailboxb01ac64] rid:[0x476] user:[HealthMailbox710

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: rpcclient $> enumdomgroups group:[Enterprise Read-only Domain Controllers] rid:[0x1f2] group:[Domain Admins] rid:[0x200] group:[Domain Users] rid:[0x201] group:[Domain Guests] rid:[0x202] group:[Domain Computers] rid:[0x203] group:[Domain Controllers] rid:[0x204] group:[Schema Admins] rid:[0x206] group:[Enterprise Admins] rid:[0x207] group:[Group Policy Creator Owners] rid:[0x208] group:[Read-only Domain Controllers] rid:[0x209] group:[Cloneable Domain Controllers] rid:[0x20a] group:[Protected Users] rid:[0x20d] group:[Key Admins] rid:[0x20e] group:[Enterprise Key Admins] rid:[0x20f] group:[DnsUpdateProxy] rid:[0x44e] group:[Organization Management] rid:[0x450] group:[Recipient Management] rid:[0x451] group:[View-Only Organization Management] rid:[0x452] group:[Public Folder Management] rid:[0x453] group:[UM Management] rid:[0x454] group:[Help Desk] rid:[0x455] group:[Records Management] rid:[0x456] group:[Discov

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: rpcclient $> querygroup 0x200 Group Name: Domain Admins Description: Designated administrators of the domain Group Attribute:7 Num Members:1 rpcclient $> querygroupmem 0x200 rid:[0x1f4] attr:[0x7]

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: rpcclient $> queryuser 0x1f4 User Name : Administrator Full Name : Administrator Home Drive : Dir Drive : Profile Path: Logon Script: Description : Built-in account for administering the computer/domain Workstations: Comment : Remote Dial : Logon Time : Fri, 20 Sep 2024 13:13:49 EDT Logoff Time : Wed, 31 Dec 1969 19:00:00 EST Kickoff Time : Wed, 31 Dec 1969 19:00:00 EST Password last set Time : Mon, 30 Aug 2021 20:51:59 EDT Password can change Time : Tue, 31 Aug 2021 20:51:59 EDT Password must change Time: Wed, 13 Sep 30828 22:48:05 EDT unknown_2[0..31]... user_rid : 0x1f4 group_rid: 0x201 acb_info : 0x00000010 fields_present: 0x00ffffff logon_divs: 168 bad_password_count: 0x00000000 logon_count: 0x0000007d padding1[0..7]... logon_hrs[0..21]...

## Placeholders to review

`WARNING`, `HEADER`, `QUERY`, `NOERROR`, `ANSWER`, `AUTHORITY`, `ADDITIONAL`, `OPT`, `PSEUDOSECTION`, `EDNS`, `COOKIE`, `QUESTION`, `SECTION`, `SMB1`, `NT_STATUS_RESOURCE_NAME_NOT_FOUND`, `SMB`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
