# 22 - Pentesting SSH/SFTP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-24BD0F247134EAB4`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-ssh.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-ssh.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

SSH (Secure Shell or Secure Socket Shell) is a network protocol that enables a secure connection to a computer over an unsecured network. It is essential for maintaining the confidentiality and integrity of data when accessing remote systems. Default port: 22 SSH servers: openSSH – OpenBSD SSH, shipped in BSD, Linux distributions and Windows since Windows 10 Dropbear – SSH implementation for environments with low memory and processor resources, shipped in OpenWrt PuTTY – SSH implementation for Windows, the client is commonly used but the use of the server is rarer CopSSH – implementation of OpenSSH for Windows SSH libraries (implementing server-side): libssh – multiplatform C library impleme

## Concept

SSH (Secure Shell or Secure Socket Shell) is a network protocol that enables a secure connection to a computer over an unsecured network. It is essential for maintaining the confidentiality and integrity of data when accessing remote systems. Default port: 22 SSH servers: openSSH – OpenBSD SSH, shipped in BSD, Linux distributions and Windows since Windows 10 Dropbear – SSH implementation for environments with low memory and processor resources, shipped in OpenWrt PuTTY – SSH implementation for Windows, the client is commonly used but the use of the server is rarer CopSSH – implementation of OpenSSH for Windows SSH libraries (implementing server-side): libssh – multiplatform C library impleme

## Objective

Reproduce the documented solution for 22 - Pentesting SSH/SFTP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Automated ssh-audit
- Username Enumeration
- Private Key Brute Force

## Tools

nmap, netcat, python, file, hydra, openssl, git, crackmapexec

## Phases

### analysis: Basic Information

SSH (Secure Shell or Secure Socket Shell) is a network protocol that enables a secure connection to a computer over an unsecured network. It is essential for maintaining the confidentiality and integrity of data when accessing remote systems. Default port: 22 SSH servers: openSSH – OpenBSD SSH, shipped in BSD, Linux distributions and Windows since Windows 10 Dropbear – SSH implementation for environments with low memory and processor resources, shipped in OpenWrt PuTTY – SSH implementation for W

**Expected:** 22/tcp open  ssh     syn-ack

### analysis: Automated ssh-audit

ssh-audit is a tool for ssh server & client configuration auditing. https://github.com/jtesta/ssh-audit is an updated fork from https://github.com/arthepsy/ssh-audit/ Features: SSH1 and SSH2 protocol server support; analyze SSH client configuration; grab banner, recognize device or software and operating system, detect compression; gather key-exchange, host-key, encryption and message authentication code algorithms; output algorithm information (available since, removed/disabled, unsafe/weak/leg

```bash
usage: ssh-audit.py [-1246pbcnjvlt] 

   -1,  --ssh1             force ssh version 1 only
   -2,  --ssh2             force ssh version 2 only
   -4,  --ipv4             enable IPv4 (order of precedence)
   -6,  --ipv6             enable IPv6 (order of precedence)
   -p,  --port=      port to connect
   -b,  --batch            batch output
   -c,  --client-audit     starts a server on port 2222 to audit client
                               software config (use -p to change port;
                               use -t to change timeout)
   -n,  --no-colors        disable colors
   -j,  --json             JSON output
   -v,  --verbose          verbose output
   -l,  --level=    minimum output level (info|warn|fail)
   -t,  --timeout=   timeout (in seconds) for connection and reading
                               (default: 5)
python3 ssh-audit
```

### enumeration: Username Enumeration

In some versions of OpenSSH you can make a timing attack to enumerate users. You can use a metasploit module in order to exploit this:

Documented artifact:
msf> use scanner/ssh/ssh_enumusers

### exploitation: Private Key Brute Force

If you know some ssh private keys that could be used... let's try it. You can use the nmap script: Or the MSF auxiliary module: Or use ssh-keybrute.py (native python3, lightweight and has legacy algorithms enabled): snowdroppe/ssh-keybrute.

Documented artifact:
msf> use scanner/ssh/ssh_identify_pubkeys

**Expected:** https://nmap.org/nsedoc/scripts/ssh-publickey-acceptance.html

### analysis: SFTP command execution

There is a common oversight occurs with SFTP setups, where administrators intend for users to exchange files without enabling remote shell access. Despite setting users with non-interactive shells (e.g., /usr/bin/nologin) and confining them to a specific directory, a security loophole remains. Users can circumvent these restrictions by requesting the execution of a command (like /bin/bash) immediately after logging in, before their designated non-interactive shell takes over. This allows for una

```bash
ssh -v noraj@{target_ip} id
...
Password:
<REDACTED_SECRET> Authentication succeeded (keyboard-interactive).
Authenticated to {target_ip} ([{target_ip}]:22).
debug1: channel 0: new [client-session]
debug1: Requesting no-more-sessions@openssh.com
debug1: Entering interactive session.
debug1: pledge: network
debug1: client_input_global_request: rtype hostkeys-00@openssh.com want_reply 0
debug1: Sending command: id
debug1: client_input_channel_req: channel 0 rtype exit-status reply 0
debug1: client_input_channel_req: channel 0 rtype eow@openssh.com reply 0
uid=1000(noraj) gid=100(users) groups=100(users)
debug1: channel 0: free: client-session, nchannels 1
Transferred: sent 2412, received 2480 bytes, in 0.1 seconds
Bytes per second: sent 43133.4, received 44349.5
debug1: Exit status 0

ssh noraj@{target_ip} /bin/bash
```

### analysis: SFTP command execution (command 2)

There is a common oversight occurs with SFTP setups, where administrators intend for users to exchange files without enabling remote shell access. Despite setting users with non-interactive shells (e.g., /usr/bin/nologin) and confining them to a specific directory, a security loophole remains. Users can circumvent these restrictions by requesting the execution of a command (like /bin/bash) immediately after logging in, before their designated non-interactive shell takes over. This allows for una

Documented artifact:
Match User noraj
        ChrootDirectory %h
        ForceCommand internal-sftp
        AllowTcpForwarding no
        PermitTunnel no
        X11Forwarding no
        PermitTTY no

### analysis: SFTP Tunneling

If you have access to a SFTP server you can also tunnel your traffic through this for example using the common port forwarding:

```bash
sudo ssh -L :: -N -f @
```

### analysis: SFTP Symlink

The sftp have the command "symlink". Therefor, if you have writable rights in some folder, you can create symlinks of other folders/files. As you are probably trapped inside a chroot this won't be specially useful for you, but, if you can access the created symlink from a no-chroot service (for example, if you can access the symlink from the web), you could open the symlinked files through the web. For example, to create a symlink from a new file "_froot_" to "_/_": If you can access the file "_

```bash
sftp> symlink / froot
```

### analysis: Authentication methods

On high security environment it’s a common practice to enable only key-based or two factor authentication rather than the simple factor password based authentication. But often the stronger authentication methods are enabled without disabling the weaker ones. A frequent case is enabling publickey on openSSH configuration and setting it as the default method but not disabling password. So by using the verbose mode of the SSH client an attacker can see that a weaker method is enabled: For example

```bash
ssh -v {target_ip}
OpenSSH_8.1p1, OpenSSL 1.1.1d  10 Sep 2019
...
debug1: Authentications that can continue: publickey,password,keyboard-interactive
```

**Fallback:** if an authentication failure limit is set and you never get the chance to reach the password method, you can use the PreferredAuthentications option to force to use this method.

### analysis: Authentication methods (command 2)

On high security environment it’s a common practice to enable only key-based or two factor authentication rather than the simple factor password based authentication. But often the stronger authentication methods are enabled without disabling the weaker ones. A frequent case is enabling publickey on openSSH configuration and setting it as the default method but not disabling password. So by using the verbose mode of the SSH client an attacker can see that a weaker method is enabled: For example

```bash
ssh -v {target_ip} -o PreferredAuthentications=password
...
debug1: Next authentication method: password
```

**Fallback:** if an authentication failure limit is set and you never get the chance to reach the password method, you can use the PreferredAuthentications option to force to use this method.

### analysis: HackTricks Automatic Commands

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks C

Documented artifact:
Protocol_Name: SSH
Port_Number: 22
Protocol_Description: Secure Shell Hardening

Entry_1:
  Name: Hydra Brute Force
  Description: Need Username
  Command: hydra -v -V -u -l {Username} -P {Big_Passwordlist} -t 1 {IP} ssh
   
Entry_2:
  Name: consolesless mfs enumeration
  Description: SSH enumeration without the need to run msfconsole
  Note: sourced from https://github.com/carlospolop/legion
  Command: msfconsole -q -x 'use auxiliary/scanner/ssh/ssh_version; set RHOSTS {IP}; set RPORT 22; run; exit' && msfconsole -q -x 'use scanner/ssh/ssh_enumusers; set RHOSTS {IP}; set RPORT 22; run; exit' && msfconsole -q -x 'use auxiliary/scanner/ssh/juniper_backdoor; set RHOSTS {IP}; set RPORT 22; run; exit'

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-ssh.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-ssh.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
