# Recon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EB321E83571882A5`
> Repository: Adamkadaban/CTFs
> Original path: 3.Boxes/TryHackMe/Willow/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/TryHackMe/Willow/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** TryHackMe
**Difficulty:** 

## Description

We can now change the permission on the ssh key with chmod 600 decrypted_rsa.key and log in with ssh willow@{target_ip} -i decrypted_rsa.key Once here, we can get the user flag I did this by doing cat user.jpg | base64 to get the following: When we view the image, the user flag is <REDACTED_FLAG>

## Concept

We can now change the permission on the ssh key with chmod 600 decrypted_rsa.key and log in with ssh willow@{target_ip} -i decrypted_rsa.key Once here, we can get the user flag I did this by doing cat user.jpg | base64 to get the following: When we view the image, the user flag is <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Recon and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- nmap
- SSH

## Tools

nmap, python, file, steghide, john, pycryptodome, z3

## Phases

### analysis: nmap

nmap -sC -sV {target_ip} -oN init.nmap

**Expected:** Starting Nmap 7.91 ( https://nmap.org ) at 2021-04-02 16:13 EDT
Nmap scan report for {target_ip}
Host is up (0.14s latency).
Not shown: 996 closed ports
PORT     STATE SERVICE VERSION
22/tcp   open  ssh     OpenSSH 6.7p1 Debian 5 (protocol 2.0)
| ssh-hostkey: 
|   1024 43:b0:87:cd:e5:54:09:b1:c1:1e:78:65:d9:78:5e:1e (DSA)
|   2048 c2:65:91:c8:38:c9:cc:c7:f9:09:20:61:e5:54:bd:cf (RSA)
|   256 bf:3e:4b:3d:78:b6:79:41:f4:7d:90:63:5e:fb:2a:40 (ECDSA)
|_  256 2c:c8:87:4a:d8:f6:4c:c3:03:8d:4c:09:22:83:66:64 (ED25519)
80/tcp   open  http    Apache httpd 2.4.10 ((Debian))
|_http-server-header: Apache/2.4.10 (Debian)
|_http-title: Recovery Page
111/tcp  open  rpcbind 2-4 (RPC #100000)
| rpcinfo: 
|   program version    port/proto  service
|   100000  2,3,4        111/tcp   rpcbind
|   100000  2,3,4        111/udp   rpcbind
|   100000  3,4          111/tcp6  rpcbind
|   100000  3,4          111/udp6  rpcbind
|   100003  2,3,4       2049/tcp   nfs
|   100003  2,3,4       2049/tcp6  nfs
|   1000

### analysis: SSH

We can now change the permission on the ssh key with chmod 600 decrypted_rsa.key and log in with ssh willow@{target_ip} -i decrypted_rsa.key Once here, we can get the user flag I did this by doing cat user.jpg | base64 to get the following: When we view the image, the user flag is <REDACTED_FLAG>

```bash
/9j/4AAQSkZJRgABAQEBLAEsAAD/2wBDAAYEBQYFBAYGBQYHBwYIChAKCgkJChQODwwQFxQYGBcU
FhYaHSUfGhsjHBYWICwgIyYnKSopGR8tMC0oMCUoKSj/2wBDAQcHBwoIChMKChMoGhYaKCgoKCgo
KCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCj/wAARCAB/A3UDASIA
AhEBAxEB/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUFBAQA
AAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3
ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWm
p6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEA
AwEBAQEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAECAxEEBSEx
BhJBUQdhcRMiMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElK
U1RVVldYWVpjZGVmZ2hpanN0dXZ3eHl6goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3
uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq8vP09fb3+Pn6/9oADAMBAAIRAxEAPwD6pooo
oAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiig
AooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAC
iiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKK
KKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooo
oAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiig
AooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAC
iiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKK
KKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooo
oAKKKKACiiigAooooAKKKKACiorq4htLWa5upUht4UMkkjnCogGSSewAFeHWv7R2k6v4ws9E8M6B
qWpwz3Udu14T5aqGdR5gXDHaM552/hQB7tRXm/xH+Luj+BfFGlaBfWN/c3+orG8bQhBGoeQoNxLZ
zkHgBq9IoAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAornvH/iux8D+E7zxBqsVzNZ
2mwOlsqtIWd1QYBIHVh3qH4beMLXx54RtfEGn201tbXDyKscpBcbHK5OOPmxQB09FFFABRRRQAUU
UUAFFFeb+Evi7o/in4j6n4P06xv0u9OE6y3E4RYyYpAjKoDEkEngnFAHpFFFFABRRRQAUUUUAFFF
FABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUVjeKvFGh+E9PW+8R6lb6fau4jDzN95j2AHJ
OATxWjp19a6lYW97p9xFc2lwgkimiYMrqehBHWgCxRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRU
N5dQWVpNdXk0cFtChklmkYKqKBksSegAoAmorE8KeLNC8W2ct14b1S21CCF/LkaFuUb0IPI/rXJ+
Nfi5o/hTx7o3hG5sb+41LU3gCSRhBEglkMYJLNnIIJwB+NAHo9FVdVvotM0u8v7gOYbWF53CDLFV
Usce+BXGfCb4naX8TLXU7nR7K8tYLKVIj9q2qz7gWzhSQOnrQB3tFFFABRRRQAUUUUAFFFFABRRR
QAUUUUAFFFFABRRRQAUUUUAFFFFABRRXn3xh+I7fDfTtPvTodzq0NzI6SGB9nkhQDub5SO/fFAHo
NFcL8K/ifoHxJ0+efRGmhurbAuLS4AEkeeh+UkFTg8g/XFd1QAUUUUAFYvjTRH8SeE9X0aO6Nm99
bPbi4C7vLZhjdjIzj6itqigD5c/4ZY1H/of5/wDwAb/49XkXw7+H1/4y+Jer+ER4inszp4uD9qMb
SeZ5UoT7m8YznP3jiv0Ar5D/AGdf+TmPF/8Au3//AKUpQB1Xhr9mrUNG8RaVqj+OJbhbK7iuTCbJ
l8wI4bbnzTjOMdDWZ+3BcTQHwX5E0kW77bnYxXP+o9K+pa+Vf25+vgn/ALff/aFAH014cJPh7SyT
km1i5/4AKuXH/HvL/un+VeHaN+0f8P7TSLG3mudRDwwRxti0YjIUA96szftKfDxonUXOpZKkD/Q2
/wAaAPNf2JrmefxD4nE80sgFrDgO5OPnb1r0X9sLUZLD4TRJDI0b3OpQw5VsHAV3/wDZK81/Yf8A
+Ri8Uf8AXrD/AOhtXU/tu3Wzwj4btc/62+eXH0jx/wCz0AQfsdfECTULG88HatO0lxag3Vi0jZLR
E/OmT6Ehh7Mf4RX0zXxv8UNCufhfrPw9+IGgxFYjZ2sN0i8AyxwqpU+gkjBH4E96+t7HW9PvfD0O
uQ3Cf2ZLbC7E7HAERXduPpx1oA8M/a9+IEmg+Grbwvpc7R6jqw8y4ZDho7cHp7eYwx9FYd6X9i
```

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `3.Boxes/TryHackMe/Willow/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/TryHackMe/Willow/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
