# DEFKTHON CTF: Recon 250

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-83014E1A823B98BD`
> Repository: ctfs/write-ups-2014
> Original path: defkthon-ctf/recon-250/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/defkthon-ctf/recon-250/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Defkthon CTF
**Difficulty:** 

## Description

The message provided in the challenge description is a PGP-encrypted email. Let’s start by downloading it and saving it as message.pgp: In order to decrypt the message, we’re gonna need the private key used to encrypt it. Luckily, the HTML source code of Ajin’s website has this in it: This leads to a PGP private key. Let’s download it and save it as private.key: Now let’s import the private key and use it to decrypt the message: Too bad; we need the private key’s passphrase before we can decrypt the message. You could bruteforce the passphrase, but there was another way to get it for this challenge. Ajin’s contact form contains the following HTML: It turns out wankoff is the passphrase. The

## Concept

The message provided in the challenge description is a PGP-encrypted email. Let’s start by downloading it and saving it as message.pgp: In order to decrypt the message, we’re gonna need the private key used to encrypt it. Luckily, the HTML source code of Ajin’s website has this in it: This leads to a PGP private key. Let’s download it and save it as private.key: Now let’s import the private key and use it to decrypt the message: Too bad; we need the private key’s passphrase before we can decrypt the message. You could bruteforce the passphrase, but there was another way to get it for this challenge. Ajin’s contact form contains the following HTML: It turns out wankoff is the passphrase. The

## Objective

Reproduce the documented solution for DEFKTHON CTF: Recon 250 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

curl

## Phases

### analysis: Write-up

The message provided in the challenge description is a PGP-encrypted email. Let’s start by downloading it and saving it as message.pgp: In order to decrypt the message, we’re gonna need the private key used to encrypt it. Luckily, the HTML source code of Ajin’s website has this in it: This leads to a PGP private key. Let’s download it and save it as private.key: Now let’s import the private key and use it to decrypt the message: Too bad; we need the private key’s passphrase before we can decrypt

```bash
curl 'http://pastebin.com/raw.php?i=nGvKgY23' > message.pgp
```

### analysis: Write-up (command 2)

The message provided in the challenge description is a PGP-encrypted email. Let’s start by downloading it and saving it as message.pgp: In order to decrypt the message, we’re gonna need the private key used to encrypt it. Luckily, the HTML source code of Ajin’s website has this in it: This leads to a PGP private key. Let’s download it and save it as private.key: Now let’s import the private key and use it to decrypt the message: Too bad; we need the private key’s passphrase before we can decrypt

Documented artifact:

### analysis: Write-up (command 3)

The message provided in the challenge description is a PGP-encrypted email. Let’s start by downloading it and saving it as message.pgp: In order to decrypt the message, we’re gonna need the private key used to encrypt it. Luckily, the HTML source code of Ajin’s website has this in it: This leads to a PGP private key. Let’s download it and save it as private.key: Now let’s import the private key and use it to decrypt the message: Too bad; we need the private key’s passphrase before we can decrypt

```bash
curl 'http://pastebin.com/raw.php?i=TYHfKbtt' > private.key
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `defkthon-ctf/recon-250/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/defkthon-ctf/recon-250/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
