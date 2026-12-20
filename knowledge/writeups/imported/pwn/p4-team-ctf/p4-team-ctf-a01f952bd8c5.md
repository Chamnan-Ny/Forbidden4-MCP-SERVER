# pwn 300 ftp2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B288F29FFEC11A19`
> Repository: p4-team/ctf
> Original path: 2015-09-16-csaw/pwn_300_ftp2/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-09-16-csaw/pwn_300_ftp2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** 2015 09 16 CSAW
**Difficulty:** 

## Description

ENG nc {target_ip} 12012 ftp_0319deb1c1c033af28613c57da686aa7 Pobieramy zalinkowany plik i ładujemy do IDY. Jest to faktycznie, zgodnie z opisem, serwer FTP - ten sam co w zadaniu FTP (re 300). Wiemy że flaga znajduje się gdzieś na serwerze. Mamy też username i hasło. Spróbowaliśmy najpierw dorwać się do serwera FTP w cywilizowany sposób - po prostu łącząc się klientem FTP. Niestety, nie wyszło (ani filezilla, ani webowe klienty nie dały rady - jednak widać ten serwer FTP nie był tak kompatybilny jak moglibyśmy liczyć). Napisaliśmy więc trywialnego klienta FTP, łączącego się z serwerem: client.py: process.py: I tutaj zdarzyła się dziwna rzecz - wylistowaliśmy katalog po połączeniu się (pol

## Concept

ENG nc {target_ip} 12012 ftp_0319deb1c1c033af28613c57da686aa7 Pobieramy zalinkowany plik i ładujemy do IDY. Jest to faktycznie, zgodnie z opisem, serwer FTP - ten sam co w zadaniu FTP (re 300). Wiemy że flaga znajduje się gdzieś na serwerze. Mamy też username i hasło. Spróbowaliśmy najpierw dorwać się do serwera FTP w cywilizowany sposób - po prostu łącząc się klientem FTP. Niestety, nie wyszło (ani filezilla, ani webowe klienty nie dały rady - jednak widać ten serwer FTP nie był tak kompatybilny jak moglibyśmy liczyć). Napisaliśmy więc trywialnego klienta FTP, łączącego się z serwerem: client.py: process.py: I tutaj zdarzyła się dziwna rzecz - wylistowaliśmy katalog po połączeniu się (pol

## Objective

Reproduce the documented solution for pwn 300 ftp2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL
- PL (command 2)
- ENG version
- ENG version (command 2)

## Tools

netcat, python, file

## Phases

### analysis: PL

ENG nc {target_ip} 12012 ftp_0319deb1c1c033af28613c57da686aa7 Pobieramy zalinkowany plik i ładujemy do IDY. Jest to faktycznie, zgodnie z opisem, serwer FTP - ten sam co w zadaniu FTP (re 300). Wiemy że flaga znajduje się gdzieś na serwerze. Mamy też username i hasło. Spróbowaliśmy najpierw dorwać się do serwera FTP w cywilizowany sposób - po prostu łącząc się klientem FTP. Niestety, nie wyszło (ani filezilla, ani webowe klienty nie dały rady - jednak widać ten serwer FTP nie był tak kompatybi

```text
import socket
import subprocess

HOST = '{target_ip}' 
s = socket.socket()
s.connect((HOST, 12012))

def send(t):
    print t
    s.send(t)

def recv():
    msg = s.recv(9999)
    print msg
    return msg

recv()
send('USER blankwall\n')
recv()
send('PASS TkCWRy')
recv()
recv()

while True:
    print ">>",
    i = raw_input() + '\n'
    send(i)
    msg = recv()
    if 'PASV succesful' in msg:
        port = int(msg.split()[-1])
        print port
        subprocess.Popen(['python', 'process.py', str(port)])
```

### analysis: PL (command 2)

ENG nc {target_ip} 12012 ftp_0319deb1c1c033af28613c57da686aa7 Pobieramy zalinkowany plik i ładujemy do IDY. Jest to faktycznie, zgodnie z opisem, serwer FTP - ten sam co w zadaniu FTP (re 300). Wiemy że flaga znajduje się gdzieś na serwerze. Mamy też username i hasło. Spróbowaliśmy najpierw dorwać się do serwera FTP w cywilizowany sposób - po prostu łącząc się klientem FTP. Niestety, nie wyszło (ani filezilla, ani webowe klienty nie dały rady - jednak widać ten serwer FTP nie był tak kompatybi

```text
import socket
import sys

HOST = '{target_ip}' 

port = int(sys.argv[1])
t = socket.socket()
t.connect((HOST, port))
print t.recv(99999999)
```

### analysis: ENG version

nc {target_ip} 12012 ftp_0319deb1c1c033af28613c57da686aa7 W download the binary and load it into IDA. It is in fact a FTP server - the same as in the task FTP (re 300). We know that the flag is somewhere on the server. We also have already the username and password. We tried to connect to the server with an actual FTP client. Unfortunately it didn't work (neither filezilla nor any web clients could do it - apparently this FTP server was not as standard as we hoped). Therefore we made a trivial

```text
import socket
import subprocess

HOST = '{target_ip}' 
s = socket.socket()
s.connect((HOST, 12012))

def send(t):
    print t
    s.send(t)

def recv():
    msg = s.recv(9999)
    print msg
    return msg

recv()
send('USER blankwall\n')
recv()
send('PASS TkCWRy')
recv()
recv()

while True:
    print ">>",
    i = raw_input() + '\n'
    send(i)
    msg = recv()
    if 'PASV succesful' in msg:
        port = int(msg.split()[-1])
        print port
        subprocess.Popen(['python', 'process.py', str(port)])
```

### analysis: ENG version (command 2)

nc {target_ip} 12012 ftp_0319deb1c1c033af28613c57da686aa7 W download the binary and load it into IDA. It is in fact a FTP server - the same as in the task FTP (re 300). We know that the flag is somewhere on the server. We also have already the username and password. We tried to connect to the server with an actual FTP client. Unfortunately it didn't work (neither filezilla nor any web clients could do it - apparently this FTP server was not as standard as we hoped). Therefore we made a trivial

```text
import socket
import sys

HOST = '{target_ip}' 

port = int(sys.argv[1])
t = socket.socket()
t.connect((HOST, port))
print t.recv(99999999)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2015-09-16-csaw/pwn_300_ftp2/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-09-16-csaw/pwn_300_ftp2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
