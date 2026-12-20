---
id: challenge-circus-5f53b9
name: Circus
description: error); return $conn; } function CloseCon($conn){ $conn -> close(); } ?> include 'db.php'; $db = OpenCon(); if ($_SERVER['REQUEST_METHOD'] == 'POST') { $stmt = $db->prepare('INSERT INTO users (name, email, password) VALUES (?, ?, ?)'); $stmt->bind_param('sss', $_POST['name'], $_POST['email'], $_POST['password']); // Execute the insert statement $stmt->execute(); // Redirect the user to the login page header('Location: login.php'); exit; } ?>
category: misc
triggers: [circus, general, ctf 11]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-bb92bdcb6184
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Circus

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-bb92bdcb6184.json` (`TECH-847935893985DA1B`)
**Source validation:** `imported`

## When to use

- Circus
- general
- CTF 11

## Steps

### 1. Port 8080 dev vhost

error); return $conn; } function CloseCon($conn){ $conn -> close(); } ?> include 'db.php'; $db = OpenCon(); if ($_SERVER['REQUEST_METHOD'] == 'POST') { $stmt = $db->prepare('INSERT INTO users (name, email, password) VALUES (?, ?, ?)'); $stmt->bind_param('sss', $_POST['name'], $_POST[

**Expected:** return $conn; } function CloseCon($conn){ $conn -> close(); } ?> include 'db.

### 2. Port 8080 dev vhost (command 2)

error); return $conn; } function CloseCon($conn){ $conn -> close(); } ?> include 'db.php'; $db = OpenCon(); if ($_SERVER['REQUEST_METHOD'] == 'POST') { $stmt = $db->prepare('INSERT INTO users (name, email, password) VALUES (?, ?, ?)'); $stmt->bind_param('sss', $_POST['name'], $_POST[ Documented artifact: sql 查询用了预编译，没啥攻击的可能性 ## Port 80 MyBB CVE-2022-24734

**Expected:** return $conn; } function CloseCon($conn){ $conn -> close(); } ?> include 'db.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
