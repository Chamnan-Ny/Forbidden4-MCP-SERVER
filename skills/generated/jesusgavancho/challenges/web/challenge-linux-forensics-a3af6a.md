---
id: challenge-linux-forensics-a3af6a
name: Linux Forensics
description: After completing this room, we will have learned: An introduction to Linux and its different flavors. Finding OS, account, and system information on a Linux machine Finding information about running processes, executed processes, and processes that are scheduled to run Finding system log files and identifying information from them Common third-party applications used in Linux and their logs
category: web
triggers: [linux forensics, path_traversal, unknown, linux, forensics]
tools: [strings, file]
artifacts: [.log]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-4fe114a9149e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Linux Forensics

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-4fe114a9149e.json` (`TECH-AFEE83C5AD319108`)
**Source validation:** `imported`

## When to use

- Linux Forensics
- path_traversal
- Unknown

## Steps

### 1. OS release information

To find the OS release information, we can use the cat utility to read the file located at /etc/os-release.To know more about the cat utility, you can read its man page. man cat The below terminal shows the OS release information. OS release Documented artifact: user@machine$ cat /etc/os-release NAME="Ubuntu" VERSION="20.04.1 LTS (Focal Fossa)" ID=ubuntu ID_LIKE=debian PRETTY_NAME="Ubuntu 20.04.1 LTS" VERSION_ID="20.04" HOME_URL="https://www.ubuntu.com/" SUPPORT_URL="https://help.ubuntu.com/" BUG_REPORT_URL="https://bugs.launchpad.net/ubuntu/" PRIVACY_POLICY_URL="https://www.ubuntu.com/legal/terms-and-policies/privacy-policy" VERSION_CODENAME=focal UBUNTU_CODENAME=focal

**Expected:** shows the OS release information.

### 2. User accounts

The /etc/passwd file contains information about the user accounts that exist on a Linux system. We can use the cat utility to read this file. The output contains 7 colon-separated fields, describing username, password information, user id (uid), group id (gid), description, home directory information, and the default shell that executes when the user logs in. It can be noticed that just like Windows, the user-created user accounts have uids 1000 or above. You can use the following command to mak Documented artifact: user@machine$cat /etc/passwd| column -t -s : root x 0 0 root /root /bin/bash daemon x 1 1 daemon /usr/sbin /usr/sbin/nologin bin x 2 2 bin /bin /usr/sbin/nologin sys x 3 3 sys /dev /usr/sbin/nologin sync x 4 65534 sync /bin /bin/sync games x 5 60 games /usr/games /usr/sbin/nologin . . . . . ubuntu x 1000 1000 Ubuntu /home/ubuntu /bin/bash pulse x 123 130 PulseAudio daemon,,, /var/run/pulse /usr/sbin/nologin tr

**Expected:** output contains 7 colon-separated fields, describing username, password information, user id (uid), group id (gid), description, home directory information, and the default shell that executes when the user logs in.

### 3. Group Information

The /etc/group file contains information about the different user groups present on the host. It can be read using the cat utility. Group information We can see that the user ubuntu belongs to the adm group, which has a password stored in the /etc/shadow file, signified by the x character. The gid is 4, and the group contains 2 users, Syslog, and ubuntu.

**Expected:** user@machine$ cat /etc/group root:x:0: daemon:x:1: bin:x:2: sys:x:3: adm:x:4:syslog,ubuntu tty:x:5:syslog

### 4. Sudoers List

A Linux host allows only those users to elevate privileges to sudo, which are present in the Sudoers list. This list is stored in the file /etc/sudoers and can be read using the cat utility. You will need to elevate privileges to access this file. Sudoers list

```bash
user@machine$ sudo cat /etc/sudoers
#
# This file MUST be edited with the 'visudo' command as root.
#
# Please consider adding local content in /etc/sudoers.d/ instead of
# directly modifying this file.
#
# See the man page for details on how to write a sudoers file.
#
Defaults	env_reset
Defaults	mail_badpass
Defaults	secure_path="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/snap/bin"

# Host alias specification

# User alias specification

# Cmnd alias specification

# User privilege specification
root	ALL=(ALL:ALL) ALL

# Members of the admin group may gain root privileges
%admin ALL=(ALL) ALL

# Allow members of group sudo to execute any command
%sudo	ALL=(ALL:ALL) ALL

# See sudoers(5) for more information on "#include" directives:

#includedir /etc/sudoers.d
```

### 5. Login information

In the /var/log directory, we can find log files of all kinds including wtmp and btmp. The btmp file saves information about failed logins, while the wtmp keeps historical data of logins. These files are not regular text files that can be read using cat, less or vim; instead, they are binary files, which have to be read using the last utility. You can learn more about the last utility by reading its man page. man last The following terminal shows the contents of wtmp being read using the last ut Documented artifact: user@machine$ sudo last -f /var/log/wtmp reboot system boot 5.4.0-1029-aws Tue Mar 29 17:28 still running reboot system boot 5.4.0-1029-aws Tue Mar 29 04:46 - 15:52 (11:05) reboot system boot 5.4.0-1029-aws Mon Mar 28 01:35 - 01:51 (1+00:16) wtmp begins Mon Mar 28 01:35:10 2022

**Expected:** shows the contents of wtmp being read using the last utility.

### 6. Authentication logs

Every user that authenticates on a Linux host is logged in the auth log. The auth log is a file placed in the location /var/log/auth.log. It can be read using the cat utility, however, given the size of the file, we can use tail, head, more or less utilities to make it easier to read. Auth logs In the above log file, we can see that the user ubuntu elevated privileges on Mar 29 17:49:52 using sudo to run the command cat /etc/sudoers. We can see the subsequent session opened and closed events for Documented artifact: user@machine$ cat /var/log/auth.log |tail Mar 29 17:28:48 tryhackme gnome-keyring-daemon[989]: The PKCS#11 component was already initialized Mar 29 17:28:48 tryhackme gnome-keyring-daemon[989]: The SSH agent was already initialized Mar 29 17:28:49 tryhackme polkitd(authority=local): Registered Authentication Agent for unix-session:2 (system bus name :1.73 [/usr/lib/x86_64-linux-gnu/polkit-mate/polkit-mate-authentication-agent-1], object path /org/mate/PolicyKit1/Authenticat

**Expected:** ubuntu@Linux4n6:~$ cat /etc/group | grep audio audio:x:29:ubuntu,pulse

### 7. Authentication logs (command 2)

Every user that authenticates on a Linux host is logged in the auth log. The auth log is a file placed in the location /var/log/auth.log. It can be read using the cat utility, however, given the size of the file, we can use tail, head, more or less utilities to make it easier to read. Auth logs In the above log file, we can see that the user ubuntu elevated privileges on Mar 29 17:49:52 using sudo to run the command cat /etc/sudoers. We can see the subsequent session opened and closed events for Documented artifact: ubuntu@Linux4n6:~$ tail /etc/passwd | column -t -s : cups-pk-helper x 121 127 user for cups-pk-helper service,,, /home/cups-pk-helper /usr/sbin/nologin geoclue x 122 128 /var/lib/geoclue /usr/sbin/nologin pulse x 123 130 PulseAudio daemon,,, /var/run/pulse /usr/sbin/nologin speech-dispatcher x 124 29 Speech Dispatcher,,, /run/speech-dispatcher /bin/false saned x 125 132 /var/lib/saned /usr/sbin/nologin nm-openvpn x 126 133 NetworkManager OpenVPN,,, /var/lib/openvpn/chroot /

**Expected:** ubuntu@Linux4n6:~$ cat /etc/group | grep audio audio:x:29:ubuntu,pulse

### 8. Authentication logs (command 3)

Every user that authenticates on a Linux host is logged in the auth log. The auth log is a file placed in the location /var/log/auth.log. It can be read using the cat utility, however, given the size of the file, we can use tail, head, more or less utilities to make it easier to read. Auth logs In the above log file, we can see that the user ubuntu elevated privileges on Mar 29 17:49:52 using sudo to run the command cat /etc/sudoers. We can see the subsequent session opened and closed events for Documented artifact: ubuntu@Linux4n6:~$ sudo last -f /var/log/wtmp reboot system boot 5.4.0-1029-aws Fri Dec 16 21:51 still running reboot system boot 5.4.0-1029-aws Sun Apr 17 21:00 still running reboot system boot 5.4.0-1029-aws Sun Apr 17 20:50 - 21:00 (00:10) reboot system boot 5.4.0-1029-aws Sun Apr 17 09:40 - 09:43 (00:03) reboot system boot 5.4.0-1029-aws Sun Apr 17 05:01 - 09:23 (04:22) reboot system boot 5.4.0-1029-aws Sat Apr 16 22:51 - 23:10 (00:18) reboot system boot 5.4.0-1029-aws 

**Expected:** ubuntu@Linux4n6:~$ cat /etc/group | grep audio audio:x:29:ubuntu,pulse

### 9. Hostname

The hostname is stored in the /etc/hostname file on a Linux Host. It can be accessed using the cat utility. Hostname Documented artifact: user@machine$ cat /etc/hostname tryhackme

### 10. Timezone

Timezone information is a significant piece of information that gives an indicator of the general location of the device or the time window it might be used in. Timezone information can be found at the location/etc/timezone and it can be read using the cat utility. Timezone Documented artifact: user@machine$ cat /etc/timezone Etc/UTC

### 11. Network Configuration

To find information about the network interfaces, we can cat the /etc/network/interfaces file. The output on your machine might be different from the one shown here, depending on your configuration. Network interfaces Similarly, to find information about the MAC and IP addresses of the different interfaces, we can use the ip utility. To learn more about the ip utility, we can see its man page. man ip The below terminal shows the usage of the ip utility. Note that this will only be helpful on a l Documented artifact: user@machine$ cat /etc/network/interfaces # This file describes the network interfaces available on your system # and how to activate them. For more information, see interfaces(5). source /etc/network/interfaces.d/* # The loopback network interface auto lo iface lo inet loopback auto eth0 iface eth0 inet dhcp

**Expected:** output on your machine might be different from the one shown here, depending on your configuration.

### 12. Network Configuration (command 2)

To find information about the network interfaces, we can cat the /etc/network/interfaces file. The output on your machine might be different from the one shown here, depending on your configuration. Network interfaces Similarly, to find information about the MAC and IP addresses of the different interfaces, we can use the ip utility. To learn more about the ip utility, we can see its man page. man ip The below terminal shows the usage of the ip utility. Note that this will only be helpful on a l Documented artifact: user@machine$ ip address show 1: lo: mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000 link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00 inet 127.0.0.1/8 scope host lo valid_lft forever preferred_lft forever inet6 ::1/128 scope host valid_lft forever preferred_lft forever 2: eth0: mtu 9001 qdisc mq state UP group default qlen 1000 link/ether 02:20:61:f1:3c:e9 brd ff:ff:ff:ff:ff:ff inet {target_ip}/16 brd {target_ip} scope global dynamic eth0 valid_lft 2522se

**Expected:** output on your machine might be different from the one shown here, depending on your configuration.

## Placeholders to review

`MUST`, `ALL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
