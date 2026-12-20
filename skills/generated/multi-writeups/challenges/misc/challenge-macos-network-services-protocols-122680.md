---
id: challenge-macos-network-services-protocols-122680
name: macOS Network Services & Protocols
description: These are the common macOS services to access them remotely.\ You can enable/disable these services in System Settings --> Sharing VNC, known as “Screen Sharing” (tcp:5900) SSH, called “Remote Login” (tcp:22) Apple Remote Desktop (ARD), or “Remote Management” (tcp:3283, tcp:5900) AppleEvent, known as “Remote Apple Event” (tcp:3031) Check if any is enabled running:
category: misc
triggers: [macos network services protocols, encoding, unknown, macos, network, services, protocols]
tools: [nmap, python, hydra]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-bd701c18ad72
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# macOS Network Services & Protocols

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-bd701c18ad72.json` (`TECH-026EE23692A64AC9`)
**Source validation:** `imported`

## When to use

- macOS Network Services & Protocols
- encoding
- Unknown

## Steps

### 1. Remote Access Services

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

### 2. Pentesting ARD

Apple Remote Desktop (ARD) is an enhanced version of Virtual Network Computing (VNC) tailored for macOS, offering additional features. A notable vulnerability in ARD is its authentication method for the control screen password, which only uses the first 8 characters of the password, making it prone to brute force attacks with tools like Hydra or GoRedShell, as there are no default rate limits. Vulnerable instances can be identified using nmap's vnc-info script. Services supporting VNC Authentica

```bash
sudo /System/Library/CoreServices/RemoteManagement/ARDAgent.app/Contents/Resources/kickstart -activate -configure -allowAccessFor -allUsers -privs -all -clientopts -setmenuextra -menuextra yes
```

### 3. Searching for SSH Services

To search for SSH services on the network, the following command is used: This command initiates browsing for _ssh._tcp services and outputs details such as timestamp, flags, interface, domain, service type, and instance name.

```bash
dns-sd -B _ssh._tcp
```

**Expected:** outputs details such as timestamp, flags, interface, domain, service type, and instance name.

### 4. Advertising an HTTP Service

To advertise an HTTP service, you can use: This command registers an HTTP service named "Index" on port 80 with a path of /index.html. To then search for HTTP services on the network: When a service starts, it announces its availability to all devices on the subnet by multicasting its presence. Devices interested in these services don't need to send requests but simply listen for these announcements. For a more user-friendly interface, the Discovery - DNS-SD Browser app available on the Apple Ap

```bash
dns-sd -R "Index" _http._tcp . 80 path=/index.html
```

### 5. Advertising an HTTP Service (command 2)

To advertise an HTTP service, you can use: This command registers an HTTP service named "Index" on port 80 with a path of /index.html. To then search for HTTP services on the network: When a service starts, it announces its availability to all devices on the subnet by multicasting its presence. Devices interested in these services don't need to send requests but simply listen for these announcements. For a more user-friendly interface, the Discovery - DNS-SD Browser app available on the Apple Ap

```bash
dns-sd -B _http._tcp
```

### 6. Advertising an HTTP Service (command 3)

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

### 7. Disabling Bonjour

If there are concerns about security or other reasons to disable Bonjour, it can be turned off using the following command:

```bash
sudo launchctl unload -w /System/Library/LaunchDaemons/com.apple.mDNSResponder.plist
```

## Placeholders to review

`LISTEN`, `OFF`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
