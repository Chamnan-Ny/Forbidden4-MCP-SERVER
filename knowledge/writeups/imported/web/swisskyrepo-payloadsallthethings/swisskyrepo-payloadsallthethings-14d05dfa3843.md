# SQL Injection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FEEC9C9AFCDEB861`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: SQL Injection/README.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/SQL%20Injection/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

CheatSheets MSSQL Injection MySQL Injection OracleSQL Injection PostgreSQL Injection SQLite Injection Cassandra Injection DB2 Injection SQLmap Tools Entry Point Detection DBMS Identification Authentication Bypass Raw MD5 and SHA1 UNION Based Injection Error Based Injection Blind Injection Boolean Based Injection Blind Error Based Injection Time Based Injection Out of Band (OAST) Stacked Based Injection Polyglot Injection Routed Injection Second Order SQL Injection PDO Prepared Statements Generic WAF Bypass No Space Allowed No Comma Allowed No Equal Allowed Case Modification Labs References

## Concept

CheatSheets MSSQL Injection MySQL Injection OracleSQL Injection PostgreSQL Injection SQLite Injection Cassandra Injection DB2 Injection SQLmap Tools Entry Point Detection DBMS Identification Authentication Bypass Raw MD5 and SHA1 UNION Based Injection Error Based Injection Blind Injection Boolean Based Injection Blind Error Based Injection Time Based Injection Out of Band (OAST) Stacked Based Injection Polyglot Injection Routed Injection Second Order SQL Injection PDO Prepared Statements Generic WAF Bypass No Space Allowed No Comma Allowed No Equal Allowed Case Modification Labs References

## Objective

Reproduce the documented solution for SQL Injection and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Authentication Bypass
- Authentication Bypass (command 2)
- Authentication Bypass (command 3)
- Raw MD5 and SHA1

## Tools

burpsuite, sqlmap, python, file

## Phases

### exploitation: Authentication Bypass

In a standard authentication mechanism, users provide a username and password. The application typically checks these credentials against a database. For example, a SQL query might look something like this: An attacker can attempt to inject malicious SQL code into the username or password fields. For instance, if the attacker types the following in the username field: This payload is injecting an always true statement into the username field and comment the rest SQL query. The attacker can write

Documented artifact:
SELECT * FROM users WHERE username = 'user' AND password = 'pass';

**Expected:** return a valid user, effectively bypassing the authentication check.

### exploitation: Authentication Bypass (command 2)

In a standard authentication mechanism, users provide a username and password. The application typically checks these credentials against a database. For example, a SQL query might look something like this: An attacker can attempt to inject malicious SQL code into the username or password fields. For instance, if the attacker types the following in the username field: This payload is injecting an always true statement into the username field and comment the rest SQL query. The attacker can write

Documented artifact:
' OR '1'='1'--

**Expected:** return a valid user, effectively bypassing the authentication check.

### exploitation: Authentication Bypass (command 3)

In a standard authentication mechanism, users provide a username and password. The application typically checks these credentials against a database. For example, a SQL query might look something like this: An attacker can attempt to inject malicious SQL code into the username or password fields. For instance, if the attacker types the following in the username field: This payload is injecting an always true statement into the username field and comment the rest SQL query. The attacker can write

Documented artifact:
SELECT * FROM users WHERE username = '' OR '1'='1'--' AND password = '';

**Expected:** return a valid user, effectively bypassing the authentication check.

### analysis: Raw MD5 and SHA1

In PHP, if the optional binary parameter is set to true, then the md5 digest is instead returned in raw binary format with a length of 16. Let's take this PHP code where the authentication is checking the MD5 hash of the password submitted by the user. An attacker can craft a payload where the result of the md5($password,true) function will contain a quote and escape the SQL context, for example with ' or 'SOMETHING. This behavior can be abused to bypass the authentication by escaping the contex

```php
sql = "SELECT * FROM admin WHERE pass = '".md5($password,true)."'";
```

**Expected:** returned in raw binary format with a length of 16.

### analysis: Raw MD5 and SHA1 (command 2)

In PHP, if the optional binary parameter is set to true, then the md5 digest is instead returned in raw binary format with a length of 16. Let's take this PHP code where the authentication is checking the MD5 hash of the password submitted by the user. An attacker can craft a payload where the result of the md5($password,true) function will contain a quote and escape the SQL context, for example with ' or 'SOMETHING. This behavior can be abused to bypass the authentication by escaping the contex

```php
sql1 = "SELECT * FROM admin WHERE pass = '".md5("ffifdyop", true)."'";
sql1 = "SELECT * FROM admin WHERE pass = ''or'6�]��!r,��b
'";
```

**Expected:** returned in raw binary format with a length of 16.

### analysis: Hashed Passwords

By 2025, applications almost never store plaintext passwords. Authentication systems instead use a representation of the password (a hash derived by a key-derivation function, often with a salt). That evolution changes the mechanics of some classic SQL injection (SQLi) bypasses: an attacker who injects rows via UNION must now supply values that match the stored representation the application expects, not the user's raw password. Many naïve authentication flows perform these high-level steps: Que

Documented artifact:
admin' AND 1=0 UNION ALL SELECT 'admin', '161ebd7d45089b3446ee4e0d86dbcf92'--

### exploitation: UNION Based Injection

In a standard SQL query, data is retrieved from one table. The UNION operator allows multiple SELECT statements to be combined. If an application is vulnerable to SQL injection, an attacker can inject a crafted SQL query that appends a UNION statement to the original query. Let's assume a vulnerable web application retrieves product details based on a product ID from a database: An attacker could modify the input_id to include the data from another table like users. After submitting our payload,

Documented artifact:
SELECT product_name, product_price FROM products WHERE product_id = 'input_id';

### exploitation: UNION Based Injection (command 2)

In a standard SQL query, data is retrieved from one table. The UNION operator allows multiple SELECT statements to be combined. If an application is vulnerable to SQL injection, an attacker can inject a crafted SQL query that appends a UNION statement to the original query. Let's assume a vulnerable web application retrieves product details based on a product ID from a database: An attacker could modify the input_id to include the data from another table like users. After submitting our payload,

Documented artifact:
1' UNION SELECT username, password FROM users --

### exploitation: UNION Based Injection (command 3)

In a standard SQL query, data is retrieved from one table. The UNION operator allows multiple SELECT statements to be combined. If an application is vulnerable to SQL injection, an attacker can inject a crafted SQL query that appends a UNION statement to the original query. Let's assume a vulnerable web application retrieves product details based on a product ID from a database: An attacker could modify the input_id to include the data from another table like users. After submitting our payload,

Documented artifact:
SELECT product_name, product_price FROM products WHERE product_id = '1' UNION SELECT username, password FROM users --';

### exploitation: Error Based Injection

Error-Based SQL Injection is a technique that relies on the error messages returned from the database to gather information about the database structure. By manipulating the input parameters of an SQL query, an attacker can make the database generate error messages. These errors can reveal critical details about the database, such as table names, column names, and data types, which can be used to craft further attacks. For example, on a PostgreSQL, injecting this payload in a SQL query would res

Documented artifact:
LIMIT CAST((SELECT version()) as numeric)

**Expected:** returned from the database to gather information about the database structure.

### exploitation: Error Based Injection (command 2)

Error-Based SQL Injection is a technique that relies on the error messages returned from the database to gather information about the database structure. By manipulating the input parameters of an SQL query, an attacker can make the database generate error messages. These errors can reveal critical details about the database, such as table names, column names, and data types, which can be used to craft further attacks. For example, on a PostgreSQL, injecting this payload in a SQL query would res

```bash
ERROR: invalid input syntax for type numeric: "PostgreSQL 9.5.25 on x86_64-pc-linux-gnu"
```

**Expected:** returned from the database to gather information about the database structure.

### exploitation: Boolean Based Injection

Attacks rely on sending an SQL query to the database, making the application return a different result depending on whether the query returns TRUE or FALSE. The attacker can infer information based on differences in the behavior of the application. Size of the page, HTTP response code, or missing parts of the page are strong indicators to detect whether the Boolean-based Blind SQL injection was successful. Here is a naive example to recover the content of the @@hostname variable. Identify Inject

```bash
http://example.com/item?id=1 AND 1=1 -- (Expected: Normal response)
http://example.com/item?id=1 AND 1=2 -- (Expected: Different response or error)
```

**Expected:** return a different result depending on whether the query returns TRUE or FALSE.

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `SQL Injection/README.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/SQL%20Injection/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
