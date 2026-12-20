---
id: challenge-anonymize-traffic-with-tor-e0cf5f
name: anonymize traffic with tor
description: First off, find the location of the proxychains configuration file. Assume we found /etc/proxychains.conf then modify this file. We need to remove # in front of dynamic_chains, then comment out the strict_chain line and the random_chain line. In addition, check the proxy_dns is uncommented for avoiding our DNS to be leaked. Add socks4 127.0.0.1 9050 and socks5 127.0.0.1 9050 in the ProxyList section.
category: pwn
triggers: [anonymize traffic with tor, general, unknown, anonymize, traffic, tor]
tools: [nmap, burpsuite, curl, file]
artifacts: [.conf]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-2605516a4b9e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# anonymize traffic with tor

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-2605516a4b9e.json` (`TECH-8E2610884DCE7C27`)
**Source validation:** `imported`

## When to use

- anonymize traffic with tor
- general
- Unknown

## Steps

### 1. 1. Configure Proxychains

First off, find the location of the proxychains configuration file. Assume we found /etc/proxychains.conf then modify this file. We need to remove # in front of dynamic_chains, then comment out the strict_chain line and the random_chain line. In addition, check the proxy_dns is uncommented for avoiding our DNS to be leaked. Add socks4 127.0.0.1 9050 and socks5 127.0.0.1 9050 in the ProxyList section.

```bash
find / -type f -name "*proxychains*" 2>/dev/null
```

**Expected:** [ProxyList] socks4 127.0.0.1 9050 socks5 127.0.0.1 9050

### 2. 1. Configure Proxychains (command 2)

First off, find the location of the proxychains configuration file. Assume we found /etc/proxychains.conf then modify this file. We need to remove # in front of dynamic_chains, then comment out the strict_chain line and the random_chain line. In addition, check the proxy_dns is uncommented for avoiding our DNS to be leaked. Add socks4 127.0.0.1 9050 and socks5 127.0.0.1 9050 in the ProxyList section.

```bash
vim /etc/proxychains
```

**Expected:** [ProxyList] socks4 127.0.0.1 9050 socks5 127.0.0.1 9050

### 3. 1. Configure Proxychains (command 3)

First off, find the location of the proxychains configuration file. Assume we found /etc/proxychains.conf then modify this file. We need to remove # in front of dynamic_chains, then comment out the strict_chain line and the random_chain line. In addition, check the proxy_dns is uncommented for avoiding our DNS to be leaked. Add socks4 127.0.0.1 9050 and socks5 127.0.0.1 9050 in the ProxyList section.

```bash
...

dynamic_chain

...

# strict_chain

...

# random_chain

...

proxy_dns
```

**Expected:** [ProxyList] socks4 127.0.0.1 9050 socks5 127.0.0.1 9050

### 4. 2. Start Tor Service

Before using proxychains, we need to start Tor service.

```bash
systemctl start tor

# Check the status
systemctl status tor
```

### 5. 3. Use Proxychains

Now we can execute arbitrary command with proxychains. Our traffic should be anonymous thanks to Tor. Check Public IP To check our public ip address from command line, run the following command. Proxhchains Bash If we don't want to append proxychains command every time, proxychains bash command eliminates the need to do that.

```bash
# Open Firefox browser.
proxychains firefox dnsleaktest.com

proxychains nmap x.x.x.x
```

### 6. 3. Use Proxychains (command 2)

Now we can execute arbitrary command with proxychains. Our traffic should be anonymous thanks to Tor. Check Public IP To check our public ip address from command line, run the following command. Proxhchains Bash If we don't want to append proxychains command every time, proxychains bash command eliminates the need to do that.

```bash
proxychains curl ifcfg.me
```

### 7. 3. Use Proxychains (command 3)

Now we can execute arbitrary command with proxychains. Our traffic should be anonymous thanks to Tor. Check Public IP To check our public ip address from command line, run the following command. Proxhchains Bash If we don't want to append proxychains command every time, proxychains bash command eliminates the need to do that.

```bash
proxychains bash

# Confirm our public ip
curl ifcfg.me
```

### 8. 5. Stop Tor Service

After using proxychains and Tor, stop the Tor service.

```bash
systemctl stop tor
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
