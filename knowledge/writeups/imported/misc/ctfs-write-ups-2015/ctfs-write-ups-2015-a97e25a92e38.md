# Boston Key Party CTF 2015: Heath Street

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB694D4E63D9EF79`
> Repository: ctfs/write-ups-2015
> Original path: boston-key-party-2015/school-bus/heath-street/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/boston-key-party-2015/school-bus/heath-street/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Boston Key Party 2015
**Difficulty:** 

## Description

by polym Using file, wee see that we are given an ext4 image: Mounting it with mount reveals a bunch of files containing a transcript of Leonid Brezhnev's Telephone Conversation with Alexander Dubček: After trying to bruteforce the password of the secret1337 password-protected ZIP file, we think that it is a red herring. The next step is to find deleted data using extundelete: We see a .secret31337 file, which is a kgb archive: The flag is <REDACTED_FLAG>. Another solution is to grep for specific strings: Then, search (First Tab to switch to the ASCII column, then press / to search for ASCII strings) in hexedit for the unusual string "KGB_arch": Extract the file be

## Concept

by polym Using file, wee see that we are given an ext4 image: Mounting it with mount reveals a bunch of files containing a transcript of Leonid Brezhnev's Telephone Conversation with Alexander Dubček: After trying to bruteforce the password of the secret1337 password-protected ZIP file, we think that it is a red herring. The next step is to find deleted data using extundelete: We see a .secret31337 file, which is a kgb archive: The flag is <REDACTED_FLAG>. Another solution is to grep for specific strings: Then, search (First Tab to switch to the ASCII column, then press / to search for ASCII strings) in hexedit for the unusual string "KGB_arch": Extract the file be

## Objective

Reproduce the documented solution for Boston Key Party CTF 2015: Heath Street and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

strings, file

## Phases

### analysis: Write-up

by polym Using file, wee see that we are given an ext4 image: Mounting it with mount reveals a bunch of files containing a transcript of Leonid Brezhnev's Telephone Conversation with Alexander Dubček: After trying to bruteforce the password of the secret1337 password-protected ZIP file, we think that it is a red herring. The next step is to find deleted data using extundelete: We see a .secret31337 file, which is a kgb archive: The flag is <REDACTED_FLAG>. Another solu

```bash
file secretArchive.6303dd5dbddb15ca9c4307d0291f77f4
ecretArchive.6303dd5dbddb15ca9c4307d0291f77f4: Linux rev 1.0 ext4 filesystem data (extents) (huge files)
```

**Expected:** $ sudo mount -o loop,rw secretArchive.6303dd5dbddb15ca9c4307d0291f77f4 /mnt
$ ls -a
. .. lost+found secret0 secret1 secret10 secret100 [...] secret998 secret999
$ file * | sort -k2
secret2:     ASCII text
secret8:     ASCII text
[...]
secret1980: UTF-8 Unicode text, with no line terminators
secret1337: Zip archive data, at least v1.0 to extract
$ mv secret1337 /tmp && cat * > /tmp/all
...
$ extundelete --restore-all secretArchive.6303dd5dbddb15ca9c4307d0291f77f4
WARNING: Extended attributes are not restored.
Loading filesystem metadata ... 2 groups loaded.
Loading journal descriptors ... 904 descriptors loaded.
Writing output to directory RECOVERED_FILES/
Searching for recoverable inodes in directory / ... 
368 recoverable inodes found.
Looking through the directory structure for deleted files ... 
Restored inode 2086 to file RECOVERED_FILES/secret5088
[...]
Restored inode 2362 to file RECOVERED_FILES/secret5364
Restored inode 2365 to file RECOVERED_FILES/.secret31337
Restored inode 2009 to file RECOVERED_FILES/secret5011
[...]
Restored inode 2296 to file RECOVERED_FILES/secret5298
0 recoverable inodes still lost.

### analysis: Write-up (command 2)

by polym Using file, wee see that we are given an ext4 image: Mounting it with mount reveals a bunch of files containing a transcript of Leonid Brezhnev's Telephone Conversation with Alexander Dubček: After trying to bruteforce the password of the secret1337 password-protected ZIP file, we think that it is a red herring. The next step is to find deleted data using extundelete: We see a .secret31337 file, which is a kgb archive: The flag is <REDACTED_FLAG>. Another solu

```bash
file .secret31337
.secret31337: KGB Archiver file with compression level 3
kgb .secret31337
Extracting archive KGB_arch -3 .secret31337 ...
         0KB .secret: <REDACTED_SECRET>
0KB -> 0KB w 0.00s. (142.86% czas: 12 KB/s)
cat .secret
<REDACTED_FLAG>
```

**Expected:** $ sudo mount -o loop,rw secretArchive.6303dd5dbddb15ca9c4307d0291f77f4 /mnt
$ ls -a
. .. lost+found secret0 secret1 secret10 secret100 [...] secret998 secret999
$ file * | sort -k2
secret2:     ASCII text
secret8:     ASCII text
[...]
secret1980: UTF-8 Unicode text, with no line terminators
secret1337: Zip archive data, at least v1.0 to extract
$ mv secret1337 /tmp && cat * > /tmp/all
...
$ extundelete --restore-all secretArchive.6303dd5dbddb15ca9c4307d0291f77f4
WARNING: Extended attributes are not restored.
Loading filesystem metadata ... 2 groups loaded.
Loading journal descriptors ... 904 descriptors loaded.
Writing output to directory RECOVERED_FILES/
Searching for recoverable inodes in directory / ... 
368 recoverable inodes found.
Looking through the directory structure for deleted files ... 
Restored inode 2086 to file RECOVERED_FILES/secret5088
[...]
Restored inode 2362 to file RECOVERED_FILES/secret5364
Restored inode 2365 to file RECOVERED_FILES/.secret31337
Restored inode 2009 to file RECOVERED_FILES/secret5011
[...]
Restored inode 2296 to file RECOVERED_FILES/secret5298
0 recoverable inodes still lost.

### analysis: Write-up (command 3)

by polym Using file, wee see that we are given an ext4 image: Mounting it with mount reveals a bunch of files containing a transcript of Leonid Brezhnev's Telephone Conversation with Alexander Dubček: After trying to bruteforce the password of the secret1337 password-protected ZIP file, we think that it is a red herring. The next step is to find deleted data using extundelete: We see a .secret31337 file, which is a kgb archive: The flag is <REDACTED_FLAG>. Another solu

```bash
strings -a secretArchive.6303dd5dbddb15ca9c4307d0291f77f4 | grep -i kgb
0kgb1
w<kGba
kkGbk
kgBh
     New York KGB messages of 1942 and 1943
[...]
The KGB communications between Mexico City and Moscow during 1943 to
KGB_arch -3
aliases GNOME (GNOM in the Russian spelling) was in reality Ramon Mercader, a Spanish Communist recruited into KGB service
[...]
years, represented NSA. During the last phase of VENONA (1978 to 1980), NSA issued thirty-nine first-time translations of KGB
KGB cipher by Cecil Phillips, Genevieve Feinstein, Lucille Campbell.
```

**Expected:** $ sudo mount -o loop,rw secretArchive.6303dd5dbddb15ca9c4307d0291f77f4 /mnt
$ ls -a
. .. lost+found secret0 secret1 secret10 secret100 [...] secret998 secret999
$ file * | sort -k2
secret2:     ASCII text
secret8:     ASCII text
[...]
secret1980: UTF-8 Unicode text, with no line terminators
secret1337: Zip archive data, at least v1.0 to extract
$ mv secret1337 /tmp && cat * > /tmp/all
...
$ extundelete --restore-all secretArchive.6303dd5dbddb15ca9c4307d0291f77f4
WARNING: Extended attributes are not restored.
Loading filesystem metadata ... 2 groups loaded.
Loading journal descriptors ... 904 descriptors loaded.
Writing output to directory RECOVERED_FILES/
Searching for recoverable inodes in directory / ... 
368 recoverable inodes found.
Looking through the directory structure for deleted files ... 
Restored inode 2086 to file RECOVERED_FILES/secret5088
[...]
Restored inode 2362 to file RECOVERED_FILES/secret5364
Restored inode 2365 to file RECOVERED_FILES/.secret31337
Restored inode 2009 to file RECOVERED_FILES/secret5011
[...]
Restored inode 2296 to file RECOVERED_FILES/secret5298
0 recoverable inodes still lost.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `boston-key-party-2015/school-bus/heath-street/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/boston-key-party-2015/school-bus/heath-street/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
