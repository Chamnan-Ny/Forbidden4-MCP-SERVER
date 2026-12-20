# Python for Pentesters

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93D166236EEEF668`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Python for Pentesters.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Python%20for%20Pentesters.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** Unknown
**Difficulty:** 

## Description

Python can be the most powerful tool in your arsenal as it can be used to build almost any of the other penetration testing tools. The scope of this module does not allow us to go into too many details on Python. Still, we will cover several key areas that will be useful during engagements and help you better understand Python. Please complete the “Python Basics” room before proceeding, as this room will not go over the basic usage and programming features of the Python language. We are not learning to become a developer; our objective is to become a penetration tester. This room will give you pointers on which you can build and improve. Examples are given on a "one of each" basis, and no co

## Concept

Python can be the most powerful tool in your arsenal as it can be used to build almost any of the other penetration testing tools. The scope of this module does not allow us to go into too many details on Python. Still, we will cover several key areas that will be useful during engagements and help you better understand Python. Please complete the “Python Basics” room before proceeding, as this room will not go over the basic usage and programming features of the Python language. We are not learning to become a developer; our objective is to become a penetration tester. This room will give you pointers on which you can build and improve. Examples are given on a "one of each" basis, and no co

## Objective

Reproduce the documented solution for Python for Pentesters and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Subdomain Enumeration
- Subdomain Enumeration (command 2)
- Directory Enumeration
- Directory Enumeration (command 2)

## Tools

wget, python, file

## Phases

### enumeration: Subdomain Enumeration

Python gives us an easy way to automate tasks during a penetration test. Any tasks that you have to perform regularly are worth automating. While the automation process comes with a learning curve, the mid and long-term gains are worth it. Finding subdomains used by the target organization is an effective way to increase the attack surface and discover more vulnerabilities. The script will use a list of potential subdomains and prepends them to the domain name provided via a command-line argumen

```text
import requests 
import sys 

sub_list = open("wordlist2.txt").read() 
subdoms = sub_list.splitlines()

for sub in subdoms:
    sub_domains = f"http://{sub}.{sys.argv[1]}" 

    try:
        requests.get(sub_domains)
    
    except requests.ConnectionError: 
        pass
    
    else:
        print("Valid domain: ",sub_domains)
```

**Expected:** gives us an easy way to automate tasks during a penetration test.

### enumeration: Subdomain Enumeration (command 2)

Python gives us an easy way to automate tasks during a penetration test. Any tasks that you have to perform regularly are worth automating. While the automation process comes with a learning curve, the mid and long-term gains are worth it. Finding subdomains used by the target organization is an effective way to increase the attack surface and discover more vulnerabilities. The script will use a list of potential subdomains and prepends them to the domain name provided via a command-line argumen

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/pentest_python]
└─$ python3 subdomain_enum.py google.com
Valid domain:  http://video.google.com
Valid domain:  http://movie.google.com
Valid domain:  http://time.google.com
Valid domain:  http://music.google.com

**Expected:** gives us an easy way to automate tasks during a penetration test.

### enumeration: Directory Enumeration

As it is often pointed out, reconnaissance is one of the most critical steps to the success of a penetration testing engagement. Once subdomains have been discovered, the next step would be to find directories. The following code will build a simple directory enumeration tool. At first glance, you will certainly notice the similarities with the subdomain enumeration script. This script takes an approach based on a for loop and passes all "404" responses. Make sure you have downloaded the wordlis

```text
import requests 
import sys 

sub_list = open("wordlist2.txt").read() 
directories = sub_list.splitlines()

for dir in directories:
    dir_enum = f"http://{sys.argv[1]}/{dir}.html" 
    r = requests.get(dir_enum)
    if r.status_code==404: 
        pass
    else:
        print("Valid directory:" ,dir_enum)
```

### enumeration: Directory Enumeration (command 2)

As it is often pointed out, reconnaissance is one of the most critical steps to the success of a penetration testing engagement. Once subdomains have been discovered, the next step would be to find directories. The following code will build a simple directory enumeration tool. At first glance, you will certainly notice the similarities with the subdomain enumeration script. This script takes an approach based on a for loop and passes all "404" responses. Make sure you have downloaded the wordlis

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/pentest_python]
└─$ python3 direnum.py {target_ip}    
Valid directory: http://{target_ip}/surfer.html
Valid directory: http://{target_ip}/private.html
Valid directory: http://{target_ip}/apollo.html
Valid directory: http://{target_ip}/index.html

index.html -> “Attack is the secret of defense; defense is the planning of an attack.” ― Sun Tzu, The Art of War 

apollo.html -> cd13b6a6af66fb774faa589a9d18f906

private.html -> login page then found script
view-source:http://{target_ip}/function.js

function validateForm() {
  
  
  var username=document.forms["loginEmail"]["username"].value;
  var password=<REDACTED_SECRET>"loginEmail"]["password"].value;
  
  
  if ((username == "brian") && (password == "8675309")) {
            alert ("Login successful.");
            return true;
        }
        else {
            alert ("Login unsuccessful.");
        }
  
}

surfer.html -> Passwords set are:

    Password for Madhatter set to MyCup

### recon: Network Scanner

Python can be used to build a simple ICMP (Internet Control Message Protocol) scanner to identify potential targets on the network. However, ICMP packets can be monitored or blocked as the target organization would not expect a regular user to “ping a server”. On the other hand, systems can be configured to not respond to ICMP requests. These are the main reasons why using the ARP (Address Resolution Protocol) to identify targets on the local network is more effective. The code: If you are using

```text
from scapy.all import *

interface = "eth0"
ip_range = "10.10.X.X/24"
broadcastMac = "ff:ff:ff:ff:ff:ff"

packet = Ether(dst=broadcastMac)/ARP(pdst = ip_range) 

ans, unans = srp(packet, timeout =2, iface=interface, inter=0.1)

for send,receive in ans:
        print (receive.sprintf(r"%Ether.src% - %ARP.psrc%"))
```

### recon: Network Scanner (command 2)

Python can be used to build a simple ICMP (Internet Control Message Protocol) scanner to identify potential targets on the network. However, ICMP packets can be monitored or blocked as the target organization would not expect a regular user to “ping a server”. On the other hand, systems can be configured to not respond to ICMP requests. These are the main reasons why using the ARP (Address Resolution Protocol) to identify targets on the local network is more effective. The code: If you are using

```text
┌──(root㉿kali)-[/home/kali/Downloads/pentest_python]
└─# apt-get update && apt-get full-upgrade

cannot because eth0 is not present 
need wifi pineaple or other like this

┌──(root㉿kali)-[/home/kali/Downloads/pentest_python]
└─# cat arp_scan.py    
from scapy.all import *
interface = f"{sys.argv[1]}"
ip_range = f"{sys.argv[2]}"
broadcastMac = "ff:ff:ff:ff:ff:ff"
packet = Ether(dst=broadcastMac)/ARP(pdst = ip_range)
ans, unans = srp(packet, timeout =2, iface=interface, inter=0.1)
for send,receive in ans:
        print (receive.sprintf(r"%Ether.src% - %ARP.psrc%"))

┌──(root㉿kali)-[/home/kali/Downloads/pentest_python]
└─# python3 arp_scan.py eth0 {target_ip}/24
Begin emission:
WARNING: Could not get the source MAC: Unsupported address family (-2) for interface [tun0]
WARNING: Could not get the source MAC: Unsupported address family (-2) for interface [tun0]
WARNING: more Could not get the source MAC: Unsupported address family (-2) for interface [tun0]
WARNING: Could not get the source MAC: Unsupported address family (-2) for interface [tun0]
WARNING: Could not get the source MAC: Unsupported address family (-2) for interface [tun0]
WARNING: more Could not get the source MAC: Unsupported address family (-2) for interface [tun0]

here works but maybe not found

root@ip-10-10-115-151:~# python3 scan.py eth0 {target_ip}/24
Begin emission:
Finished sending 256 packets.
.......................................................................................................................................................
Received 151 packets, got 0 answers, remaining 256 packets
```

### recon: Port Scanner

In this task, we will be looking at a script to build a simple port scanner. The code: To better understand the port scanning process, we can break down the code into several sections: Importing modules that will help the code run: import sys import socket Modules could also be imported with a single line using import socket,sys Specifying the target: ip = '{target_ip}' An empty “open_ports” array that will be populated later with the detected open ports: open_ports =[] Ports that will be probed

```text
import sys
import socket
import pyfiglet

ascii_banner = pyfiglet.figlet_format("TryHackMe \n Python 4 Pentesters \nPort Scanner")
print(ascii_banner)

ip = '{target_ip}' 
open_ports =[] 

ports = range(1, 65535)

def probe_port(ip, port, result = 1): 
  try: 
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
    sock.settimeout(0.5) 
    r = sock.connect_ex((ip, port))   
    if r == 0: 
      result = r 
    sock.close() 
  except Exception as e: 
    pass 
  return result

for port in ports: 
    sys.stdout.flush() 
    response = probe_port(ip, port) 
    if response == 0: 
        open_ports.append(port) 
    

if open_ports: 
  print ("Open Ports are: ") 
  print (sorted(open_ports)) 
else: 
  print ("Looks like no ports are open :(")
```

**Expected:** ┌──(kali㉿kali)-[~/Downloads/pentest_python]
└─$ cat portscan.py        
import sys
import socket
import pyfiglet

ascii_banner = pyfiglet.figlet_format("TryHackMe \n Python 4 Pentesters \nPort Scanner")
print(ascii_banner)

ip = '{target_ip}' 
open_ports =[] 

ports = range(1, 65535)

def probe_port(ip, port, result = 1): 
  try: 
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
    sock.settimeout(0.5) 
    r = sock.connect_ex((ip, port))   
    if r == 0: 
      result = r 
    sock.close() 
  except Exception as e: 
    pass 
  return result

for port in ports: 
    sys.stdout.flush() 
    response = probe_port(ip, port) 
    if response == 0: 
        open_ports.append(port) 
    

if open_ports: 
  print ("Open Ports are: ") 
  print (sorted(open_ports)) 
else: 
  print ("Looks like no ports are open :(")

in attackbox is quickly but in my machine a long long time ...

root@ip-10-10-138-192:~# python3 port.py 
Open Ports are: 
[22, 80, 2100]

### analysis: File Downloader

Wget on Linux systems or Certutil on Windows are useful tools to download files. Python can also be used for the same purpose. The code: This short piece of code can easily be adapted to retrieve any other type of file, as seen below: ﻿PSexec allow system administrators to run commands on remote Windows systems. We see that PSexec is also used in cyber attacks as it is usually not detected by antivirus software. You can learn more about PSexec here and read this blogpost about its use by attacke

```text
import requests

url = 'https://assets.tryhackme.com/img/THMlogo.png'
r = requests.get(url, allow_redirects=True)
open('THMlogo.png', 'wb').write(r.content)
```

**Expected:** We see that PSexec is also used in cyber attacks as it is usually not detected by antivirus software.

### analysis: File Downloader (command 2)

Wget on Linux systems or Certutil on Windows are useful tools to download files. Python can also be used for the same purpose. The code: This short piece of code can easily be adapted to retrieve any other type of file, as seen below: ﻿PSexec allow system administrators to run commands on remote Windows systems. We see that PSexec is also used in cyber attacks as it is usually not detected by antivirus software. You can learn more about PSexec here and read this blogpost about its use by attacke

```text
import requests

url = 'https://download.sysinternals.com/files/PSTools.zip'
r = requests.get(url, allow_redirects=True)
open('PSTools.zip', 'wb').write(r.content)
```

**Expected:** We see that PSexec is also used in cyber attacks as it is usually not detected by antivirus software.

### analysis: File Downloader (command 3)

Wget on Linux systems or Certutil on Windows are useful tools to download files. Python can also be used for the same purpose. The code: This short piece of code can easily be adapted to retrieve any other type of file, as seen below: ﻿PSexec allow system administrators to run commands on remote Windows systems. We see that PSexec is also used in cyber attacks as it is usually not detected by antivirus software. You can learn more about PSexec here and read this blogpost about its use by attacke

```text
┌──(kali㉿kali)-[~/Downloads/pentest_python]
└─$ cat file_downloader.py 
import requests

url = 'https://assets.tryhackme.com/img/THMlogo.png'
r = requests.get(url, allow_redirects=True)
open('THMlogo.png', 'wb').write(r.content)
```

**Expected:** We see that PSexec is also used in cyber attacks as it is usually not detected by antivirus software.

### analysis: Hash Cracker

A Hash is often used to safeguard passwords and other important data. As a penetration tester, you may need to find the cleartext value for several different hashes. The Hash library in Python allows you to build hash crackers according to your requirements quickly. Hashlib is a powerful module that supports a wide range of algorithms. Leaving aside some of the more exotic ones you will see in the list above, hashlib will support most of the commonly used hashing algorithms. Hash Cracker This sc

```text
import hashlib
import pyfiglet

ascii_banner = pyfiglet.figlet_format("TryHackMe \n Python 4 Pentesters \n HASH CRACKER for MD 5")
print(ascii_banner)

wordlist_location = str(input('Enter wordlist file location: '))
hash_input = str(input('Enter hash to be cracked: '))

with open(wordlist_location, 'r') as file:
    for line in file.readlines():
        hash_ob = hashlib.md5(line.strip().encode())
        hashed_pass = hash_ob.hexdigest()
        if hashed_pass == hash_input:
            print('Found cleartext password! ' + line.strip())
            exit(0)
```

**Expected:** ┌──(kali㉿kali)-[~/Downloads/pentest_python]
└─$ python3                   
Python 3.10.7 (main, Sep  8 2022, 14:34:29) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> import hashlib
>>> hashlib.algorithms_available
{'sha512_256', 'sm3', 'sha3_224', 'sha1', 'sha512_224', 'md5-sha1', 'shake_256', 'sha3_256', 'whirlpool', 'sha224', 'sha3_384', 'blake2s', 'sha384', 'md5', 'md4', 'sha512', 'sha256', 'ripemd160', 'blake2b', 'shake_128', 'sha3_512'}
>>> exit()

### analysis: Hash Cracker (command 2)

A Hash is often used to safeguard passwords and other important data. As a penetration tester, you may need to find the cleartext value for several different hashes. The Hash library in Python allows you to build hash crackers according to your requirements quickly. Hashlib is a powerful module that supports a wide range of algorithms. Leaving aside some of the more exotic ones you will see in the list above, hashlib will support most of the commonly used hashing algorithms. Hash Cracker This sc

```text
generating a md5 for hola

4d186321c1a7f0f354b297e8914ab240

yep it fails because enter a path like /usr/share/wordlists/rockyou.txt but in the same path pentes_python works

to test

┌──(kali㉿kali)-[~/Downloads/pentest_python]
└─$ python3 hashcracker_md5.py
 _____           _   _            _    __  __       
|_   _| __ _   _| | | | __ _  ___| | _|  \/  | ___  
  | || '__| | | | |_| |/ _` |/ __| |/ / |\/| |/ _ \ 
  | || |  | |_| |  _  | (_| | (__|   <| |  | |  __/ 
  |_||_|   \__, |_| |_|\__,_|\___|_|\_\_|  |_|\___| 
           |___/                                    
  ____        _   _                   _  _   
 |  _ \ _   _| |_| |__   ___  _ __   | || |  
 | |_) | | | | __| '_ \ / _ \| '_ \  | || |_ 
 |  __/| |_| | |_| | | | (_) | | | | |__   _|
 |_|    \__, |\__|_| |_|\___/|_| |_|    |_|  
        |___/                                
 ____            _            _                 
|  _ \ ___ _ __ | |_ ___  ___| |_ ___ _ __ ___  
| |_) / _ \ '_ \| __/ _ \/ __| __/ _ \ '__/ __| 
|  __/  __/ | | | ||  __/\__ \ ||  __/ |  \__ \ 
|_|   \___|_| |_|\__\___||___/\__\___|_|  |___/ 
                                                
  _   _    _    ____  _   _    ____ ____      _    ____ _  _______ ____  
 | | | |  / \  / ___|| | | |  / ___|  _ \    / \  / ___| |/ / ____|  _ \ 
 | |_| | / _ \ \___ \| |_| | | |   | |_) |  / _ \| |   | ' /|  _| | |_) |
 |  _  |/ ___ \ ___) |  _  | | |___|  _ <  / ___ \ |___| . \| |___|  _ < 
 |_| |_/_/   \_\____/|_| |_|  \____|_| \_\/_/   \_\____|_|\_\_____|_| \_\
                                                                         
  __              __  __ ____    ____  
 / _| ___  _ __  |  \/  |  _ \  | ___| 
| |_ / _ \| '__| | |\/| | | | | |___ \ 
|  _| (_) | |    | |  | | |_| |  ___) |
|_|  \___/|_|    |_|  |_|____/  |____/ 
                                       

Enter wordlist file location: wordlist2.txt
Enter hash to be cracked: 4d186321c1a7f0f354b297e8914ab240
Found cleartext password! hola

in apollo.html found cd13b6a6af66fb774faa589a9d18f906

┌──(kali㉿kali)-[~/Downloads/pentest_python]
└─$ python3 hashcracker_md5.py 
 _____           _   _            _    __  __       
|_   _| __ _   _| | | | __ _  ___| | _|  \/  | ___  
  | || '__| | | | |_| |/ _` |/ __| |/ / |\/| |/ _ \ 
  | || |  | |_| |  _  | (_| | (__|   <| |  | |  __/ 
  |_||_|   \__, |_| |_|\__,_|\___|_|\_\_|  |_|\___| 
           |___/                                    
  ____        _   _                   _  _   
 |  _ \ _   _| |_| |__   ___  _ __   | || |  
 | |_) | | | | __| '_ \ / _ \| '_ \  | || |_ 
 |  __/| |_| | |_| | | | (_) | | | | |__   _|
 |_|    \__, |\__|_| |_|\___/|_| |_|    |_|  
        |___/                                
 ____            _            _                 
|  _ \ ___ _ __ | |_ ___  ___| |_ ___ _ __ ___  
| |_) / _ \ '_ \| __/ _ \/ __| __/ _ \ '__/ __| 
|  __/  __/ | | | ||  __/\__ \ ||  __/ |  \__ \ 
|_|   \___|_| |_|\__\___||___/\__\___|_|  |___/ 
                                                
  _   _    _    ____  _   _    ____ ____      _    ____ _  _______ ____  
 | | | |  / \  / ___|| | | |  / ___|  _ \    / \  / ___| |/ / ____|  _ \ 
 | |_| | / _ \ \___ \| |_| | | |   | |_) |  / _ \| |   | ' /|  _| | |_) |
 |  _  |/ ___ \ ___) |  _  | | |___|  _ <  / ___ \ |___| . \| |___|  _ < 
 |_| |_/_/   \_\____/|_| |_|  \____|_| \_\/_/   \_\____|_|\_\_____|_| \_\
                                                                         
  __              __  __ ____    ____  
 / _| ___  _ __  |  \/  |  _ \  | ___| 
| |_ / _ \| '__| | |\/| | | | | |___ \ 
|  _| (_) | |    | |  | | |_| |  ___) |
|_|  \___/|_|    |_|  |_|____/  |____/ 
                                       

Enter wordlist file location: wordlist2.txt
Enter hash to be cracked: cd13b6a6af66fb774faa589a9d18f906
Found cleartext password! rainbow

sha256

┌──(kali㉿kali)-[~/Downloads/pentest_python]
└─$ python3 hashcracker_sha256.py 
Enter wordlist file location: wordlist2.txt
Enter hash to be cracked: 5030c5bd002de8713fef5daebd597620f5e8bcea31c603dccdfcdf502a57cc60
Found cleartext password! redwings

┌──(kali㉿kali)-[~/Downloads/pentest_python]
└─$ cat hashcracker_sha256.py 
import hashlib

wordlist_location = str(input('Enter wordlist file location: '))
hash_input = str(input('Enter hash to be cracked: '))

with open(wordlist_location, 'r') as file:
    for line in file.readlines():
        hash_ob = hashlib.sha256(line.strip().encode())
        hashed_pass = hash_ob.hexdigest()
        if hashed_pass == hash_input:
            print('Found cleartext password! ' + line.strip())
            exit(0)
                                                                                                             
┌──(kali㉿kali)-[~/Downloads/pentest_python]
└─$ cat hashcracker_md5.py 
import hashlib
import pyfiglet

ascii_banner = pyfiglet.figlet_format("TryHackMe \n Python 4 Pentesters \n HASH CRACKER for MD 5")
print(ascii_banner)

wordlist_location = str(input('Enter wordlist file location: '))
hash_input = str(inp
```

**Expected:** ┌──(kali㉿kali)-[~/Downloads/pentest_python]
└─$ python3                   
Python 3.10.7 (main, Sep  8 2022, 14:34:29) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> import hashlib
>>> hashlib.algorithms_available
{'sha512_256', 'sm3', 'sha3_224', 'sha1', 'sha512_224', 'md5-sha1', 'shake_256', 'sha3_256', 'whirlpool', 'sha224', 'sha3_384', 'blake2s', 'sha384', 'md5', 'md4', 'sha512', 'sha256', 'ripemd160', 'blake2b', 'shake_128', 'sha3_512'}
>>> exit()

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Python for Pentesters.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Python%20for%20Pentesters.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
