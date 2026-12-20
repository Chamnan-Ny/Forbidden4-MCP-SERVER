---
id: challenge-support-5d202c
name: Support
description: Welcome to my another writeup! In this HackTheBox Support machine, there are tons of stuff that's worth learning! Without further ado, let's dive in.
category: misc
triggers: [support, encoding, unknown]
tools: [nmap, python, strings, file, smbclient, evil-winrm]
artifacts: [.zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-0e1dc096be75
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [impacket]
---
# Support

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-0e1dc096be75.json` (`TECH-6F760C20B2BB2345`)
**Source validation:** `imported`

## When to use

- Support
- encoding
- Unknown

## Steps

### 1. Ldap on Port 389,636,3268,3269

Try anonymous authenication: It needs authentication. Documented artifact: ┌──(root🌸siunam)-[~/ctf/htb/Machines/Support] └─# ldapsearch -x -H ldap://$RHOSTS -b "dc=support,dc=htb" # extended LDIF # # LDAPv3 # base with scope subtree # filter: (objectclass=*) # requesting: ALL # # search result search: 2 result: 1 Operations error text: 000004DC: LdapErr: DSID-0C090A5A, comment: In order to perform this opera tion a successful bind must be completed on the connection., data 0, v4f7c # numResponses: 1

### 2. Kerberos on Port 88,464

Try brute forcing username: Nothing useful.

**Expected:** ┌──(root🌸siunam)-[~/ctf/htb/Machines/Support] └─# nmap -p88 --script=krb5-enum-users --script-args krb5-enum-users.realm="support.htb",userdb="/usr/share/seclists/Usernames/top-usernames-shortlist.txt" $RHOSTS Starting Nmap 7.92 ( https://nmap.org ) at 2022-09-18 05:10 EDT Nmap scan report for support.htb ({target_ip}) Host is up (0.20s latency). PORT STATE SERVICE 88/tcp open kerberos-sec | krb5-enum-users: | Discovered Kerberos principals | administrator@support.htb |_ guest@support.htb

### 3. SMB on Port 139,445

Enumerate share: Found unusual share: support-tools Enumerate share support-tools: The UserInfo.exe.zip looks interesting. Let's get that file: Let's unzip it: The UserInfo.exe is .Net assembly, maybe we can reverse engineering it with dnSpy? We can use mono or wine64 to run Windows executable in Linux: Looks like it's fetching an Active Directory's user details. Maybe via LDAP query. Let's just run strings first to see string inside that binary: Hmm... Some interesting strings, we can use dnSpy Documented artifact: ┌──(root🌸siunam)-[~/ctf/htb/Machines/Support] └─# smbclient -L \\$RHOSTS Password for [WORKGROUP\nam]: Sharename Type Comment --------- ---- ------- ADMIN$ Disk Remote Admin C$ Disk Default share IPC$ IPC Remote IPC NETLOGON Disk Logon server share support-tools Disk support staff tools SYSVOL Disk Logon server share

**Expected:** ┌──(root🌸siunam)-[~/…/htb/Machines/Support/smb] └─# file UserInfo.exe UserInfo.exe: PE32 executable (console) Intel 80386 Mono/.Net assembly, for MS Windows ... ┌──(root🌸siunam)-[~/…/htb/Machines/Support/smb] └─# strings UserInfo.exe [...] getPassword enc_password get_Message [...] username Username [...]

### 4. SMB on Port 139,445 (command 2)

Enumerate share: Found unusual share: support-tools Enumerate share support-tools: The UserInfo.exe.zip looks interesting. Let's get that file: Let's unzip it: The UserInfo.exe is .Net assembly, maybe we can reverse engineering it with dnSpy? We can use mono or wine64 to run Windows executable in Linux: Looks like it's fetching an Active Directory's user details. Maybe via LDAP query. Let's just run strings first to see string inside that binary: Hmm... Some interesting strings, we can use dnSpy Documented artifact: ┌──(root🌸siunam)-[~/ctf/htb/Machines/Support] └─# smbclient \\\\$RHOSTS\\support-tools Password for [WORKGROUP\nam]: Try "help" to get a list of possible commands. smb: \> dir . D 0 Wed Jul 20 13:01:06 2022 .. D 0 Sat May 28 07:18:25 2022 7-ZipPortable_21.07.paf.exe A 2880728 Sat May 28 07:19:19 2022 npp.8.4.1.portable.x64.zip A 5439245 Sat May 28 07:19:55 2022 putty.exe A 1273576 Sat May 28 07:20:06 2022 SysinternalsSuite.zip A 48102161 Sat May 28 07:19:31 2022 UserInfo.ex

**Expected:** ┌──(root🌸siunam)-[~/…/htb/Machines/Support/smb] └─# file UserInfo.exe UserInfo.exe: PE32 executable (console) Intel 80386 Mono/.Net assembly, for MS Windows ... ┌──(root🌸siunam)-[~/…/htb/Machines/Support/smb] └─# strings UserInfo.exe [...] getPassword enc_password get_Message [...] username Username [...]

### 5. SMB on Port 139,445 (command 3)

Enumerate share: Found unusual share: support-tools Enumerate share support-tools: The UserInfo.exe.zip looks interesting. Let's get that file: Let's unzip it: The UserInfo.exe is .Net assembly, maybe we can reverse engineering it with dnSpy? We can use mono or wine64 to run Windows executable in Linux: Looks like it's fetching an Active Directory's user details. Maybe via LDAP query. Let's just run strings first to see string inside that binary: Hmm... Some interesting strings, we can use dnSpy Documented artifact: smb: \> get UserInfo.exe.zip

**Expected:** ┌──(root🌸siunam)-[~/…/htb/Machines/Support/smb] └─# file UserInfo.exe UserInfo.exe: PE32 executable (console) Intel 80386 Mono/.Net assembly, for MS Windows ... ┌──(root🌸siunam)-[~/…/htb/Machines/Support/smb] └─# strings UserInfo.exe [...] getPassword enc_password get_Message [...] username Username [...]

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
