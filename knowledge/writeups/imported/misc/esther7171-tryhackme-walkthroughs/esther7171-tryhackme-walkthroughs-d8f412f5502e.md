# Anonforce - TryHackMe writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5039F646BC66716E`
> Repository: Esther7171/TryHackMe-Walkthroughs
> Original path: Room/Anonforce/readme.md
> Source: https://github.com/Esther7171/TryHackMe-Walkthroughs/blob/138c0c2c34de41237df1170ed20b355e15193173/Room/Anonforce/readme.md
> License: BSD
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

My journey into the Anonforce TryHackMe boot2root challenge started with a thorough nmap scan to enumerate open ports and services on the target machine. FTP (Port 21) running vsftpd 3.0.3, which allowed anonymous login. SSH (Port 22) running OpenSSH 7.2. Here's the relevant part of the scan output: FTP Login and File Enumeration Connecting to the FTP service was straightforward. I logged in using default anonymous credentials: bash ftp Credentials: anonymous:anonymous After logging in successfully, I explored the remote file system. The root FTP directory contained several folders, and I noticed a directory named home. Digging deeper, I navigated into: Inside the melodias directory, there w

## Concept

My journey into the Anonforce TryHackMe boot2root challenge started with a thorough nmap scan to enumerate open ports and services on the target machine. FTP (Port 21) running vsftpd 3.0.3, which allowed anonymous login. SSH (Port 22) running OpenSSH 7.2. Here's the relevant part of the scan output: FTP Login and File Enumeration Connecting to the FTP service was straightforward. I logged in using default anonymous credentials: bash ftp Credentials: anonymous:anonymous After logging in successfully, I explored the remote file system. The root FTP directory contained several folders, and I noticed a directory named home. Digging deeper, I navigated into: Inside the melodias directory, there w

## Objective

Reproduce the documented solution for Anonforce - TryHackMe writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- User.txt
- Root.txt
- Initial Enumeration
- Initial Enumeration (command 2)

## Tools

nmap, file, john

## Phases

### flag_recovery: User.txt

Perform the documented User.txt step.

**Expected:** 606083fd33beb1284fc51f411a706af8

### flag_recovery: Root.txt

Perform the documented Root.txt step.

**Expected:** f706456440c7af4187810c31c6cebdce

### enumeration: Initial Enumeration

My journey into the Anonforce TryHackMe boot2root challenge started with a thorough nmap scan to enumerate open ports and services on the target machine. FTP (Port 21) running vsftpd 3.0.3, which allowed anonymous login. SSH (Port 22) running OpenSSH 7.2. Here's the relevant part of the scan output: FTP Login and File Enumeration Connecting to the FTP service was straightforward. I logged in using default anonymous credentials: bash ftp Credentials: anonymous:anonymous After logging in successfu

```bash
nmap -sC -sV
```

**Expected:** 21/tcp open  ftp     vsftpd 3.0.3
| ftp-anon: Anonymous FTP login allowed
22/tcp open  ssh     OpenSSH 7.2p2 Ubuntu 4ubuntu2.8
Given the anonymous FTP login was enabled, I decided to investigate it further.
...
ftp> cd home
ftp> ls
drwxr-xr-x    4 1000     1000         4096 Aug 11  2019 melodias
...
606083fd33beb1284fc51f411a706af8

### enumeration: Initial Enumeration (command 2)

My journey into the Anonforce TryHackMe boot2root challenge started with a thorough nmap scan to enumerate open ports and services on the target machine. FTP (Port 21) running vsftpd 3.0.3, which allowed anonymous login. SSH (Port 22) running OpenSSH 7.2. Here's the relevant part of the scan output: FTP Login and File Enumeration Connecting to the FTP service was straightforward. I logged in using default anonymous credentials: bash ftp Credentials: anonymous:anonymous After logging in successfu

Documented artifact:
ftp> get user.txt

**Expected:** 21/tcp open  ftp     vsftpd 3.0.3
| ftp-anon: Anonymous FTP login allowed
22/tcp open  ssh     OpenSSH 7.2p2 Ubuntu 4ubuntu2.8
Given the anonymous FTP login was enabled, I decided to investigate it further.
...
ftp> cd home
ftp> ls
drwxr-xr-x    4 1000     1000         4096 Aug 11  2019 melodias
...
606083fd33beb1284fc51f411a706af8

### enumeration: Initial Enumeration (command 3)

My journey into the Anonforce TryHackMe boot2root challenge started with a thorough nmap scan to enumerate open ports and services on the target machine. FTP (Port 21) running vsftpd 3.0.3, which allowed anonymous login. SSH (Port 22) running OpenSSH 7.2. Here's the relevant part of the scan output: FTP Login and File Enumeration Connecting to the FTP service was straightforward. I logged in using default anonymous credentials: bash ftp Credentials: anonymous:anonymous After logging in successfu

```bash
cat user.txt
```

**Expected:** 21/tcp open  ftp     vsftpd 3.0.3
| ftp-anon: Anonymous FTP login allowed
22/tcp open  ssh     OpenSSH 7.2p2 Ubuntu 4ubuntu2.8
Given the anonymous FTP login was enabled, I decided to investigate it further.
...
ftp> cd home
ftp> ls
drwxr-xr-x    4 1000     1000         4096 Aug 11  2019 melodias
...
606083fd33beb1284fc51f411a706af8

### recon: Discovering and Cracking the GPG Key

While continuing my FTP exploration, I stumbled upon an interesting directory named notread that contained two suspicious files: backup.pgp (an encrypted backup file) private.asc (a private GPG key) Naturally, I downloaded both files for offline analysis:

```bash
ftp> get backup.pgp
ftp> get private.asc
```

### analysis: Converting Private Key for Cracking

My goal was to extract the passphrase protecting the private key. To do this, I used gpg2john, a tool designed to convert GPG private key files into a format suitable for John the Ripper: Once converted, I ran John the Ripper to crack the passphrase: And success! The passphrase was revealed as:

```bash
gpg2john private.asc > privatex
```

**Expected:** xbox360

### analysis: Converting Private Key for Cracking (command 2)

My goal was to extract the passphrase protecting the private key. To do this, I used gpg2john, a tool designed to convert GPG private key files into a format suitable for John the Ripper: Once converted, I ran John the Ripper to crack the passphrase: And success! The passphrase was revealed as:

```bash
john privatex --show
```

**Expected:** xbox360

### exploitation: Decrypting the Backup File

Armed with the passphrase, I imported the private key into my GPG keyring: Then I decrypted the backup file using the discovered password: The decrypted content revealed a critical piece of information — a list of system users with hashed passwords, including the root hash: This was a major breakthrough. I now had the root hash.

```bash
gpg --import private.asc
```

**Expected:** root:$6$07nYFaYf$F4VMaegmz7dKjsTukBLh6cP01iMmL7CiQDt1ycIm6a.bsOIBp0DwXVb9XI2EtULXJzBtaMZMNd2tV4uob5RVM0:18120:0:99999:7:::

### exploitation: Decrypting the Backup File (command 2)

Armed with the passphrase, I imported the private key into my GPG keyring: Then I decrypted the backup file using the discovered password: The decrypted content revealed a critical piece of information — a list of system users with hashed passwords, including the root hash: This was a major breakthrough. I now had the root hash.

```bash
gpg --decrypt backup.pgp
```

**Expected:** root:$6$07nYFaYf$F4VMaegmz7dKjsTukBLh6cP01iMmL7CiQDt1ycIm6a.bsOIBp0DwXVb9XI2EtULXJzBtaMZMNd2tV4uob5RVM0:18120:0:99999:7:::

### analysis: Cracking the Root Hash

After extracting the root hash from the decrypted backup.pgp file, the next logical step was to crack it. I used John the Ripper with the popular rockyou.txt wordlist: Within seconds, John successfully cracked the root password: This gave me the credentials I needed to gain full root access on the machine.

```bash
john hash -w=/usr/share/wordlists/rockyou.txt
```

**Expected:** hikari (root)

### flag_recovery: Capturing the Root Flag

With the cracked password in hand, I initiated an SSH session as the root user: When prompted, I entered the password hikari, and I was instantly logged in as root. From here, I navigated to the /root directory and captured the final root flag: The flag was revealed as:

```bash
ssh root@{target_ip}
```

**Expected:** f706456440c7af4187810c31c6cebdce

## Source

- Repository: `Esther7171/TryHackMe-Walkthroughs`
- Path: `Room/Anonforce/readme.md`
- Commit: `138c0c2c34de41237df1170ed20b355e15193173`
- URL: https://github.com/Esther7171/TryHackMe-Walkthroughs/blob/138c0c2c34de41237df1170ed20b355e15193173/Room/Anonforce/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
