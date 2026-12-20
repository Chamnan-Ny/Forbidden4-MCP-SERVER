# Warm Me Up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2DA93BC535900588`
> Repository: Walid-Berrouk/BlackHat_MEA_Qualification_CTF2k23_Write-Ups
> Original path: web/WarmMeUp/solution.md
> Source: https://github.com/Walid-Berrouk/BlackHat_MEA_Qualification_CTF2k23_Write-Ups/blob/30939f15c5ad68c69fca03ce32ae7dab802e4c5b/web/WarmMeUp/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

The most secure login page you will ever come across.

## Concept

The most secure login page you will ever come across.

## Objective

Reproduce the documented solution for Warm Me Up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-Up

## Phases

### analysis: Write-Up

We have a simple login with an additionnal field : otp. As we do multiple tries, we can see that the username field is vulnerable to an SQL Injection with two columns in the user table. For example with this payload : This payload will give Internal Error, the same thing as with three NULL columns. But with two columns: It gives you a Login Failed. Note: the previous payload, as the table contains two columns, it returns 1. So, the server interprets it as there is a username. From there, the pas

**Expected:** ' UNION SELECT NULL--
...
' UNION SELECT NULL,NULL--
...
eyJvdHAiOiJGVzRJWDBJVUZGOU5ZQzIwIn0.ZSLvmQ.L6UI1v_v3H5EX1EiDbwQEaGpfV8
...
{"otp":"FW4IX0IUFF9NYC20"}H»æ@¾#[ïÜ~D_Q"¼¡©}_
...
username : ' UNION SELECT NULL,NULL--
password : <REDACTED_SECRET>
otp : FW4IX0IUFF9NYC20

## Source

- Repository: `Walid-Berrouk/BlackHat_MEA_Qualification_CTF2k23_Write-Ups`
- Path: `web/WarmMeUp/solution.md`
- Commit: `30939f15c5ad68c69fca03ce32ae7dab802e4c5b`
- URL: https://github.com/Walid-Berrouk/BlackHat_MEA_Qualification_CTF2k23_Write-Ups/blob/30939f15c5ad68c69fca03ce32ae7dab802e4c5b/web/WarmMeUp/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
