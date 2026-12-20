# crypto mindblown

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A0BCB1C581AF3152`
> Repository: p4-team/ctf
> Original path: 2016-06-04-backdoor-ctf/crypto_mindblown/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-06-04-backdoor-ctf/crypto_mindblown/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** 2016 06 04 Backdoor CTF
**Difficulty:** 

## Description

ENG PL We are given authentication logic running on the server: It seems straightforward: we need to login as user chintu and our password hash has to match the hash value for complexPasswordWhichContainsManyCharactersWithRandomSuffixeghjrjg while at the same time it has to be a different string. Initially we thought it will require time-consuming hash collision generation, almost impossible since we don't know the number of iterations and keylen. However, we found this: https://mathiasbynens.be/notes/pbkdf2-hmac which describes vulnerability of pbkdf2Sync function in case password is longer than the size of hash function used. In our case the default sha1 hash is used and we notice that the

## Concept

ENG PL We are given authentication logic running on the server: It seems straightforward: we need to login as user chintu and our password hash has to match the hash value for complexPasswordWhichContainsManyCharactersWithRandomSuffixeghjrjg while at the same time it has to be a different string. Initially we thought it will require time-consuming hash collision generation, almost impossible since we don't know the number of iterations and keylen. However, we found this: https://mathiasbynens.be/notes/pbkdf2-hmac which describes vulnerability of pbkdf2Sync function in case password is longer than the size of hash function used. In our case the default sha1 hash is used and we notice that the

## Objective

Reproduce the documented solution for crypto mindblown and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Mindblown (Crypto)
- Mindblown (Crypto) (command 2)

## Phases

### analysis: Mindblown (Crypto)

ENG PL We are given authentication logic running on the server: It seems straightforward: we need to login as user chintu and our password hash has to match the hash value for complexPasswordWhichContainsManyCharactersWithRandomSuffixeghjrjg while at the same time it has to be a different string. Initially we thought it will require time-consuming hash collision generation, almost impossible since we don't know the number of iterations and keylen. However, we found this: https://mathiasbynens.be

Documented artifact:
var express = require('express');
var app = express();
var port = process.env.PORT || 9898;
var crypto = require('crypto');
var bodyParser = require('body-parser')
var salt = 'somestring';
var iteration = /// some number here;
var keylength = // some number here;

app.post('/login', function (req, res) {
	var username = req.body.username;
	var password = <REDACTED_SECRET>;
	if (username !== 'chintu') {
		res.send('Username is wrong');
		return;
	}
	if (crypto.pbkdf2Sync(password, salt, iteration, keylength).toString() === hashOfPassword) {
		if (password === 'complexPasswordWhichContainsManyCharactersWithRandomSuffixeghjrjg') {
			// some logic here and return something
		} else {
			// return flag here
		}
	} else {
		res.send('Password is wrong');
	}
});

### analysis: Mindblown (Crypto) (command 2)

ENG PL We are given authentication logic running on the server: It seems straightforward: we need to login as user chintu and our password hash has to match the hash value for complexPasswordWhichContainsManyCharactersWithRandomSuffixeghjrjg while at the same time it has to be a different string. Initially we thought it will require time-consuming hash collision generation, almost impossible since we don't know the number of iterations and keylen. However, we found this: https://mathiasbynens.be

Documented artifact:
var express = require('express');
var app = express();
var port = process.env.PORT || 9898;
var crypto = require('crypto');
var bodyParser = require('body-parser')
var salt = 'somestring';
var iteration = /// some number here;
var keylength = // some number here;

app.post('/login', function (req, res) {
	var username = req.body.username;
	var password = <REDACTED_SECRET>;
	if (username !== 'chintu') {
		res.send('Username is wrong');
		return;
	}
	if (crypto.pbkdf2Sync(password, salt, iteration, keylength).toString() === hashOfPassword) {
		if (password === 'complexPasswordWhichContainsManyCharactersWithRandomSuffixeghjrjg') {
			// some logic here and return something
		} else {
			// return flag here
		}
	} else {
		res.send('Password is wrong');
	}
});

## Source

- Repository: `p4-team/ctf`
- Path: `2016-06-04-backdoor-ctf/crypto_mindblown/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-06-04-backdoor-ctf/crypto_mindblown/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
