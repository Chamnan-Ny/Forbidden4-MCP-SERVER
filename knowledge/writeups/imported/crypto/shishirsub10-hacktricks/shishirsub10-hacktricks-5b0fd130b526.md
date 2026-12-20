# CBC - Cipher Block Chaining

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-778E429A9C61314B`
> Repository: shishirsub10/hacktricks
> Original path: cryptography/padding-oracle-priv.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/cryptography/padding-oracle-priv.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Concept

Register and account and log in with this account .\ If you log in many times and always get the same cookie, there is probably something wrong in the application. The cookie sent back should be unique each time you log in. If the cookie is always the same, it will probably always be valid and there won't be anyway to invalidate it. Now, if you try to modify the cookie, you can see that you get an error from the application.\ But if you BF the padding (using padbuster for example) you manage to get another cookie valid for a different user. This scenario is highly probably vulnerable to padbuster.

## Objective

Reproduce the documented solution for CBC - Cipher Block Chaining and recover the flag.

## Prerequisites

- Install: sudo apt-get install padbuster

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How to exploit
- How to exploit (command 2)
- How to exploit (command 3)

## Phases

### exploitation: How to exploit

You could use https://github.com/AonCyberLabs/PadBuster to exploit this kind of vulnerability or just do In order to test if the cookie of a site is vulnerable you could try: Encoding 0 means that base64 is used (but others are available, check the help menu). You could also abuse this vulnerability to encrypt new data. For example, imagine that the content of the cookie is "_user=MyUsername_", then you may change it to "\_user=administrator\_" and escalate privileges inside the application. You

```bash
perl ./padBuster.pl http://{target_ip}/index.php "RVJDQrwUdTRWJUVUeBKkEA==" 8 -encoding 0 -cookies "login=RVJDQrwUdTRWJUVUeBKkEA=="
```

**Expected:** sudo apt-get install padbuster

### exploitation: How to exploit (command 2)

You could use https://github.com/AonCyberLabs/PadBuster to exploit this kind of vulnerability or just do In order to test if the cookie of a site is vulnerable you could try: Encoding 0 means that base64 is used (but others are available, check the help menu). You could also abuse this vulnerability to encrypt new data. For example, imagine that the content of the cookie is "_user=MyUsername_", then you may change it to "\_user=administrator\_" and escalate privileges inside the application. You

```bash
perl ./padBuster.pl http://{target_ip}/index.php "RVJDQrwUdTRWJUVUeBKkEA==" 8 -encoding 0 -cookies "login=RVJDQrwUdTRWJUVUeBKkEA==" -plaintext "user=administrator"
```

**Expected:** sudo apt-get install padbuster

### exploitation: How to exploit (command 3)

You could use https://github.com/AonCyberLabs/PadBuster to exploit this kind of vulnerability or just do In order to test if the cookie of a site is vulnerable you could try: Encoding 0 means that base64 is used (but others are available, check the help menu). You could also abuse this vulnerability to encrypt new data. For example, imagine that the content of the cookie is "_user=MyUsername_", then you may change it to "\_user=administrator\_" and escalate privileges inside the application. You

```bash
perl ./padBuster.pl http://{target_ip}/index.php "" 8 -encoding 0 -cookies "hcon=RVJDQrwUdTRWJUVUeBKkEA==" -error "Invalid padding"
```

**Expected:** sudo apt-get install padbuster

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `cryptography/padding-oracle-priv.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/cryptography/padding-oracle-priv.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
