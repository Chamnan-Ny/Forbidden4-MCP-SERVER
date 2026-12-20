# srpp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-761E6017050FEAAF`
> Repository: p4-team/ctf
> Original path: 2016-09-09-asis-final/srpp/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-09-asis-final/srpp/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2016 09 09 Asis Final
**Difficulty:** 

## Description

ENG PL We are given quite complicated file, but after simplification, the only important part is this: This looks complicated, and hard to break, but let's look again. There are basically two checks we have to pass: And the second one is no-issue (because every variable used in assert is given to us by challenge!). So we only have to calculate K_client. How are we going to achieve this? Well this looks impossible - algorithm here is almost bulletproof. Almost - except one small scar... A here is controlled by us. What if we could send A=0? Recovering S_s would be trivial (0*anything == 0). Alternatively we could send A=N. Unfortunatelly, challenge authors have thought about it: But wait, wha

## Concept

ENG PL We are given quite complicated file, but after simplification, the only important part is this: This looks complicated, and hard to break, but let's look again. There are basically two checks we have to pass: And the second one is no-issue (because every variable used in assert is given to us by challenge!). So we only have to calculate K_client. How are we going to achieve this? Well this looks impossible - algorithm here is almost bulletproof. Almost - except one small scar... A here is controlled by us. What if we could send A=0? Recovering S_s would be trivial (0*anything == 0). Alternatively we could send A=N. Unfortunatelly, challenge authors have thought about it: But wait, wha

## Objective

Reproduce the documented solution for srpp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Srpp (Crypto, 231p)
- Srpp (Crypto, 231p) (command 2)
- Srpp (Crypto, 231p) (command 3)

## Tools

python, file

## Phases

### analysis: Srpp (Crypto, 231p)

ENG PL We are given quite complicated file, but after simplification, the only important part is this: This looks complicated, and hard to break, but let's look again. There are basically two checks we have to pass: And the second one is no-issue (because every variable used in assert is given to us by challenge!). So we only have to calculate K_client. How are we going to achieve this? Well this looks impossible - algorithm here is almost bulletproof. Almost - except one small scar... A here is

```python
params = getParams(nbit)
N, g, k = params
email = 'admin@asis-ctf.ir'
client.send('params = (N, g, k) = ' + str(params) + '\n')
salt = urandom(32)
N, g, _ = params
x = Hash(salt, email, password)
verifier = pow(g, x, N)

client.send('Send the email address and the public random positive value A seperated by "," as "email, A": ' + '\n')
ans = client.recv(_bufsize).strip()
print ans
email, A = ans.split(',')
A = int(A)
assert (A != 0 and A != N), client.send('Are you kidding me?! :P' + '\n')
assert email == 'admin@asis-ctf.ir', client.send('You should login as admin@asis-ctf.ir' + '\n')
b = getRandomRange(1, N)
B = (k * verifier + pow(g, b, N)) % N

client.send('(salt,  public_ephemeral) = (%s, %d) \n' % (salt.encode('base64')[:-1], B))

u = Hash(A, B)

client.send('Send the session key: ' + '\n')
K_client = client.recv(_bufsize).strip()
assert K_client.isdigit(), client.send('Please send a valid positive integer as session key.' + '\n')
K_client = int(K_client)

S_s = pow(A * pow(verifier, u, N), b, N)
print 'S_s', S_s
K_server = Hash(S_s)
print 'K_server', K_server

client.send('Send a POC of session key: ' + '\n')
M_client = client.recv(_bufsize).strip()

assert M_client.isdigit(), client.send('Please send valid positive integer as POC.' + '\n')
M_client = int(M_client)

assert (K_server == K_client), client.send('The session key is not correct!' + '\n')
assert (M_client == Hash(Hash(N) ^ Hash(g), Hash(email), salt, A, B, K_client)), client.send('The POC is not correct!' + '\n')

M_server = Hash(A, M_client, K_server) # TODO: check server POC in clinet side

client.send('Great, you got the flag: ' + flag + '\n')
client.close()
```

### analysis: Srpp (Crypto, 231p) (command 2)

ENG PL We are given quite complicated file, but after simplification, the only important part is this: This looks complicated, and hard to break, but let's look again. There are basically two checks we have to pass: And the second one is no-issue (because every variable used in assert is given to us by challenge!). So we only have to calculate K_client. How are we going to achieve this? Well this looks impossible - algorithm here is almost bulletproof. Almost - except one small scar... A here is

```python
assert (K_server == K_client), client.send('The session key is not correct!' + '\n')
assert (M_client == Hash(Hash(N) ^ Hash(g), Hash(email), salt, A, B, K_client)), client.send('The POC is not correct!' + '\n')
```

### analysis: Srpp (Crypto, 231p) (command 3)

ENG PL We are given quite complicated file, but after simplification, the only important part is this: This looks complicated, and hard to break, but let's look again. There are basically two checks we have to pass: And the second one is no-issue (because every variable used in assert is given to us by challenge!). So we only have to calculate K_client. How are we going to achieve this? Well this looks impossible - algorithm here is almost bulletproof. Almost - except one small scar... A here is

```python
S_s = pow(A * pow(verifier, u, N), b, N)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-09-09-asis-final/srpp/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-09-asis-final/srpp/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
