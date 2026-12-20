---
id: challenge-linux-forensics-a69afa
name: Linux Forensics
description: First of all, it's recommended to have some USB with good known binaries and libraries on it (you can just get ubuntu and copy the folders _/bin_, _/sbin_, _/lib,_ and _/lib64_), then mount the USB, and modify the env variables to use those binaries: Once you have configured the system to use good and known binaries you can start extracting some basic information:
category: forensics
triggers: [linux forensics, memory_forensics, unknown, linux, forensics]
tools: [python, file, autopsy, git]
artifacts: [.log]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-4a53e84ebcd4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [sleuthkit]
---
# Linux Forensics

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-4a53e84ebcd4.json` (`TECH-BFF2F3D26D7CC04E`)
**Source validation:** `imported`

## When to use

- Linux Forensics
- memory_forensics
- Unknown

## Steps

### 1. Basic Information

First of all, it's recommended to have some USB with good known binaries and libraries on it (you can just get ubuntu and copy the folders _/bin_, _/sbin_, _/lib,_ and _/lib64_), then mount the USB, and modify the env variables to use those binaries: Once you have configured the system to use good and known binaries you can start extracting some basic information:

```bash
export PATH=/mnt/usb/bin:/mnt/usb/sbin
export LD_LIBRARY_PATH=/mnt/usb/lib:/mnt/usb/lib64
```

### 2. Basic Information (command 2)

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

### 3. Memory Dump

To obtain the memory of the running system, it's recommended to use LiME.\ To compile it, you need to use the same kernel that the victim machine is using. {% hint style="info" %} Remember that you cannot install LiME or any other thing in the victim machine as it will make several changes to it {% endhint %} So, if you have an identical version of Ubuntu you can use apt-get install lime-forensics-dkms\ In other cases, you need to download LiME from github and compile it with correct kernel head

```bash
make -C /lib/modules//build M=$PWD
sudo insmod lime.ko "path=/home/sansforensics/Desktop/mem_dump.bin format=lime"
```

### 4. Taking an image of the disk

It's important to note that before connecting your computer to anything related to the case, you need to be sure that it's going to be mounted as read only to avoid modifying any information.

```bash
#Create a raw copy of the disk
dd if= of= bs=512

#Raw copy with hashes along the way (more secure as it checks hashes while it's copying the data)
dcfldd if= of= bs=512 hash= hashwindow= hashlog=
dcfldd if=/dev/sdc of=/media/usb/pc.image hash=sha256 hashwindow=1M hashlog=/media/usb/pc.hashes
```

### 5. Disk Image pre-analysis

Imaging a disk image with no more data. \ Use Trickest to easily build and automate workflows powered by the world's most advanced community tools.\ Get Access Today: {% embed url="https://trickest.com/?utm_campaign=hacktrics&utm_medium=banner&utm_source=hacktricks" %}

**Expected:** #Find out if it's a disk image using "file" command file disk.img disk.img: Linux rev 1.0 ext4 filesystem data, UUID=59e7a736-9c90-4fab-ae35-1d6a28e5de27 (extents) (64bit) (large files) (huge files) #Check which type of disk image it's img_stat -t evidence.img raw #You can list supported types with img_stat -i list Supported image format types: raw (Single or split raw file (dd)) aff (Advanced Forensic Format) afd (AFF Multiple File) afm (AFF with external metadata) afflib (All AFFLIB image form

### 6. Search installed programs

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

### 7. Recover Deleted Running Binaries

Imagine a process that was executed from /tmp/exec and then deleted. It's possible to extract it

```bash
cd /proc/3746/ #PID with the exec file deleted
head -1 maps #Get address of the file. It was 08048000-08049000
dd if=mem bs=1 skip=08048000 count=1000 of=/tmp/exec2 #Recorver it
```

### 8. Examples

More examples and info inside the github: https://github.com/snovvcrash/usbrip \ Use Trickest to easily build and automate workflows powered by the world's most advanced community tools.\ Get Access Today: {% embed url="https://trickest.com/?utm_campaign=hacktrics&utm_medium=banner&utm_source=hacktricks" %}

```bash
usbrip events history #Get USB history of your curent linux machine
usbrip events history --pid 0002 --vid 0e0f --user kali #Search by pid OR vid OR user
#Search for vid and/or pid
usbrip ids download #Downlaod database
usbrip ids search --pid 0002 --vid 0e0f #Search for pid AND vid
```

### 9. Filesystem Version Comparison Summary

To compare filesystem versions and pinpoint changes, we use simplified git diff commands: To find new files, compare two directories: For modified content, list changes while ignoring specific lines: To detect deleted files: Filter options (--diff-filter) help narrow down to specific changes like added (A), deleted (D), or modified (M) files. A: Added files C: Copied files D: Deleted files M: Modified files R: Renamed files T: Type changes (e.g., file to symlink) U: Unmerged files X: Unknown fil

```bash
git diff --no-index --diff-filter=A path/to/old_version/ path/to/new_version/
```

### 10. Filesystem Version Comparison Summary (command 2)

To compare filesystem versions and pinpoint changes, we use simplified git diff commands: To find new files, compare two directories: For modified content, list changes while ignoring specific lines: To detect deleted files: Filter options (--diff-filter) help narrow down to specific changes like added (A), deleted (D), or modified (M) files. A: Added files C: Copied files D: Deleted files M: Modified files R: Renamed files T: Type changes (e.g., file to symlink) U: Unmerged files X: Unknown fil

```bash
git diff --no-index --diff-filter=M path/to/old_version/ path/to/new_version/ | grep -E "^\+" | grep -v "Installed-Time"
```

### 11. Filesystem Version Comparison Summary (command 3)

To compare filesystem versions and pinpoint changes, we use simplified git diff commands: To find new files, compare two directories: For modified content, list changes while ignoring specific lines: To detect deleted files: Filter options (--diff-filter) help narrow down to specific changes like added (A), deleted (D), or modified (M) files. A: Added files C: Copied files D: Deleted files M: Modified files R: Renamed files T: Type changes (e.g., file to symlink) U: Unmerged files X: Unknown fil

```bash
git diff --no-index --diff-filter=D path/to/old_version/ path/to/new_version/
```

### 12. Disk Image pre-analysis

Imaging a disk image with no more data. \ Use Trickest to easily build and automate workflows powered by the world's most advanced community tools.\ Get Access Today: {% embed url="https://trickest.com/?utm_source=hacktricks&utm_medium=banner&utm_campaign=ppc&utm_content=linux-forensics" %}

**Expected:** #Find out if it's a disk image using "file" command file disk.img disk.img: Linux rev 1.0 ext4 filesystem data, UUID=59e7a736-9c90-4fab-ae35-1d6a28e5de27 (extents) (64bit) (large files) (huge files) #Check which type of disk image it's img_stat -t evidence.img raw #You can list supported types with img_stat -i list Supported image format types: raw (Single or split raw file (dd)) aff (Advanced Forensic Format) afd (AFF Multiple File) afm (AFF with external metadata) afflib (All AFFLIB image form

### 13. Examples

More examples and info inside the github: https://github.com/snovvcrash/usbrip \ Use Trickest to easily build and automate workflows powered by the world's most advanced community tools.\ Get Access Today: {% embed url="https://trickest.com/?utm_source=hacktricks&utm_medium=banner&utm_campaign=ppc&utm_content=linux-forensics" %}

```bash
usbrip events history #Get USB history of your curent linux machine
usbrip events history --pid 0002 --vid 0e0f --user kali #Search by pid OR vid OR user
#Search for vid and/or pid
usbrip ids download #Downlaod database
usbrip ids search --pid 0002 --vid 0e0f #Search for pid AND vid
```

## Placeholders to review

`LD_LIBRARY_PATH`, `RPM`, `PID`, `AND`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
