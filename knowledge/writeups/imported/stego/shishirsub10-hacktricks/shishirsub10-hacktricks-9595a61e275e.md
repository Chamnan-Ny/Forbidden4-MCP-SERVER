# ECB

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D954772FB53F928`
> Repository: shishirsub10/hacktricks
> Original path: crypto-and-stego/electronic-code-book-ecb.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/crypto-and-stego/electronic-code-book-ecb.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Concept

Imagine you login into an application several times and you always get the same cookie. This is because the cookie of the application is |.\ Then, you generate to new users, both of them with the same long password and almost the same username.\ You find out that the blocks of 8B where the info of both users is the same are equals. Then, you imagine that this might be because ECB is being used. Like in the following example. Observe how these 2 decoded cookies has several times the block \x23U\xE45K\xCB\x21\xC8 This is because the username and password of those cookies contained several times the letter "a" (for example). The blocks that are different are blocks that contained at least 1 dif

## Objective

Reproduce the documented solution for ECB and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Removing entire blocks

## Phases

### analysis: Removing entire blocks

Knowing the format of the cookie (|), in order to impersonate the username admin create a new user called aaaaaaaaadmin and get the cookie and decode it: We can see the pattern \x23U\xE45K\xCB\x21\xC8 created previously with the username that contained only a.\ Then, you can remove the first block of 8B and you will et a valid cookie for the username admin:

**Expected:** \x23U\xE45K\xCB\x21\xC8\xE0Vd8oE\x123\aO\x43T\x32\xD5U\xD4
...
\xE0Vd8oE\x123\aO\x43T\x32\xD5U\xD4

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `crypto-and-stego/electronic-code-book-ecb.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/crypto-and-stego/electronic-code-book-ecb.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
