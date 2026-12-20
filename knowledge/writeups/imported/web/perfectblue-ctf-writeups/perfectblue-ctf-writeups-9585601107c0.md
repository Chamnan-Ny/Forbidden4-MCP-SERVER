# Bookhub

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-14FA9026E9B86701`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/RealWorldCTF-2018/bookhub.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/RealWorldCTF-2018/bookhub.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `deserialization`
**Platform:** 2018
**Difficulty:** 

## Description

Public 2018 write-up for Bookhub.

## Concept

Reproduce the documented solution for Bookhub and recover the flag.

## Objective

Reproduce the documented solution for Bookhub and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

nmap, curl, python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** How to pwn bookhub?  
  
[http://{target_ip}:8080/](http://{target_ip}:8080/)  
  
hint: www.zip

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** As you would suspect, www.zip contained the source code of all the web app. Fortunately for me, it was written in Flask and I'm quite familiar with Flask.

The login happens in `bookhub/forms.user.py`

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def get_remote_addr():
    address = flask.request.headers.get('X-Forwarded-For', flask.request.remote_addr)

    try:
        ipaddress.ip_address(address)
    except ValueError:
        return None
    else:
        return address
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
sudo nmap -A -O -Pn {target_ip}
[sudo] password for jazzy:

Starting Nmap 7.01 ( https://nmap.org ) at 2018-07-29 23:22 PDT
Nmap scan report for ec2-18-213-16-123.compute-1.amazonaws.com ({target_ip})
Host is up (0.056s latency).
Not shown: 995 closed ports
PORT      STATE    SERVICE VERSION
22/tcp    open     ssh     OpenSSH 7.2p2 Ubuntu 4ubuntu2.4 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey:
|   2048 56:5e:e6:61:1d:d8:e4:ab:24:fa:00:da:eb:ec:7c:ad (RSA)
|_  256 63:d4:e2:fc:41:59:90:83:b3:37:8a:4c:04:b9:93:96 (ECDSA)
25/tcp    filtered smtp
113/tcp   filtered ident
5000/tcp  open     http    nginx 1.15.2
|_http-server-header: nginx/1.15.2
|_http-title: pwnhub_6672
10010/tcp open     rxapi?
.....
Device type: general purpose|phone|storage-misc|WAP
Running (JUST GUESSING): Linux 3.X|2.6.X|4.X|2.4.X (95%), Google Android 5.X (93%), HP embedded (90%)
OS CPE: cpe:/o:linux:linux_kernel:3 cpe:/o:linux:linux_kernel:2.6 cpe:/o:google:android:5.0.2 cpe:/o:linux:linux_kernel:4 cpe:/h:hp:p2000_g3 cpe:/o:linux:linux_kernel:2.6.22 cpe:/o:linux:linux_kernel:2.4
Aggressive OS guesses: Linux 3.10 - 3.19 (95%), Linux 3.2 - 3.8 (95%), Linux 2.6.26 - 2.6.35 (93%), Linux 2.6.32 - 3.13 (93%), Android 5.0.2 (93%), Linux 3.2 - 3.10 (93%), Linux 3.2 - 3.13 (93%), Linux 3.2 - 4.0 (93%), Linux 2.6.23 - 2.6.38 (92%), Linux 3.10 (92%)
No exact OS matches for host (test conditions non-ideal).
Network Distance: 1 hop
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

TRACEROUTE (using port 445/tcp)
HOP RTT     ADDRESS
1   2.78 ms ec2-18-213-16-123.compute-1.amazonaws.com ({target_ip})

OS and Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 334.85 seconds
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
if app.debug:
    """
    For CTF administrator, only running in debug mode
    """

    @user_blueprint.route('/admin/system/')
    @login_required
    def system():
...

    @user_blueprint.route('/admin/system/change_name/', methods=['POST'])
    @login_required
    def change_name():
...

    @login_required
    @user_blueprint.route('/admin/system/refresh_session/', methods=['POST'])
    def refresh_session():
....

        return flask.jsonify(dict(status=status))
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
@login_required
    @user_blueprint.route('/admin/system/refresh_session/', methods=['POST'])
    def refresh_session():
        """
        delete all session except the logined user

        :return: json
        """
        ...
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/RealWorldCTF-2018/bookhub.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/RealWorldCTF-2018/bookhub.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
