# crypto rabit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B4B94DF3F45DBA8D`
> Repository: p4-team/ctf
> Original path: 2016-04-15-plaid-ctf/crypto_rabit/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-04-15-plaid-ctf/crypto_rabit/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2016 04 15 Plaid CTF
**Difficulty:** 

## Description

Just give me a bit, the least significant's enough. Just a second we’re not broken, just very, very insecure. Running at rabit.pwning.xxx:7763 ENG PL We get the server files so we can analyse the cryptosystem. It turns out that the flag is encrypted with Rabin cryptosystem so if encodes the data as message^2 mod N. The server provides us with the N modulus value and with the encrypted flag CT. We would like to get the value of PT = sqrt_mod(CT, N) The server lets us to ask for the least-significant-bit (LSB) of selected decrypted ciphertexts of our choosing. This means that the server acts a least significant bit oracle and we need to use this to our advantage. If we send the encrypted flag

## Concept

Just give me a bit, the least significant's enough. Just a second we’re not broken, just very, very insecure. Running at rabit.pwning.xxx:7763 ENG PL We get the server files so we can analyse the cryptosystem. It turns out that the flag is encrypted with Rabin cryptosystem so if encodes the data as message^2 mod N. The server provides us with the N modulus value and with the encrypted flag CT. We would like to get the value of PT = sqrt_mod(CT, N) The server lets us to ask for the least-significant-bit (LSB) of selected decrypted ciphertexts of our choosing. This means that the server acts a least significant bit oracle and we need to use this to our advantage. If we send the encrypted flag

## Objective

Reproduce the documented solution for crypto rabit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Rabit (Crypto, 175 points, 71 solves)
- Rabit (Crypto, 175 points, 71 solves) (command 2)
- Rabit (Crypto, 175 points, 71 solves) (command 3)

## Tools

python

## Phases

### exploitation: Rabit (Crypto, 175 points, 71 solves)

Just give me a bit, the least significant's enough. Just a second we’re not broken, just very, very insecure. Running at rabit.pwning.xxx:7763 ENG PL We get the server files so we can analyse the cryptosystem. It turns out that the flag is encrypted with Rabin cryptosystem so if encodes the data as message^2 mod N. The server provides us with the N modulus value and with the encrypted flag CT. We would like to get the value of PT = sqrt_mod(CT, N) The server lets us to ask for the least-signific

```python
def oracle(ciphertext, s):
    print("sent ciphertext " + str(ciphertext))
    s.sendall(str(ciphertext) + "\n")
    data = recvline(s)
    print("oracle response: " + data)
    lsb = int(re.findall("lsb is (.*)", data)[0])
    return lsb

def brute_flag(encrypted_flag, N, socket):
    flag_lower_bound = 0
    flag_upper_bound = N
    mult = 0
    ciphertext = (encrypted_flag * pow(4, mult)) % N
    while flag_upper_bound > flag_lower_bound:
        data = s.recv(512)
        ciphertext = (ciphertext * 4) % N
        mult += 1
        print("main loop: " + data)
        print("upper = %d" % flag_upper_bound)
        print("upper flag = %s" % long_to_bytes(flag_upper_bound))
        print("lower = %d" % flag_lower_bound)
        print("lower flag = %s" % long_to_bytes(flag_lower_bound))
        print("multiplier = %d" % mult)
        if oracle(ciphertext, socket) == 0:
            flag_upper_bound = (flag_upper_bound + flag_lower_bound) / 2
        else:
            flag_lower_bound = (flag_upper_bound + flag_lower_bound) / 2
    return flag_upper_bound
```

### exploitation: Rabit (Crypto, 175 points, 71 solves) (command 2)

Just give me a bit, the least significant's enough. Just a second we’re not broken, just very, very insecure. Running at rabit.pwning.xxx:7763 ENG PL We get the server files so we can analyse the cryptosystem. It turns out that the flag is encrypted with Rabin cryptosystem so if encodes the data as message^2 mod N. The server provides us with the N modulus value and with the encrypted flag CT. We would like to get the value of PT = sqrt_mod(CT, N) The server lets us to ask for the least-signific

Documented artifact:
main loop: Give a ciphertext: 
upper = 220166400929873038171224043083387335590015857856801737690673880396419795615547577312678070179481369128029264724566861040868992922377738134245284720456363270069895363821431128690061826490011022637831305626391095236981088399616123236780868219333517868946867381881069203811100413120301449973114417385114578488
upper flag = <REDACTED_FLAG>�MT�Ҵņ�|
O�a�.Gȵ�j~R���Rڟ��NL�����o��Z�l����)�A�
8{����Mm�Q1fܛ�H�[���"7���rɭEi�h9��f�.8
lower = 220166400929873038171224043083387335590015857856801737690673855617979183125104747088116187584366205351152315709323988324491729476435566167017734911926070078152771437195128495335458854458923475782666648931612841151096923643810580803048301608534266786867097762790952153653675570921913681095277174947521916134
lower flag = <REDACTED_FLAG>��P6�X�����ꕎ81���e�3�~��ę���4$Pz9��� ���0en"��̥�o�cȢ���.*z��?n�Ƨ>6�o���#���)G�
jl�
multiplier = 212
sent ciphertext 5025075585434906027360074805834749246

### exploitation: Rabit (Crypto, 175 points, 71 solves) (command 3)

Just give me a bit, the least significant's enough. Just a second we’re not broken, just very, very insecure. Running at rabit.pwning.xxx:7763 ENG PL We get the server files so we can analyse the cryptosystem. It turns out that the flag is encrypted with Rabin cryptosystem so if encodes the data as message^2 mod N. The server provides us with the N modulus value and with the encrypted flag CT. We would like to get the value of PT = sqrt_mod(CT, N) The server lets us to ask for the least-signific

```python
def oracle(ciphertext, s):
    print("sent ciphertext " + str(ciphertext))
    s.sendall(str(ciphertext) + "\n")
    data = recvline(s)
    print("oracle response: " + data)
    lsb = int(re.findall("lsb is (.*)", data)[0])
    return lsb

def brute_flag(encrypted_flag, N, socket):
    flag_lower_bound = 0
    flag_upper_bound = N
    mult = 0
    ciphertext = (encrypted_flag * pow(4, mult)) % N
    while flag_upper_bound > flag_lower_bound:
        data = s.recv(512)
        ciphertext = (ciphertext * 4) % N
        mult += 1
        print("main loop: " + data)
        print("upper = %d" % flag_upper_bound)
        print("upper flag = %s" % long_to_bytes(flag_upper_bound))
        print("lower = %d" % flag_lower_bound)
        print("lower flag = %s" % long_to_bytes(flag_lower_bound))
        print("multiplier = %d" % mult)
        if oracle(ciphertext, socket) == 0:
            flag_upper_bound = (flag_upper_bound + flag_lower_bound) / 2
        else:
            flag_lower_bound = (flag_upper_bound + flag_lower_bound) / 2
    return flag_upper_bound
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-04-15-plaid-ctf/crypto_rabit/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-04-15-plaid-ctf/crypto_rabit/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
