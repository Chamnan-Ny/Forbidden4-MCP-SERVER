# rev05

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F00B3F77B9B19F96`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/whitehat-grandprix-2018/rev05.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/whitehat-grandprix-2018/rev05.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2018
**Difficulty:** 

## Description

rev05 writeup =============== Reversing the ctfq.exe binary, we notice the main function first calls sub_401090. This looks to be connecting to {target_ip}:8888 and sends 111|test|test|test and waits for the response of "Ok fine". If we play around with this socket, we notice that there seem to be specific correct IDs like 111. We write a brute force script that runs through all the IDs in the range mentioned to see if we can find something interesting. Running this, we find besides 111 one other valid ID in 720. If we use the view command with 720, we see it's giving an error for "wrong company". If we remember the problem statement, we had a list of companies in it. We try all those companies to see if something works. So, if we send the company name fis, we get back a code. If we reverse through the rest of the program, we will find a serial key generation routine in sub_401310. It t

## Concept

rev05 writeup =============== Reversing the ctfq.exe binary, we notice the main function first calls sub_401090. This looks to be connecting to {target_ip}:8888 and sends 111|test|test|test and waits for the response of "Ok fine". If we play around with this socket, we notice that there seem to be specific correct IDs like 111. We write a brute force script that runs through all the IDs in the range mentioned to see if we can find something interesting. Running this, we find besides 111 one other valid ID in 720. If we use the view command with 720, we see it's giving an error for "wrong company". If we remember the problem statement, we had a list of companies in it. We try all those companies to see if something works. So, if we send the company name fis, we get back a code. If we reverse through the rest of the program, we will find a serial key generation routine in sub_401310. It t

## Objective

Reproduce the documented solution for rev05 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

pwntools

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** material.grandprix.whitehatvn.com/re05

This program is a keygen of a vendor. Many company (bkav,vtv,vtc,voz,vna,fpt,fis.....) used software with license provided from it. Our boss want to find some secrect license! Do it.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
SOCKET sub_4014A0()
{
  DWORD v0; // eax
  SOCKET v1; // edi
  DWORD v2; // eax
  DWORD v3; // eax
  struct sockaddr name; // [esp+8h] [ebp-1A8h]
  struct WSAData WSAData; // [esp+18h] [ebp-198h]

  name.sa_family = 2;
  *(_DWORD *)&name.sa_data[2] = inet_addr("{target_ip}");
  *(_WORD *)name.sa_data = htons(0x22B8u);
  WSAStartup(0x202u, &WSAData);
  v0 = GetLastError();
  sub_401010("startup socket er %d ", v0);
  v1 = socket(2, 1, 6);
  v2 = GetLastError();
  sub_401010("socket er %d ", v2);
  connect(v1, &name, 16);
  v3 = GetLastError();
  sub_401010("connect er %d\n", v3);
  if ( v1 == -1 )
    sub_4052AB("Pause");
  return v1;
}

int sub_401090()
{
  v0 = sub_4014A0();
  s = v0;
  v1 = send(v0, "111|test|test|test\n", 19, 0);
  if ( v1 == -1 || v1 != 19 )
    sub_401010("\nsend error %x\n", v1);
  v2 = s;
  memset(&buf, 0, 0x800u);
  Sleep(0x3E8u);
  v3 = recv(v2, &buf, 2048, 0);
  v4 = v3;
  if ( v3 > 0 )
  {
    v5 = malloc(v3);
    memmove(v5, &buf, v4);
  }
  else
  {
    v5 = 0;
  }
  if ( !strstr((const char *)v5, "Ok fine") )
    exit(0);
  return sub_401010("\n work ok\n");
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
{target_ip}.vultr.com [{target_ip}] 8888 (?) open
111|test|test|test
Ok fine
1|||
wrong id
 id looklike 000-999
500|||
wrong id
 id looklike 000-999

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```py
from pwn import *

context.log_level = 'error'

for i in range(1000):
    proc = remote('{target_ip}', 8888)
    curr = str(i).zfill(3)
    proc.sendline(curr + '|||')
    resp = proc.recvline()
    print '{} - {}'.format(curr, repr(resp))
    proc.close()
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
716 - 'wrong id\n'
717 - 'wrong id\n'
718 - 'wrong id\n'
719 - 'wrong id\n'
720 - 'wrong view command\n'
721 - 'wrong id\n'
722 - 'wrong id\n'
723 - 'wrong id\n'

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** 720|view||
wrong company

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/whitehat-grandprix-2018/rev05.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/whitehat-grandprix-2018/rev05.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
