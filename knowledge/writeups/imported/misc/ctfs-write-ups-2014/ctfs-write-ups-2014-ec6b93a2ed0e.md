# Nuit du Hack CTF Qualifications: Nightly Auth

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A1A0347C5122ED80`
> Repository: ctfs/write-ups-2014
> Original path: nuit-du-hack-ctf-qualifications/nightly-auth/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/nuit-du-hack-ctf-qualifications/nightly-auth/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Nuit Du Hack CTF Qualifications
**Difficulty:** 

## Description

The provided Nightlyauth.tar.gz file contains parts of the source code for a server-side script and a client. The server reads the client data until it sends a packet ending with \x45\x4f\x53 (EOS). After receiving all the client data, the server checks if the supplied username is valid. Let’s take a look at the client. 1. The client first sends a get_challenge (Opcode: 1) request, with an UID and a password. 2. The server answers with a token. The size differs with every packet. 3. The client sends an auth_packet (Opcode: 2) with the same UID, the same password and the token sent by the server. After trying the client with username 1, the server sent me a token. The same thing happened for

## Concept

The provided Nightlyauth.tar.gz file contains parts of the source code for a server-side script and a client. The server reads the client data until it sends a packet ending with \x45\x4f\x53 (EOS). After receiving all the client data, the server checks if the supplied username is valid. Let’s take a look at the client. 1. The client first sends a get_challenge (Opcode: 1) request, with an UID and a password. 2. The server answers with a token. The size differs with every packet. 3. The client sends an auth_packet (Opcode: 2) with the same UID, the same password and the token sent by the server. After trying the client with username 1, the server sent me a token. The same thing happened for

## Objective

Reproduce the documented solution for Nuit du Hack CTF Qualifications: Nightly Auth and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file

## Phases

### analysis: Write-up

The provided Nightlyauth.tar.gz file contains parts of the source code for a server-side script and a client. The server reads the client data until it sends a packet ending with \x45\x4f\x53 (EOS). After receiving all the client data, the server checks if the supplied username is valid. Let’s take a look at the client. 1. The client first sends a get_challenge (Opcode: 1) request, with an UID and a password. 2. The server answers with a token. The size differs with every packet. 3. The client s

```python
while line[-3:] != "\x45\x4f\x53":
  data = socket.recv(1024)
  if not data:
    break
  line += data
  cur_data += 1
  # If the client have sent too much packets, kick it.
  if cur_data >= max_data:
    kick_notice(socket,"Too much data.")
    line = ""
    break
if line:
  print("[~] Checking token.")
  auth_class.check_token(line)
```

**Expected:** [~] Uid: 3240 took: 0.068480 (32% completed)
[~] Uid: 3241 took: 0.069281 (32% completed)
[~] Uid: 3242 took: 0.069874 (32% completed)
[~] Uid: 3243 took: 0.224517 (32% completed)
[+] Possible valid UID: 3243 found in 484 seconds.
[~] Test n°0: 0.215680
[+] BANGARANG!
[~] Test n°1: 0.217219
[+] BANGARANG!
[~] Test n°2: 0.208675
[+] BANGARANG!
[~] Test n°3: 0.199905
[+] BANGARANG!
[~] Test n°4: 0.229774
[+] BANGARANG!
[~] Test n°5: 0.208620
[+] BANGARANG!
[~] Test n°6: 0.193230
[+] BANGARANG!
[~] Test n°7: 0.204750
[+] BANGARANG!
[~] Test n°8: 0.215756
[+] BANGARANG!
[~] Test n°9: 0.211181
[+] BANGARANG!
[~] Test n°10: 0.196094
[+] BANGARANG!
[~] Test n°11: 0.213732
[+] BANGARANG!
[~] Test n°12: 0.197914
[+] BANGARANG!
[~] Test n°13: 0.195056
[+] BANGARANG!
[~] Test n°14: 0.210873
[+] BANGARANG!
[~] Test n°15: 0.201116
[+] BANGARANG!
[~] Test n°16: 0.218596
[+] BANGARANG!
[~] Test n°17: 0.216802
[+] BANGARANG!
[~] Test n°18: 0.215007
[+] BANGARANG!
[~] Test n°19: 0.222972
[+] BANGARANG!
...
Nightlysploit $> nico
[~] Sending get_challenge
[~] Got challenge... Sending auth.
[~] Auth failed...
[~] Auth failed...
[~] Auth failed...
[~] Auth failed...
[~] Auth failed...
...
Nightlysploit

### analysis: Write-up (command 2)

The provided Nightlyauth.tar.gz file contains parts of the source code for a server-side script and a client. The server reads the client data until it sends a packet ending with \x45\x4f\x53 (EOS). After receiving all the client data, the server checks if the supplied username is valid. Let’s take a look at the client. 1. The client first sends a get_challenge (Opcode: 1) request, with an UID and a password. 2. The server answers with a token. The size differs with every packet. 3. The client s

```python
def check_token(self,token):
  print("[~] Processing token...")
  # Split the data and check the opcode.
  data = re.split(regexsplitter, token)
  if data[0] == "1":
    print("[+] TOKEN_REQUEST !")
    # Check if the user is valid...
    if check_username(data[1]):
      print("[+] Valid UserID :)")
      # Generate a token for the client.
      self.process(data)
    else:
      print("[!] Bad UserID...")
      self.fail()
  elif data[0] == "2":
    print("[+] AUTH_REQUEST !")
    self.process(data)
```

**Expected:** [~] Uid: 3240 took: 0.068480 (32% completed)
[~] Uid: 3241 took: 0.069281 (32% completed)
[~] Uid: 3242 took: 0.069874 (32% completed)
[~] Uid: 3243 took: 0.224517 (32% completed)
[+] Possible valid UID: 3243 found in 484 seconds.
[~] Test n°0: 0.215680
[+] BANGARANG!
[~] Test n°1: 0.217219
[+] BANGARANG!
[~] Test n°2: 0.208675
[+] BANGARANG!
[~] Test n°3: 0.199905
[+] BANGARANG!
[~] Test n°4: 0.229774
[+] BANGARANG!
[~] Test n°5: 0.208620
[+] BANGARANG!
[~] Test n°6: 0.193230
[+] BANGARANG!
[~] Test n°7: 0.204750
[+] BANGARANG!
[~] Test n°8: 0.215756
[+] BANGARANG!
[~] Test n°9: 0.211181
[+] BANGARANG!
[~] Test n°10: 0.196094
[+] BANGARANG!
[~] Test n°11: 0.213732
[+] BANGARANG!
[~] Test n°12: 0.197914
[+] BANGARANG!
[~] Test n°13: 0.195056
[+] BANGARANG!
[~] Test n°14: 0.210873
[+] BANGARANG!
[~] Test n°15: 0.201116
[+] BANGARANG!
[~] Test n°16: 0.218596
[+] BANGARANG!
[~] Test n°17: 0.216802
[+] BANGARANG!
[~] Test n°18: 0.215007
[+] BANGARANG!
[~] Test n°19: 0.222972
[+] BANGARANG!
...
Nightlysploit $> nico
[~] Sending get_challenge
[~] Got challenge... Sending auth.
[~] Auth failed...
[~] Auth failed...
[~] Auth failed...
[~] Auth failed...
[~] Auth failed...
...
Nightlysploit

### analysis: Write-up (command 3)

The provided Nightlyauth.tar.gz file contains parts of the source code for a server-side script and a client. The server reads the client data until it sends a packet ending with \x45\x4f\x53 (EOS). After receiving all the client data, the server checks if the supplied username is valid. Let’s take a look at the client. 1. The client first sends a get_challenge (Opcode: 1) request, with an UID and a password. 2. The server answers with a token. The size differs with every packet. 3. The client s

```python
def token_packet(self,uid,pwd):
      print("[~] Sending TOKEN Request...")
      return ("%s\x02\x01\x02\x01%s\x02\x01\x02\x01%s\x02\x01\x02\x01\x45\x4f\x53" % (1, uid, pwd))

  def auth_packet(self,uid,pwd,token):
      print("[~] Sending AUTH Request...")
      return ("%s\x02\x01\x02\x01%s\x02\x01\x02\x01%s\x02\x01\x02\x01%s\x02\x01\x02\x01\x45\x4f\x53" % (2, uid, pwd, token))

  def get_challenge(self):
    s = self.make_socket()
    s.sendall(self.token_packet(self.uid,self.pwd))
    data = s.recv(1024)
    self.nonce = data
    print("Got new challenge. Len: %s" % len(self.nonce))
    s.close()

  def auth(self):
    print("[~] Sending with new challenge...")
    s = self.make_socket()
    s.sendall(self.auth_packet(self.uid,self.pwd,self.nonce))
    print("Server response: %s" % s.recv(1024))
    s.close()

if __name__ == "__main__":
  print("Client started.")
  auth = Authentification()
  auth.set_credentials("1","password")
  auth.get_challenge()
  auth.auth()
```

**Expected:** [~] Uid: 3240 took: 0.068480 (32% completed)
[~] Uid: 3241 took: 0.069281 (32% completed)
[~] Uid: 3242 took: 0.069874 (32% completed)
[~] Uid: 3243 took: 0.224517 (32% completed)
[+] Possible valid UID: 3243 found in 484 seconds.
[~] Test n°0: 0.215680
[+] BANGARANG!
[~] Test n°1: 0.217219
[+] BANGARANG!
[~] Test n°2: 0.208675
[+] BANGARANG!
[~] Test n°3: 0.199905
[+] BANGARANG!
[~] Test n°4: 0.229774
[+] BANGARANG!
[~] Test n°5: 0.208620
[+] BANGARANG!
[~] Test n°6: 0.193230
[+] BANGARANG!
[~] Test n°7: 0.204750
[+] BANGARANG!
[~] Test n°8: 0.215756
[+] BANGARANG!
[~] Test n°9: 0.211181
[+] BANGARANG!
[~] Test n°10: 0.196094
[+] BANGARANG!
[~] Test n°11: 0.213732
[+] BANGARANG!
[~] Test n°12: 0.197914
[+] BANGARANG!
[~] Test n°13: 0.195056
[+] BANGARANG!
[~] Test n°14: 0.210873
[+] BANGARANG!
[~] Test n°15: 0.201116
[+] BANGARANG!
[~] Test n°16: 0.218596
[+] BANGARANG!
[~] Test n°17: 0.216802
[+] BANGARANG!
[~] Test n°18: 0.215007
[+] BANGARANG!
[~] Test n°19: 0.222972
[+] BANGARANG!
...
Nightlysploit $> nico
[~] Sending get_challenge
[~] Got challenge... Sending auth.
[~] Auth failed...
[~] Auth failed...
[~] Auth failed...
[~] Auth failed...
[~] Auth failed...
...
Nightlysploit

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `nuit-du-hack-ctf-qualifications/nightly-auth/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/nuit-du-hack-ctf-qualifications/nightly-auth/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
