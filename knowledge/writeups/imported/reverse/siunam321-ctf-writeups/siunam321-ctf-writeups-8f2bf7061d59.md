# Guess the Password?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9984B74C971CA7D0`
> Repository: siunam321/CTF-Writeups
> Original path: RITSEC-CTF-2023/Reversing/Guess-the-Password/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Reversing/Guess-the-Password/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `python_bytecode`
**Platform:** RITSEC CTF 2023
**Difficulty:** 

## Description

We found a VIP's box, but when we try to guess his short password, we get rate limited! We managed to get the source code and it looks like the server implements its security in a way that isn't secure! Can you reverse the python code and get the flag? nc guessthepassword.challenges.ctf.ritsec.club 1337

## Concept

We found a VIP's box, but when we try to guess his short password, we get rate limited! We managed to get the source code and it looks like the server implements its security in a way that isn't secure! Can you reverse the python code and get the flag? nc guessthepassword.challenges.ctf.ritsec.club 1337

## Objective

Reproduce the documented solution for Guess the Password? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

netcat, python, file

## Phases

### flag_recovery: Find the flag

In this challenge, we can download 3 files: By looking at function chatter() in server.py, we need to send a 8-digit password to the server. Then, i'll check our input (encoder.check_input()): encoding.py: Next, our user input will be hashed via SHA256 with salt RITSEC_Salt. If the our user input hash is matched to the correct one, we're in! supersecret.json: With that said, we can write a script that brute force the 8-digit password with that salt! Since I'm good at Python, let's write a Python

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Reversing/Guess-the-Password?)-[2023.04.01|20:06:26(HKT)]
└> file *
encoding.py:      Python script, ASCII text executable
server.py:        Python script, ASCII text executable
supersecret.json: JSON text data
```

**Expected:** [...]
def chatter(self, connection_info):
    self.debug_print("Client connected")
    client_socket = connection_info[0]
    client_ip = connection_info[1][0]

    if self.user_is_rate_limited(client_ip):
        client_socket.send( "You are being rate limited".encode() )
        client_socket.close()
        return

    client_socket.send( "Enter the passcode to access the secret: \n".encode() )
    user_input = client_socket.recv(1024).decode() [:8]

    if len(user_input) == 8 and self.encoder.check_input(user_input):
        secret = <REDACTED_SECRET>
        response = f"<REDACTED_FLAG> }\n"

    else:
        response = "That password isn't right!\n\tHint: The last 8 digits of your phone number\n"

    response += "\nClosing connection...\n"
    client_socket.send(response.encode())
    client_socket.close()

    self.debug_print("Client connection closed")
[...]
...
[...]
def hash(self, user_input):
    salt = "RITSEC_Salt"
    return hashlib.sha256(salt.encode() + user_input.encode()).hexdigest()

def check_input(self, user_input):
    hashed_user_input = self.hash(user_input)
    # print("{0} vs {1}".format(hashed_user_input, self.hashed_key))
    retur

### flag_recovery: Find the flag (command 2)

In this challenge, we can download 3 files: By looking at function chatter() in server.py, we need to send a 8-digit password to the server. Then, i'll check our input (encoder.check_input()): encoding.py: Next, our user input will be hashed via SHA256 with salt RITSEC_Salt. If the our user input hash is matched to the correct one, we're in! supersecret.json: With that said, we can write a script that brute force the 8-digit password with that salt! Since I'm good at Python, let's write a Python

Documented artifact:
{
    "key":"657fa7558ae9011e8b9d3f56d5c083273557c3139f27d7b62cac458eb1a1a19d",
    "secret":"xxxxCORRUPTED_SECRETxxxx"
}

**Expected:** [...]
def chatter(self, connection_info):
    self.debug_print("Client connected")
    client_socket = connection_info[0]
    client_ip = connection_info[1][0]

    if self.user_is_rate_limited(client_ip):
        client_socket.send( "You are being rate limited".encode() )
        client_socket.close()
        return

    client_socket.send( "Enter the passcode to access the secret: \n".encode() )
    user_input = client_socket.recv(1024).decode() [:8]

    if len(user_input) == 8 and self.encoder.check_input(user_input):
        secret = <REDACTED_SECRET>
        response = f"<REDACTED_FLAG> }\n"

    else:
        response = "That password isn't right!\n\tHint: The last 8 digits of your phone number\n"

    response += "\nClosing connection...\n"
    client_socket.send(response.encode())
    client_socket.close()

    self.debug_print("Client connection closed")
[...]
...
[...]
def hash(self, user_input):
    salt = "RITSEC_Salt"
    return hashlib.sha256(salt.encode() + user_input.encode()).hexdigest()

def check_input(self, user_input):
    hashed_user_input = self.hash(user_input)
    # print("{0} vs {1}".format(hashed_user_input, self.hashed_key))
    retur

### flag_recovery: Find the flag (command 3)

In this challenge, we can download 3 files: By looking at function chatter() in server.py, we need to send a 8-digit password to the server. Then, i'll check our input (encoder.check_input()): encoding.py: Next, our user input will be hashed via SHA256 with salt RITSEC_Salt. If the our user input hash is matched to the correct one, we're in! supersecret.json: With that said, we can write a script that brute force the 8-digit password with that salt! Since I'm good at Python, let's write a Python

```py
#!/usr/bin/env python3
import hashlib

def main():
    salt = 'RITSEC_Salt'
    key = '657fa7558ae9011e8b9d3f56d5c083273557c3139f27d7b62cac458eb1a1a19d'

    for i in range(100000000):
        user_input = f'{i:08d}'

        hashed = hashlib.sha256(salt.encode() + user_input.encode()).hexdigest()
        print(f'[*] Trying password {user_input}, after hashed: {hashed}', end='\r')

        if hashed == key:
            print('[+] Found the correct password!')
            print(f'[+] Before hashed: {user_input}')
            print(f'[+] After hashed: {hashed}')
            exit()

if __name__ == '__main__':
    main()
```

**Expected:** [...]
def chatter(self, connection_info):
    self.debug_print("Client connected")
    client_socket = connection_info[0]
    client_ip = connection_info[1][0]

    if self.user_is_rate_limited(client_ip):
        client_socket.send( "You are being rate limited".encode() )
        client_socket.close()
        return

    client_socket.send( "Enter the passcode to access the secret: \n".encode() )
    user_input = client_socket.recv(1024).decode() [:8]

    if len(user_input) == 8 and self.encoder.check_input(user_input):
        secret = <REDACTED_SECRET>
        response = f"<REDACTED_FLAG> }\n"

    else:
        response = "That password isn't right!\n\tHint: The last 8 digits of your phone number\n"

    response += "\nClosing connection...\n"
    client_socket.send(response.encode())
    client_socket.close()

    self.debug_print("Client connection closed")
[...]
...
[...]
def hash(self, user_input):
    salt = "RITSEC_Salt"
    return hashlib.sha256(salt.encode() + user_input.encode()).hexdigest()

def check_input(self, user_input):
    hashed_user_input = self.hash(user_input)
    # print("{0} vs {1}".format(hashed_user_input, self.hashed_key))
    retur

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `RITSEC-CTF-2023/Reversing/Guess-the-Password/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Reversing/Guess-the-Password/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
