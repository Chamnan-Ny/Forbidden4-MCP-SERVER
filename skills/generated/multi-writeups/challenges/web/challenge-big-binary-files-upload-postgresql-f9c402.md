---
id: challenge-big-binary-files-upload-postgresql-f9c402
name: big binary files upload postgresql
description: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.
category: web
triggers: [big binary files upload postgresql, sql_injection, unknown, big, binary, files, upload, postgresql]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-9cc048bfbe52
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# big binary files upload postgresql

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-9cc048bfbe52.json` (`TECH-169AFC7989255559`)
**Source validation:** `imported`

## When to use

- big binary files upload postgresql
- sql_injection
- Unknown

## Steps

### 1. PostgreSQL Large Objects

PostgreSQL offers a structure known as large objects, accessible via the pg_largeobject table, designed for storing large data types, such as images or PDF documents. This approach is advantageous over the COPY TO function as it enables the exportation of data back to the file system, ensuring an exact replica of the original file is maintained. For storing a complete file within this table, an object must be created in the pg_largeobject table (identified by a LOID), followed by the insertion o

```bash
split -b 2048 your_file # Creates 2KB sized files
```

### 2. PostgreSQL Large Objects (command 2)

PostgreSQL offers a structure known as large objects, accessible via the pg_largeobject table, designed for storing large data types, such as images or PDF documents. This approach is advantageous over the COPY TO function as it enables the exportation of data back to the file system, ensuring an exact replica of the original file is maintained. For storing a complete file within this table, an object must be created in the pg_largeobject table (identified by a LOID), followed by the insertion o

```bash
base64 -w 0  # Encodes in Base64 in one line
xxd -ps -c 99999999999  # Encodes in Hex in one line
```

### 3. PostgreSQL Large Objects (command 3)

PostgreSQL offers a structure known as large objects, accessible via the pg_largeobject table, designed for storing large data types, such as images or PDF documents. This approach is advantageous over the COPY TO function as it enables the exportation of data back to the file system, ensuring an exact replica of the original file is maintained. For storing a complete file within this table, an object must be created in the pg_largeobject table (identified by a LOID), followed by the insertion o Documented artifact: select loid, pageno, encode(data, 'escape') from pg_largeobject;

### 4. Using `lo_creat` & Base64

To store binary data, a LOID is first created: In situations requiring precise control, such as exploiting a Blind SQL Injection, lo_create is preferred for specifying a fixed LOID. Data chunks can then be inserted as follows: To export and potentially delete the large object after use: Documented artifact: SELECT lo_creat(-1); -- Creates a new, empty large object SELECT lo_create(173454); -- Attempts to create a large object with a specific OID

### 5. Using `lo_creat` & Base64 (command 2)

To store binary data, a LOID is first created: In situations requiring precise control, such as exploiting a Blind SQL Injection, lo_create is preferred for specifying a fixed LOID. Data chunks can then be inserted as follows: To export and potentially delete the large object after use: Documented artifact: INSERT INTO pg_largeobject (loid, pageno, data) VALUES (173454, 0, decode('', 'base64')); INSERT INTO pg_largeobject (loid, pageno, data) VALUES (173454, 1, decode('', 'base64'));

### 6. Using `lo_creat` & Base64 (command 3)

To store binary data, a LOID is first created: In situations requiring precise control, such as exploiting a Blind SQL Injection, lo_create is preferred for specifying a fixed LOID. Data chunks can then be inserted as follows: To export and potentially delete the large object after use: Documented artifact: SELECT lo_export(173454, '/tmp/your_file'); SELECT lo_unlink(173454); -- Deletes the specified large object

### 7. Using `lo_import` & Hex

The lo_import function can be utilized to create and specify a LOID for a large object: Following object creation, data is inserted per page, ensuring each chunk does not exceed 2KB: To complete the process, the data is exported and the large object is deleted: Documented artifact: select lo_import('/path/to/file'); select lo_import('/path/to/file', 173454);

### 8. Using `lo_import` & Hex (command 2)

The lo_import function can be utilized to create and specify a LOID for a large object: Following object creation, data is inserted per page, ensuring each chunk does not exceed 2KB: To complete the process, the data is exported and the large object is deleted: Documented artifact: update pg_largeobject set data=decode('', 'hex') where loid=173454 and pageno=0; update pg_largeobject set data=decode('', 'hex') where loid=173454 and pageno=1;

### 9. Using `lo_import` & Hex (command 3)

The lo_import function can be utilized to create and specify a LOID for a large object: Following object creation, data is inserted per page, ensuring each chunk does not exceed 2KB: To complete the process, the data is exported and the large object is deleted: Documented artifact: select lo_export(173454, '/path/to/your_file'); select lo_unlink(173454); -- Deletes the specified large object

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
