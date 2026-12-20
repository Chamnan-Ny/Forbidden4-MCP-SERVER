# Linux Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BFF2F3D26D7CC04E`
> Repository: shishirsub10/hacktricks
> Original path: forensics/basic-forensic-methodology/linux-forensics.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/forensics/basic-forensic-methodology/linux-forensics.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

First of all, it's recommended to have some USB with good known binaries and libraries on it (you can just get ubuntu and copy the folders _/bin_, _/sbin_, _/lib,_ and _/lib64_), then mount the USB, and modify the env variables to use those binaries: Once you have configured the system to use good and known binaries you can start extracting some basic information:

## Concept

Imaging a disk image with no more data. \ Use Trickest to easily build and automate workflows powered by the world's most advanced community tools.\ Get Access Today: {% embed url="https://trickest.com/?utm_source=hacktricks&utm_medium=banner&utm_campaign=ppc&utm_content=linux-forensics" %}

## Objective

Reproduce the documented solution for Linux Forensics and recover the flag.

## Prerequisites

- Install: pip3 install usbrip

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Basic Information (command 2)
- Memory Dump
- Taking an image of the disk

## Tools

python, file, autopsy, sleuthkit, git

## Phases

### analysis: Basic Information

First of all, it's recommended to have some USB with good known binaries and libraries on it (you can just get ubuntu and copy the folders _/bin_, _/sbin_, _/lib,_ and _/lib64_), then mount the USB, and modify the env variables to use those binaries: Once you have configured the system to use good and known binaries you can start extracting some basic information:

```bash
export PATH=/mnt/usb/bin:/mnt/usb/sbin
export LD_LIBRARY_PATH=/mnt/usb/lib:/mnt/usb/lib64
```

### analysis: Basic Information (command 2)

First of all, it's recommended to have some USB with good known binaries and libraries on it (you can just get ubuntu and copy the folders _/bin_, _/sbin_, _/lib,_ and _/lib64_), then mount the USB, and modify the env variables to use those binaries: Once you have configured the system to use good and known binaries you can start extracting some basic information:

```bash
date #Date and time (Clock may be skewed, Might be at a different timezone)
uname -a #OS info
ifconfig -a || ip a #Network interfaces (promiscuous mode?)
ps -ef #Running processes
netstat -anp #Proccess and ports
lsof -V #Open files
netstat -rn; route #Routing table
df; mount #Free space and mounted devices
free #Meam and swap space
w #Who is connected
last -Faiwx #Logins
lsmod #What is loaded
cat /etc/passwd #Unexpected data?
cat /etc/shadow #Unexpected data?
find /directory -type f -mtime -1 -print #Find modified files during the last minute in the directory
```

### exfiltration: Memory Dump

To obtain the memory of the running system, it's recommended to use LiME.\ To compile it, you need to use the same kernel that the victim machine is using. {% hint style="info" %} Remember that you cannot install LiME or any other thing in the victim machine as it will make several changes to it {% endhint %} So, if you have an identical version of Ubuntu you can use apt-get install lime-forensics-dkms\ In other cases, you need to download LiME from github and compile it with correct kernel head

```bash
make -C /lib/modules//build M=$PWD
sudo insmod lime.ko "path=/home/sansforensics/Desktop/mem_dump.bin format=lime"
```

### analysis: Taking an image of the disk

It's important to note that before connecting your computer to anything related to the case, you need to be sure that it's going to be mounted as read only to avoid modifying any information.

```bash
#Create a raw copy of the disk
dd if= of= bs=512

#Raw copy with hashes along the way (more secure as it checks hashes while it's copying the data)
dcfldd if= of= bs=512 hash= hashwindow= hashlog=
dcfldd if=/dev/sdc of=/media/usb/pc.image hash=sha256 hashwindow=1M hashlog=/media/usb/pc.hashes
```

### analysis: Disk Image pre-analysis

Imaging a disk image with no more data. \ Use Trickest to easily build and automate workflows powered by the world's most advanced community tools.\ Get Access Today: {% embed url="https://trickest.com/?utm_campaign=hacktrics&utm_medium=banner&utm_source=hacktricks" %}

**Expected:** #Find out if it's a disk image using "file" command
file disk.img 
disk.img: Linux rev 1.0 ext4 filesystem data, UUID=59e7a736-9c90-4fab-ae35-1d6a28e5de27 (extents) (64bit) (large files) (huge files)

#Check which type of disk image it's
img_stat -t evidence.img 
raw
#You can list supported types with
img_stat -i list
Supported image format types:
        raw (Single or split raw file (dd))
        aff (Advanced Forensic Format)
        afd (AFF Multiple File)
        afm (AFF with external metadata)
        afflib (All AFFLIB image formats (including beta ones))
        ewf (Expert Witness Format (EnCase))

#Data of the image
fsstat -i raw -f ext4 disk.img 
FILE SYSTEM INFORMATION
--------------------------------------------
File System Type: Ext4
Volume Name: 
Volume ID: 162850f203fd75afab4f1e4736a7e776

Last Written at: 2020-02-06 06:22:48 (UTC)
Last Checked at: 2020-02-06 06:15:09 (UTC)

Last Mounted at: 2020-02-06 06:15:18 (UTC)
Unmounted properly
Last mounted on: /mnt/disk0

Sour

### analysis: Search installed programs

To effectively search for installed programs on both Debian and RedHat systems, consider leveraging system logs and databases alongside manual checks in common directories. For Debian, inspect _/var/lib/dpkg/status_ and _/var/log/dpkg.log_ to fetch details about package installations, using grep to filter for specific information. RedHat users can query the RPM database with rpm -qa --root=/mntpath/var/lib/rpm to list installed packages. To uncover software installed manually or outside of these

```bash
# Debian package and log details
cat /var/lib/dpkg/status | grep -E "Package:|Status:"
cat /var/log/dpkg.log | grep installed
# RedHat RPM database query
rpm -qa --root=/mntpath/var/lib/rpm
# Listing directories for manual installations
ls /usr/sbin /usr/bin /bin /sbin
# Identifying non-package executables (Debian)
find /sbin/ -exec dpkg -S {} \; | grep "no path found"
# Identifying non-package executables (RedHat)
find /sbin/ –exec rpm -qf {} \; | grep "is not"
# Find exacuable files
find / -type f -executable | grep
```

### exploitation: Recover Deleted Running Binaries

Imagine a process that was executed from /tmp/exec and then deleted. It's possible to extract it

```bash
cd /proc/3746/ #PID with the exec file deleted
head -1 maps #Get address of the file. It was 08048000-08049000
dd if=mem bs=1 skip=08048000 count=1000 of=/tmp/exec2 #Recorver it
```

### analysis: Examples

More examples and info inside the github: https://github.com/snovvcrash/usbrip \ Use Trickest to easily build and automate workflows powered by the world's most advanced community tools.\ Get Access Today: {% embed url="https://trickest.com/?utm_campaign=hacktrics&utm_medium=banner&utm_source=hacktricks" %}

```bash
usbrip events history #Get USB history of your curent linux machine
usbrip events history --pid 0002 --vid 0e0f --user kali #Search by pid OR vid OR user
#Search for vid and/or pid
usbrip ids download #Downlaod database
usbrip ids search --pid 0002 --vid 0e0f #Search for pid AND vid
```

### analysis: Filesystem Version Comparison Summary

To compare filesystem versions and pinpoint changes, we use simplified git diff commands: To find new files, compare two directories: For modified content, list changes while ignoring specific lines: To detect deleted files: Filter options (--diff-filter) help narrow down to specific changes like added (A), deleted (D), or modified (M) files. A: Added files C: Copied files D: Deleted files M: Modified files R: Renamed files T: Type changes (e.g., file to symlink) U: Unmerged files X: Unknown fil

```bash
git diff --no-index --diff-filter=A path/to/old_version/ path/to/new_version/
```

### analysis: Filesystem Version Comparison Summary (command 2)

To compare filesystem versions and pinpoint changes, we use simplified git diff commands: To find new files, compare two directories: For modified content, list changes while ignoring specific lines: To detect deleted files: Filter options (--diff-filter) help narrow down to specific changes like added (A), deleted (D), or modified (M) files. A: Added files C: Copied files D: Deleted files M: Modified files R: Renamed files T: Type changes (e.g., file to symlink) U: Unmerged files X: Unknown fil

```bash
git diff --no-index --diff-filter=M path/to/old_version/ path/to/new_version/ | grep -E "^\+" | grep -v "Installed-Time"
```

### analysis: Filesystem Version Comparison Summary (command 3)

To compare filesystem versions and pinpoint changes, we use simplified git diff commands: To find new files, compare two directories: For modified content, list changes while ignoring specific lines: To detect deleted files: Filter options (--diff-filter) help narrow down to specific changes like added (A), deleted (D), or modified (M) files. A: Added files C: Copied files D: Deleted files M: Modified files R: Renamed files T: Type changes (e.g., file to symlink) U: Unmerged files X: Unknown fil

```bash
git diff --no-index --diff-filter=D path/to/old_version/ path/to/new_version/
```

### analysis: Disk Image pre-analysis

Imaging a disk image with no more data. \ Use Trickest to easily build and automate workflows powered by the world's most advanced community tools.\ Get Access Today: {% embed url="https://trickest.com/?utm_source=hacktricks&utm_medium=banner&utm_campaign=ppc&utm_content=linux-forensics" %}

**Expected:** #Find out if it's a disk image using "file" command
file disk.img 
disk.img: Linux rev 1.0 ext4 filesystem data, UUID=59e7a736-9c90-4fab-ae35-1d6a28e5de27 (extents) (64bit) (large files) (huge files)

#Check which type of disk image it's
img_stat -t evidence.img 
raw
#You can list supported types with
img_stat -i list
Supported image format types:
        raw (Single or split raw file (dd))
        aff (Advanced Forensic Format)
        afd (AFF Multiple File)
        afm (AFF with external metadata)
        afflib (All AFFLIB image formats (including beta ones))
        ewf (Expert Witness Format (EnCase))

#Data of the image
fsstat -i raw -f ext4 disk.img 
FILE SYSTEM INFORMATION
--------------------------------------------
File System Type: Ext4
Volume Name: 
Volume ID: 162850f203fd75afab4f1e4736a7e776

Last Written at: 2020-02-06 06:22:48 (UTC)
Last Checked at: 2020-02-06 06:15:09 (UTC)

Last Mounted at: 2020-02-06 06:15:18 (UTC)
Unmounted properly
Last mounted on: /mnt/disk0

Sour

### analysis: Examples

More examples and info inside the github: https://github.com/snovvcrash/usbrip \ Use Trickest to easily build and automate workflows powered by the world's most advanced community tools.\ Get Access Today: {% embed url="https://trickest.com/?utm_source=hacktricks&utm_medium=banner&utm_campaign=ppc&utm_content=linux-forensics" %}

```bash
usbrip events history #Get USB history of your curent linux machine
usbrip events history --pid 0002 --vid 0e0f --user kali #Search by pid OR vid OR user
#Search for vid and/or pid
usbrip ids download #Downlaod database
usbrip ids search --pid 0002 --vid 0e0f #Search for pid AND vid
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `forensics/basic-forensic-methodology/linux-forensics.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/forensics/basic-forensic-methodology/linux-forensics.md
- Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/basic-forensic-methodology/linux-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
