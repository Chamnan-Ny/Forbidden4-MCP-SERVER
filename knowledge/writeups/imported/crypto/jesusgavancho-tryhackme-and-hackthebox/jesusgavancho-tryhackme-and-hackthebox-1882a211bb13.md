# Introduction to Cryptography

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-194C07ED42410B1A`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Introduction to Cryptography.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Introduction%20to%20Cryptography.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn about encryption algorithms such as AES, Diffie-Hellman key exchange, hashing, PKI, and TLS.

## Concept

Learn about encryption algorithms such as AES, Diffie-Hellman key exchange, hashing, PKI, and TLS.

## Objective

Reproduce the documented solution for Introduction to Cryptography and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Introduction
- OpenSSL Project
- OpenSSL Project (command 2)
- RSA

## Tools

strings, file, openssl

## Phases

### analysis: Introduction

The purpose of this room is to introduce users to basic cryptography concepts such as: Symmetric encryption, such as AES Asymmetric encryption, such as RSA Diffie-Hellman Key Exchange Hashing PKI Suppose you want to send a message that no one can understand except the intended recipient. How would you do that? One of the simplest ciphers is the Caesar cipher, used more than 2000 years ago. Caesar Cipher shifts the letter by a fixed number of places to the left or to the right. Consider the case

Documented artifact:
1.  Symmetric encryption, such as AES, uses a single key to encrypt and decrypt data. This means that the same key is used for both encryption and decryption, and the key must be securely exchanged between the sender and recipient.
    
2.  Asymmetric encryption, such as RSA, uses two keys: a public key and a private key. The public key is used to encrypt data, while the private key is used to decrypt it. This allows for secure communication even if the public key is publicly available.
    
3.  Diffie-Hellman Key Exchange is a method for securely exchanging keys over an insecure channel. It allows two parties to establish a shared secret key that can be used for encryption and decryption.
    
4.  Hashing is a one-way function that takes an input and produces a fixed-length output, called a hash. Hashes are commonly used for verifying the integrity of data, since even a small change in the input will result in a completely different output hash.
    
5.  PKI (Pub

**Expected:** shown in the figure below.

### analysis: OpenSSL Project

The OpenSSL Project maintains the OpenSSL software. We can encrypt a file using OpenSSL using the following command: openssl aes-256-cbc -e -in message.txt -out encrypted_message We can decrypt the resulting file using the following command: openssl aes-256-cbc -d -in encrypted_message -out original_message.txt To make the encryption more secure and resilient against brute-force attacks, we can add -pbkdf2 to use the Password-Based Key Derivation Function 2 (PBKDF2); moreover, we can specify the

Documented artifact:
https://lasec.epfl.ch/memo/memo_des.shtml

Deep Crack Machine by Paul Kocher

The plaintext is a 16-byte (128-bit) block represented by the hexadecimal values: `01 23 45 67 89 AB CD EF FE DC BA 98 76 54 32 10`.

The round key is also a 16-byte (128-bit) block represented by the hexadecimal values: `10 20 30 40 50 60 70 80 90 A0 B0 C0 D0 E0 F0 00`.

To perform the AddRoundKey operation, we perform an XOR operation between each corresponding byte of the plaintext and the round key:

01 (plaintext)
10 (round key)
--------- (XOR)
11 (ciphertext)

23 (plaintext)
20 (round key)
--------- (XOR)
03 (ciphertext)

45 (plaintext)
30 (round key)
--------- (XOR)
75 (ciphertext)

...

BA (plaintext)
A0 (round key)
--------- (XOR)
1A (ciphertext)

76 (plaintext)
70 (round key)
--------- (XOR)
06 (ciphertext)

54 (plaintext)
60 (round key)
--------- (XOR)
34 (ciphertext)

32 (plaintext)
50 (round key)
--------- (XOR)
22 (ciphertext)

10 (plaintext)
00 (round key)
--------- (XOR)

### analysis: OpenSSL Project (command 2)

The OpenSSL Project maintains the OpenSSL software. We can encrypt a file using OpenSSL using the following command: openssl aes-256-cbc -e -in message.txt -out encrypted_message We can decrypt the resulting file using the following command: openssl aes-256-cbc -d -in encrypted_message -out original_message.txt To make the encryption more secure and resilient against brute-force attacks, we can add -pbkdf2 to use the Password-Based Key Derivation Function 2 (PBKDF2); moreover, we can specify the

Documented artifact:
┌──(witty㉿kali)-[~/Downloads/intro-to-cryptography/task02]
└─$ gpg --version                                                                                      
gpg (GnuPG) 2.2.40
libgcrypt 1.10.1
Copyright (C) 2022 g10 Code GmbH
License GNU GPL-3.0-or-later 
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.

Home: /home/witty/.gnupg
Supported algorithms:
Pubkey: RSA, ELG, DSA, ECDH, ECDSA, EDDSA
Cipher: IDEA, 3DES, CAST5, BLOWFISH, AES, AES192, AES256, TWOFISH,
        CAMELLIA128, CAMELLIA192, CAMELLIA256
Hash: SHA1, RIPEMD160, SHA256, SHA384, SHA512, SHA224
Compression: Uncompressed, ZIP, ZLIB, BZIP2
                                                                                                                                                                       
┌──(witty㉿kali)-[~/Downloads/intro-to-cryptography/task02]
└─$ ls
quote01.txt.gpg  quote02  quote03.txt.gpg

### analysis: RSA

RSA got its name from its inventors, Rivest, Shamir, and Adleman. It works as follows: 1. Choose two random prime numbers, _p_ and _q_. Calculate _N_ = _p_ × _q_. 2. Choose two integers _e_ and _d_ such that _e_ × _d_ = 1 mod _ϕ_(_N_), where _ϕ_(_N_) = _N_ − _p_ − _q_ + 1. This step will let us generate the public key (_N_,_e_) and the private key (_N_,_d_). 3. The sender can encrypt a value _x_ by calculating _y_ = _xe_ mod _N_. (Modulus) 4. The recipient can decrypt _y_ by calculating _x_ = _y

Documented artifact:
Sure! The RSA algorithm is a method for securely transmitting information. It works by creating two keys - a public key and a private key.

First, two random prime numbers, p and q, are chosen. Then, the product of those two numbers, N, is calculated.

Next, two integers, e and d, are chosen such that e * d is equal to 1 when divided by a value calculated from N. This value is called "phi(N)" and is equal to N - p - q + 1.

The public key is a pair of values (N, e) and is used to encrypt a message. The recipient of the message can then use their private key, which is a pair of values (N, d), to decrypt the message.

The reason this works is because of the mathematical property that the encryption and decryption calculations follow, specifically the one where (x^e)^d is equal to x (mod N). This means that if you encrypt a message using the public key, only someone with the matching private key can properly decrypt it.

The number of digits in an RSA key is a direc

**Expected:** user@TryHackMe$ openssl genrsa -out private-key.pem 2048

user@TryHackMe$ openssl rsa -in private-key.pem -pubout -out public-key.pem
writing RSA key

user@TryHackMe$ cat public-key.pem
-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAymcAeYg1ohPQLHu7u9l1
UutN8bCP7r6czRX2zrQrpElYrm5mHERi1xweWEhTJ/0Q13FJcHLGtLbdQc0rGpOd
DnYJBuzrqXU2hC7E7dlqLsj63NPADqlOGYCGCWnm/HGM2WuVtDXqRitN4zeNKEWI
QmEctfucopZx5AVJ1vTn+qMv/0D6QU7Mm65MTSYg1SCRA0D0N9NLMj4rYlLOIr5q
5g3iunAE4tCROMcHf7fxWMuWdJTdtxTv7+4P5XGkWrWriO22JFHp9N22Fm96V9jH
7aASRkIZvQFmx+1dl7btZDhsm2ezU07LBabv9efj0gIwz6P3mTJVm+wxaDH6jiXB
dwIDAQAB
-----END PUBLIC KEY-----

user@TryHackMe$ openssl rsa -in private-key.pem -text -noout
Private-Key: <REDACTED_SECRET> bit, 2 primes)
modulus:
    00:ca:67:00:79:88:35:a2:13:d0:2c:7b:bb:bb:d9:
    75:52:eb:4d:f1:b0:8f:ee:be:9c:cd:15:f6:ce:b4:
    2b:a4:49:58:ae:6e:66:1c:44:62:d7:1c:1e:58:48:
    53:27:fd:10:d7:71:49:70:72:c6:b4:b6:dd:41:cd:
    2b:1a:93:9d:0e:76:09:06:ec:eb:a9:75:36:84:2e:
    c4:e

### analysis: Diffie-Hellman Key Exchange

Alice and Bob can communicate over an insecure channel. By insecure, we mean that there are eavesdroppers who can read the messages exchanged on this channel. How can Alice and Bob agree on a secret key in such a setting? One way would be to use the Diffie-Hellman key exchange. Diffie-Hellman is an asymmetric encryption algorithm. It allows the exchange of a secret over a public channel. We will skip the modular arithmetic background and provide a simple numeric example. We will need two mathema

Documented artifact:
┌──(witty㉿kali)-[~/Downloads/intro-to-cryptography/task04]
└─$ openssl dhparam -out dhparams2.pem 2048
Generating DH parameters, 2048 bit long safe prime
..............+......................................................+.................................................................................................................................................................................................................................+.........................................+............................................................................+...........+.................................................................................................+.....................................................................................................................................................................................................................................................................+....................................

**Expected:** user@TryHackMe$ openssl dhparam -out dhparams.pem 2048
Generating DH parameters, 2048 bit long safe prime
[...]
$ openssl dhparam -in dhparams.pem -text -noout
    DH Parameters: (2048 bit)
    P:   
        00:82:3b:9d:b5:29:31:f8:12:fe:21:e1:90:30:37:
        ac:d2:48:41:f7:d7:55:e5:d2:5d:dd:87:67:9e:bd:
        b3:97:df:05:a9:d2:d9:56:4f:66:b5:d9:d8:65:06:
        58:c3:8f:b3:0e:30:d2:9a:0b:c3:0a:56:8d:fc:0f:
        f2:e2:9e:4f:16:16:93:4e:b9:a4:c3:9c:09:2d:48:
        a2:ec:b6:97:92:63:a3:b4:75:36:3f:51:77:ca:ac:
        44:6d:99:eb:4d:4a:97:d5:4b:52:c8:07:f8:16:30:
        37:d3:b2:47:30:e6:4e:bc:6a:53:d1:9b:6a:4d:91:
        7a:4b:4f:af:3b:f0:ce:b9:ed:91:4d:8b:52:5a:3f:
        bb:6b:06:ae:32:95:7d:53:da:9b:ce:b0:ec:7d:81:
        25:05:d8:ce:ca:76:e7:d1:5a:31:13:d2:9f:62:b4:
        d5:ad:7d:cd:c9:ab:3d:28:e3:92:27:9f:f3:66:a0:
        be:61:49:cc:47:21:d8:e0:2c:e8:c6:35:4b:2f:ba:
        35:36:8f:bb:41:c6:89:b2:60:3c:62:bb:fe:bf:59:
        d3:7f:05:69:55:dc:61:1b:b4:bb:68:fa:

### analysis: Hashing

A cryptographic hash function is an algorithm that takes data of arbitrary size as its input and returns a fixed size value, called _message digest_ or _checksum_, as its output. For example, sha256sum calculates the SHA256 (Secure Hash Algorithm 256) message digest. SHA256, as the name indicates, returns a checksum of size 256 bits (32 bytes). This checksum is usually written using hexadecimal digits. Knowing that a hexadecimal digit represents 4 bits, the 256 bits checksum can be represented a

Documented artifact:
user@TryHackMe$ ls -lh
total 5.5G
-rw-r--r--. 1 strategos strategos    4  7月 21 12:46 abc.txt
-rw-r--r--. 1 strategos strategos 275M  2月 12 19:08 debian-hurd.img.tar.xz
-rw-r--r--. 1 strategos strategos 5.2G  4月 26 16:55 Win11_English_x64v1.iso
$ sha256sum *
c38bb113c89d8fec6475a9936411007c45563ecb7ce8acd5db7fb58c0872bda0  abc.txt
0317ff0150e0d64b70284b28c97bb788310585ea7ac46cc8139d5a3c850dea55  debian-hurd.img.tar.xz
4bc6c7e7c61af4b5d1b086c5d279947357cff45c2f82021bb58628c2503eb64e  Win11_English_x64v1.iso

**Expected:** returns a fixed size value, called _message digest_ or _checksum_, as its output.

### analysis: Hashing (command 2)

A cryptographic hash function is an algorithm that takes data of arbitrary size as its input and returns a fixed size value, called _message digest_ or _checksum_, as its output. For example, sha256sum calculates the SHA256 (Secure Hash Algorithm 256) message digest. SHA256, as the name indicates, returns a checksum of size 256 bits (32 bytes). This checksum is usually written using hexadecimal digits. Knowing that a hexadecimal digit represents 4 bits, the 256 bits checksum can be represented a

Documented artifact:
user@TryHackMe$ hexdump text1.txt -C
00000000  54 72 79 48 61 63 6b 4d  65 0a                    |TryHackMe.|
0000000a
$ hexdump text2.txt -C
00000000  74 72 79 48 61 63 6b 4d  65 0a                    |tryHackMe.|
0000000a
$ sha256sum text1.txt
f4616fd825a10ded9af58fbaee09f3e31751d15591f9323ea68b03a0e8ac3783  text1.txt
$ sha256sum text2.txt
9ffa3533ee33998aeb1df76026f8031c8af6ccabd8393eca002d5b7471a0b536  text2.txt

**Expected:** returns a fixed size value, called _message digest_ or _checksum_, as its output.

### analysis: HMAC

Hash-based message authentication code (HMAC) is a message authentication code (MAC) that uses a cryptographic key in addition to a hash function. According to RFC2104, HMAC needs: secret key inner pad (ipad) a constant string. (RFC2104 uses the byte 0x36 repeated B times. The value of B depends on the chosen hash function.) outer pad (opad) a constant string. (RFC2104 uses the byte 0x5C repeated B times.) Calculating the HMAC follows the following steps as shown in the figure: 1. Append zeroes

Documented artifact:
user@TryHackMe$ hmac256 s!Kr37 message.txt
3ec65b7e80c5bf2e623e52e0528f1c6a74f605b10616621ba1c22a89fb244e65  message.txt

user@TryHackMe$ hmac256 1234 message.txt
4b6a2783631180fca6128592e3d17fb5bff6b0e563ad8f1c6afc1050869e440f  message.txt

user@TryHackMe$ sha256hmac message.txt --key s!Kr37
3ec65b7e80c5bf2e623e52e0528f1c6a74f605b10616621ba1c22a89fb244e65  message.txt

user@TryHackMe$ sha256hmac message.txt --key 1234
4b6a2783631180fca6128592e3d17fb5bff6b0e563ad8f1c6afc1050869e440f  message.txt

**Expected:** shown in the figure: 1.

### analysis: HMAC (command 2)

Hash-based message authentication code (HMAC) is a message authentication code (MAC) that uses a cryptographic key in addition to a hash function. According to RFC2104, HMAC needs: secret key inner pad (ipad) a constant string. (RFC2104 uses the byte 0x36 repeated B times. The value of B depends on the chosen hash function.) outer pad (opad) a constant string. (RFC2104 uses the byte 0x5C repeated B times.) Calculating the HMAC follows the following steps as shown in the figure: 1. Append zeroes

Documented artifact:
So, to convert binary data to hexadecimal, groups of 4 binary digits are converted to a single hexadecimal digit. This provides a convenient way to represent and work with large amounts of binary data, as hexadecimal digits are easier to work with than long strings of binary digits.

For example, the binary number 1101 could be represented as the hexadecimal number D.

┌──(witty㉿kali)-[~/Downloads/intro-to-cryptography/task05]
└─$ mkdir sha_examples  
                                                                                                                                                                       
┌──(witty㉿kali)-[~/Downloads/intro-to-cryptography/task05]
└─$ cd sha_examples 
                                                                                                                                                                       
┌──(witty㉿kali)-[~/Downloads/intro-to-cryptography/task05/sha_examples]
└─$ echo 'hi' > tst.txt

**Expected:** shown in the figure: 1.

### analysis: PKI and SSL/TLS

Using a key exchange such as the Diffie-Hellman key exchange allows us to agree on a secret key under the eyes and ears of eavesdroppers. This key can be used with a symmetric encryption algorithm to ensure confidential communication. However, the key exchange we described earlier is not immune to Man-in-the-Middle (MITM) attack. The reason is that Alice has no way of ensuring that she is communicating with Bob, and Bob has no way of ensuring that he is communicating with Alice when exchanging t

Documented artifact:
┌──(witty㉿kali)-[~/Downloads/intro-to-cryptography/task06/my_certificate]
└─$ openssl req -new -nodes -newkey rsa:4096 -keyout key.pem -out cert.csr
.....+.....+......+.+...+......+.....+.+.....+.+..+............+.+..+...+.........+...+.......+.....+......+............+...+.......+...........+.+......+...+............+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++*.....+...+...+......+...+........+...+.........+.+..+...+.+........+................+.....+......+.........+.+...+......+.....+....+..+.+............+...........+....+...+.....+...+......+.+..+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++*.+...................+..+..........+........+.+....................+.............+.....+.............+..+...+...+.........+.......+........+......+......+..........+......+............+............+........+.+..+.............+.....................+........+...+.......+.....+......+....+........+............+.+......+.....+......+...

**Expected:** user@TryHackMe$ openssl req -new -nodes -newkey rsa:4096 -keyout key.pem -out cert.csr
[...]
-----
You are about to be asked to enter information that will be incorporated
into your certificate request.
What you are about to enter is what is called a Distinguished Name or a DN.
There are quite a few fields but you can leave some blank
For some fields there will be a default value,
If you enter '.', the field will be left blank.
-----
Country Name (2 letter code) [XX]:UK
State or Province Name (full name) []:London
Locality Name (eg, city) [Default City]:London
[...]

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Introduction to Cryptography.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Introduction%20to%20Cryptography.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
