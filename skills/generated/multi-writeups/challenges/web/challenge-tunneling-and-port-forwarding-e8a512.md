---
id: challenge-tunneling-and-port-forwarding-e8a512
name: Tunneling and Port Forwarding
description: {% hint style="warning" %} ICMP and SYN scans cannot be tunnelled through socks proxies, so we must disable ping discovery (-Pn) and specify TCP scans (-sT) for this to work. {% endhint %}
category: web
triggers: [tunneling and port forwarding, xss, unknown, tunneling, port, forwarding]
tools: [nmap, netcat, socat, python, file, openssl, git, evil-winrm, dig]
artifacts: [.conf]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-ad9e8b19ea49
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Tunneling and Port Forwarding

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-ad9e8b19ea49.json` (`TECH-14B9B87DBAC50D13`)
**Source validation:** `imported`

## When to use

- Tunneling and Port Forwarding
- xss
- Unknown

## Steps

### 1. **Bash**

Host -> Jump -> InternalA -> InternalB

```bash
# On the jump server connect the port 3333 to the 5985
mknod backpipe p;
nc -lvnp 5985 0backpipe

# On InternalA accessible from Jump and can access InternalB
## Expose port 3333 and connect it to the winrm port of InternalB
exec 3<>/dev/tcp/internalB/5985
exec 4<>/dev/tcp/Jump/3333
cat &4 &
cat &3 &

# From the host, you can now access InternalB from the Jump server
evil-winrm -u username -i Jump
```

### 2. **SSH**

SSH graphical connection (X)

```bash
ssh -Y -C @ #-Y is less secure but faster than -X
```

### 3. Local Port2Port

Open new Port in SSH Server --> Other port

```bash
ssh -R 0.0.0.0:10521:127.0.0.1:1521 user@{target_ip} #Local port 1521 accessible in port 10521 from everywhere
```

### 4. Local Port2Port (command 2)

Open new Port in SSH Server --> Other port

```bash
ssh -R 0.0.0.0:10521:{target_ip}:1521 user@{target_ip} #Remote port 1521 accessible in port 10521 from everywhere
```

### 5. Port2hostnet (proxychains)

Local Port --> Compromised host (SSH) --> Wherever

```bash
ssh -f -N -D  @ #All sent to local port will exit through the compromised server (use as proxy)
```

### 6. Reverse Port Forwarding

This is useful to get reverse shells from internal hosts through a DMZ to your host:

```bash
ssh -i dmz_key -R :443:0.0.0.0:7000 root@{target_ip} -vN
# Now you can send a rev to dmz_internal_ip:443 and caputure it in localhost:7000
# Note that port 443 must be open
# Also, remmeber to edit the /etc/ssh/sshd_config file on Ubuntu systems
# and change the line "GatewayPorts no" to "GatewayPorts yes"
# to be able to make ssh listen in non internal interfaces in the victim (443 in this case)
```

### 7. VPN-Tunnel

You need root in both devices (as you are going to create new interfaces) and the sshd config has to allow root login:\ PermitRootLogin yes\ PermitTunnel yes Enable forwarding on the Server side Set a new route on the client side

```bash
ssh root@server -w any:any #This will create Tun interfaces in both devices
ip addr add {target_ip}/32 peer {target_ip} dev tun0 #Client side VPN IP
ifconfig tun0 up #Activate the client side network interface
ip addr add {target_ip}/32 peer {target_ip} dev tun0 #Server side VPN IP
ifconfig tun0 up #Activate the server side network interface
```

**Expected:** route add -net {target_ip}/16 gw {target_ip}

### 8. VPN-Tunnel (command 2)

You need root in both devices (as you are going to create new interfaces) and the sshd config has to allow root login:\ PermitRootLogin yes\ PermitTunnel yes Enable forwarding on the Server side Set a new route on the client side

```bash
echo 1 > /proc/sys/net/ipv4/ip_forward
iptables -t nat -A POSTROUTING -s {target_ip} -o eth0 -j MASQUERADE
```

**Expected:** route add -net {target_ip}/16 gw {target_ip}

### 9. SSHUTTLE

You can tunnel via ssh all the traffic to a subnetwork through a host.\ For example, forwarding all the traffic going to {target_ip}/24

```bash
pip install sshuttle
sshuttle -r user@host {target_ip}/24
```

### 10. SSHUTTLE (command 2)

You can tunnel via ssh all the traffic to a subnetwork through a host.\ For example, forwarding all the traffic going to {target_ip}/24

```bash
sshuttle -D -r user@host {target_ip} 0/0 --ssh-cmd 'ssh -i ./id_rsa'
# -D : Daemon mode
```

### 11. Port2Port

Local port --> Compromised host (active session) --> Third\_box:Port

```bash
# Inside a meterpreter session
portfwd add -l  -p  -r
```

### 12. SOCKS

Another way:

```bash
background# meterpreter session
route add    # (ex: route add {target_ip} {target_ip} 8)
use auxiliary/server/socks_proxy
run #Proxy port 1080 by default
echo "socks4 127.0.0.1 1080" > /etc/proxychains.conf #Proxychains
```

## Placeholders to review

`VPN`, `POSTROUTING`, `MASQUERADE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
