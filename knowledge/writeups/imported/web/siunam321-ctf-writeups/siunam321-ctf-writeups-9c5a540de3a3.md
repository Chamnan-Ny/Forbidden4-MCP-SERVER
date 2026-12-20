# Spyce

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A2397FB7C9DBDF1D`
> Repository: siunam321/CTF-Writeups
> Original path: HKCERT-CTF-2022/Web/Spyce/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2022/Web/Spyce/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** HKCERT CTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge difficulty: ★☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge difficulty: ★☆☆☆☆

## Objective

Reproduce the documented solution for Spyce and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

python, file

## Phases

### flag_recovery: Find the flag

In this challenge, we can download an attachment: Dockerfile: chal-a: Spyce 2.1.3? Let's look at are there any public exploits via searchsploit: Some XSS exploits? That's not helpful, as I don't see any account that I can hijack. Hmm... Let's poking around the web page! Let's click on Hello, world! In here, we can there is a Source for this page! Which would be helpful for us! Hmm... Looks like the path GET parameter might vulnerable to Local File Inclusion (LFI)! Which in URL decoded: Armed wit

Documented artifact:
┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Web/Spyce]
└─# unzip spyce_222c677640e7721636b146c58425aee3.zip 
Archive:  spyce_222c677640e7721636b146c58425aee3.zip
  inflating: Dockerfile

**Expected:** %2Fhome%2Fspwnce%2Fwww%2Fdocs%2Fexamples%2Fhello.spy

### flag_recovery: Find the flag (command 2)

In this challenge, we can download an attachment: Dockerfile: chal-a: Spyce 2.1.3? Let's look at are there any public exploits via searchsploit: Some XSS exploits? That's not helpful, as I don't see any account that I can hijack. Hmm... Let's poking around the web page! Let's click on Hello, world! In here, we can there is a Source for this page! Which would be helpful for us! Hmm... Looks like the path GET parameter might vulnerable to Local File Inclusion (LFI)! Which in URL decoded: Armed wit

Documented artifact:
FROM python:2.7.18-buster

COPY flag1 /flag1
COPY flag2 /flag2
RUN mv /flag2 /flag2-$(cat /dev/urandom | tr -dc 'a-zA-Z0-9' | fold -w 64 | head -n 1)
RUN chown root /flag* && chmod 444 /flag*

RUN pip install SQLAlchemy pysqlite
RUN apt-get -y update && apt-get install -y sqlite cron

RUN useradd spwnce --create-home
USER spwnce 
WORKDIR /home/spwnce

COPY spyce-2.1-3.zip /tmp
RUN unzip /tmp/spyce-2.1-3.zip -d /tmp

# fix the reserved word 'as' and 'with'
COPY --chown=spwnce:spwnce spyce.py /tmp/spyce-2.1/spyce.py     
COPY --chown=spwnce:spwnce form.py /tmp/spyce-2.1/tags/form.py 

RUN cp -R /tmp/spyce-2.1/* /home/spwnce/

# backup and recovery
USER root
RUN mv /tmp/spyce-2.1/* /root/
RUN crontab -l | { cat; echo "*/1 * * * * cp -Rp /root/* /home/spwnce"; } | crontab
COPY entrypoint.sh /entrypoint.sh
RUN chmod 555 /entrypoint.sh

CMD ["/entrypoint.sh"]

**Expected:** %2Fhome%2Fspwnce%2Fwww%2Fdocs%2Fexamples%2Fhello.spy

### flag_recovery: Find the flag (command 3)

In this challenge, we can download an attachment: Dockerfile: chal-a: Spyce 2.1.3? Let's look at are there any public exploits via searchsploit: Some XSS exploits? That's not helpful, as I don't see any account that I can hijack. Hmm... Let's poking around the web page! Let's click on Hello, world! In here, we can there is a Source for this page! Which would be helpful for us! Hmm... Looks like the path GET parameter might vulnerable to Local File Inclusion (LFI)! Which in URL decoded: Armed wit

Documented artifact:
┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Web/Spyce]
└─# searchsploit Spyce 2.1.3
-------------------------------------------------------------------------------------------------------- ---------------------------------
 Exploit Title                                                                                          |  Path
-------------------------------------------------------------------------------------------------------- ---------------------------------
Spyce 2.1.3 - '/docs/examples/redirect.spy' Multiple Cross-Site Scripting Vulnerabilities               | php/webapps/31265.txt
Spyce 2.1.3 - '/spyce/examples/formtag.spy' Multiple Cross-Site Scripting Vulnerabilities               | php/webapps/31269.txt
Spyce 2.1.3 - 'docs/examples/handlervalidate.spy?x' Cross-Site Scripting                                | php/webapps/31266.txt
Spyce 2.1.3 - 'spyce/examples/getpost.spy?Name' Cross-Site Scripting                                    | php/webapps/31268

**Expected:** %2Fhome%2Fspwnce%2Fwww%2Fdocs%2Fexamples%2Fhello.spy

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HKCERT-CTF-2022/Web/Spyce/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2022/Web/Spyce/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
