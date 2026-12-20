# scrambled-bytes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A3229382C2F7D9C3`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF_redpwn/scrambled-bytes.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF_redpwn/scrambled-bytes.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** 

## Description

I sent my secret flag over the wires, but the bytes got all mixed up! A network capture and the following script were attached:

## Concept

I sent my secret flag over the wires, but the bytes got all mixed up! A network capture and the following script were attached:

## Objective

Reproduce the documented solution for scrambled-bytes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file, tshark

## Phases

### exploitation: Solution

From the script we see that some payload is read from a file, randomly shuffled, and then XORed with a random value and sent with a random source port to some known destination. We obviously need to recover the payload using the network capture. Let's take a look at the packets in the network capture. We can search for UDP packets with a data length of 1: This is just a subset of the results, but according to what we see we can be fairly sure that the packets we are looking for are sent from (17

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/scrambled-bytes]
└─$ tshark -r ./capture.pcapng -Y "udp && data.len==1" | tail
10926 83.266506563   {target_ip} → {target_ip}   UDP 43 17207 → 56742 Len=1
10927 83.314105386   {target_ip} → {target_ip}   UDP 43 51423 → 56742 Len=1
10928 83.362080970   {target_ip} → {target_ip}   UDP 43 7689 → 56742 Len=1
10929 83.398016166   {target_ip} → {target_ip}   UDP 43 10149 → 56742 Len=1
10930 83.434074029   {target_ip} → {target_ip}   UDP 43 43851 → 56742 Len=1
10931 83.470284116   {target_ip} → {target_ip}   UDP 43 26482 → 56742 Len=1
10932 83.510271119   {target_ip} → {target_ip}   UDP 43 32839 → 56742 Len=1
10933 83.542154486   {target_ip} → {target_ip}   UDP 43 27300 → 56742 Len=1
10934 83.542199430   {target_ip} → {target_ip}   ICMP 71 Destination unreachable (Port unreachable)
10935 83.574211122   {target_ip} → {target_ip}   UDP 43 15891 → 56742 Len=1
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/scrambled-bytes]
└─$ python3 solve.py
1992
...
┌──(user@kali)-[/media/sf_CTFs/pico/scrambled-bytes]
└─$ tshark -r ./capture.pcapng -Y "frame.number == 1921" -V -t e
Frame 1921: 43 bytes on wire (344 bits), 43 bytes captured (344 bits) on interface docker0, id 0
    Interface id: 0 (docker0)
        Interface name: docker0
    Encapsulation type: Ethernet (1)
    Arrival Time: Feb 23, 2021 03:44:10.913789387 IST
    [Time shift for this packet: 0.000000000 seconds]
    Epoch Time: 1614044650.913789387 seconds
    [Time delta from previous captured frame: 0.015624605 seconds]
    [Time delta from previous displayed frame: 0.000000000 seconds]
    [Time since reference or first frame: 3.514431477 seconds]
    Frame Number: 1921
    Frame Length: 43 bytes (344 bits)
    Capture Length: 43 bytes (344 bits)
    [Frame is marked: False]
    [Frame is ignored: False]
    [Protocols in frame: eth:ethertype:ip:udp:data]
Ethernet II, Src: 02:42:ac:11:00:02 (02:42:ac:11:00:02), Dst: 02:42:ac:11:00:03 (02:42:ac:11:00:03)
    Destination: 02:42:
...
Arrival Time: Feb 23, 2021 03:44:10.913789387 IST
    [Time shift for this packet: 0.000000000 seconds]
    Epoc

### exploitation: Solution (command 2)

From the script we see that some payload is read from a file, randomly shuffled, and then XORed with a random value and sent with a random source port to some known destination. We obviously need to recover the payload using the network capture. Let's take a look at the packets in the network capture. We can search for UDP packets with a data length of 1: This is just a subset of the results, but according to what we see we can be fairly sure that the packets we are looking for are sent from (17

```python
from scapy.all import *
from collections import namedtuple

packets = rdpcap('capture.pcapng')

Packet = namedtuple("Packet", "src_port payload")

payload_packets = []

for packet in packets:
    if not packet.haslayer(IP):
        continue
    if not packet.haslayer(UDP):
        continue
    if not packet[IP].src == "{target_ip}":
        continue
    if not packet[IP].dst == "{target_ip}":
        continue
    if not packet[UDP].dport == 56742:
        continue
    if not len(packet[UDP].payload) == 1:
        continue

    payload_packets.append(Packet(packet[UDP].sport, bytes(packet[UDP].payload)))

print(len(payload_packets))
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/scrambled-bytes]
└─$ python3 solve.py
1992
...
┌──(user@kali)-[/media/sf_CTFs/pico/scrambled-bytes]
└─$ tshark -r ./capture.pcapng -Y "frame.number == 1921" -V -t e
Frame 1921: 43 bytes on wire (344 bits), 43 bytes captured (344 bits) on interface docker0, id 0
    Interface id: 0 (docker0)
        Interface name: docker0
    Encapsulation type: Ethernet (1)
    Arrival Time: Feb 23, 2021 03:44:10.913789387 IST
    [Time shift for this packet: 0.000000000 seconds]
    Epoch Time: 1614044650.913789387 seconds
    [Time delta from previous captured frame: 0.015624605 seconds]
    [Time delta from previous displayed frame: 0.000000000 seconds]
    [Time since reference or first frame: 3.514431477 seconds]
    Frame Number: 1921
    Frame Length: 43 bytes (344 bits)
    Capture Length: 43 bytes (344 bits)
    [Frame is marked: False]
    [Frame is ignored: False]
    [Protocols in frame: eth:ethertype:ip:udp:data]
Ethernet II, Src: 02:42:ac:11:00:02 (02:42:ac:11:00:02), Dst: 02:42:ac:11:00:03 (02:42:ac:11:00:03)
    Destination: 02:42:
...
Arrival Time: Feb 23, 2021 03:44:10.913789387 IST
    [Time shift for this packet: 0.000000000 seconds]
    Epoc

### exploitation: Solution (command 3)

From the script we see that some payload is read from a file, randomly shuffled, and then XORed with a random value and sent with a random source port to some known destination. We obviously need to recover the payload using the network capture. Let's take a look at the packets in the network capture. We can search for UDP packets with a data length of 1: This is just a subset of the results, but according to what we see we can be fairly sure that the packets we are looking for are sent from (17

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/scrambled-bytes]
└─$ tshark -r ./capture.pcapng -Y "udp && data.len==1" | head -n 1
 1921 3.514431477   {target_ip} → {target_ip}   UDP 43 45829 → 56742 Len=1
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/scrambled-bytes]
└─$ python3 solve.py
1992
...
┌──(user@kali)-[/media/sf_CTFs/pico/scrambled-bytes]
└─$ tshark -r ./capture.pcapng -Y "frame.number == 1921" -V -t e
Frame 1921: 43 bytes on wire (344 bits), 43 bytes captured (344 bits) on interface docker0, id 0
    Interface id: 0 (docker0)
        Interface name: docker0
    Encapsulation type: Ethernet (1)
    Arrival Time: Feb 23, 2021 03:44:10.913789387 IST
    [Time shift for this packet: 0.000000000 seconds]
    Epoch Time: 1614044650.913789387 seconds
    [Time delta from previous captured frame: 0.015624605 seconds]
    [Time delta from previous displayed frame: 0.000000000 seconds]
    [Time since reference or first frame: 3.514431477 seconds]
    Frame Number: 1921
    Frame Length: 43 bytes (344 bits)
    Capture Length: 43 bytes (344 bits)
    [Frame is marked: False]
    [Frame is ignored: False]
    [Protocols in frame: eth:ethertype:ip:udp:data]
Ethernet II, Src: 02:42:ac:11:00:02 (02:42:ac:11:00:02), Dst: 02:42:ac:11:00:03 (02:42:ac:11:00:03)
    Destination: 02:42:
...
Arrival Time: Feb 23, 2021 03:44:10.913789387 IST
    [Time shift for this packet: 0.000000000 seconds]
    Epoc

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF_redpwn/scrambled-bytes.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF_redpwn/scrambled-bytes.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
