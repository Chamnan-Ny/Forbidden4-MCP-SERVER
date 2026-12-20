# Tunneling and Port Forwarding

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-14B9B87DBAC50D13`
> Repository: shishirsub10/hacktricks
> Original path: generic-methodologies-and-resources/tunneling-and-port-forwarding.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/tunneling-and-port-forwarding.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

{% hint style="warning" %} ICMP and SYN scans cannot be tunnelled through socks proxies, so we must disable ping discovery (-Pn) and specify TCP scans (-sT) for this to work. {% endhint %}

## Concept

{% hint style="warning" %} ICMP and SYN scans cannot be tunnelled through socks proxies, so we must disable ping discovery (-Pn) and specify TCP scans (-sT) for this to work. {% endhint %}

## Objective

Reproduce the documented solution for Tunneling and Port Forwarding and recover the flag.

## Prerequisites

- Install: pip install sshuttle

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Bash
- SSH
- Local Port2Port
- Local Port2Port (command 2)

## Tools

nmap, netcat, socat, python, file, openssl, git, evil-winrm, dig

## Phases

### analysis: **Bash**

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

### analysis: **SSH**

SSH graphical connection (X)

```bash
ssh -Y -C @ #-Y is less secure but faster than -X
```

### analysis: Local Port2Port

Open new Port in SSH Server --> Other port

```bash
ssh -R 0.0.0.0:10521:127.0.0.1:1521 user@{target_ip} #Local port 1521 accessible in port 10521 from everywhere
```

### analysis: Local Port2Port (command 2)

Open new Port in SSH Server --> Other port

```bash
ssh -R 0.0.0.0:10521:{target_ip}:1521 user@{target_ip} #Remote port 1521 accessible in port 10521 from everywhere
```

### analysis: Port2hostnet (proxychains)

Local Port --> Compromised host (SSH) --> Wherever

```bash
ssh -f -N -D  @ #All sent to local port will exit through the compromised server (use as proxy)
```

### analysis: Reverse Port Forwarding

This is useful to get reverse shells from internal hosts through a DMZ to your host:

```bash
ssh -i dmz_key -R :443:0.0.0.0:7000 root@{target_ip} -vN
# Now you can send a rev to dmz_internal_ip:443 and caputure it in localhost:7000
# Note that port 443 must be open
# Also, remmeber to edit the /etc/ssh/sshd_config file on Ubuntu systems
# and change the line "GatewayPorts no" to "GatewayPorts yes"
# to be able to make ssh listen in non internal interfaces in the victim (443 in this case)
```

### analysis: VPN-Tunnel

You need root in both devices (as you are going to create new interfaces) and the sshd config has to allow root login:\ PermitRootLogin yes\ PermitTunnel yes Enable forwarding on the Server side Set a new route on the client side

```bash
ssh root@server -w any:any #This will create Tun interfaces in both devices
ip addr add {target_ip}/32 peer {target_ip} dev tun0 #Client side VPN IP
ifconfig tun0 up #Activate the client side network interface
ip addr add {target_ip}/32 peer {target_ip} dev tun0 #Server side VPN IP
ifconfig tun0 up #Activate the server side network interface
```

**Expected:** route add -net {target_ip}/16 gw {target_ip}

### analysis: VPN-Tunnel (command 2)

You need root in both devices (as you are going to create new interfaces) and the sshd config has to allow root login:\ PermitRootLogin yes\ PermitTunnel yes Enable forwarding on the Server side Set a new route on the client side

```bash
echo 1 > /proc/sys/net/ipv4/ip_forward
iptables -t nat -A POSTROUTING -s {target_ip} -o eth0 -j MASQUERADE
```

**Expected:** route add -net {target_ip}/16 gw {target_ip}

### analysis: SSHUTTLE

You can tunnel via ssh all the traffic to a subnetwork through a host.\ For example, forwarding all the traffic going to {target_ip}/24

```bash
pip install sshuttle
sshuttle -r user@host {target_ip}/24
```

### analysis: SSHUTTLE (command 2)

You can tunnel via ssh all the traffic to a subnetwork through a host.\ For example, forwarding all the traffic going to {target_ip}/24

```bash
sshuttle -D -r user@host {target_ip} 0/0 --ssh-cmd 'ssh -i ./id_rsa'
# -D : Daemon mode
```

### analysis: Port2Port

Local port --> Compromised host (active session) --> Third\_box:Port

```bash
# Inside a meterpreter session
portfwd add -l  -p  -r
```

### analysis: SOCKS

Another way:

```bash
background# meterpreter session
route add    # (ex: route add {target_ip} {target_ip} 8)
use auxiliary/server/socks_proxy
run #Proxy port 1080 by default
echo "socks4 127.0.0.1 1080" > /etc/proxychains.conf #Proxychains
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `generic-methodologies-and-resources/tunneling-and-port-forwarding.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/tunneling-and-port-forwarding.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
