# Appointment Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B0D95E4294B684C5`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/unclasified/start_/htb_Appoitment.pdf
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/unclasified/start_/htb_Appoitment.pdf
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Hack The Box
**Difficulty:** 

## Description

Appointment is a box that is mostly web-application oriented. More specifically, we will find out how to perform an against an enabled web application. Our target is running a website with search capabilities against a back-end database containing searchable items vulnerable to this type of attack. Not all items in this database should be seen by any user, so different privileges on the website will grant you different search results. Hypothetically, an administrator of the website will search up users, their emails, billing information, shipping address, and others. In contrast, a simple user or unauthenticated visitor might only have permission to search for the products on sale. These of

## Concept

Appointment is a box that is mostly web-application oriented. More specifically, we will find out how to perform an against an enabled web application. Our target is running a website with search capabilities against a back-end database containing searchable items vulnerable to this type of attack. Not all items in this database should be seen by any user, so different privileges on the website will grant you different search results. Hypothetically, an administrator of the website will search up users, their emails, billing information, shipping address, and others. In contrast, a simple user or unauthenticated visitor might only have permission to search for the products on sale. These of

## Objective

Reproduce the documented solution for Appointment Write-up and recover the flag.

## Prerequisites

- Install: apt install gobuster; go install; go install github.com/OJ/gobuster/v3@latest

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Introduction
- Enumeration
- Gobuster
- package manager

## Tools

nmap, gobuster, dirb, python, file, git

## Phases

### analysis: Introduction

Appointment is a box that is mostly web-application oriented. More specifically, we will find out how to perform an against an enabled web application. Our target is running a website with search capabilities against a back-end database containing searchable items vulnerable to this type of attack. Not all items in this database should be seen by any user, so different privileges on the website will grant you different search results. Hypothetically, an administrator of the website will search u

**Expected:** SQL Injection
SQL Database
...
tables
...
SQL Statements
...
SQL Injection

### enumeration: Enumeration

First, we perform an nmap scan to find the open and available ports and their services. If no alternative flag is specified in the command syntax, nmap will scan the most common 1000 TCP ports for active services. This will suit us in our case. Additionally, we will need super-user privileges to run the command below with the or flags. This is because script scanning ( ) and version detection ( ) are considered more intrusive methods of scanning the target. This results in a higher probability o

```bash
Gobuster
```

**Expected:** -sC
-sV
...
-sC
-sV
...
-sC: Performs a script scan using the default set of scripts. It is equivalent to --
script=default. Some of the scripts in this category are considered intrusive and should
not be run against a target network without permission.
...
-sV: Enables version detection, which will detect what versions are running on what port.
...
Apache httpd
2.4.38
...
Foothold
...
Home
About
Contact
Register
...
Log-in
...
Home
Contact
...
https://www.example.com/home
...
https://www.example.com/contact
...
nested
...
Forgot Password
...
Login
...
https://www.example.com/login
...
https://www.example.com/login/forgot
...
HTTP1/1 200 OK : Page/resource exists, proceeds with sending you the data.
...
HTTP1/1 404 Not Found : Page/resource does not exist.
...
HTTP1/1 302 Found : Page/resource found, but by redirection to another directory (moved
temporarily). This is an invitation to the user-agent (the web browser) to make a second,
identical request to the new URL specified in the location field. You will perceive the
whole process as a seamless redirection to the new URL of the specified resource.
...
/
...
200 OK
...
404
...
Page
404 Not Found
...
images
scripts
login.php
admi

### analysis: Gobuster

Gobuster is written in Golang, which is short for the Go programming language. According to Wikipedia's definition of Golang:

**Expected:** Go is a statically typed, compiled programming language designed at Google [..].
...
Go is syntactically similar to C but with memory safety, garbage collection, structural
typing, and CSP-style concurrency. The language is often referred to as Golang because of
its domain name, golang.org, but the proper name is Go.
...
Go is influenced by C, but with an emphasis on greater simplicity and safety. The language
consists of:
...
- A syntax and environment adopting patterns more common in dynamic languages:
- Optional concise variable declaration and initialization through type inference [..].
- Fast compilation.
- Remote package management (go get) and online package documentation.
...
- Distinctive approaches to particular problems:
...
- Built-in concurrency primitives: light-weight processes (goroutines), channels, and
the select statement.
- An interface system in place of virtual inheritance and type embedding instead of non-
virtual inheritance.
- A toolchain that, by default, produces statically linked native binaries without
external dependencies.
...
- A desire to keep the language specification simple enough to hold in a programmer's
head, in part by omitting features that

### analysis: package manager

If you are using a Debian/Ubuntu-based Linux distribution, you can use the package manager to install gobuster using the following command.

```bash
sudo
apt install gobuster
```

**Expected:** apt
...
apt

### analysis: command

If you have a environment ready to go (at least go 1.19), it is as easy as: After the installation finishes, skip to the "Using Gobuster" section.

**Expected:** go install
...
Go
...
go install github.com/OJ/gobuster/v3@latest

### exploitation: C. Building from source code and compiling

First, you will need to clone the GitHub repository: After cloning is complete, there will be a folder in the directory you are currently in. Navigate to the folder where the files are located. The has external dependencies, and so they need to be pulled in first: This will create a binary for you. If you want to install it in the folder, you can run: If you have all the dependencies already, you can make use of the build scripts: builds for the current Go configuration (i.e., runs ). builds 32

```bash
git clone https://github.com/OJ/gobuster.git
```

**Expected:** go get && go build
...
go install
...
make
go build
...
make windows
build
...
make linux
build
...
make darwin
build
...
make all
build
...
make clean
build
...
make test

### exploitation: C. Building from source code and compiling (command 2)

First, you will need to clone the GitHub repository: After cloning is complete, there will be a folder in the directory you are currently in. Navigate to the folder where the files are located. The has external dependencies, and so they need to be pulled in first: This will create a binary for you. If you want to install it in the folder, you can run: If you have all the dependencies already, you can make use of the build scripts: builds for the current Go configuration (i.e., runs ). builds 32

```bash
gobuster
```

**Expected:** go get && go build
...
go install
...
make
go build
...
make windows
build
...
make linux
build
...
make darwin
build
...
make all
build
...
make clean
build
...
make test

### exploitation: C. Building from source code and compiling (command 3)

First, you will need to clone the GitHub repository: After cloning is complete, there will be a folder in the directory you are currently in. Navigate to the folder where the files are located. The has external dependencies, and so they need to be pulled in first: This will create a binary for you. If you want to install it in the folder, you can run: If you have all the dependencies already, you can make use of the build scripts: builds for the current Go configuration (i.e., runs ). builds 32

```bash
gobuster
```

**Expected:** go get && go build
...
go install
...
make
go build
...
make windows
build
...
make linux
build
...
make darwin
build
...
make all
build
...
make clean
build
...
make test

### analysis: Using Gobuster

To see how we can use Gobuster, we can use the following syntax. After checking the option, we can now use the program to find interesting pages and directories. However, we still lack a wordlist. There is a dedicated folder with a myriad of wordlists, dictionaries, and rainbow tables that comes pre-installed with Parrot OS, found under the path . However, you can download the SecLists collection as well, it being one of the most famous wordlist collections in use today. SecLists can be download

```bash
git clone https://github.com/danielmiessler/SecLists.git
```

**Expected:** help
...
/usr/share/wordlists
...
dir : Specify that we wish to do web directory enumeration.
--url : Specify the web address of the target machine that runs the HTTP server.
--wordlist : Specify the wordlist that we want to use.

### exploitation: Foothold

Since Gobuster did not find anything useful, we need to check for any default credentials or bypass the log- in page somehow. To check for default credentials, we could type the most common combinations in the username and password fields, such as: After attempting all of those combinations, we have still failed to log in. We could, hypothetically, use a tool to attempt brute-forcing the log-in page. However, that would take much time and might trigger a security measure. The next sensible tacti

```python
SQL Injection is a common way of exploiting web pages that use `SQL Statements` that
retrieve and store user input data. If configured incorrectly, one can use this attack to
exploit the well-known `SQL Injection` vulnerability, which is very dangerous. There are
many different techniques of protecting from SQL injections, some of them being input
validation, parameterized queries, stored procedures, and implementing a WAF (Web
Application Firewall) on the perimeter of the server's network. However, instances can be
found where none of these fixes are in place, hence why this type of attack is prevalent,
according to the [OWASP Top 10](https://owasp.org/www-project-top-ten/) list of web
vulnerabilities.
```

**Expected:** admin:admin
guest:guest
user:user
root:root
administrator:password
...
Introduction
...

...
#
...
Username: admin'#
...
admin
...
admin
...
admin
1
...
if statement
...
admin
administrator
...
root
john_doe
...
Password: <REDACTED_SECRET>
...
username = 'admin'
...
password

### exploitation: Foothold (command 2)

Since Gobuster did not find anything useful, we need to check for any default credentials or bypass the log- in page somehow. To check for default credentials, we could type the most common combinations in the username and password fields, such as: After attempting all of those combinations, we have still failed to log in. We could, hypothetically, use a tool to attempt brute-forcing the log-in page. However, that would take much time and might trigger a security measure. The next sensible tacti

```bash
$username
=
$_POST
[
'username'
];
# User-specified username.
$password
=
<REDACTED_SECRET>
[
'password'
];
#User-specified password.
```

**Expected:** admin:admin
guest:guest
user:user
root:root
administrator:password
...
Introduction
...

...
#
...
Username: admin'#
...
admin
...
admin
...
admin
1
...
if statement
...
admin
administrator
...
root
john_doe
...
Password: <REDACTED_SECRET>
...
username = 'admin'
...
password

### exploitation: Foothold (command 3)

Since Gobuster did not find anything useful, we need to check for any default credentials or bypass the log- in page somehow. To check for default credentials, we could type the most common combinations in the username and password fields, such as: After attempting all of those combinations, we have still failed to log in. We could, hypothetically, use a tool to attempt brute-forcing the log-in page. However, that would take much time and might trigger a security measure. The next sensible tacti

```python
$sql
=
"SELECT * FROM users WHERE username='
$username
' AND password='
$password
'"
;
# Query for user/pass retrieval from the DB.
```

**Expected:** admin:admin
guest:guest
user:user
root:root
administrator:password
...
Introduction
...

...
#
...
Username: admin'#
...
admin
...
admin
...
admin
1
...
if statement
...
admin
administrator
...
root
john_doe
...
Password: <REDACTED_SECRET>
...
username = 'admin'
...
password

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/unclasified/start_/htb_Appoitment.pdf`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/unclasified/start_/htb_Appoitment.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
