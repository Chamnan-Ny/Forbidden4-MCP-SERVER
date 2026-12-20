# Unknown - Inside Secret Base

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51C5E96505BFE54F`
> Repository: Dvd848/CTFs
> Original path: 2021_GoogleCTF_BQ/17_Unknown_-_Inside_Secret_Base.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_GoogleCTF_BQ/17_Unknown_-_Inside_Secret_Base.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2021 GoogleCTF BQ
**Difficulty:** 

## Description

You are walking through a corridor, but hey, what was that?! Changing room, you enter and find a uniform, you put it on, wow, you’re hot in uniform! You peek outside, and notice a sign on the wall that says "Master office, 100m". You close the door and plan your next steps. You're pretty close to completing your mission, but if anything goes wrong everything you've learnt will be lost. So you pull out your laptop, write down everything you know, encrypt it, hit send, and in horror watch an error appearing on the screen! You start investigating and quickly find out that a few blocks on your SSD chose this moment to die. But it gets worse - one of these blocks contained an encoding routine you needed for the data! No matter, you can implement it yourself in a few minutes, right? Challenge: Playing golf (misc) What luck! You found the official documentation of the protocol with an example i

## Concept

You are walking through a corridor, but hey, what was that?! Changing room, you enter and find a uniform, you put it on, wow, you’re hot in uniform! You peek outside, and notice a sign on the wall that says "Master office, 100m". You close the door and plan your next steps. You're pretty close to completing your mission, but if anything goes wrong everything you've learnt will be lost. So you pull out your laptop, write down everything you know, encrypt it, hit send, and in horror watch an error appearing on the screen! You start investigating and quickly find out that a few blocks on your SSD chose this moment to die. But it gets worse - one of these blocks contained an encoding routine you needed for the data! No matter, you can implement it yourself in a few minutes, right? Challenge: Playing golf (misc) What luck! You found the official documentation of the protocol with an example i

## Objective

Reproduce the documented solution for Unknown - Inside Secret Base and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python

## Phases

### exploitation: Solution

This is a code golf challenge. We need to implement the encoding protocol in less than 235 bytes. The largest chunk of data in the protocol is the XOR table. We can easily compress it once we notice that it is composed of the first 1000 prime numbers. This means we can reuse a golfed prime number generator such as the one here. We get: Notice that we use this opportunity to XOR the prime number with 0xff (i.e. mod it with 256) like step2_encrypt_data does. We also create a function to provide th

```python
k=P=1
p=[]
while k0: p+=[k%256]
 P*=k*k;k+=1
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/17_ Unknown_-_Inside_Secret_Base]
└─$ nc playing-golf.2021.ctfcompetition.com 1337
== proof-of-work: disabled ==
Please send your code followed by a line containing only #END
- We will rstrip the lines for you btw.
- Time limit is 5 seconds.
b=bytes
k=P=1
p=[]
while k0: p+=[k%256]
 P*=k*k;k+=1
v=lambda d,s:d+b'\0'*3+b'\x1a'+b(range(s,s+26))
encode=lambda m:b(g^e for g,e in zip(v(b'BEGN',97)+b'DATA'+__import__('struct').pack(">I",len(m))+m+v(b'END.',65),p))
#END
Testing your code (length 232)...
[I][2021-08-30T13:30:10+0000] Mode: STANDALONE_ONCE
[I][2021-08-30T13:30:10+0000] Jail parameters: hostname:'NSJAIL', chroot:'/', process:'/usr/bin/python3', bind:[::]:0, max_conns:0, max_conns_per_ip:0, time_limit:5, personality:0, daemonize:false, clone_newnet:true, clone_newuser:true, clone_newns:true, clone_newpid:true, clone_newipc:true, clone_newuts:true, clone_newcgroup:false, clone_newtime:false, keep_caps:false, disable_no_new_privs:fa

### exploitation: Solution (command 2)

This is a code golf challenge. We need to implement the encoding protocol in less than 235 bytes. The largest chunk of data in the protocol is the XOR table. We can easily compress it once we notice that it is composed of the first 1000 prime numbers. This means we can reuse a golfed prime number generator such as the one here. We get: Notice that we use this opportunity to XOR the prime number with 0xff (i.e. mod it with 256) like step2_encrypt_data does. We also create a function to provide th

```python
b=bytes
v=lambda d,s:d+b'\0'*3+b'\x1a'+b(range(s,s+26))
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/17_ Unknown_-_Inside_Secret_Base]
└─$ nc playing-golf.2021.ctfcompetition.com 1337
== proof-of-work: disabled ==
Please send your code followed by a line containing only #END
- We will rstrip the lines for you btw.
- Time limit is 5 seconds.
b=bytes
k=P=1
p=[]
while k0: p+=[k%256]
 P*=k*k;k+=1
v=lambda d,s:d+b'\0'*3+b'\x1a'+b(range(s,s+26))
encode=lambda m:b(g^e for g,e in zip(v(b'BEGN',97)+b'DATA'+__import__('struct').pack(">I",len(m))+m+v(b'END.',65),p))
#END
Testing your code (length 232)...
[I][2021-08-30T13:30:10+0000] Mode: STANDALONE_ONCE
[I][2021-08-30T13:30:10+0000] Jail parameters: hostname:'NSJAIL', chroot:'/', process:'/usr/bin/python3', bind:[::]:0, max_conns:0, max_conns_per_ip:0, time_limit:5, personality:0, daemonize:false, clone_newnet:true, clone_newuser:true, clone_newns:true, clone_newpid:true, clone_newipc:true, clone_newuts:true, clone_newcgroup:false, clone_newtime:false, keep_caps:false, disable_no_new_privs:fa

### exploitation: Solution (command 3)

This is a code golf challenge. We need to implement the encoding protocol in less than 235 bytes. The largest chunk of data in the protocol is the XOR table. We can easily compress it once we notice that it is composed of the first 1000 prime numbers. This means we can reuse a golfed prime number generator such as the one here. We get: Notice that we use this opportunity to XOR the prime number with 0xff (i.e. mod it with 256) like step2_encrypt_data does. We also create a function to provide th

```python
>>> v(b'BEGN',97)
b'BEGN\x00\x00\x00\x1aabcdefghijklmnopqrstuvwxyz'
>>> v(b'END.',65)
b'END.\x00\x00\x00\x1aABCDEFGHIJKLMNOPQRSTUVWXYZ'
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/17_ Unknown_-_Inside_Secret_Base]
└─$ nc playing-golf.2021.ctfcompetition.com 1337
== proof-of-work: disabled ==
Please send your code followed by a line containing only #END
- We will rstrip the lines for you btw.
- Time limit is 5 seconds.
b=bytes
k=P=1
p=[]
while k0: p+=[k%256]
 P*=k*k;k+=1
v=lambda d,s:d+b'\0'*3+b'\x1a'+b(range(s,s+26))
encode=lambda m:b(g^e for g,e in zip(v(b'BEGN',97)+b'DATA'+__import__('struct').pack(">I",len(m))+m+v(b'END.',65),p))
#END
Testing your code (length 232)...
[I][2021-08-30T13:30:10+0000] Mode: STANDALONE_ONCE
[I][2021-08-30T13:30:10+0000] Jail parameters: hostname:'NSJAIL', chroot:'/', process:'/usr/bin/python3', bind:[::]:0, max_conns:0, max_conns_per_ip:0, time_limit:5, personality:0, daemonize:false, clone_newnet:true, clone_newuser:true, clone_newns:true, clone_newpid:true, clone_newipc:true, clone_newuts:true, clone_newcgroup:false, clone_newtime:false, keep_caps:false, disable_no_new_privs:fa

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_GoogleCTF_BQ/17_Unknown_-_Inside_Secret_Base.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_GoogleCTF_BQ/17_Unknown_-_Inside_Secret_Base.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
