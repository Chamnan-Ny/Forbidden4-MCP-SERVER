# Level Info

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-96CDD1A1B2081E91`
> Repository: beta-j/WIP---Krypton-Wargame-Writeup
> Original path: Level2->3.md
> Source: https://github.com/beta-j/WIP---Krypton-Wargame-Writeup/blob/69c428ee0fed14c3478c66b1f2955dde4c340931/Level2->3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Unknown
**Difficulty:** 

## Description

Looking into the directory /krypton/krypton2 we are presented with a keyfile.dat a binary called encrypt and a file called krypton3 which we are told contains the password for the next level encrypted with the encrypt binary. We can follow the steps in the level info to create a temporary directory and a symlink to keyfile.dat: Since we know that this is a simple Caeser cipher, we can simply encrypt the whole alphabet and use it's inverse to decrypt the ciphertext. So now we know that ABCDEFGHIJKLMNOPQRSTUVWXYZ is encrypted to MNOPQRSTUVWXYZABCDEFGHIJKL So the inverse should also true: So we can change each letter in the encrypted password OMQEMDUEQMEK to its corresponding plaintext letter,

## Concept

Looking into the directory /krypton/krypton2 we are presented with a keyfile.dat a binary called encrypt and a file called krypton3 which we are told contains the password for the next level encrypted with the encrypt binary. We can follow the steps in the level info to create a temporary directory and a symlink to keyfile.dat: Since we know that this is a simple Caeser cipher, we can simply encrypt the whole alphabet and use it's inverse to decrypt the ciphertext. So now we know that ABCDEFGHIJKLMNOPQRSTUVWXYZ is encrypted to MNOPQRSTUVWXYZABCDEFGHIJKL So the inverse should also true: So we can change each letter in the encrypted password OMQEMDUEQMEK to its corresponding plaintext letter,

## Objective

Reproduce the documented solution for Level Info and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Log-In Info
- Procedure
- Procedure (command 2)

## Tools

file

## Phases

### analysis: Log-In Info

Username: krypton2 Password: <REDACTED_SECRET>

```bash
ssh krypton2@krypton.labs.overthewire.org -p 2231
```

### analysis: Procedure

Looking into the directory /krypton/krypton2 we are presented with a keyfile.dat a binary called encrypt and a file called krypton3 which we are told contains the password for the next level encrypted with the encrypt binary. We can follow the steps in the level info to create a temporary directory and a symlink to keyfile.dat: Since we know that this is a simple Caeser cipher, we can simply encrypt the whole alphabet and use it's inverse to decrypt the ciphertext. So now we know that ABCDEFGHIJ

```bash
krypton2@bandit:~$ mktemp -d
/tmp/tmp.1NUJxzSICZ
krypton2@bandit:~$ cd /tmp/tmp.1NUJxzSICZ
krypton2@bandit:/tmp/tmp.1NUJxzSICZ$ ln -s /krypton/krypton2/k
keyfile.dat  krypton3
krypton2@bandit:/tmp/tmp.1NUJxzSICZ$ ln -s /krypton/krypton2/keyfile.dat
krypton2@bandit:/tmp/tmp.1NUJxzSICZ$ ls
keyfile.dat
krypton2@bandit:/tmp/tmp.1NUJxzSICZ$ chmod 777
chmod: missing operand after ‘777’
Try 'chmod --help' for more information.
krypton2@bandit:/tmp/tmp.1NUJxzSICZ$ chmod 777 .
```

**Expected:** Ciphertext:  M N O P Q R S T U V W X Y Z A B C D E F G H I J K L
Plaintext:   A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
...
krypton2@bandit:/tmp/tmp.1NUJxzSICZ$ cat /krypton/krypton2/krypton3
OMQEMDUEQMEK

### analysis: Procedure (command 2)

Looking into the directory /krypton/krypton2 we are presented with a keyfile.dat a binary called encrypt and a file called krypton3 which we are told contains the password for the next level encrypted with the encrypt binary. We can follow the steps in the level info to create a temporary directory and a symlink to keyfile.dat: Since we know that this is a simple Caeser cipher, we can simply encrypt the whole alphabet and use it's inverse to decrypt the ciphertext. So now we know that ABCDEFGHIJ

```bash
krypton2@bandit:/tmp/tmp.1NUJxzSICZ$ touch plaintext
krypton2@bandit:/tmp/tmp.1NUJxzSICZ$ echo "ABCDEFGHIJKLMNOPQRSTUVWXYZ" >> plaintext
krypton2@bandit:/tmp/tmp.1NUJxzSICZ$ /krypton/krypton2/encrypt plaintext
krypton2@bandit:/tmp/tmp.1NUJxzSICZ$ ls
ciphertext  keyfile.dat  plaintext
krypton2@bandit:/tmp/tmp.1NUJxzSICZ$ cat ciphertext
MNOPQRSTUVWXYZABCDEFGHIJKL
```

**Expected:** Ciphertext:  M N O P Q R S T U V W X Y Z A B C D E F G H I J K L
Plaintext:   A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
...
krypton2@bandit:/tmp/tmp.1NUJxzSICZ$ cat /krypton/krypton2/krypton3
OMQEMDUEQMEK

## Source

- Repository: `beta-j/WIP---Krypton-Wargame-Writeup`
- Path: `Level2->3.md`
- Commit: `69c428ee0fed14c3478c66b1f2955dde4c340931`
- URL: https://github.com/beta-j/WIP---Krypton-Wargame-Writeup/blob/69c428ee0fed14c3478c66b1f2955dde4c340931/Level2->3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
