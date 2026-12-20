# Pentesting Network

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D1E90D563D967778`
> Repository: shishirsub10/hacktricks
> Original path: generic-methodologies-and-resources/pentesting-network/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/pentesting-network/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

This is going to be a brief section about how to find IPs responding from the Internet.\ In this situation you have some scope of IPs (maybe even several ranges) and you just to find which IPs are responding.

## Concept

This is going to be a brief section about how to find IPs responding from the Internet.\ In this situation you have some scope of IPs (maybe even several ranges) and you just to find which IPs are responding.

## Objective

Reproduce the documented solution for Pentesting Network and recover the flag.

## Prerequisites

- Install: apt-get install yersinia #Installation; sudo apt install kali-linux-large #Another way to install it in Kali; apt-get install dnsmasqecho "addn-hosts=dnsmasq.hosts" > dnsmasq.conf #Create dnsmasq.confecho "127.0.0.1 domain.example.com" > dnsmasq.hosts #Domains in dnsmasq.hosts will be the domains resolved by the Dsudo dnsmasq -C dnsmasq.conf --no-daemon

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ICMP
- TCP Port Discovery
- HTTP Port Discovery
- UDP Port Discovery

## Tools

nmap, sqlmap, netcat, socat, python, file, wireshark, tcpdump, john, openssl, git, responder, dig

## Phases

### analysis: ICMP

This is the easiest and fastest way to discover if a host is up or not.\ You could try to send some ICMP packets and expect responses. The easiest way is just sending an echo request and expect from the response. You can do that using a simple pingor using fpingfor ranges.\ You could also use nmap to send other types of ICMP packets (this will avoid filters to common ICMP echo request-response).

```bash
ping -c 1 {target_ip}    # 1 echo request to a host
fping -g {target_ip}/24  # Send echo requests to ranges
nmap -PE -PM -PP -sn -n {target_ip}/24 #Send echo, timestamp requests and subnet mask requests
```

### recon: TCP Port Discovery

It's very common to find that all kind of ICMP packets are being filtered. Then, all you can do to check if a host is up is try to find open ports. Each host has 65535 ports, so, if you have a "big" scope you cannot test if each port of each host is open or not, that will take too much time.\ Then, what you need is a fast port scanner (masscan) and a list of the ports more used: You could also perform this step with nmap, but it slower and somewhat nmaphas problems identifying hosts up.

```bash
#Using masscan to scan top20ports of nmap in a /24 range (less than 5min)
masscan -p20,21-23,25,53,80,110,111,135,139,143,443,445,993,995,1723,3306,3389,5900,8080 {target_ip}/24
```

### recon: HTTP Port Discovery

This is just a TCP port discovery useful when you want to focus on discovering HTTP services:

```bash
masscan -p80,443,8000-8100,8443 {target_ip}/24
```

### recon: UDP Port Discovery

You could also try to check for some UDP port open to decide if you should pay more attention to a host. As UDP services usually don't respond with any data to a regular empty UDP probe packet it is difficult to say if a port is being filtered or open. The easiest way to decide this is to send a packet related to the running service, and as you don't know which service is running, you should try the most probable based on the port number: The nmap line proposed before will test the top 1000 UDP

```bash
nmap -sU -sV --version-intensity 0 -F -n {target_ip}/24
# The -sV will make nmap test each possible known UDP service packet
# The "--version-intensity 0" will make nmap only test the most probable
```

### analysis: Passive

You can use these tools to passively discover hosts inside a connected network:

```bash
netdiscover -p
p0f -i eth0 -p -o /tmp/p0f.log
# Bettercap
net.recon on/off #Read local ARP cache periodically
net.show
set net.show.meta true #more info
```

### analysis: Active

Note that the techniques commented in _Discovering hosts from the outside_ (_TCP/HTTP/UDP/SCTP Port Discovery_) can be also applied here.\ But, as you are in the same network as the other hosts, you can do more things:

```bash
#ARP discovery
nmap -sn  #ARP Requests (Discover IPs)
netdiscover -r  #ARP requests (Discover IPs)

#NBT discovery
nbtscan -r {target_ip}/24 #Search in Domain

# Bettercap
net.probe on/off #Discover hosts on current subnet by probing with ARP, mDNS, NBNS, UPNP, and/or WSD
set net.probe.mdns true/false #Enable mDNS discovery probes (default=true)
set net.probe.nbns true/false #Enable NetBIOS name service discovery probes (default=true)
set net.probe.upnp true/false #Enable UPNP discovery probes (default=true)
set net.probe.wsd true/false #Enable WSD discovery probes (default=true)
set net.probe.throttle 10 #10ms between probes sent (default=10)

#IPv6
alive6  # Send a pingv6 to multicast.
```

### analysis: **Wake On Lan**

Wake On Lan is used to turn on computers through a network message. The magic packet used to turn on the computer is only a packet where a MAC Dst is provided and then it is repeated 16 times inside the same paket.\ Then this kind of packets are usually sent in an ethernet 0x0842 or in a UDP packet to port 9.\ If no \[MAC] is provided, the packet is sent to broadcast ethernet (and the broadcast MAC will be the one being repeated).

```bash
# Bettercap (if no [MAC] is specificed ff:ff:ff:ff:ff:ff will be used/entire broadcast domain)
wol.eth [MAC] #Send a WOL as a raw ethernet packet of type 0x0847
wol.udp [MAC] #Send a WOL as an IPv4 broadcast packet to UDP port 9
```

### analysis: TCP

Open port: _SYN --> SYN/ACK --> RST_ Closed port: _SYN --> RST/ACK_ Filtered port: _SYN --> \[NO RESPONSE]_ Filtered port: _SYN --> ICMP message_

```bash
# Nmap fast scan for the most 1000tcp ports used
nmap -sV -sC -O -T4 -n -Pn -oA fastscan 
# Nmap fast scan for all the ports
nmap -sV -sC -O -T4 -n -Pn -p- -oA fullfastscan 
# Nmap fast scan for all the ports slower to avoid failures due to -T4
nmap -sV -sC -O -p- -n -Pn -oA fullscan 

#Bettercap Scan
syn.scan {target_ip}/24 1 10000 #Ports 1-10000
```

### analysis: UDP

There are 2 options to scan an UDP port: Send a UDP packet and check for the response _ICMP unreachable_ if the port is closed (in several cases ICMP will be filtered so you won't receive any information inf the port is close or open). Send a formatted datagrams to elicit a response from a service (e.g., DNS, DHCP, TFTP, and others, as listed in _nmap-payloads_). If you receive a response, then, the port is open. Nmap will mix both options using "-sV" (UDP scans are very slow), but notice that U

```bash
# Check if any of the most common udp services is running
udp-proto-scanner.pl 
# Nmap fast check if any of the 100 most common UDP services is running
nmap -sU -sV --version-intensity 0 -n -F -T4 
# Nmap check if any of the 100 most common UDP services is running and launch defaults scripts
nmap -sU -sV -sC -n -F -T4 
# Nmap "fast" top 1000 UDP ports
nmap -sU -sV --version-intensity 0 -n -T4 
# You could use nmap to test all the UDP ports, but that will take a lot of time
```

### recon: SCTP Scan

SCTP (Stream Control Transmission Protocol) is designed to be used alongside TCP (Transmission Control Protocol) and UDP (User Datagram Protocol). Its main purpose is to facilitate the transport of telephony data over IP networks, mirroring many of the reliability features found in Signaling System 7 (SS7). SCTP is a core component of the SIGTRAN protocol family, which aims to transport SS7 signals over IP networks. The support for SCTP is provided by various operating systems, such as IBM AIX,

```bash
# Nmap fast SCTP scan
nmap -T4 -sY -n -oA SCTFastScan 
# Nmap all SCTP scan
nmap -T4 -p- -sY -sV -sC -F -n -oA SCTAllScan
```

### analysis: Revealing Internal IP Addresses

Misconfigured routers, firewalls, and network devices sometimes respond to network probes using nonpublic source addresses. tcpdump can be utilized to identify packets received from private addresses during testing. Specifically, on Kali Linux, packets can be captured on the eth2 interface, which is accessible from the public Internet. It's important to note that if your setup is behind a NAT or a Firewall, such packets are likely to be filtered out.

```bash
tcpdump –nt -i eth2 src net 10 or 172.16/12 or 192.168/16
tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
listening on eth2, link-type EN10MB (Ethernet), capture size 65535 bytes
IP {target_ip} > {target_ip}: ICMP echo reply, id 25804, seq 1582, length 64
IP {target_ip} > {target_ip}: ICMP echo reply, id 25804, seq 1586, length 64
```

### exfiltration: TCPDump

One can, also, capture packets from a remote machine over an SSH session with Wireshark as the GUI in realtime.

```bash
sudo tcpdump -i  udp port 53 #Listen to DNS request to discover what is searching the host
tcpdump -i  icmp #Listen to icmp packets
sudo bash -c "sudo nohup tcpdump -i eth0 -G 300 -w \"/tmp/dump-%m-%d-%H-%M-%S-%s.pcap\" -W 50 'tcp and (port 80 or port 443)' &"
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `generic-methodologies-and-resources/pentesting-network/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/pentesting-network/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
