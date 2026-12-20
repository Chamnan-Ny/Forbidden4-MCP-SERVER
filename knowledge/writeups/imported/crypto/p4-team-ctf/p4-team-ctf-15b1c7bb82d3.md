# crypto tonnerre

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-36580F045B1186C4`
> Repository: p4-team/ctf
> Original path: 2016-04-15-plaid-ctf/crypto_tonnerre/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-04-15-plaid-ctf/crypto_tonnerre/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2016 04 15 Plaid CTF
**Difficulty:** 

## Description

We were pretty sure the service at tonnerre.pwning.xxx:8561 (source) was totally secure. But then we came across this website and now we’re having second thoughts... We think they store the service users in the same database? ENG PL This task consisted of two parts: website vulnerable to SQL injection and server authenticating via zero knowledge proof protocol specifically Secure Remote Password protocol. Using script we quickly exploited the SQL vulnerability to dump information about the only user stored in database: username, verifier and salt (although we didn't need salt). The next part was forcing server script to authenticate us and get the flag. The idea of zero knowledge proof is th

## Concept

We were pretty sure the service at tonnerre.pwning.xxx:8561 (source) was totally secure. But then we came across this website and now we’re having second thoughts... We think they store the service users in the same database? ENG PL This task consisted of two parts: website vulnerable to SQL injection and server authenticating via zero knowledge proof protocol specifically Secure Remote Password protocol. Using script we quickly exploited the SQL vulnerability to dump information about the only user stored in database: username, verifier and salt (although we didn't need salt). The next part was forcing server script to authenticate us and get the flag. The idea of zero knowledge proof is th

## Objective

Reproduce the documented solution for crypto tonnerre and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Tonnerre (Crypto, 200 points, 119 solves)
- Tonnerre (Crypto, 200 points, 119 solves) (command 2)
- Tonnerre (Crypto, 200 points, 119 solves) (command 3)

## Phases

### exploitation: Tonnerre (Crypto, 200 points, 119 solves)

We were pretty sure the service at tonnerre.pwning.xxx:8561 (source) was totally secure. But then we came across this website and now we’re having second thoughts... We think they store the service users in the same database? ENG PL This task consisted of two parts: website vulnerable to SQL injection and server authenticating via zero knowledge proof protocol specifically Secure Remote Password protocol. Using script we quickly exploited the SQL vulnerability to dump information about the only

Documented artifact:
c=(pC*v)%N
if c not in forbidden set:
	r=random(2,N-3)
	pS=(g**r)%N
	res=(pS+v)%N
	secret=<REDACTED_SECRET>
	key=f(res, secret)

### exploitation: Tonnerre (Crypto, 200 points, 119 solves) (command 2)

We were pretty sure the service at tonnerre.pwning.xxx:8561 (source) was totally secure. But then we came across this website and now we’re having second thoughts... We think they store the service users in the same database? ENG PL This task consisted of two parts: website vulnerable to SQL injection and server authenticating via zero knowledge proof protocol specifically Secure Remote Password protocol. Using script we quickly exploited the SQL vulnerability to dump information about the only

Documented artifact:
Given pS, N, v, g
knowing pS=g**r % N,
 find (pC*v)**r % N for any pC.

### exploitation: Tonnerre (Crypto, 200 points, 119 solves) (command 3)

We were pretty sure the service at tonnerre.pwning.xxx:8561 (source) was totally secure. But then we came across this website and now we’re having second thoughts... We think they store the service users in the same database? ENG PL This task consisted of two parts: website vulnerable to SQL injection and server authenticating via zero knowledge proof protocol specifically Secure Remote Password protocol. Using script we quickly exploited the SQL vulnerability to dump information about the only

Documented artifact:
pC*v=g (mod N)

## Source

- Repository: `p4-team/ctf`
- Path: `2016-04-15-plaid-ctf/crypto_tonnerre/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-04-15-plaid-ctf/crypto_tonnerre/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
