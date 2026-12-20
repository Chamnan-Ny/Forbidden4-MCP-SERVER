# HITCON CTF 2021

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93FF7A6C1DF2BE8A`
> Repository: balsn/ctf_writeup
> Original path: 20211203-hitconctf2021/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20211203-hitconctf2021/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 20211203 Hitconctf 2021
**Difficulty:** 

## Description

In this challenge, we can flip a single bit in a Wordpress blog server. The objective is to get RCE of the server. Intuitively, wordpress provides admin servers at /wp-admin, but in the source code it's disabled. The password hash is changed to a dummy value, and it would be difficult to just flip one single bit to bypass the authentication. However, if we cannot flip the schema, how about flip the authentication logic in the source code? We can simply negate the logic: luckily fliping one bit can make ! (0x21) become (space, 0x20). Therefore, we flip the specific one bit: /var/www/html/wp-includes/user.php 5389th byte flip 0 bit (LSB) And any password will lead to successfully login. Finall

## Concept

In this challenge, we can flip a single bit in a Wordpress blog server. The objective is to get RCE of the server. Intuitively, wordpress provides admin servers at /wp-admin, but in the source code it's disabled. The password hash is changed to a dummy value, and it would be difficult to just flip one single bit to bypass the authentication. However, if we cannot flip the schema, how about flip the authentication logic in the source code? We can simply negate the logic: luckily fliping one bit can make ! (0x21) become (space, 0x20). Therefore, we flip the specific one bit: /var/www/html/wp-includes/user.php 5389th byte flip 0 bit (LSB) And any password will lead to successfully login. Finall

## Objective

Reproduce the documented solution for HITCON CTF 2021 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- One-Bit Man
- One-Bit Man (command 2)
- W3rmup PHP
- W3rmup PHP (command 2)

## Tools

curl, python, pwntools, file, ida, pycryptodome

## Phases

### analysis: One-Bit Man

In this challenge, we can flip a single bit in a Wordpress blog server. The objective is to get RCE of the server. Intuitively, wordpress provides admin servers at /wp-admin, but in the source code it's disabled. The password hash is changed to a dummy value, and it would be difficult to just flip one single bit to bypass the authentication. However, if we cannot flip the schema, how about flip the authentication logic in the source code? We can simply negate the logic: luckily fliping one bit c

```php
# files/init.sql
382:INSERT INTO `wp_users` VALUES (1,'admin','$P$AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA','admin','admin@example.com','{BASE}','2021-11-21 15:58:50','',0,'admin');
```

### analysis: One-Bit Man (command 2)

In this challenge, we can flip a single bit in a Wordpress blog server. The objective is to get RCE of the server. Intuitively, wordpress provides admin servers at /wp-admin, but in the source code it's disabled. The password hash is changed to a dummy value, and it would be difficult to just flip one single bit to bypass the authentication. However, if we cannot flip the schema, how about flip the authentication logic in the source code? We can simply negate the logic: luckily fliping one bit c

```bash
rg 'wp_check_password'
user.php
174:    if ( ! wp_check_password( $password, $user->user_pass, $user->ID ) ) {
```

### analysis: W3rmup PHP

Find a Norway proxy (I simply googled norway proxy and try each proxy to see if it works or not.), then curl -x http://{target_ip}:80 'http://{target_ip}/?mail=a|/readflag||@a.bc' from dnslib.server import DNSServer, DNSLogger, DNSRecord, RR import time import sys class TestResolver: def resolve(self,request,handler): q_name = str(request.q.get_qname()) print('[<-] ' + q_name) reply = request.reply() reply.add_answer(*RR.fromZone(q_name + " 0 A {target_ip}")) # my server's ip reply.add_answer(*

Documented artifact:
Notes:

1. The NFS server requires the src port of the TCP connection to [be less than 1024](https://www.spinics.net/lists/linux-nfs/msg32356.html). Otherwise it will give permission error. Fortunately we can use PyCurl's option `LOCALPORT` to do this.
2. Initially, we are trying to SSRF and replay the NFS packet, but the NFS protocol is so complicated (e.g. file handle), so we then work on how to estblish a proxy to perform NFS operations.
3. I'm not sure whether NFS V3 makes a difference here. We use `rpcinfo -p localhost` with the gopher proxy to determine if remote supports V3 or V4. It turns out both are supported.
4. Appending 2-byte garbage `xx`  in gopher is intentional. Otherwise the gopher will simply hang and not return.

### FBI WARNING

We find a very closed source code at [GitHub](https://github.com/hametsu/futaba). It seems like there are a lot of variation of this source code, but the core logic is the same.

Here is the source code of generating t

**Expected:** You can see [author's twitter](https://twitter.com/orange_8361/status/1467495104240062466) to get more details of this.

### Vulpixelize

#### Solution 1: DNS rebinding

Since the server does not check the `Host:` header, we can perform DNS rebinding on `0.0.0.0` and our server IP to exfitrate the flag.

You can read more about DNS rebinding in bookgin's blog: 
[Abusing DNS: Browser-based port scanning and DNS rebinding](https://bookgin.tw/2019/01/05/abusing-dns-browser-based-port-scanning-and-dns-rebinding/).

Create a dns server that provides multiple answers:
...
Then create a simple http server, which will exit immediately after processing one GET request:
...
#### Solution 2: iFrame resize
...
### Metamon-Verse

Create a gopher proxy:
...
Then mount nfs.server:/data to create a soft link
...
Finally overwrite index.html to SSTI
...
With the hint that the IP starts with `219.`, we can brute-force the IP address.
...
### uml
...
### metatalk
...
### chaos [sandbox]

main.c
...
firmware.s
...
## Reverse

### cclemon
...
Obviously, the emulator also offers a build-in disassembler, but somehow I didn't notice that.... So I upgraded the [IDA processor module developed by the HITCON]

### analysis: W3rmup PHP (command 2)

Find a Norway proxy (I simply googled norway proxy and try each proxy to see if it works or not.), then curl -x http://{target_ip}:80 'http://{target_ip}/?mail=a|/readflag||@a.bc' from dnslib.server import DNSServer, DNSLogger, DNSRecord, RR import time import sys class TestResolver: def resolve(self,request,handler): q_name = str(request.q.get_qname()) print('[<-] ' + q_name) reply = request.reply() reply.add_answer(*RR.fromZone(q_name + " 0 A {target_ip}")) # my server's ip reply.add_answer(*

Documented artifact:
The flag is `<REDACTED_FLAG>`.

## Pwn

### dtcaas

**Expected:** You can see [author's twitter](https://twitter.com/orange_8361/status/1467495104240062466) to get more details of this.

### Vulpixelize

#### Solution 1: DNS rebinding

Since the server does not check the `Host:` header, we can perform DNS rebinding on `0.0.0.0` and our server IP to exfitrate the flag.

You can read more about DNS rebinding in bookgin's blog: 
[Abusing DNS: Browser-based port scanning and DNS rebinding](https://bookgin.tw/2019/01/05/abusing-dns-browser-based-port-scanning-and-dns-rebinding/).

Create a dns server that provides multiple answers:
...
Then create a simple http server, which will exit immediately after processing one GET request:
...
#### Solution 2: iFrame resize
...
### Metamon-Verse

Create a gopher proxy:
...
Then mount nfs.server:/data to create a soft link
...
Finally overwrite index.html to SSTI
...
With the hint that the IP starts with `219.`, we can brute-force the IP address.
...
### uml
...
### metatalk
...
### chaos [sandbox]

main.c
...
firmware.s
...
## Reverse

### cclemon
...
Obviously, the emulator also offers a build-in disassembler, but somehow I didn't notice that.... So I upgraded the [IDA processor module developed by the HITCON]

### analysis: W3rmup PHP (command 3)

Find a Norway proxy (I simply googled norway proxy and try each proxy to see if it works or not.), then curl -x http://{target_ip}:80 'http://{target_ip}/?mail=a|/readflag||@a.bc' from dnslib.server import DNSServer, DNSLogger, DNSRecord, RR import time import sys class TestResolver: def resolve(self,request,handler): q_name = str(request.q.get_qname()) print('[<-] ' + q_name) reply = request.reply() reply.add_answer(*RR.fromZone(q_name + " 0 A {target_ip}")) # my server's ip reply.add_answer(*

Documented artifact:
### baba is game
This challenge is basically a slightly modified version of the game [Baba is you](https://en.wikipedia.org/wiki/Baba_Is_You).

BabaCLI takes map file as argument, outputs several rules. After checking it with IDA, we found out that the program takes 7 kinds of inputs: w, a, s, d, x, r, l (and ends otherwise). The BabaCLI basically do the following operations after every input:

**Expected:** You can see [author's twitter](https://twitter.com/orange_8361/status/1467495104240062466) to get more details of this.

### Vulpixelize

#### Solution 1: DNS rebinding

Since the server does not check the `Host:` header, we can perform DNS rebinding on `0.0.0.0` and our server IP to exfitrate the flag.

You can read more about DNS rebinding in bookgin's blog: 
[Abusing DNS: Browser-based port scanning and DNS rebinding](https://bookgin.tw/2019/01/05/abusing-dns-browser-based-port-scanning-and-dns-rebinding/).

Create a dns server that provides multiple answers:
...
Then create a simple http server, which will exit immediately after processing one GET request:
...
#### Solution 2: iFrame resize
...
### Metamon-Verse

Create a gopher proxy:
...
Then mount nfs.server:/data to create a soft link
...
Finally overwrite index.html to SSTI
...
With the hint that the IP starts with `219.`, we can brute-force the IP address.
...
### uml
...
### metatalk
...
### chaos [sandbox]

main.c
...
firmware.s
...
## Reverse

### cclemon
...
Obviously, the emulator also offers a build-in disassembler, but somehow I didn't notice that.... So I upgraded the [IDA processor module developed by the HITCON]

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20211203-hitconctf2021/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20211203-hitconctf2021/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
