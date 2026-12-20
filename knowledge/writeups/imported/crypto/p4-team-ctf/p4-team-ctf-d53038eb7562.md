# Public Key Infrastructure (crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-791BB5691BBEBEA9`
> Repository: p4-team/ctf
> Original path: 2017-04-02-confidence-teaser/pki/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-04-02-confidence-teaser/pki/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2017 04 02 Confidence Teaser
**Difficulty:** 

## Description

PL In the task we get code running on the server. We can "register" a new user, and for given login name and set of binary bytes n we get RSA-encrypted with (65537, n) digital signature of string 'MSG = {n: ' + n + ', name: ' + name + '}'. Bytes n are simply casted to int. We can also "login" by providing login name, n and a proper signature, and this will give us the flag if we login as admin. Obviously we can't register "admin" and there is no way around the check here. The Digital Signature Algorithm is implemented with no issues here, so there is no vulnerability there. It took us a while to figure out the mistake and how to exploit it. The problem in the code is here: Value k should be

## Concept

PL In the task we get code running on the server. We can "register" a new user, and for given login name and set of binary bytes n we get RSA-encrypted with (65537, n) digital signature of string 'MSG = {n: ' + n + ', name: ' + name + '}'. Bytes n are simply casted to int. We can also "login" by providing login name, n and a proper signature, and this will give us the flag if we login as admin. Obviously we can't register "admin" and there is no way around the check here. The Digital Signature Algorithm is implemented with no issues here, so there is no vulnerability there. It took us a while to figure out the mistake and how to exploit it. The problem in the code is here: Value k should be

## Objective

Reproduce the documented solution for Public Key Infrastructure (crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG
- ENG (command 2)
- ENG (command 3)
- PL version

## Tools

python, file

## Phases

### analysis: ENG

PL In the task we get code running on the server. We can "register" a new user, and for given login name and set of binary bytes n we get RSA-encrypted with (65537, n) digital signature of string 'MSG = {n: ' + n + ', name: ' + name + '}'. Bytes n are simply casted to int. We can also "login" by providing login name, n and a proper signature, and this will give us the flag if we login as admin. Obviously we can't register "admin" and there is no way around the check here. The Digital Signature A

```python
def makeK(name, n):
  return 'K = {n: ' + n + ', name: ' + name + ', secret: ' + SECRET + '}'
```

### analysis: ENG (command 2)

PL In the task we get code running on the server. We can "register" a new user, and for given login name and set of binary bytes n we get RSA-encrypted with (65537, n) digital signature of string 'MSG = {n: ' + n + ', name: ' + name + '}'. Bytes n are simply casted to int. We can also "login" by providing login name, n and a proper signature, and this will give us the flag if we login as admin. Obviously we can't register "admin" and there is no way around the check here. The Digital Signature A

```python
def is_ok(data):
	if data.strip() == "CF *":
		return False
	if data.strip() == "CF":
		return False
	return True

def check_n(file):
	payload = open("colisions/"+file, "rb").read()[8:]
	n = int(payload.encode('hex'), 16)
	r = get(url="https://factordb.com/index.php?query="+str(n))	
	soup = BeautifulSoup(r.text)
	data = soup.getText().split("\n")
	return is_ok(data[data.index('Result:')+4])
```

### analysis: ENG (command 3)

PL In the task we get code running on the server. We can "register" a new user, and for given login name and set of binary bytes n we get RSA-encrypted with (65537, n) digital signature of string 'MSG = {n: ' + n + ', name: ' + name + '}'. Bytes n are simply casted to int. We can also "login" by providing login name, n and a proper signature, and this will give us the flag if we login as admin. Obviously we can't register "admin" and there is no way around the check here. The Digital Signature A

Documented artifact:
factors1 = [234616432627, 705869477985961204313551643916777744071330628233585786045998984992545254851001542557142933879996265894077678757754161926225017823868556053452942288402098017612976595081470669501660030315795007199720049960329731910224810022789423585714786440228952065540955255662140767866791612922576360776884260619L]

factors2 = [119851, 236017, 5854608817710130372948444562294396040006311067115965740712711205981029362712183315259168783815905208719000197236691607700100836391807927746833977891792631066541406816904680111217125634549418611669208807316369565620310660295144628581977856740654199823679135895590513942858128229967305158632385155587L]

### analysis: PL version

W zadaniu dostajemy kod działający na serwerze. Możemy "zarejestrować" nowego użytkownika, a dla danego loginu oraz pewnych danych binarnych n dostaniemy zaszyfrowane za pomocą RSA z (65537, n) cyfrowy podpis dla stringa 'MSG = {n: ' + n + ', name: ' + name + '}'. Bajty n są tutaj zwyczajnie rzutowane do inta. Możemy także "zalogować" się podając login, n oraz poprawny podpis i to da nam flagę jeśli zalogujemy się jako admin. Oczywiście nie możemy zarejestrować loginu "admin" i nie ma da się teg

```python
def makeK(name, n):
  return 'K = {n: ' + n + ', name: ' + name + ', secret: ' + SECRET + '}'
```

### analysis: PL version (command 2)

W zadaniu dostajemy kod działający na serwerze. Możemy "zarejestrować" nowego użytkownika, a dla danego loginu oraz pewnych danych binarnych n dostaniemy zaszyfrowane za pomocą RSA z (65537, n) cyfrowy podpis dla stringa 'MSG = {n: ' + n + ', name: ' + name + '}'. Bajty n są tutaj zwyczajnie rzutowane do inta. Możemy także "zalogować" się podając login, n oraz poprawny podpis i to da nam flagę jeśli zalogujemy się jako admin. Oczywiście nie możemy zarejestrować loginu "admin" i nie ma da się teg

```python
def is_ok(data):
	if data.strip() == "CF *":
		return False
	if data.strip() == "CF":
		return False
	return True

def check_n(file):
	payload = open("colisions/"+file, "rb").read()[8:]
	n = int(payload.encode('hex'), 16)
	r = get(url="https://factordb.com/index.php?query="+str(n))	
	soup = BeautifulSoup(r.text)
	data = soup.getText().split("\n")
	return is_ok(data[data.index('Result:')+4])
```

### analysis: PL version (command 3)

W zadaniu dostajemy kod działający na serwerze. Możemy "zarejestrować" nowego użytkownika, a dla danego loginu oraz pewnych danych binarnych n dostaniemy zaszyfrowane za pomocą RSA z (65537, n) cyfrowy podpis dla stringa 'MSG = {n: ' + n + ', name: ' + name + '}'. Bajty n są tutaj zwyczajnie rzutowane do inta. Możemy także "zalogować" się podając login, n oraz poprawny podpis i to da nam flagę jeśli zalogujemy się jako admin. Oczywiście nie możemy zarejestrować loginu "admin" i nie ma da się teg

Documented artifact:
factors1 = [234616432627, 705869477985961204313551643916777744071330628233585786045998984992545254851001542557142933879996265894077678757754161926225017823868556053452942288402098017612976595081470669501660030315795007199720049960329731910224810022789423585714786440228952065540955255662140767866791612922576360776884260619L]

factors2 = [119851, 236017, 5854608817710130372948444562294396040006311067115965740712711205981029362712183315259168783815905208719000197236691607700100836391807927746833977891792631066541406816904680111217125634549418611669208807316369565620310660295144628581977856740654199823679135895590513942858128229967305158632385155587L]

## Source

- Repository: `p4-team/ctf`
- Path: `2017-04-02-confidence-teaser/pki/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-04-02-confidence-teaser/pki/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
