# macOS Network Services & Protocols

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-026EE23692A64AC9`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-protocols.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-protocols.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

These are the common macOS services to access them remotely.\ You can enable/disable these services in System Settings --> Sharing VNC, known as “Screen Sharing” (tcp:5900) SSH, called “Remote Login” (tcp:22) Apple Remote Desktop (ARD), or “Remote Management” (tcp:3283, tcp:5900) AppleEvent, known as “Remote Apple Event” (tcp:3031) Check if any is enabled running:

## Concept

These are the common macOS services to access them remotely.\ You can enable/disable these services in System Settings --> Sharing VNC, known as “Screen Sharing” (tcp:5900) SSH, called “Remote Login” (tcp:22) Apple Remote Desktop (ARD), or “Remote Management” (tcp:3283, tcp:5900) AppleEvent, known as “Remote Apple Event” (tcp:3031) Check if any is enabled running:

## Objective

Reproduce the documented solution for macOS Network Services & Protocols and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Remote Access Services
- Pentesting ARD
- Searching for SSH Services
- Advertising an HTTP Service

## Tools

nmap, python, hydra

## Phases

### analysis: Remote Access Services

These are the common macOS services to access them remotely.\ You can enable/disable these services in System Settings --> Sharing VNC, known as “Screen Sharing” (tcp:5900) SSH, called “Remote Login” (tcp:22) Apple Remote Desktop (ARD), or “Remote Management” (tcp:3283, tcp:5900) AppleEvent, known as “Remote Apple Event” (tcp:3031) Check if any is enabled running:

```bash
rmMgmt=$(netstat -na | grep LISTEN | grep tcp46 | grep "*.3283" | wc -l);
scrShrng=$(netstat -na | grep LISTEN | egrep 'tcp4|tcp6' | grep "*.5900" | wc -l);
flShrng=$(netstat -na | grep LISTEN | egrep 'tcp4|tcp6' | egrep "\*.88|\*.445|\*.548" | wc -l);
rLgn=$(netstat -na | grep LISTEN | egrep 'tcp4|tcp6' | grep "*.22" | wc -l);
rAE=$(netstat -na | grep LISTEN | egrep 'tcp4|tcp6' | grep "*.3031" | wc -l);
bmM=$(netstat -na | grep LISTEN | egrep 'tcp4|tcp6' | grep "*.4488" | wc -l);
printf "\nThe following services are OFF if '0', or ON otherwise:\nScreen Sharing: %s\nFile Sharing: %s\nRemote Login: %s\nRemote Mgmt: %s\nRemote Apple Events: %s\nBack to My Mac: %s\n\n" "$scrShrng" "$flShrng" "$rLgn" "$rmMgmt" "$rAE" "$bmM";
```

### analysis: Pentesting ARD

Apple Remote Desktop (ARD) is an enhanced version of Virtual Network Computing (VNC) tailored for macOS, offering additional features. A notable vulnerability in ARD is its authentication method for the control screen password, which only uses the first 8 characters of the password, making it prone to brute force attacks with tools like Hydra or GoRedShell, as there are no default rate limits. Vulnerable instances can be identified using nmap's vnc-info script. Services supporting VNC Authentica

```bash
sudo /System/Library/CoreServices/RemoteManagement/ARDAgent.app/Contents/Resources/kickstart -activate -configure -allowAccessFor -allUsers -privs -all -clientopts -setmenuextra -menuextra yes
```

### analysis: Searching for SSH Services

To search for SSH services on the network, the following command is used: This command initiates browsing for _ssh._tcp services and outputs details such as timestamp, flags, interface, domain, service type, and instance name.

```bash
dns-sd -B _ssh._tcp
```

**Expected:** outputs details such as timestamp, flags, interface, domain, service type, and instance name.

### analysis: Advertising an HTTP Service

To advertise an HTTP service, you can use: This command registers an HTTP service named "Index" on port 80 with a path of /index.html. To then search for HTTP services on the network: When a service starts, it announces its availability to all devices on the subnet by multicasting its presence. Devices interested in these services don't need to send requests but simply listen for these announcements. For a more user-friendly interface, the Discovery - DNS-SD Browser app available on the Apple Ap

```bash
dns-sd -R "Index" _http._tcp . 80 path=/index.html
```

### analysis: Advertising an HTTP Service (command 2)

To advertise an HTTP service, you can use: This command registers an HTTP service named "Index" on port 80 with a path of /index.html. To then search for HTTP services on the network: When a service starts, it announces its availability to all devices on the subnet by multicasting its presence. Devices interested in these services don't need to send requests but simply listen for these announcements. For a more user-friendly interface, the Discovery - DNS-SD Browser app available on the Apple Ap

```bash
dns-sd -B _http._tcp
```

### analysis: Advertising an HTTP Service (command 3)

To advertise an HTTP service, you can use: This command registers an HTTP service named "Index" on port 80 with a path of /index.html. To then search for HTTP services on the network: When a service starts, it announces its availability to all devices on the subnet by multicasting its presence. Devices interested in these services don't need to send requests but simply listen for these announcements. For a more user-friendly interface, the Discovery - DNS-SD Browser app available on the Apple Ap

```python
from zeroconf import ServiceBrowser, Zeroconf

class MyListener:

    def remove_service(self, zeroconf, type, name):
        print("Service %s removed" % (name,))

    def add_service(self, zeroconf, type, name):
        info = zeroconf.get_service_info(type, name)
        print("Service %s added, service info: %s" % (name, info))

zeroconf = Zeroconf()
listener = MyListener()
browser = ServiceBrowser(zeroconf, "_http._tcp.local.", listener)
try:
    input("Press enter to exit...\n\n")
finally:
    zeroconf.close()
```

### analysis: Disabling Bonjour

If there are concerns about security or other reasons to disable Bonjour, it can be turned off using the following command:

```bash
sudo launchctl unload -w /System/Library/LaunchDaemons/com.apple.mDNSResponder.plist
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-protocols.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-protocols.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
