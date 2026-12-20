# Snort Challenge Live Attacks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EC99FD58CC94DA36`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Snort Challenge - Live Attacks.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Snort%20Challenge%20-%20Live%20Attacks.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Use the attached VM to finish this task. [+] THE NARRATOR J&Y Enterprise is one of the top coffee retails in the world. They are known as tech-coffee shops and serve millions of coffee lover tech geeks and IT specialists every day. They are famous for specific coffee recipes for the IT community and unique names for these products. Their top five recipe names are; WannaWhite, ZeroSleep, MacDown, BerryKeep and CryptoY. J&Y's latest recipe, "Shot4J", attracted great attention at the global coffee festival. J&Y officials promised that the product will hit the stores in the coming months. The super-secret of this recipe is hidden in a digital safe. Attackers are after this recipe, and J&Y enterprises are having difficulties protecting their digital assets. Last week, they received multiple attacks and decided to work with you to help them improve their security level and protect their recipe

## Concept

Use the attached VM to finish this task. [+] THE NARRATOR J&Y Enterprise is one of the top coffee retails in the world. They are known as tech-coffee shops and serve millions of coffee lover tech geeks and IT specialists every day. They are famous for specific coffee recipes for the IT community and unique names for these products. Their top five recipe names are; WannaWhite, ZeroSleep, MacDown, BerryKeep and CryptoY. J&Y's latest recipe, "Shot4J", attracted great attention at the global coffee festival. J&Y officials promised that the product will hit the stores in the coming months. The super-secret of this recipe is hidden in a digital safe. Attackers are after this recipe, and J&Y enterprises are having difficulties protecting their digital assets. Last week, they received multiple attacks and decided to work with you to help them improve their security level and protect their recipe

## Objective

Reproduce the documented solution for Snort Challenge Live Attacks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Scenario 1 | Brute-Force
- Scenario 2 | Reverse-Shell

## Tools

file

## Phases

### exploitation: Scenario 1 | Brute-Force

Use the attached VM to finish this task. [+] THE NARRATOR J&Y Enterprise is one of the top coffee retails in the world. They are known as tech-coffee shops and serve millions of coffee lover tech geeks and IT specialists every day. They are famous for specific coffee recipes for the IT community and unique names for these products. Their top five recipe names are; WannaWhite, ZeroSleep, MacDown, BerryKeep and CryptoY. J&Y's latest recipe, "Shot4J", attracted great attention at the global coffee

**Expected:** ubuntu@ip-10-10-72-206:~$ sudo su
root@ip-10-10-72-206:/home/ubuntu# ls
Desktop  Documents  Downloads  Music  Pictures  Public  Templates  Videos
root@ip-10-10-72-206:/home/ubuntu# cd Desktop/
root@ip-10-10-72-206:/home/ubuntu/Desktop# ls
root@ip-10-10-72-206:/home/ubuntu/Desktop# ls -lah
total 8.0K
drwxr-xr-x  2 ubuntu ubuntu 4.0K Feb  2  2022 .
drwxr-xr-x 22 ubuntu ubuntu 4.0K Dec  7 16:23 ..
root@ip-10-10-72-206:/home/ubuntu/Desktop# cd ..
root@ip-10-10-72-206:/home/ubuntu# ls
Desktop  Documents  Downloads  Music  Pictures  Public  Templates  Videos
root@ip-10-10-72-206:/home/ubuntu# cd /etc/snort/rules/
root@ip-10-10-72-206:/etc/snort/rules# ls
attack-responses.rules         community-web-dos.rules   policy.rules
backdoor.rules                 community-web-iis.rules   pop2.rules
bad-traffic.rules              community-web-misc.rules  pop3.rules
chat.rules                     community-web-php.rules   porn.rules
community-bot.rules            ddos.rules                rpc.rules
co

### exploitation: Scenario 2 | Reverse-Shell

Use the attached VM to finish this task. [+] THE NARRATOR Good Job! Glad to have you in the team! [+] J.A.V.A. Congratulations sir. It is inspiring watching you work. [+] You Thanks team. J.A.V.A. can you do a quick scan for me? We haven't investigated the outbound traffic yet. [+] J.A.V.A. Yes, sir. Outbound traffic investigation has begun. [+] THE NARRATOR The outbound traffic? Why? [+] YOU We have stopped some inbound access attempts, so we didn't let the bad guys get in. How about the bad gu

Documented artifact:
again replacing

┌──(kali㉿kali)-[~]
└─$ mkpasswd -m sha-512 Password1234
$6$WzIYjkxUA0Q6QYCL$A1EcSuJVv4UMmlTaM4w/NMG8.uLZ02a7wJwVpUamQxfxnkfgYEVcLSpYy/bC42hrZnQ8vDcAqXATWLod58/ot0
                                                                                             
┌──(kali㉿kali)-[~]
└─$ ssh ubuntu@{target_ip}
The authenticity of host '{target_ip} ({target_ip})' can't be established.
ED25519 key fingerprint is SHA256:GHvuqyCyMreJYZjBh6SdD7miBXbe9oviCxIMlOmn47Q.
This key is not known by any other names
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '{target_ip}' (ED25519) to the list of known hosts.
ubuntu@{target_ip}'s password: 
<REDACTED_SECRET> to Ubuntu 20.04.2 LTS (GNU/Linux 5.8.0-1038-aws x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Wed Dec  7 17:19:29 UTC 2022

  S

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Snort Challenge - Live Attacks.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Snort%20Challenge%20-%20Live%20Attacks.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
