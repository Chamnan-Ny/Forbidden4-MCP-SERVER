# Basics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7CF806DAC7DB3E71`
> Repository: 0xsyr0/Awesome-Cybersecurity-Handbooks
> Original path: handbooks/basics.md
> Source: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/basics.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

.NET 2to3 7z adb (Andoid Debug Bridge) ar ash ack ASCII awk Bash Bash Listenning Ports Bash POSIX cadaver capsh certutil changelist chmod gcc Copy Files (Bash only) Core Dump curl dig dos2unix dpkg echo egrep faketime fg file File Transfer find findmnt for loop FTP getent getfacl gin Git Gitea glab Go goshs gpg grep grpc host icacls inotifywait IPython Java jq KeePassXC Kerberos ldd less lftp Linux Logfiles Logging Microsoft Windows mkpasswd mount Mozilla Firefox mp64 Nano nc / Ncat / netcat Network File System (NFS) NetworkManager nfsshell NFS Security Tools npx nsupdate objectdump OpenBSD paste Perl pgrep PHP pipenv PNG PowerShell printf proc ProFTP Python2 Python Python TOTP rdate rdeskto

## Concept

.NET 2to3 7z adb (Andoid Debug Bridge) ar ash ack ASCII awk Bash Bash Listenning Ports Bash POSIX cadaver capsh certutil changelist chmod gcc Copy Files (Bash only) Core Dump curl dig dos2unix dpkg echo egrep faketime fg file File Transfer find findmnt for loop FTP getent getfacl gin Git Gitea glab Go goshs gpg grep grpc host icacls inotifywait IPython Java jq KeePassXC Kerberos ldd less lftp Linux Logfiles Logging Microsoft Windows mkpasswd mount Mozilla Firefox mp64 Nano nc / Ncat / netcat Network File System (NFS) NetworkManager nfsshell NFS Security Tools npx nsupdate objectdump OpenBSD paste Perl pgrep PHP pipenv PNG PowerShell printf proc ProFTP Python2 Python Python TOTP rdate rdeskto

## Objective

Reproduce the documented solution for Basics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- List available Versions
- 2to3
- List Files in Archive and Technical Information
- Extract Archive

## Tools

nmap, burpsuite, curl, wget, netcat, python, objdump, strings, file, openssl, cyberchef, strace, git, docker, smbclient, impacket

## Phases

### analysis: List available Versions

Perform the documented List available Versions step.

```bash
C:\> reg query "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\NET Framework Setup\NDP"
```

### analysis: 2to3

Perform the documented 2to3 step.

```bash
2to3 .py -w .py
2to3-2.7 .py -w .py
```

### analysis: List Files in Archive and Technical Information

Perform the documented List Files in Archive and Technical Information step.

```bash
7z l -slt
```

### exfiltration: Extract Archive

Perform the documented Extract Archive step.

```bash
7z x
```

### analysis: adb (Andoid Debug Bridge)

Perform the documented adb (Andoid Debug Bridge) step.

```bash
adb connect :5555
adb shell
adb devices
adb install .apk
```

### analysis: Set Proxy

Perform the documented Set Proxy step.

```bash
adb shell settings put global http_proxy :
```

### analysis: Unpacking .deb Files

Perform the documented Unpacking .deb Files step.

```bash
ar x .deb
```

### exploitation: Interactive Shell sdterr to sdtout

Perform the documented Interactive Shell sdterr to sdtout step.

```bash
ash -i 2>&1
```

### analysis: ack

Perform the documented ack step.

```bash
ack -i ''    // like password
```

### analysis: ASCII

Perform the documented ASCII step.

**Expected:** $ man ascii

### analysis: Use . as Seperator

Perform the documented Use . as Seperator step.

```bash
awk -F. '{print $1}'
```

### analysis: Field Seperator is ":" and it prints the output from Row 3

Perform the documented Field Seperator is ":" and it prints the output from Row 3 step.

```bash
awk -F':' '{print $3}'
```

## Source

- Repository: `0xsyr0/Awesome-Cybersecurity-Handbooks`
- Path: `handbooks/basics.md`
- Commit: `c5672bdd871a4f128abb237eaf677770874d5651`
- URL: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/basics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
