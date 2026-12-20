# Starlink

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-64CCBD71E260FF6B`
> Repository: HeroCTF/HeroCTF_v4
> Original path: System/Starlink/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/System/Starlink/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

Here is your chance to take a look at one of starlinks internal systems. This server hosts the tool used by Elon Musks engineers to clone various websites. We've heard both the v1 and the v2 are flawed. Can you find and exploit the problems ? The base credentials are: Format : <REDACTED_FLAG> Author : Log_s

## Concept

Here is your chance to take a look at one of starlinks internal systems. This server hosts the tool used by Elon Musks engineers to clone various websites. We've heard both the v1 and the v2 are flawed. Can you find and exploit the problems ? The base credentials are: Format : <REDACTED_FLAG> Author : Log_s

## Objective

Reproduce the documented solution for Starlink and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)
- Write up (command 3)

## Tools

wget, netcat, python, file

## Phases

### analysis: Write up

Part 1 When loggin in, we notice the script clone1.py. sudo -l reveals that we can run the script as user2. The script makes a call to wget with some parameters and the user provided URL. It clones a website, zips it, and moves it to the folder /home/zip. The challenges name is a hint in itself. We have to exploit symlinks. The no-clobber option prevents us to exploit symlinks to overwrite files. But the fact that we are zipping the folder as user2, allows us to exploit symlinks to read any file

```bash
sudo -l
Matching Defaults entries for user1 on c7e3b2581fd9:
    env_reset, mail_badpass,
    secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin

User user1 may run the following commands on c7e3b2581fd9:
    (user2) NOPASSWD: /home/user1/clone1.py
```

**Expected:** $ mkdir /tmp/localhost
$ ln -s /home/user2/.ssh/id_rsa /tmp/localhost/id_rsa
$ sudo -u user2 ./clone1.py http://localhost

### analysis: Write up (command 2)

Part 1 When loggin in, we notice the script clone1.py. sudo -l reveals that we can run the script as user2. The script makes a call to wget with some parameters and the user provided URL. It clones a website, zips it, and moves it to the folder /home/zip. The challenges name is a hint in itself. We have to exploit symlinks. The no-clobber option prevents us to exploit symlinks to overwrite files. But the fact that we are zipping the folder as user2, allows us to exploit symlinks to read any file

```python
p1 = subprocess.Popen(['wget', '-nc', '-r', '-l', 'inf', '--no-remove-listing', '-q', '-P', '/tmp', url])
```

**Expected:** $ mkdir /tmp/localhost
$ ln -s /home/user2/.ssh/id_rsa /tmp/localhost/id_rsa
$ sudo -u user2 ./clone1.py http://localhost

### analysis: Write up (command 3)

Part 1 When loggin in, we notice the script clone1.py. sudo -l reveals that we can run the script as user2. The script makes a call to wget with some parameters and the user provided URL. It clones a website, zips it, and moves it to the folder /home/zip. The challenges name is a hint in itself. We have to exploit symlinks. The no-clobber option prevents us to exploit symlinks to overwrite files. But the fact that we are zipping the folder as user2, allows us to exploit symlinks to read any file

Documented artifact:
-nc: The no clobber option prevents the download of a file if it already exists.
-r: The recursive option causes wget to download the contents of a directory.
-l: The level option causes wget to download the contents of a directory up to the specified level. (infinit in our case)
--no-remove-listing: The no-remove-listing option prevents wget from removing the directory listing for a directory that is being downloaded.
-q: The quiet option prevents wget from printing progress information to the terminal.
-P: The output directory option specifies the directory where the downloaded files are stored. The directory is /tmp in our case.

**Expected:** $ mkdir /tmp/localhost
$ ln -s /home/user2/.ssh/id_rsa /tmp/localhost/id_rsa
$ sudo -u user2 ./clone1.py http://localhost

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `System/Starlink/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/System/Starlink/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
