# QuantgnomeLeap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7CEC2E735489BDD9`
> Repository: silly-lily/CTF-Writeups
> Original path: 2025_SANS_Holiday_Hack/Act2/QuantgnomeLeap/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_SANS_Holiday_Hack/Act2/QuantgnomeLeap/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2025 SANS Holiday Hack
**Difficulty:** 

## Description

Charlie in the hotel has quantum gnome mysteries waiting to be solved. What is the flag that you find? Difficulty: 2 Charlie Goldner* Hello! I'm not JJ. I like music. I accept AI tokens. I like quantum pancakes. I enjoy social engineeering. I just spotted a mysterious gnome - he winked and vanished, or maybe he’s still here? Things are getting strange, and I think we’ve wandered into a quantum conundrum! If you help me unravel these riddles, we might just outsmart future quantum computers. Cryptic puzzles, quirky gnomes, and post-quantum secrets—will you leap with me?

## Concept

Reproduce the documented solution for QuantgnomeLeap and recover the flag.

## Objective

Reproduce the documented solution for QuantgnomeLeap and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 6/12 snippets parsed; none executed.

## Indicators

- Intro
- pqc-keygen
- pqc-keygen (command 2)
- SSH into pqc-server.com

## Tools

file

## Phases

### analysis: Intro

Perform the documented Intro step.

```bash
+---------------------------------+
                                           |  "If we knew the unknown, the   |
                                           |  unknown wouldn't be unknown."  |
                                           |   — Quantum Leap (TV series)    |
                                           +---------------------------------+

                                              You observed me, the Gnome...
                                               ...and I observed you back.
                                            Did you see me? Am I here or not?
                                                     Both? Neither?
                                           Am I a figment of your imagination?
                                   Nay, I am the QuantGnome. Welcome to my challenge!
                                                           ***
                         Like me, the world of cryptography is full of mysteries and surprises.
                           In this challenge, you will learn about the latest advancements in
                       post-quantum cryptography (PQC), and how they can help secure our digital
                                 future against the threats posed by quantum computers.

                                     I am a reminder that the future is uncertain,
                                         but with the right tools and knowledge,
                                    we can navigate the unknowns and emerge stronger.

                                               Take the PQC leap with me!

                             I have created a *PQC* key generation program on this system.
                                                  Find and execute it.
```

### analysis: pqc-keygen

We can use the compgen command to find the program: We run pqc-keygen:

```bash
qgnome@quantgnome_leap:~$ compgen -c | grep pqc
pqc-keygen
```

### analysis: pqc-keygen (command 2)

We can use the compgen command to find the program: We run pqc-keygen:

```bash
qgnome@quantgnome_leap:~$ pqc-keygen

— Summary -> Total algorithms = 28 | ✔ Keys generated = 28

Next, use -t to display key characteristics.

qgnome@quantgnome_leap:~$ pqc-keygen -t
Algorithm                             Bits  NIST    Kind
------------------------------------  ----  ----  ---------
sphincssha2128fsimple                   32   1          PQC
sphincssha2256fsimple                   64   5          PQC
ed25519                                256   0    Classical
ecdsa-nistp256-sphincssha2128fsimple   288   1       Hybrid
ecdsa-nistp521-sphincssha2256fsimple   585   5       Hybrid
falcon512                              897   1          PQC
ecdsa-nistp256-falcon512              1153   1       Hybrid
mldsa-44                              1312   0          PQC
ecdsa-nistp256-mldsa-44               1568   1       Hybrid
falcon1024                            1793   5          PQC
mldsa-65                              1952   0          PQC
rsa-2048                              2048   0    Classical
ecdsa-nistp521-falcon1024             2314   5       Hybrid
ecdsa-nistp384-mldsa-65               2336   3       Hybrid
mldsa-87                              2592   0          PQC
mayo3                                 2986   3          PQC
rsa-3072                              3072   1    Classical
rsa3072-sphincssha2128fsimple         3104   1       Hybrid
ecdsa-nistp521-mldsa-87               3113   5       Hybrid
ecdsa-nistp384-mayo3                  3370   3       Hybrid
rsa3072-falcon512                     3969   1       Hybrid
rsa-4096                              4096   1    Classical
rsa3072-mldsa-44                      4384   0       Hybrid
mayo2                                 4912   1          PQC
ecdsa-nistp256-mayo2                  5168   1       Hybrid
mayo5                                 5554   5          PQC
ecdsa-nistp521-mayo5                  6075   5       Hybrid
rsa3072-mayo2                         7984   1       Hybrid
------------------------------------  ----  ----  ---------

You can use 'ssh-keygen -l -f ' to see the bit size of a key.
Next step, SSH into pqc-server.com.
```

### analysis: SSH into pqc-server.com

The home directory contains many separate key files. One key file .ssh/id_rsa stands out because it contains the key comment gnome1: We can use that key to ssh into the pqc-server as the gnome1 user:

```bash
qgnome@quantgnome_leap:~$ ls -a
.                                            id_ssh-ecdsa-nistp521-sphincssha2256fsimple
..                                           id_ssh-falcon1024
.ssh                                         id_ssh-falcon512
id_ed25519                                   id_ssh-mayo2
id_rsa-2048                                  id_ssh-mayo3
id_rsa-3072                                  id_ssh-mayo5
id_rsa-4096                                  id_ssh-mldsa-44
id_ssh-ecdsa-nistp256-falcon512              id_ssh-mldsa-65
id_ssh-ecdsa-nistp256-mayo2                  id_ssh-mldsa-87
id_ssh-ecdsa-nistp256-mldsa-44               id_ssh-rsa3072-falcon512
id_ssh-ecdsa-nistp256-sphincssha2128fsimple  id_ssh-rsa3072-mayo2
id_ssh-ecdsa-nistp384-mayo3                  id_ssh-rsa3072-mldsa-44
id_ssh-ecdsa-nistp384-mldsa-65               id_ssh-rsa3072-sphincssha2128fsimple
id_ssh-ecdsa-nistp521-falcon1024             id_ssh-sphincssha2128fsimple
id_ssh-ecdsa-nistp521-mayo5                  id_ssh-sphincssha2256fsimple
id_ssh-ecdsa-nistp521-mldsa-87

qgnome@quantgnome_leap:~$ ls .ssh
id_rsa      id_rsa.pub

qgnome@quantgnome_leap:~$ ssh-keygen -l -f .ssh/id_rsa
3072 SHA256:fH6/jjjz8zlcqrBcTFryBEIR1MHyweyZZl4WqJQPb0o gnome1 (RSA)
```

### analysis: SSH into pqc-server.com (command 2)

The home directory contains many separate key files. One key file .ssh/id_rsa stands out because it contains the key comment gnome1: We can use that key to ssh into the pqc-server as the gnome1 user:

```bash
qgnome@quantgnome_leap:~$ ssh -i ~/.ssh/id_rsa -o IdentitiesOnly=yes gnome1@pqc-server.com
```

### analysis: SSH into gnome2 account

We can use the .ssh/id_ed25519 key to SSH into the gnome2 account:

```bash
qgnome@quantgnome_leap:~$ ssh -i ~/.ssh/id_rsa -o IdentitiesOnly=yes gnome1@pqc-server.com
###########################################################################################################################

Welcome, gnome1 user! You made the first leap!

You authenticated with an RSA key, but that isn't very secure in a post-quantum world. RSA depends on large prime numbers,
which a quantum computer can easily solve with something like Shor's algorithm.

Take a look around and see if you can find a way to login to the gnome2 account.

###########################################################################################################################
gnome1@pqc-server:~$ ls -a
.        ..       .bashrc  .ssh
gnome1@pqc-server:~$ ls .ssh
id_ed25519      id_ed25519.pub
gnome1@pqc-server:~$ ssh-keygen -l -f .ssh/id_ed25519
256 SHA256:rChf/GWCEn5X6BnQlBZL3r96y+eBxPB9ItyXuVmanvI gnome2 (ED25519)
```

### analysis: SSH into gnome2 account (command 2)

We can use the .ssh/id_ed25519 key to SSH into the gnome2 account:

```bash
gnome1@pqc-server:~$ ssh -i ~/.ssh/id_ed25519 -o IdentitiesOnly=yes gnome2@pqc-server.com
```

### analysis: SSH into gnome3 account

The .ssh/id_mayo2 key can be used to SSH into the gnome3 account:

```bash
gnome1@pqc-server:~$ ssh -i ~/.ssh/id_ed25519 -o IdentitiesOnly=yes gnome2@pqc-server.com
###########################################################################################################################

Welcome, gnome2 user! You made the second leap!

You authenticated with an ED25519 key, smaller than an RSA key, but still not secure in a post-quantum world
due to Shor's algorithm.

Take a look around and see if you can find a way to login to the gnome3 account.

###########################################################################################################################
gnome2@pqc-server:~$ ls -a
.        ..       .bashrc  .ssh
gnome2@pqc-server:~$ ls .ssh
id_mayo2      id_mayo2.pub
gnome2@pqc-server:~$ ssh-keygen -l -f .ssh/id_mayo2
4912 SHA256:7G14ooh63tRscJGdZm9xftyH9JF6hfd24fUlxCTXBcI gnome3 (MAYO2)
```

### analysis: SSH into gnome3 account (command 2)

The .ssh/id_mayo2 key can be used to SSH into the gnome3 account:

```bash
gnome2@pqc-server:~$ ssh -i ~/.ssh/id_mayo2 -o IdentitiesOnly=yes gnome3@pqc-server.com
```

### analysis: SSH into gnome4 account

The .ssh/id_ecdsa_nistp256_sphincssha2128fsimple key can be used to SSh into the gnome4 account:

```bash
gnome2@pqc-server:~$ ssh -i ~/.ssh/id_mayo2 -o IdentitiesOnly=yes gnome3@pqc-server.com
###########################################################################################################################

Welcome, gnome3 user! You made the third leap!

You authenticated with a MAYO post-quantum key.
A post-quantum cryptographic algorithm with promising results for embedded systems. HOWEVER, use MAYO with
caution! Wait for a standardized implementation (if/when that happens).

Take a look around and see if you can find a way to login to the gnome4 account.

###########################################################################################################################
gnome3@pqc-server:~$ ls -a
.        ..       .bashrc  .ssh
gnome3@pqc-server:~$ ls .ssh
id_ecdsa_nistp256_sphincssha2128fsimple      id_ecdsa_nistp256_sphincssha2128fsimple.pub
gnome3@pqc-server:~$ ssh-keygen -l -f .ssh/id_ecdsa_nistp256_sphincssha2128fsimple
288 SHA256:+BcS35iUozrKf3Gqxrde3THlaLnz0cwmNE4NF7WIaCY gnome4 (ECDSA_NISTP256_SPHINCSSHA2128FSIMPLE)
```

### analysis: SSH into gnome4 account (command 2)

The .ssh/id_ecdsa_nistp256_sphincssha2128fsimple key can be used to SSh into the gnome4 account:

```bash
gnome3@pqc-server:~$ ssh -i ~/.ssh/id_ecdsa_nistp256_sphincssha2128fsimple -o IdentitiesOnly=yes gnome4@pqc-server.com
```

### analysis: SSH into the admin account

We can use the .ssh/id_ecdsa_nistp521_mldsa87 key to SSH into the admin account:

```bash
gnome3@pqc-server:~$ ssh -i ~/.ssh/id_ecdsa_nistp256_sphincssha2128fsimple -o IdentitiesOnly=yes gnome4@pqc-server.com
###########################################################################################################################

Welcome, gnome4 user! You made the fourth leap!

You authenticated with a post-quantum hybrid key! What does that mean? A blended approach with proven classical
cryptography and post-quantum cryptography.

In this case, you authenticated with a NIST P-256 ECDSA key (a classical elliptic curve) that also uses post-quantum
SPHINCS+ (standardized by NIST in FIPS 205 as SLH-DSA). That makes this key extremely robust. According to NIST, this is a
security level 1 key, which means this key is at least as strong as AES128.

Instead of a single exchange/signature (as with RSA or ED25519), this key produces two (one classical and one
post-quantum) that are both checked together. If one fails, authentication fails. A hybrid approach is a great first step
when testing and implementing post-quantum cryptography, giving organizations 'Quantum Agility'.

Take a look around and see if you can find a way to login to the admin account.

###########################################################################################################################
gnome4@pqc-server:~$ ls -a
.        ..       .bashrc  .ssh
gnome4@pqc-server:~$ ls .ssh
id_ecdsa_nistp521_mldsa87      id_ecdsa_nistp521_mldsa87.pub
gnome4@pqc-server:~$ ssh-keygen -l -f .ssh/id_ecdsa_nistp521_mldsa87
3113 SHA256:D4O70vf68kHerDAWNkvjYlEDKNfpZxKmzexsz3ZGvRc admin (ECDSA_NISTP521_MLDSA-87)
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2025_SANS_Holiday_Hack/Act2/QuantgnomeLeap/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_SANS_Holiday_Hack/Act2/QuantgnomeLeap/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
