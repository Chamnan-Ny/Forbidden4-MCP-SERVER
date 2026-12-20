---
id: challenge-required-notes-7d3e17
name: required notes
description: Solved by: @siunam Contributor: @obeidat., @yakikdafi 36 solves / 311 points Author: Z_Pacifist Overall difficulty for me (From 1-10 stars): ★★★★★★★☆☆☆
category: web
triggers: [required notes, prototype_pollution, bi 0 sctf 2024, required, notes]
tools: [burpsuite, curl, python, file, docker]
artifacts: [.zip, .json]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-1d752a9dd28a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# required notes

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-1d752a9dd28a.json` (`TECH-25DBB385343BC8C5`)
**Source validation:** `imported`

## When to use

- required notes
- prototype_pollution
- Bi 0 SCTF 2024

## Steps

### 1. Enumeration

Index page: When we go to the index page (/), it redirected us to /create. In here, we can create some notes: Burp Suite HTTP history: When we clicked the "Create Note" button, it'll send a POST request to /create with a JSON object attribute title and content. Upon successful creation, a JSON object with Message and Noteid is respond back to us. Then, the front-end will display a note ID link. When we clicked on the note ID link, it brings us to /view/: We can also delete the created notes if w

```bash
┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|10:43:27(HKT)]
└> file requirednotes.zip
requirednotes.zip: Zip archive data, at least v1.0 to extract, compression method=store
┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|10:43:27(HKT)]
└> unzip requirednotes.zip
Archive:  requirednotes.zip
   creating: src/
  inflating: src/Dockerfile
  inflating: src/package-lock.json
  inflating: src/bot.js
   creating: src/views/
  inflating: src/views/create.ejs
  inflating: src/views/view.ejs
  inflating: src/views/customise.ejs
  inflating: src/index.js
  inflating: src/settings.proto
  inflating: src/package.json
```

**Expected:** [...] const fs = require('fs'); [...] function generateNoteId(length) { const characters = 'abcdefghijklmnopqrstuvwxyz0123456789'; let result = ''; for (let i = 0; i { requestBody=req.body try{ schema = fs.readFileSync('./settings.proto', 'utf-8'); root = protobuf.parse(schema).root; Note = root.lookupType('Note'); errMsg = Note.verify(requestBody); if (errMsg){ return res.json({ Message: `Verification failed: ${errMsg}` }); } buffer = Note.encode(Note.create(requestBody)).finish(); decodedData 

### 2. Enumeration (command 2)

Index page: When we go to the index page (/), it redirected us to /create. In here, we can create some notes: Burp Suite HTTP history: When we clicked the "Create Note" button, it'll send a POST request to /create with a JSON object attribute title and content. Upon successful creation, a JSON object with Message and Noteid is respond back to us. Then, the front-end will display a note ID link. When we clicked on the note ID link, it brings us to /view/: We can also delete the created notes if w Documented artifact: syntax = "proto2"; message Note { optional string title = 1 [default="user"]; optional string content = 2; optional string author = 3 [default="user"]; }

**Expected:** [...] const fs = require('fs'); [...] function generateNoteId(length) { const characters = 'abcdefghijklmnopqrstuvwxyz0123456789'; let result = ''; for (let i = 0; i { requestBody=req.body try{ schema = fs.readFileSync('./settings.proto', 'utf-8'); root = protobuf.parse(schema).root; Note = root.lookupType('Note'); errMsg = Note.verify(requestBody); if (errMsg){ return res.json({ Message: `Verification failed: ${errMsg}` }); } buffer = Note.encode(Note.create(requestBody)).finish(); decodedData 

### 3. Enumeration (command 3)

Index page: When we go to the index page (/), it redirected us to /create. In here, we can create some notes: Burp Suite HTTP history: When we clicked the "Create Note" button, it'll send a POST request to /create with a JSON object attribute title and content. Upon successful creation, a JSON object with Message and Noteid is respond back to us. Then, the front-end will display a note ID link. When we clicked on the note ID link, it brings us to /view/: We can also delete the created notes if w Documented artifact: { "name": "bi0sctfchall", "version": "1.0.0", "description": "", "main": "index.js", "scripts": { "test": "echo \"Error: no test specified\" && exit 1" }, "author": "", "license": "ISC", "dependencies": { "body-parser": "1.20.2", "ejs": "3.1.9", "express": "4.18.2", "glob": "10.3.3", "protobufjs": "7.2.3", "puppeteer": "21.5.2" } }

**Expected:** [...] const fs = require('fs'); [...] function generateNoteId(length) { const characters = 'abcdefghijklmnopqrstuvwxyz0123456789'; let result = ''; for (let i = 0; i { requestBody=req.body try{ schema = fs.readFileSync('./settings.proto', 'utf-8'); root = protobuf.parse(schema).root; Note = root.lookupType('Note'); errMsg = Note.verify(requestBody); if (errMsg){ return res.json({ Message: `Verification failed: ${errMsg}` }); } buffer = Note.encode(Note.create(requestBody)).finish(); decodedData 

### 4. Exploitation

Armed with the above information, we can put all the puzzles altogether! Here's the flow: 1. Inject our own Prototype Pollution payload into the message type Note via POST method route /customise 2. Pollute the payload's object attribute with the payload's object attribute's value via POST method route /create 3. Brute force the flag's note ID via GET method route /search/:noteId 4. View the flag's note via GET method route /view/:noteId Hmm... Which object's attribute should we pollute? To find

```bash
┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:27:39(HKT)]
└> sudo docker cp src/index.js ctf-required-notes:/app/index.js
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:13:54(HKT)] └> sudo docker build -t required-notes src/. [...] ... ┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:20:39(HKT)] └> sudo docker run --name ctf-required-notes -it --entrypoint='/bin/sh' --user 0 -p 3000:3000 required-notes:latest /app # whoami; id root uid=0(root) gid=0(root) groups=0(root),1(bin),2(daemon),3(sys),4(adm),6(disk),10(wheel),11(floppy),20(dialout)

### 5. Exploitation (command 2)

Armed with the above information, we can put all the puzzles altogether! Here's the flow: 1. Inject our own Prototype Pollution payload into the message type Note via POST method route /customise 2. Pollute the payload's object attribute with the payload's object attribute's value via POST method route /create 3. Brute force the flag's note ID via GET method route /search/:noteId 4. View the flag's note via GET method route /view/:noteId Hmm... Which object's attribute should we pollute? To find

```bash
/app # nodejs index.js
Server running on port 3000
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:13:54(HKT)] └> sudo docker build -t required-notes src/. [...] ... ┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:20:39(HKT)] └> sudo docker run --name ctf-required-notes -it --entrypoint='/bin/sh' --user 0 -p 3000:3000 required-notes:latest /app # whoami; id root uid=0(root) gid=0(root) groups=0(root),1(bin),2(daemon),3(sys),4(adm),6(disk),10(wheel),11(floppy),20(dialout)

### 6. Exploitation (command 3)

Armed with the above information, we can put all the puzzles altogether! Here's the flow: 1. Inject our own Prototype Pollution payload into the message type Note via POST method route /customise 2. Pollute the payload's object attribute with the payload's object attribute's value via POST method route /create 3. Brute force the flag's note ID via GET method route /search/:noteId 4. View the flag's note via GET method route /view/:noteId Hmm... Which object's attribute should we pollute? To find

```bash
/app # nodejs index.js
Server running on port 3000
 Socket {
  connecting: false,
  _hadError: false,
  _parent: null,
  [...]
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:13:54(HKT)] └> sudo docker build -t required-notes src/. [...] ... ┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:20:39(HKT)] └> sudo docker run --name ctf-required-notes -it --entrypoint='/bin/sh' --user 0 -p 3000:3000 required-notes:latest /app # whoami; id root uid=0(root) gid=0(root) groups=0(root),1(bin),2(daemon),3(sys),4(adm),6(disk),10(wheel),11(floppy),20(dialout)

## Placeholders to review

`HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
