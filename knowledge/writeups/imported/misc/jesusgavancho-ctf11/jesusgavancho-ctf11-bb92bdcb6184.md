# Circus

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-847935893985DA1B`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Battlegrounds/Circus.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Circus.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

error); return $conn; } function CloseCon($conn){ $conn -> close(); } ?> include 'db.php'; $db = OpenCon(); if ($_SERVER['REQUEST_METHOD'] == 'POST') { $stmt = $db->prepare('INSERT INTO users (name, email, password) VALUES (?, ?, ?)'); $stmt->bind_param('sss', $_POST['name'], $_POST['email'], $_POST['password']); // Execute the insert statement $stmt->execute(); // Redirect the user to the login page header('Location: login.php'); exit; } ?>

## Concept

error); return $conn; } function CloseCon($conn){ $conn -> close(); } ?> include 'db.php'; $db = OpenCon(); if ($_SERVER['REQUEST_METHOD'] == 'POST') { $stmt = $db->prepare('INSERT INTO users (name, email, password) VALUES (?, ?, ?)'); $stmt->bind_param('sss', $_POST['name'], $_POST['email'], $_POST['password']); // Execute the insert statement $stmt->execute(); // Redirect the user to the login page header('Location: login.php'); exit; } ?>

## Objective

Reproduce the documented solution for Circus and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Port 8080 dev vhost
- Port 8080 dev vhost (command 2)

## Tools

file

## Phases

### analysis: Port 8080 dev vhost

error); return $conn; } function CloseCon($conn){ $conn -> close(); } ?> include 'db.php'; $db = OpenCon(); if ($_SERVER['REQUEST_METHOD'] == 'POST') { $stmt = $db->prepare('INSERT INTO users (name, email, password) VALUES (?, ?, ?)'); $stmt->bind_param('sss', $_POST['name'], $_POST[

**Expected:** return $conn; } function CloseCon($conn){ $conn -> close(); } ?> include 'db.

### analysis: Port 8080 dev vhost (command 2)

error); return $conn; } function CloseCon($conn){ $conn -> close(); } ?> include 'db.php'; $db = OpenCon(); if ($_SERVER['REQUEST_METHOD'] == 'POST') { $stmt = $db->prepare('INSERT INTO users (name, email, password) VALUES (?, ?, ?)'); $stmt->bind_param('sss', $_POST['name'], $_POST[

Documented artifact:
sql 查询用了预编译，没啥攻击的可能性

## Port 80 MyBB

CVE-2022-24734

**Expected:** return $conn; } function CloseCon($conn){ $conn -> close(); } ?> include 'db.

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Battlegrounds/Circus.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Circus.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
