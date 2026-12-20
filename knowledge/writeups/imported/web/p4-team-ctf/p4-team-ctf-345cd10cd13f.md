# B3tterS0ci4lN3twork (web 50)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD2B632334A222C4`
> Repository: p4-team/ctf
> Original path: 2017-08-25-hackit/web50/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-08-25-hackit/web50/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** 2017 08 25 Hackit
**Difficulty:** 

## Description

PL In the task we get access to some webpage. We can register and log in. In this webpage we can send messages to other users and there is a clear XSS in the messages. This pointed us (and many other players) in wrong direction. We can also change password and upload avatar, but it takes only .png/.jpg files. Once the hint was released we had to change the approach -> CVE has to be about some real software, webserver, php version etc. All seemed right, but we decided to check how the avatar is uploaded to the server, and we found out that it is using wget 1.15. It's not the latest version, so it's a good candidate for some know vulnerabilty. Some looking around and we found: https://legalhac

## Concept

PL In the task we get access to some webpage. We can register and log in. In this webpage we can send messages to other users and there is a clear XSS in the messages. This pointed us (and many other players) in wrong direction. We can also change password and upload avatar, but it takes only .png/.jpg files. Once the hint was released we had to change the approach -> CVE has to be about some real software, webserver, php version etc. All seemed right, but we decided to check how the avatar is uploaded to the server, and we found out that it is using wget 1.15. It's not the latest version, so it's a good candidate for some know vulnerabilty. Some looking around and we found: https://legalhac

## Objective

Reproduce the documented solution for B3tterS0ci4lN3twork (web 50) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG
- PL version

## Tools

wget, python, file

## Phases

### analysis: ENG

PL In the task we get access to some webpage. We can register and log in. In this webpage we can send messages to other users and there is a clear XSS in the messages. This pointed us (and many other players) in wrong direction. We can also change password and upload avatar, but it takes only .png/.jpg files. Once the hint was released we had to change the approach -> CVE has to be about some real software, webserver, php version etc. All seemed right, but we decided to check how the avatar is u

```python
while True:
	command = raw_input(">")
	print urllib2.urlopen(WEBSHELL_URL+"?cmd="+command).read()
```

### analysis: PL version

W zadaniu dostajemy link do strony internetowej. Możemy się tam zarejestrować i zalogować. Strona pozwala wysyłać wiadomości między użytkownikami i jest tam ewidentna podatność XSS. To skierowało nas (i wiele innych osób) na złe tory. Na stronie możemy też zminić hasło oraz uploadować avatar, ale tylko .png/.jpg. Po udostępnieniu podpowiedzi musieliśmy zmienić podejscie -> CVE musi dotyczyć jakiegoś prawdziwego oprogramowania, serwera, wersji php itd. Wszystko wyglądało dobrze, ale postanowiśmy

```python
while True:
	command = raw_input(">")
	print urllib2.urlopen(WEBSHELL_URL+"?cmd="+command).read()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-08-25-hackit/web50/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-08-25-hackit/web50/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
