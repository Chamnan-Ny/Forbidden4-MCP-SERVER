---
id: challenge-virtualbox-settings-for-nat-network-and-port-forwarding-e73e4c
name: virtualbox settings for nat network and port forwarding
description: 1. Open network settings in Tools menu. 2. In General Options tab, fill each field as below. Regarding IPv4 Prefix field, we can see the IP address of local network by ip config command in Windows, or ip addr command inLinux. Here is the example. Name: MyNetwork IPv4 Prefix: 10.x.x.x/24 or 192.168.x..x/24 Then uncheck Enable DHCP to set static ip address. 3. In Port Forwarding tab, set ip/port for each guest OS. Here is the example. Name: Guest 1 Protocol: TCP Host IP: (empty) Host Port: 9999 (note that this value must not duplicate the other Host Port in other guest OS line) Guest IP: {target
category: pwn
triggers: [virtualbox settings for nat network and port forwarding, general, unknown, virtualbox, settings, nat, network, port, forwarding]
tools: [curl, python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-9dfac7b02238
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# virtualbox settings for nat network and port forwarding

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-9dfac7b02238.json` (`TECH-690D92AB1BD227A5`)
**Source validation:** `imported`

## When to use

- virtualbox settings for nat network and port forwarding
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
# In guest OS, start web server on port 1234.
python3 -m http.server 1234

# In host OS, we can access to the web server on local port 9999.
curl http://localhost:9999
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
# In guest OS, start SSH server on port 1234.
sudo vim /etc/ssh/sshd_config # edit port number to 1234 from the default port 22.
sudo systemctl start ssh

# In host OS, we can connect SSH on local port 9999
ssh parrot@localhost -p 9999
```

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
# In host OS, start web server on arbitrary port
python3 -m http.server 8000

# In guest OS, we can access to the web server by specifying the second ip address (x.x.x.2) in local network.
curl http://{target_ip}:8000
```

## Placeholders to review

`SSH`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
