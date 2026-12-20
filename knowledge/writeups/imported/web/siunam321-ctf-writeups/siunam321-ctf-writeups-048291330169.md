# Telepathy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CAE37E32FB0F67BF`
> Repository: siunam321/CTF-Writeups
> Original path: CUHK-CTF-2024/Web-Exploitation/Telepathy/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/CUHK-CTF-2024/Web-Exploitation/Telepathy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** CUHK CTF 2024
**Difficulty:** 

## Description

Contributor: @siunam, @b4bop4 0 solves / 500 points Author: @chemistrying Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★

## Concept

Contributor: @siunam, @b4bop4 0 solves / 500 points Author: @chemistrying Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★

## Objective

Reproduce the documented solution for Telepathy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)

## Tools

burpsuite, strings, file, docker

## Phases

### enumeration: Enumeration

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

**Expected:** func main() {
    go initDB()
    [...]

// initialise the database
func initDB() {
    [...]
    flagFile, err := os.Open("flag.txt")
    [...]
    flag, _ := io.ReadAll(flagFile)
    [...]
    connStr := fmt.Sprintf("host=%s port=%d user=%s password=%s dbname=%s sslmode=disable", "telepathy-db", 5432, postgresUser, postgresPassword, dbName)
    rootDB, err := sql.Open("postgres", connStr)
    [...]
    if count == 0 {
        flagInsertStmt := fmt.Sprintf(`INSERT INTO items (name, description) VALUES ('Flagmon', 'Flagmon stores a flag called %s')`, string(flag))
        _, err = rootDB.Exec(flagInsertStmt)
        [...]
    }
...
func main() {
    [...]
    mux.HandleFunc("/query", limit(postQuery))
    [...]
}
...
// constant variables
var (
    [...]
    bannedCharacters = `[^a-zA-Z0-9{\\'"_\-$ }]`
    bannedWords      = `(?i)like|similar +to`
)
[...]
func postQuery(w http.ResponseWriter, r *http.Request) {
    if r.Method == http.MethodPost {
        r.ParseForm()
        value := r.Form.Get("value")
        
        re := regexp.MustCompile(bannedCharacters)
        re2 := regexp.MustCompile(bannedWords)
        if re.MatchString(value) || re2.MatchString(value) {

### enumeration: Enumeration (command 2)

Index page: In here, we can submit an item name. Let's try it: Burp Suite HTTP history: When we clicked the "Submit!" button, it'll send a POST request to /query with POST parameter value. Hmm... The server only responds to us with "WIP". There's not much we can do in here. Let's view this web application's source code! In this challenge, we can download a file: After reading the source code a little bit, we have the following findings: 1. The web application is written in Golang 2. It uses DBMS

Documented artifact:
SELECT * FROM items WHERE name = E''

**Expected:** func main() {
    go initDB()
    [...]

// initialise the database
func initDB() {
    [...]
    flagFile, err := os.Open("flag.txt")
    [...]
    flag, _ := io.ReadAll(flagFile)
    [...]
    connStr := fmt.Sprintf("host=%s port=%d user=%s password=%s dbname=%s sslmode=disable", "telepathy-db", 5432, postgresUser, postgresPassword, dbName)
    rootDB, err := sql.Open("postgres", connStr)
    [...]
    if count == 0 {
        flagInsertStmt := fmt.Sprintf(`INSERT INTO items (name, description) VALUES ('Flagmon', 'Flagmon stores a flag called %s')`, string(flag))
        _, err = rootDB.Exec(flagInsertStmt)
        [...]
    }
...
func main() {
    [...]
    mux.HandleFunc("/query", limit(postQuery))
    [...]
}
...
// constant variables
var (
    [...]
    bannedCharacters = `[^a-zA-Z0-9{\\'"_\-$ }]`
    bannedWords      = `(?i)like|similar +to`
)
[...]
func postQuery(w http.ResponseWriter, r *http.Request) {
    if r.Method == http.MethodPost {
        r.ParseForm()
        value := r.Form.Get("value")
        
        re := regexp.MustCompile(bannedCharacters)
        re2 := regexp.MustCompile(bannedWords)
        if re.MatchString(value) || re2.MatchString(value) {

### enumeration: Enumeration (command 3)

Index page: In here, we can submit an item name. Let's try it: Burp Suite HTTP history: When we clicked the "Submit!" button, it'll send a POST request to /query with POST parameter value. Hmm... The server only responds to us with "WIP". There's not much we can do in here. Let's view this web application's source code! In this challenge, we can download a file: After reading the source code a little bit, we have the following findings: 1. The web application is written in Golang 2. It uses DBMS

```go
db.Exec("SELECT * FROM items WHERE name = E'%s'", value)
```

**Expected:** func main() {
    go initDB()
    [...]

// initialise the database
func initDB() {
    [...]
    flagFile, err := os.Open("flag.txt")
    [...]
    flag, _ := io.ReadAll(flagFile)
    [...]
    connStr := fmt.Sprintf("host=%s port=%d user=%s password=%s dbname=%s sslmode=disable", "telepathy-db", 5432, postgresUser, postgresPassword, dbName)
    rootDB, err := sql.Open("postgres", connStr)
    [...]
    if count == 0 {
        flagInsertStmt := fmt.Sprintf(`INSERT INTO items (name, description) VALUES ('Flagmon', 'Flagmon stores a flag called %s')`, string(flag))
        _, err = rootDB.Exec(flagInsertStmt)
        [...]
    }
...
func main() {
    [...]
    mux.HandleFunc("/query", limit(postQuery))
    [...]
}
...
// constant variables
var (
    [...]
    bannedCharacters = `[^a-zA-Z0-9{\\'"_\-$ }]`
    bannedWords      = `(?i)like|similar +to`
)
[...]
func postQuery(w http.ResponseWriter, r *http.Request) {
    if r.Method == http.MethodPost {
        r.ParseForm()
        value := r.Form.Get("value")
        
        re := regexp.MustCompile(bannedCharacters)
        re2 := regexp.MustCompile(bannedWords)
        if re.MatchString(value) || re2.MatchString(value) {

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `CUHK-CTF-2024/Web-Exploitation/Telepathy/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/CUHK-CTF-2024/Web-Exploitation/Telepathy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
