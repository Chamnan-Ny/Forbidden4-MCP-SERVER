---
id: challenge-telepathy-fab0f5
name: Telepathy
description: Contributor: @siunam, @b4bop4 0 solves / 500 points Author: @chemistrying Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★
category: web
triggers: [telepathy, sql_injection, cuhk ctf 2024]
tools: [burpsuite, strings, file, docker]
artifacts: [.zip, .json, .txt, .yml]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-048291330169
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Telepathy

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-048291330169.json` (`TECH-CAE37E32FB0F67BF`)
**Source validation:** `imported`

## When to use

- Telepathy
- sql_injection
- CUHK CTF 2024

## Steps

### 1. Enumeration

Index page: In here, we can submit an item name. Let's try it: Burp Suite HTTP history: When we clicked the "Submit!" button, it'll send a POST request to /query with POST parameter value. Hmm... The server only responds to us with "WIP". There's not much we can do in here. Let's view this web application's source code! In this challenge, we can download a file: After reading the source code a little bit, we have the following findings: 1. The web application is written in Golang 2. It uses DBMS

```bash
┌[siunam♥Mercury]-(~/ctf/CUHK-CTF-2024/Web-Exploitation/Telepathy)-[2024.10.15|14:02:20(HKT)]
└> file 21_telepathy_d546e662acc5c34b63cf0efd60940263.zip
21_telepathy_d546e662acc5c34b63cf0efd60940263.zip: Zip archive data, at least v2.0 to extract, compression method=store
┌[siunam♥Mercury]-(~/ctf/CUHK-CTF-2024/Web-Exploitation/Telepathy)-[2024.10.15|14:02:22(HKT)]
└> unzip 21_telepathy_d546e662acc5c34b63cf0efd60940263.zip
Archive:  21_telepathy_d546e662acc5c34b63cf0efd60940263.zip
   creating: static/
  inflating: items.json
  inflating: go.mod
  inflating: main.go
  inflating: .gitignore
  inflating: Dockerfile
  inflating: go.sum
  inflating: entrypoint.sh
  inflating: flag.txt
  inflating: docker-compose.yml
  inflating: static/index.html
```

**Expected:** func main() { go initDB() [...] // initialise the database func initDB() { [...] flagFile, err := os.Open("flag.txt") [...] flag, _ := io.ReadAll(flagFile) [...] connStr := fmt.Sprintf("host=%s port=%d user=%s password=%s dbname=%s sslmode=disable", "telepathy-db", 5432, postgresUser, postgresPassword, dbName) rootDB, err := sql.Open("postgres", connStr) [...] if count == 0 { flagInsertStmt := fmt.Sprintf(`INSERT INTO items (name, description) VALUES ('Flagmon', 'Flagmon stores a flag called %s'

### 2. Enumeration (command 2)

Index page: In here, we can submit an item name. Let's try it: Burp Suite HTTP history: When we clicked the "Submit!" button, it'll send a POST request to /query with POST parameter value. Hmm... The server only responds to us with "WIP". There's not much we can do in here. Let's view this web application's source code! In this challenge, we can download a file: After reading the source code a little bit, we have the following findings: 1. The web application is written in Golang 2. It uses DBMS Documented artifact: SELECT * FROM items WHERE name = E''

**Expected:** func main() { go initDB() [...] // initialise the database func initDB() { [...] flagFile, err := os.Open("flag.txt") [...] flag, _ := io.ReadAll(flagFile) [...] connStr := fmt.Sprintf("host=%s port=%d user=%s password=%s dbname=%s sslmode=disable", "telepathy-db", 5432, postgresUser, postgresPassword, dbName) rootDB, err := sql.Open("postgres", connStr) [...] if count == 0 { flagInsertStmt := fmt.Sprintf(`INSERT INTO items (name, description) VALUES ('Flagmon', 'Flagmon stores a flag called %s'

### 3. Enumeration (command 3)

Index page: In here, we can submit an item name. Let's try it: Burp Suite HTTP history: When we clicked the "Submit!" button, it'll send a POST request to /query with POST parameter value. Hmm... The server only responds to us with "WIP". There's not much we can do in here. Let's view this web application's source code! In this challenge, we can download a file: After reading the source code a little bit, we have the following findings: 1. The web application is written in Golang 2. It uses DBMS

```bash
db.Exec("SELECT * FROM items WHERE name = E'%s'", value)
```

**Expected:** func main() { go initDB() [...] // initialise the database func initDB() { [...] flagFile, err := os.Open("flag.txt") [...] flag, _ := io.ReadAll(flagFile) [...] connStr := fmt.Sprintf("host=%s port=%d user=%s password=%s dbname=%s sslmode=disable", "telepathy-db", 5432, postgresUser, postgresPassword, dbName) rootDB, err := sql.Open("postgres", connStr) [...] if count == 0 { flagInsertStmt := fmt.Sprintf(`INSERT INTO items (name, description) VALUES ('Flagmon', 'Flagmon stores a flag called %s'

## Placeholders to review

`CUHK`, `HKT`, `SELECT`, `FROM`, `WHERE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
