# Network Services 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1BC8BD39C5FA775D`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Network Services 2.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Network%20Services%202.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Unknown
**Difficulty:** 

## Description

What is NFS? NFS stands for "Network File System" and allows a system to share directories and files with others over a network. By using NFS, users and programs can access files on remote systems almost as if they were local files. It does this by mounting all, or a portion of a file system on a server. The portion of the file system that is mounted can be accessed by clients with whatever privileges are assigned to each file. How does NFS work? Computer network - Vector stencils library | Computers ... We don't need to understand the technical exchange in too much detail to be able to exploit NFS effectively- however if this is something that interests you, I would recommend this resource:

## Concept

What is NFS? NFS stands for "Network File System" and allows a system to share directories and files with others over a network. By using NFS, users and programs can access files on remote systems almost as if they were local files. It does this by mounting all, or a portion of a file system on a server. The portion of the file system that is mounted can be accessed by clients with whatever privileges are assigned to each file. How does NFS work? Computer network - Vector stencils library | Computers ... We don't need to understand the technical exchange in too much detail to be able to exploit NFS effectively- however if this is something that interests you, I would recommend this resource:

## Objective

Reproduce the documented solution for Network Services 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumerating NFS
- Enumerating NFS (command 2)
- Enumerating NFS (command 3)

## Tools

nmap, file, john, hydra

## Phases

### enumeration: Enumerating NFS

Let's Get Started Before we begin, make sure to deploy the room and give it some time to boot. Please be aware - this can take up to five minutes so be patient! What is Enumeration? Enumeration is defined as "a process which establishes an active connection to the target hosts to discover potential attack vectors in the system, and the same can be used for further exploitation of the system." - Infosec Institute. It is a critical phase when considering how to enumerate and exploit a remote machi

```bash
ls -al /tmp/mount
```

**Expected:** showmount -e {target_ip}
...
mkdir /tmp/mount
...
sudo mount -t nfs {target_ip}:home /tmp/mount/ -nolock
...
Good! We've now got a good amount of information on the target system to move onto the next stage. Let's search for the module "smtp_enum", what's it's full module name?
*auxiliary/scanner/smtp/smtp_enum *
...
Okay! Now that's finished, what username is returned? *administrator*

### Exploiting SMTP 

What do we know?

Okay, at the end of our Enumeration section we have a few vital pieces of information:

1. A user account name

2. The type of SMTP server and Operating System running.

We know from our port scan, that the only other open port on this machine is an SSH login. We're going to use this information to try and bruteforce the password of the SSH login for our user using Hydra.

Preparation

It's advisable that you exit Metasploit to continue the exploitation of this section of the room. Secondly, it's useful to keep a note of the information you gathered during the enumeration stage, to aid in the exploitation.

Hydra

There is a wide array of customisability when it comes to using Hydra, and it allows for adaptive password attacks against of many different ser

### enumeration: Enumerating NFS (command 2)

Let's Get Started Before we begin, make sure to deploy the room and give it some time to boot. Please be aware - this can take up to five minutes so be patient! What is Enumeration? Enumeration is defined as "a process which establishes an active connection to the target hosts to discover potential attack vectors in the system, and the same can be used for further exploitation of the system." - Infosec Institute. It is a critical phase when considering how to enumerate and exploit a remote machi

Documented artifact:
Have a look inside this directory, look at the files. Looks like  we're inside a user's home directory... *No answer needed*

Interesting! Let's do a bit of research now, have a look through the folders. Which of these folders could contain keys that would give us remote access to the server? *.ssh*

Which of these keys is most useful to us? *id_rsa*

Copy this file to a different location your local machine, and change the permissions to "600" using "chmod 600 [file]".

Assuming we were right about what type of directory this is, we can pretty easily work out the name of the user this key corresponds to.

Can we log into the machine using `ssh -i  @` ? (Y/N) *Y*

**Expected:** showmount -e {target_ip}
...
mkdir /tmp/mount
...
sudo mount -t nfs {target_ip}:home /tmp/mount/ -nolock
...
Good! We've now got a good amount of information on the target system to move onto the next stage. Let's search for the module "smtp_enum", what's it's full module name?
*auxiliary/scanner/smtp/smtp_enum *
...
Okay! Now that's finished, what username is returned? *administrator*

### Exploiting SMTP 

What do we know?

Okay, at the end of our Enumeration section we have a few vital pieces of information:

1. A user account name

2. The type of SMTP server and Operating System running.

We know from our port scan, that the only other open port on this machine is an SSH login. We're going to use this information to try and bruteforce the password of the SSH login for our user using Hydra.

Preparation

It's advisable that you exit Metasploit to continue the exploitation of this section of the room. Secondly, it's useful to keep a note of the information you gathered during the enumeration stage, to aid in the exploitation.

Hydra

There is a wide array of customisability when it comes to using Hydra, and it allows for adaptive password attacks against of many different ser

### enumeration: Enumerating NFS (command 3)

Let's Get Started Before we begin, make sure to deploy the room and give it some time to boot. Please be aware - this can take up to five minutes so be patient! What is Enumeration? Enumeration is defined as "a process which establishes an active connection to the target hosts to discover potential attack vectors in the system, and the same can be used for further exploitation of the system." - Infosec Institute. It is a critical phase when considering how to enumerate and exploit a remote machi

Documented artifact:
### Exploiting NFS 

We're done, right?

Not quite, if you have a low privilege shell on any machine and you found that a machine has an NFS share you might be able to use that to escalate privileges, depending on how it is configured.

What is root_squash?

By default, on NFS shares- Root Squashing is enabled, and prevents anyone connecting to the NFS share from having root access to the NFS volume. Remote root users are assigned a user “nfsnobody” when connected, which has the least local privileges. Not what we want. However, if this is turned off, it can allow the creation of SUID bit files, allowing a remote user root access to the connected system.
SUID

So, what are files with the SUID bit set? Essentially, this means that the file or files can be run with the permissions of the file(s) owner/group. In this case, as the super-user. We can leverage this to get a shell with these privileges!

Method

This sounds complicated, but really- provided you're famil

**Expected:** showmount -e {target_ip}
...
mkdir /tmp/mount
...
sudo mount -t nfs {target_ip}:home /tmp/mount/ -nolock
...
Good! We've now got a good amount of information on the target system to move onto the next stage. Let's search for the module "smtp_enum", what's it's full module name?
*auxiliary/scanner/smtp/smtp_enum *
...
Okay! Now that's finished, what username is returned? *administrator*

### Exploiting SMTP 

What do we know?

Okay, at the end of our Enumeration section we have a few vital pieces of information:

1. A user account name

2. The type of SMTP server and Operating System running.

We know from our port scan, that the only other open port on this machine is an SSH login. We're going to use this information to try and bruteforce the password of the SSH login for our user using Hydra.

Preparation

It's advisable that you exit Metasploit to continue the exploitation of this section of the room. Secondly, it's useful to keep a note of the information you gathered during the enumeration stage, to aid in the exploitation.

Hydra

There is a wide array of customisability when it comes to using Hydra, and it allows for adaptive password attacks against of many different ser

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Network Services 2.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Network%20Services%202.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
