# CS-hAcked

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-69DE467D7812D769`
> Repository: Dvd848/CTFs
> Original path: 2020_CheckPoint_CSA/CS-hAcked.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_CheckPoint_CSA/CS-hAcked.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** 2020 CheckPoint CSA
**Difficulty:** 

## Description

uuuuuuu uu$$$$$$$$$$$uu uu$$$$$$$$$$$$$$$$$uu u$$$$$$$$$$$$$$$$$$$$$u u$$$$$$$$$$$$$$$$$$$$$$$u u$$$$$$$$$$$$$$$$$$$$$$$$$u u$$$$$$$$$$$$$$$$$$$$$$$$$u u$$$$$$" "$$$" "$$$$$$u "$$$$" u$u $$$$" $$$u u$u u$$$ $$$u u$$$u u$$$ "$$$$uu$$$ $$$uu$$$$" "$$$$$$$" "$$$$$$$" u$$$$$$$u$$$$$$$u u$"$"$"$"$"$"$u uuu $$u$ $ $ $ $u$$ uuu u$$$$ $$$$$u$u$u$$$ u$$$$ $$$$$uu "$$$$$$$$$" uu$$$$$$ u$$$$$$$$$$$uu """"" uuuu$$$$$$$$$$ $$$$"""$$$$$$$$$$uuu uu$$$$$$$$$"""$$$" """ ""$$$$$$$$$$$uu ""$""" uuuu ""$$$$$$$$$$uuu u$$$uuu$$$$$$$$$uu ""$$$$$$$$$$$uuu$$$ $$$$$$$$$$"""" ""$$$$$$$$$$$" "$$$$$" ""$$$$"" $$$" $$$$" CS-hAcked Dear fellow, we've heard you've got some hacking skills - this is the time to use them ;) For some time now we've been investing great efforts to get a hold of an extremely dangerous hacking team network that goes by the name "CS-hAcked". According to our intelligence, we believe that on th

## Concept

uuuuuuu uu$$$$$$$$$$$uu uu$$$$$$$$$$$$$$$$$uu u$$$$$$$$$$$$$$$$$$$$$u u$$$$$$$$$$$$$$$$$$$$$$$u u$$$$$$$$$$$$$$$$$$$$$$$$$u u$$$$$$$$$$$$$$$$$$$$$$$$$u u$$$$$$" "$$$" "$$$$$$u "$$$$" u$u $$$$" $$$u u$u u$$$ $$$u u$$$u u$$$ "$$$$uu$$$ $$$uu$$$$" "$$$$$$$" "$$$$$$$" u$$$$$$$u$$$$$$$u u$"$"$"$"$"$"$u uuu $$u$ $ $ $ $u$$ uuu u$$$$ $$$$$u$u$u$$$ u$$$$ $$$$$uu "$$$$$$$$$" uu$$$$$$ u$$$$$$$$$$$uu """"" uuuu$$$$$$$$$$ $$$$"""$$$$$$$$$$uuu uu$$$$$$$$$"""$$$" """ ""$$$$$$$$$$$uu ""$""" uuuu ""$$$$$$$$$$uuu u$$$uuu$$$$$$$$$uu ""$$$$$$$$$$$uuu$$$ $$$$$$$$$$"""" ""$$$$$$$$$$$" "$$$$$" ""$$$$"" $$$" $$$$" CS-hAcked Dear fellow, we've heard you've got some hacking skills - this is the time to use them ;) For some time now we've been investing great efforts to get a hold of an extremely dangerous hacking team network that goes by the name "CS-hAcked". According to our intelligence, we believe that on th

## Objective

Reproduce the documented solution for CS-hAcked and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The SSH Server
- The SSH Server (command 2)
- The SSH Server (command 3)
- The Flag Server

## Tools

nmap, netcat, python, file, wireshark, tshark, tcpdump, pycryptodome

## Phases

### analysis: The SSH Server

We start by connecting to the SSH server and searching around: This is a networking challenge, so let's take a look at network related properties, such as our IP addresses and MAC addresses. Commands such as ifconfig were blocked, but we can use: We have two interfaces, let's scan for other IP addresses on our network like the hint told us to: So on one of the subnets, we have two additional hosts: {target_ip} {target_ip} Let's try to capture some network traffic on the interface: Not much is

```bash
root@kali:/media/sf_CTFs/checkpoint/CS-hAcked# sshpass -p 123123 ssh csa@{target_ip} -p 2222
                 uuuuuuu
             uu$$$$$$$$$$$uu
          uu$$$$$$$$$$$$$$$$$uu
         u$$$$$$$$$$$$$$$$$$$$$u
        u$$$$$$$$$$$$$$$$$$$$$$$u
       u$$$$$$$$$$$$$$$$$$$$$$$$$u
       u$$$$$$$$$$$$$$$$$$$$$$$$$u
       u$$$$$$"   "$$$"   "$$$$$$u
       "$$$$"      u$u       $$$$"
        $$$u       u$u       u$$$
        $$$u      u$$$u      u$$$
         "$$$$uu$$$   $$$uu$$$$"
          "$$$$$$$"   "$$$$$$$"
            u$$$$$$$u$$$$$$$u
             u$"$"$"$"$"$"$u
  uuu        $$u$ $ $ $ $u$$       uuu
 u$$$$        $$$$$u$u$u$$$       u$$$$
  $$$$$uu      "$$$$$$$$$"     uu$$$$$$
u$$$$$$$$$$$uu    """""    uuuu$$$$$$$$$$
$$$$"""$$$$$$$$$$uuu   uu$$$$$$$$$"""$$$"
 """      ""$$$$$$$$$$$uu ""$"""
           uuuu ""$$$$$$$$$$uuu
  u$$$uuu$$$$$$$$$uu ""$$$$$$$$$$$uuu$$$
  $$$$$$$$$$""""           ""$$$$$$$$$$$"
   "$$$$$"                      ""$$$$""
     $$$"                         $$$$"
----------------------------------------
---------------CS-hAcked----------------
----------------------------------------
-bash: /usr/bin/groups: Permission denied
-bash: /usr/bin/locale-check: Permission denied
-bash: /usr/bin/mesg: Permission denied
Great! let's go quick get the sequence before getting detected
Goodluck!
```

**Expected:** csa@9fdd7bdc3e3f:~$ tcpdump -i eth1
tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
listening on eth1, link-type EN10MB (Ethernet), capture size 262144 bytes

### analysis: The SSH Server (command 2)

We start by connecting to the SSH server and searching around: This is a networking challenge, so let's take a look at network related properties, such as our IP addresses and MAC addresses. Commands such as ifconfig were blocked, but we can use: We have two interfaces, let's scan for other IP addresses on our network like the hint told us to: So on one of the subnets, we have two additional hosts: {target_ip} {target_ip} Let's try to capture some network traffic on the interface: Not much is

```bash
csa@9fdd7bdc3e3f:~$ hostname -I
{target_ip} {target_ip}
csa@9fdd7bdc3e3f:~$ cat /sys/class/net/eth0/address
02:42:ac:1d:00:02
csa@9fdd7bdc3e3f:~$ cat /sys/class/net/eth1/address
02:42:ac:10:ee:03
```

**Expected:** csa@9fdd7bdc3e3f:~$ tcpdump -i eth1
tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
listening on eth1, link-type EN10MB (Ethernet), capture size 262144 bytes

### analysis: The SSH Server (command 3)

We start by connecting to the SSH server and searching around: This is a networking challenge, so let's take a look at network related properties, such as our IP addresses and MAC addresses. Commands such as ifconfig were blocked, but we can use: We have two interfaces, let's scan for other IP addresses on our network like the hint told us to: So on one of the subnets, we have two additional hosts: {target_ip} {target_ip} Let's try to capture some network traffic on the interface: Not much is

```bash
csa@9fdd7bdc3e3f:~$ nmap -sP {target_ip}/24

Starting Nmap 7.60 ( https://nmap.org ) at 2020-05-24 08:18 UTC
Nmap scan report for {target_ip}
Host is up (0.00039s latency).
Nmap scan report for ubuntu_server-in_1.ubuntu_local-net ({target_ip})
Host is up (0.00022s latency).
Nmap scan report for 9fdd7bdc3e3f ({target_ip})
Host is up (0.00018s latency).
Nmap scan report for ubuntu_client_1.ubuntu_local-net ({target_ip})
Host is up (0.00015s latency).
Nmap done: 256 IP addresses (4 hosts up) scanned in 15.72 seconds
csa@9fdd7bdc3e3f:~$ nmap -sP {target_ip}/24

Starting Nmap 7.60 ( https://nmap.org ) at 2020-05-24 08:19 UTC
Nmap scan report for 9fdd7bdc3e3f ({target_ip})
Host is up (0.00012s latency).
Nmap done: 256 IP addresses (1 host up) scanned in 3.01 seconds
```

**Expected:** csa@9fdd7bdc3e3f:~$ tcpdump -i eth1
tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
listening on eth1, link-type EN10MB (Ethernet), capture size 262144 bytes

### flag_recovery: The Flag Server

Let's connect to the flag server we've received in the challenge description: We get an RC4 key and some gibberish. Let's try to communicate using RC4: Output: The server is asking us for the secret sequence, it can't hurt to try: Output:

```bash
root@kali:/media/sf_CTFs/checkpoint/CS-hAcked# nc {target_ip} 80
Welcome! your RC4 key is: csa-mitm-key
:2$O,}Tɒ_;28
root@kali:/media/sf_CTFs/checkpoint/CS-hAcked# nc {target_ip} 80 | xxd -g 1
00000000: 57 65 6c 63 6f 6d 65 21 20 79 6f 75 72 20 52 43  Welcome! your RC
00000010: 34 20 6b 65 79 20 69 73 3a 20 63 73 61 2d 6d 69  4 key is: csa-mi
00000020: 74 6d 2d 6b 65 79 0a 01 3a a1 32 24 c1 4f 2c 41  tm-key..:.2$.O,A
00000030: 82 ee 08 7d 80 1f 10 54 c9 92 a5 5f 1b ec 40 f3  ...}...T..._..@.
```

### flag_recovery: The Flag Server (command 2)

Let's connect to the flag server we've received in the challenge description: We get an RC4 key and some gibberish. Let's try to communicate using RC4: Output: The server is asking us for the secret sequence, it can't hurt to try: Output:

```python
from Crypto.Cipher import ARC4
import socket

TCP_IP = '{target_ip}'
TCP_PORT = 80
BUFFER_SIZE = 1024

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((TCP_IP, TCP_PORT))
data = s.recv(BUFFER_SIZE)
print ("received data: {}".format(data.decode("ascii")))
cipher = ARC4.new("csa-mitm-key")

data = s.recv(BUFFER_SIZE)
print ("received data (Length: {}): {}".format(len(data), data.hex()))
print(cipher.decrypt(data))

s.close()
```

### flag_recovery: The Flag Server (command 3)

Let's connect to the flag server we've received in the challenge description: We get an RC4 key and some gibberish. Let's try to communicate using RC4: Output: The server is asking us for the secret sequence, it can't hurt to try: Output:

```bash
root@kali:/media/sf_CTFs/checkpoint/CS-hAcked# python3 rc4_comm.py
received data: Welcome! your RC4 key is: csa-mitm-key

received data (Length: 32): 013aa13224c14f2c4182ee087d801f1054c992a55f1bec40f3db3b9532ea38f9
b"Hi! what's the secret sequence?\n"
```

### exploitation: Decrypting RC4

Let's see what we have. {target_ip} connects to {target_ip} and receives 32 bytes: 596e2b00b349e78de0cc586e4582c8d70e6027f76af0220da7a31e3376447cbb We connect to the flag server and receive 32 RC4-encrypted bytes (ignoring the plaintext instructions which contain the key): 013aa13224c14f2c4182ee087d801f1054c992a55f1bec40f3db3b9532ea38f9 It seems like a reasonable assumption that the analysis of the network traffic is as follows: {target_ip} is another flag server. It starts by sending 172.16.

```bash
root@kali:/media/sf_CTFs/checkpoint/CS-hAcked# cat CS-hAcked/dictionary.txt | grep -x '.\{15\}'
root@kali:/media/sf_CTFs/checkpoint/CS-hAcked# cat CS-hAcked/dictionary.txt | grep -x '.\{14\}'
administration
```

**Expected:** root@kali:/media/sf_CTFs/checkpoint/CS-hAcked# python3 decrypt.py 41da4ce1741d4ba884d499f94af4c4951f
Encrypted bytes: 6ed101ee76155ffc90da9fb05cf5bbd51f
Decrypted bytes: b'administration\na\n'
...
root@kali:/media/sf_CTFs/checkpoint/CS-hAcked# python3 decrypt.py 90f19bb1010992d8f130db7153a8a2759f
Encrypted bytes: bffdd8b81f0c9c96f055
Decrypted bytes: b'according\n

### exploitation: Decrypting RC4 (command 2)

Let's see what we have. {target_ip} connects to {target_ip} and receives 32 bytes: 596e2b00b349e78de0cc586e4582c8d70e6027f76af0220da7a31e3376447cbb We connect to the flag server and receive 32 RC4-encrypted bytes (ignoring the plaintext instructions which contain the key): 013aa13224c14f2c4182ee087d801f1054c992a55f1bec40f3db3b9532ea38f9 It seems like a reasonable assumption that the analysis of the network traffic is as follows: {target_ip} is another flag server. It starts by sending 172.16.

```bash
root@kali:/media/sf_CTFs/checkpoint/CS-hAcked# cat CS-hAcked/dictionary.txt | grep -x '.\{2\}'
as
at
be
```

**Expected:** root@kali:/media/sf_CTFs/checkpoint/CS-hAcked# python3 decrypt.py 41da4ce1741d4ba884d499f94af4c4951f
Encrypted bytes: 6ed101ee76155ffc90da9fb05cf5bbd51f
Decrypted bytes: b'administration\na\n'
...
root@kali:/media/sf_CTFs/checkpoint/CS-hAcked# python3 decrypt.py 90f19bb1010992d8f130db7153a8a2759f
Encrypted bytes: bffdd8b81f0c9c96f055
Decrypted bytes: b'according\n

### exploitation: Decrypting RC4 (command 3)

Let's see what we have. {target_ip} connects to {target_ip} and receives 32 bytes: 596e2b00b349e78de0cc586e4582c8d70e6027f76af0220da7a31e3376447cbb We connect to the flag server and receive 32 RC4-encrypted bytes (ignoring the plaintext instructions which contain the key): 013aa13224c14f2c4182ee087d801f1054c992a55f1bec40f3db3b9532ea38f9 It seems like a reasonable assumption that the analysis of the network traffic is as follows: {target_ip} is another flag server. It starts by sending 172.16.

```python
>>> "".join(format(c1 ^ c2, 'x') for c1, c2 in zip(bytes.fromhex('e88c91fbb4'), 'abcde'.encode('ascii')))
'89eef29fd1'
```

**Expected:** root@kali:/media/sf_CTFs/checkpoint/CS-hAcked# python3 decrypt.py 41da4ce1741d4ba884d499f94af4c4951f
Encrypted bytes: 6ed101ee76155ffc90da9fb05cf5bbd51f
Decrypted bytes: b'administration\na\n'
...
root@kali:/media/sf_CTFs/checkpoint/CS-hAcked# python3 decrypt.py 90f19bb1010992d8f130db7153a8a2759f
Encrypted bytes: bffdd8b81f0c9c96f055
Decrypted bytes: b'according\n

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_CheckPoint_CSA/CS-hAcked.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_CheckPoint_CSA/CS-hAcked.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
