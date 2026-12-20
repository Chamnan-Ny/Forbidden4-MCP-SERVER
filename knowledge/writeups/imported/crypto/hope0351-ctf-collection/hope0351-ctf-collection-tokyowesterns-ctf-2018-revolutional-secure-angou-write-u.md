# TokyoWesterns CTF 2018 — Revolutional Secure Angou Write Up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6AE7160CCFEE384A`
> Repository: Hope0351/CTF-collection
> Original path: 03-crypto/writeups/medium/tokyowestern-ctf-2018-revolutional-secure-angou-write-up-d5aa2b73ae8c.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/03-crypto/writeups/medium/tokyowestern-ctf-2018-revolutional-secure-angou-write-up-d5aa2b73ae8c.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

In this challenge we have been provided with a zip archive containing the following files: The generator.rb is simply the code for encrypting the flag: The publickey.pem is the public key used for encryption and the flag.encrypted is the encrypted flag. As it seems the challenge is pretty straightforward. Given the public key we must factorize n to get the private key and therefore decrypting the flag. Firstly, I used openssl to reveal n and e from the public key: I used a bash script that I made which utilizes openssl* Converting n from hex to decimal we have: I quickly checked FactorDB (https://factordb.com/) if there are any known prime factors but as expected it came up with nothing. By analysing the generator file we can see that q is not chosen randomly as it should but rather it is directly related to p . More particularly it satisfies the following equation: Working out the maths

## Concept

Reproduce the documented solution for TokyoWesterns CTF 2018 — Revolutional Secure Angou Write Up and recover the flag.

## Objective

Reproduce the documented solution for TokyoWesterns CTF 2018 — Revolutional Secure Angou Write Up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- The Challenge:
- The Challenge: (command 2)
- The Challenge: (command 3)

## Tools

file, openssl, sage

## Phases

### analysis: The Challenge:

In this challenge we have been provided with a zip archive containing the following files: The generator.rb is simply the code for encrypting the flag: The publickey.pem is the public key used for encryption and the flag.encrypted is the encrypted flag. As it seems the challenge is pretty straightforward. Given the public key we must factorize n to get the private key and therefore decrypting the flag. Firstly, I used openssl to reveal n and e from the public key: I used a bash script that I mad

Documented artifact:
n = 16809924442712290290403972268146404729136337398387543585587922385691232205208904952456166894756423463681417301476531768597525526095592145907599331332888256802856883222089636138597763209373618772218321592840374842334044137335907260797472710869521753591357268215122104298868917562185292900513866206744431640042086483729385911318269030906569639399362889194207326479627835332258695805485714124959985930862377523511276514446771151440627624648692470758438999548140726103882523526460632932758848850419784646449190855119546581907152400013892131830430363417922752725911748860326944837167427691071306540321213837143845664837111e = 65537

**Expected:** - flag.encrypted
- generator.rb
- publickey.pem

**Fallback:** if there are any known prime factors but as expected it came up with nothing.

### analysis: The Challenge: (command 2)

In this challenge we have been provided with a zip archive containing the following files: The generator.rb is simply the code for encrypting the flag: The publickey.pem is the public key used for encryption and the flag.encrypted is the encrypted flag. As it seems the challenge is pretty straightforward. Given the public key we must factorize n to get the private key and therefore decrypting the flag. Firstly, I used openssl to reveal n and e from the public key: I used a bash script that I mad

Documented artifact:
n = 16809924442712290290403972268146404729136337398387543585587922385691232205208904952456166894756423463681417301476531768597525526095592145907599331332888256802856883222089636138597763209373618772218321592840374842334044137335907260797472710869521753591357268215122104298868917562185292900513866206744431640042086483729385911318269030906569639399362889194207326479627835332258695805485714124959985930862377523511276514446771151440627624648692470758438999548140726103882523526460632932758848850419784646449190855119546581907152400013892131830430363417922752725911748860326944837167427691071306540321213837143845664837111
e = 65537q = var('q')
root = 0
k = 2while not root:
eq = e*q^2 - q - k*n
root = eq.roots(q, ring=ZZ)
k += 1q = root[0][0]p = n/qq
p

**Expected:** - flag.encrypted
- generator.rb
- publickey.pem

**Fallback:** if there are any known prime factors but as expected it came up with nothing.

### analysis: The Challenge: (command 3)

In this challenge we have been provided with a zip archive containing the following files: The generator.rb is simply the code for encrypting the flag: The publickey.pem is the public key used for encryption and the flag.encrypted is the encrypted flag. As it seems the challenge is pretty straightforward. Given the public key we must factorize n to get the private key and therefore decrypting the flag. Firstly, I used openssl to reveal n and e from the public key: I used a bash script that I mad

Documented artifact:
q = 117776309990537864360810812340917258096636219871129327152749744175094693075913995854147376703562090249517854407162616412941789644355136574651545193852293544566513866746012759544621873312628262933928953504305148673201262843795559879423287920215664535429854303448257904097546288383796049755601625835244054479553
p = 142727552290123521017279182847387099553980176436653156686571005621360593567236973858972940588412513104338972342496604878974964273707518226570604980944855067127507753049804700855693115963197456876865788199179854448882972688495369967044453040443306336140280352904742571391288666823388345281672776486027914172087

**Expected:** - flag.encrypted
- generator.rb
- publickey.pem

**Fallback:** if there are any known prime factors but as expected it came up with nothing.

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `03-crypto/writeups/medium/tokyowestern-ctf-2018-revolutional-secure-angou-write-up-d5aa2b73ae8c.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/03-crypto/writeups/medium/tokyowestern-ctf-2018-revolutional-secure-angou-write-up-d5aa2b73ae8c.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
