# SECCON 2019 Online CTF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C96D835A658DA9C4`
> Repository: balsn/ctf_writeup
> Original path: 20191019-secconquals/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20191019-secconquals/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 20191019 Secconquals
**Difficulty:** 

## Description

We are given the encrypted flag FyRyZNBO2MG6ncd3hEkC/yeYKUseI/CxYoZiIeV2fe/Jmtwx+WbWmU1gtMX9m905. The encryption is described as follow. Firstly, it is encrypted by an encryption function encrypt defined in the code, with key SECCON, then it's padded. Secondly, it is then encrypted by ECB mode AES, with key seccon2019\0\0\0\0...\0. Both of them are obviously invertible, which gave us the flag. <REDACTED_FLAG>

## Concept

We are given the encrypted flag FyRyZNBO2MG6ncd3hEkC/yeYKUseI/CxYoZiIeV2fe/Jmtwx+WbWmU1gtMX9m905. The encryption is described as follow. Firstly, it is encrypted by an encryption function encrypt defined in the code, with key SECCON, then it's padded. Secondly, it is then encrypted by ECB mode AES, with key seccon2019\0\0\0\0...\0. Both of them are obviously invertible, which gave us the flag. <REDACTED_FLAG>

## Objective

Reproduce the documented solution for SECCON 2019 Online CTF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ZKPay

## Tools

python, pwntools, file, binwalk

## Phases

### analysis: ZKPay

After Registering the site with any new username and password, we know there are 500 dollar in a new account and our goal is to make an account with more than 1,000,000 dollar. Use the functionality "Send Money", it generates a QR code with the following text value: Try to generate one more QR code with different amount of money, we see that only the "amount" value differs. Hence, we can forge some strange amount of money in our transaction. If we send minus amount to another account, my Balance

Documented artifact:
username=helloworld&amount=100&proof=MN5WdjPmu9rNgswKNMYaA2Ktw9qa01YD4LGQmPIqo+slMSAwTD7QBwdxfVNnTm+PntPhzuNAqLKXAT0Pcfn6nlusRxswCjCdAjvql47aX8W5UrCtwvaQkYu7OjyWL4kmCwk25T/cLcnLd0WV7PZQ7fPVyGICHRDgwzvhrpmVKeXClZBiwagMMCAwxsG5bgjAaRO85MQQJwfFNaKP85KTzu2XWhnzGBjL9SQwCjA0TYNsuNLj7Vq2z5ZGnZEGp9RW0hQ7Q9HMwkQwvKHdATEgMIlaN2hxW+dol7Xq1ysg/ZUEM2j6/6D3/TY/p567VwArMAowtsm/Hzj2y18pjeXV3ZMWfhGdn0dz0iZdgE9ccL1ZqwswCjCEKxwu1THo1s5a8InYdF16UwKQuDNfvjDoWYCpciUlJjEK&hash=e87511c561c5eb1ece61dfe556537cc1152479ff8e1f721eff16d7248adde849

**Expected:** we see that only the "amount" value differs.

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20191019-secconquals/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20191019-secconquals/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
