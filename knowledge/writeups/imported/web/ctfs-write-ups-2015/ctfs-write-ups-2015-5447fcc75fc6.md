# Hack.lu CTF 2015: Teacher's Pinboard

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5B0CFD1BF9CC15EF`
> Repository: ctfs/write-ups-2015
> Original path: hack-lu-ctf-2015/web/teachers-pinboard/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/hack-lu-ctf-2015/web/teachers-pinboard/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Hack Lu CTF 2015
**Difficulty:** 

## Description

by agix The application seems to be almost client side only. Login and registration are on the same form and you can login with the "admin" username. It gives you access to new notes that you can modify and which would be stored in your localStorage with a PBKDF2 derived key of your password. What's interesting here is the javascript file named pickle.js. Indeed one of the cookies is pickled. accountinfo=(dp0%0AS'username'%0Ap1%0AS'admin'%0Ap2%0AsS'password'%0Ap3%0AS'toto'%0Ap4%0AsS'admin'%0Ap5%0AI00%0As. Even if pickle seems to be the same as in python, the server is using Express (so it's a custom JavaScript implementation). Reading the pickle.js source code show us this usage that doesn't

## Concept

by agix The application seems to be almost client side only. Login and registration are on the same form and you can login with the "admin" username. It gives you access to new notes that you can modify and which would be stored in your localStorage with a PBKDF2 derived key of your password. What's interesting here is the javascript file named pickle.js. Indeed one of the cookies is pickled. accountinfo=(dp0%0AS'username'%0Ap1%0AS'admin'%0Ap2%0AsS'password'%0Ap3%0AS'toto'%0Ap4%0AsS'admin'%0Ap5%0AI00%0As. Even if pickle seems to be the same as in python, the server is using Express (so it's a custom JavaScript implementation). Reading the pickle.js source code show us this usage that doesn't

## Objective

Reproduce the documented solution for Hack.lu CTF 2015: Teacher's Pinboard and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, strings, file

## Phases

### analysis: Write-up

by agix The application seems to be almost client side only. Login and registration are on the same form and you can login with the "admin" username. It gives you access to new notes that you can modify and which would be stored in your localStorage with a PBKDF2 derived key of your password. What's interesting here is the javascript file named pickle.js. Indeed one of the cookies is pickled. accountinfo=(dp0%0AS'username'%0Ap1%0AS'admin'%0Ap2%0AsS'password'%0Ap3%0AS'toto'%0Ap4%0AsS'admin'%0Ap5%

Documented artifact:
case REDUCE:
    var args = stack.pop();
    var func = stack.pop();
    var value = func.apply(this, args);
    stack.push(value);
    break;

**Expected:** show us this usage that doesn't exist in browser context.

### analysis: Write-up (command 2)

by agix The application seems to be almost client side only. Login and registration are on the same form and you can login with the "admin" username. It gives you access to new notes that you can modify and which would be stored in your localStorage with a PBKDF2 derived key of your password. What's interesting here is the javascript file named pickle.js. Indeed one of the cookies is pickled. accountinfo=(dp0%0AS'username'%0Ap1%0AS'admin'%0Ap2%0AsS'password'%0Ap3%0AS'toto'%0Ap4%0AsS'admin'%0Ap5%

Documented artifact:
case GLOBAL:
    var modulename = readline().slice(0,-1);
    var name = readline().slice(0,-1);
    var className = findClass(modulename, name);
    stack.push(className);
    break;

**Expected:** show us this usage that doesn't exist in browser context.

### analysis: Write-up (command 3)

by agix The application seems to be almost client side only. Login and registration are on the same form and you can login with the "admin" username. It gives you access to new notes that you can modify and which would be stored in your localStorage with a PBKDF2 derived key of your password. What's interesting here is the javascript file named pickle.js. Indeed one of the cookies is pickled. accountinfo=(dp0%0AS'username'%0Ap1%0AS'admin'%0Ap2%0AsS'password'%0Ap3%0AS'toto'%0Ap4%0AsS'admin'%0Ap5%

Documented artifact:
case SETITEM:
    var value = stack.pop();
    var key = stack.pop();
    var obj = stack.pop();
    obj[key] = value;
    stack.push(obj);
    break;

**Expected:** show us this usage that doesn't exist in browser context.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `hack-lu-ctf-2015/web/teachers-pinboard/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/hack-lu-ctf-2015/web/teachers-pinboard/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
