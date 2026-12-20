---
id: challenge-ms-access-sql-injection-42e5a4
name: MS Access SQL Injection
description: https://www.w3schools.com/sql/trysql.asp?filename=trysql\_func\_ms\_format\&ss=-1
category: web
triggers: [ms access sql injection, sql_injection, unknown, access, sql, injection]
tools: [sqlmap, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-ae6eda0adde2
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# MS Access SQL Injection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-ae6eda0adde2.json` (`TECH-4ABF70E1EF469518`)
**Source validation:** `imported`

## When to use

- MS Access SQL Injection
- sql_injection
- Unknown

## Steps

### 1. String Concatenation

String concatenation is possible with & (%26) and + (%2b) characters. Documented artifact: 1' UNION SELECT 'web' %2b 'app' FROM table%00 1' UNION SELECT 'web' %26 'app' FROM table%00

### 2. Comments

There are no comments in MS access, but apparently it's possible to remove the last of a query with a NULL char: If this is not working you could always fix the syntax of the query: Documented artifact: 1' union select 1,2 from table%00

### 3. Comments (command 2)

There are no comments in MS access, but apparently it's possible to remove the last of a query with a NULL char: If this is not working you could always fix the syntax of the query: Documented artifact: 1' UNION SELECT 1,2 FROM table WHERE ''='

### 4. LIMIT

The LIMIT operator isn't implemented. However, it's possible to limit SELECT query results to the first N table rows using the TOP operator. TOP accepts as argument an integer, representing the number of rows to be returned. Just like TOP you can use LAST which will get the rows from the end. Documented artifact: 1' UNION SELECT TOP 3 attr FROM table%00

**Expected:** returned.

### 5. UNION Queries/Sub queries

In a SQLi you usually will want to somehow execute a new query to extract information from other tables. MS Access always requires that in subqueries or extra queries a FROM is indicated.\ So, if you want to execute a UNION SELECT or UNION ALL SELECT or a SELECT between parenthesis in a condition, you always need to indicate a FROM with a valid table name.\ Therefore, you need to know a valid table name. Documented artifact: -1' UNION SELECT username,password from users%00

### 6. Chaining equals + Substring

{% hint style="warning" %} This will allow you to exfiltrate values of the current table without needing to know the name of the table. {% endhint %} MS Access allows weird syntax such as '1'=2='3'='asd'=false. As usually the SQL injection will be inside a WHERE clause we can abuse that. Imagine you have a SQLi in a MS Access database and you know (or guessed) that one column name is username, and thats the field you want to exfiltrate. You could check the different responses of the web app when Documented artifact: '=(Mid(username,1,3)='adm')='

### 7. Chaining equals + Substring (command 2)

{% hint style="warning" %} This will allow you to exfiltrate values of the current table without needing to know the name of the table. {% endhint %} MS Access allows weird syntax such as '1'=2='3'='asd'=false. As usually the SQL injection will be inside a WHERE clause we can abuse that. Imagine you have a SQLi in a MS Access database and you know (or guessed) that one column name is username, and thats the field you want to exfiltrate. You could check the different responses of the web app when Documented artifact: '=(Mid((select last(useranme) from (select top 1 username from usernames)),1,3)='Alf')='

### 8. Brute-forcing Tables names

Using the chaining equals technique you can also bruteforce table names with something like: You can also use a more traditional way: _Feel free to check this in the online playground._ Sqlmap common table names: https://github.com/sqlmapproject/sqlmap/blob/master/data/txt/common-tables.txt There is another list in http://nibblesec.org/files/MSAccessSQLi/MSAccessSQLi.html Documented artifact: '=(select+top+1+'lala'+from+)='

### 9. Brute-forcing Tables names (command 2)

Using the chaining equals technique you can also bruteforce table names with something like: You can also use a more traditional way: _Feel free to check this in the online playground._ Sqlmap common table names: https://github.com/sqlmapproject/sqlmap/blob/master/data/txt/common-tables.txt There is another list in http://nibblesec.org/files/MSAccessSQLi/MSAccessSQLi.html Documented artifact: -1' AND (SELECT TOP 1 )%00

### 10. Brute-Forcing Columns names

You can brute-force current columns names with the chaining equals trick with: Or with a group by: Or you can brute-force column names of a different table with: Documented artifact: '=column_name='

### 11. Brute-Forcing Columns names (command 2)

You can brute-force current columns names with the chaining equals trick with: Or with a group by: Or you can brute-force column names of a different table with: Documented artifact: -1' GROUP BY column_name%00

### 12. Brute-Forcing Columns names (command 3)

You can brute-force current columns names with the chaining equals trick with: Or with a group by: Or you can brute-force column names of a different table with: Documented artifact: '=(SELECT TOP 1 column_name FROM valid_table_name)=' -1' AND (SELECT TOP 1 column_name FROM valid_table_name)%00

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
