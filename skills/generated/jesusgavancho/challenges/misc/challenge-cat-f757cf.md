---
id: challenge-cat-f757cf
name: Cat
description: Public ctf 11 write-up for Cat.
category: misc
triggers: [cat, general, ctf 11]
tools: [ffuf, sqlmap, python, file, git]
artifacts: [.db]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-738b196b5020
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Cat

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-738b196b5020.json` (`TECH-6D6C1FE4A4BEB092`)
**Source validation:** `imported`

## When to use

- Cat
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 8.2p1 Ubuntu 4ubuntu0.11 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 3072 96:2d:f5:c6:f6:9f:59:60:e5:65:85:ab:49:e4:76:14 (RSA) | 256 9e:c4:a4:40:e9:da:cc:62:d1:d6:5a:2f:9e:7b:d4:aa (ECDSA) |_ 256 6e:22:2a:6a:6d:eb:de:19:b7:16:97:c2:7e:89:29:d5 (ED25519) 80/tcp open http Apache httpd 2.4.41 ((Ubuntu)) |_http-title: Did not follow redirect to http://cat.htb/ |_http-server-header: Apache/2.4.41 (Ubuntu) Service Info: OS: Linux; CPE: cpe:/o:linux

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** .htaccess [Status: 403, Size: 272, Words: 20, Lines: 10, Duration: 137ms] admin.php [Status: 302, Size: 1, Words: 1, Lines: 2, Duration: 20ms] [Status: 200, Size: 3075, Words: 870, Lines: 130, Duration: 577ms] css [Status: 301, Size: 300, Words: 20, Lines: 10, Duration: 12ms] .hta [Status: 403, Size: 272, Words: 20, Lines: 10, Duration: 1000ms] img [Status: 301, Size: 300, Words: 20, Lines: 10, Duration: 15ms] .git/HEAD [Status: 200, Size: 23, Words: 2, Lines: 2, Duration: 1458ms] .htpasswd [Sta

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
cat config.php

php
// Database configuration
$db_file = '/databases/cat.db';

// Connect to the database
try {
 $pdo = new PDO("sqlite:$db_file");
 $pdo-

setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
} catch (PDOException $e) {
 die("Error: " . $e->getMessage());
}
?>
```

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: php session_start(); include 'config.php'; // Check if the user is logged in if (!isset($_SESSION['username']) || $_SESSION['username'] !== 'axel') { header("Location: /join.php"); exit(); } // Fetch cat data from the database $stmt = $pdo- prepare("SELECT * FROM cats"); $stmt->execute(); $cats = $stmt->fetchAll(PDO::FETCH_ASSOC); ?>

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: 1, registered user with the name 2, open your python http.server 3, come to Contest, and send request in the contest with random data 4, get the cookie back and login as admin python3 -m http.server 80 Serving HTTP on 0.0.0.0 port 80 (http://0.0.0.0:80/) ... {target_ip} - - [02/Feb/2025 11:16:15] "GET /?c=PHPSESSID=n8tjmpqrh47hpo4u74tdo5hcjs HTTP/1.1" 200 - {target_ip} - - [02/Feb/2025 11:16:15] code 404, message File not found {target_ip} - - [02/Feb/2025 11:16:15] "GET /favicon.ico HTTP/1.1" 404 - If there is nothing happen, please reset the machine.

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: php include 'config.php'; session_start(); if (isset($_SESSION['username']) && $_SESSION['username'] === 'axel') { if ($_SERVER["REQUEST_METHOD"] == "POST") { if (isset($_POST['catId']) && isset($_POST['catName'])) { $cat_name = $_POST['catName']; $catId = $_POST['catId']; $sql_insert = "INSERT INTO accepted_cats (name) VALUES ('$cat_name')"; $pdo- exec($sql_insert); $stmt_delete = $pdo->prepare("DELETE FROM cats WHERE cat_id = :cat_id"); $stmt_delete->bindParam(':cat_id', $catId, PDO::PARAM_INT); $stmt_delete->execute(); echo "The cat has been accepted and added successfully."; } else { echo "Error: Cat ID or Cat Name not provided."; } } else { header("Location: /"); exit(); } } else { echo "Access denied."; } ?>

## Placeholders to review

`PDO`, `ATTR_ERRMODE`, `ERRMODE_EXCEPTION`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
