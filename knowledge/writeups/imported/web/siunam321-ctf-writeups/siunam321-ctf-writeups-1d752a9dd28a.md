# required notes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-25DBB385343BC8C5`
> Repository: siunam321/CTF-Writeups
> Original path: bi0sCTF-2024/Web-Exploitation/required-notes/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/bi0sCTF-2024/Web-Exploitation/required-notes/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `prototype_pollution`
**Platform:** Bi 0 SCTF 2024
**Difficulty:** 

## Description

Solved by: @siunam Contributor: @obeidat., @yakikdafi 36 solves / 311 points Author: Z_Pacifist Overall difficulty for me (From 1-10 stars): ★★★★★★★☆☆☆

## Concept

Solved by: @siunam Contributor: @obeidat., @yakikdafi 36 solves / 311 points Author: Z_Pacifist Overall difficulty for me (From 1-10 stars): ★★★★★★★☆☆☆

## Objective

Reproduce the documented solution for required notes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)
- Exploitation

## Tools

burpsuite, curl, python, file, docker

## Phases

### enumeration: Enumeration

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

**Expected:** [...]
const fs = require('fs');
[...]
function generateNoteId(length) {
  const characters = 'abcdefghijklmnopqrstuvwxyz0123456789';
  let result = '';
  for (let i = 0; i  {
  requestBody=req.body
  try{
    schema = fs.readFileSync('./settings.proto', 'utf-8');
    root = protobuf.parse(schema).root;
    Note = root.lookupType('Note');
    errMsg = Note.verify(requestBody);

    if (errMsg){
      return res.json({ Message: `Verification failed: ${errMsg}` });
    }
    buffer = Note.encode(Note.create(requestBody)).finish();
    decodedData = Note.decode(buffer).toJSON();

    const noteId = generateNoteId(16);
    fs.writeFileSync(`./notes/${noteId}.json`, JSON.stringify(decodedData)

### enumeration: Enumeration (command 2)

Index page: When we go to the index page (/), it redirected us to /create. In here, we can create some notes: Burp Suite HTTP history: When we clicked the "Create Note" button, it'll send a POST request to /create with a JSON object attribute title and content. Upon successful creation, a JSON object with Message and Noteid is respond back to us. Then, the front-end will display a note ID link. When we clicked on the note ID link, it brings us to /view/: We can also delete the created notes if w

Documented artifact:
syntax = "proto2";

message Note {
  optional string title = 1 [default="user"];
  optional string content = 2;
  optional string author = 3 [default="user"];
}

**Expected:** [...]
const fs = require('fs');
[...]
function generateNoteId(length) {
  const characters = 'abcdefghijklmnopqrstuvwxyz0123456789';
  let result = '';
  for (let i = 0; i  {
  requestBody=req.body
  try{
    schema = fs.readFileSync('./settings.proto', 'utf-8');
    root = protobuf.parse(schema).root;
    Note = root.lookupType('Note');
    errMsg = Note.verify(requestBody);

    if (errMsg){
      return res.json({ Message: `Verification failed: ${errMsg}` });
    }
    buffer = Note.encode(Note.create(requestBody)).finish();
    decodedData = Note.decode(buffer).toJSON();

    const noteId = generateNoteId(16);
    fs.writeFileSync(`./notes/${noteId}.json`, JSON.stringify(decodedData)

### enumeration: Enumeration (command 3)

Index page: When we go to the index page (/), it redirected us to /create. In here, we can create some notes: Burp Suite HTTP history: When we clicked the "Create Note" button, it'll send a POST request to /create with a JSON object attribute title and content. Upon successful creation, a JSON object with Message and Noteid is respond back to us. Then, the front-end will display a note ID link. When we clicked on the note ID link, it brings us to /view/: We can also delete the created notes if w

Documented artifact:
{
  "name": "bi0sctfchall",
  "version": "1.0.0",
  "description": "",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "author": "",
  "license": "ISC",
  "dependencies": {
    "body-parser": "1.20.2",
    "ejs": "3.1.9",
    "express": "4.18.2",
    "glob": "10.3.3",
    "protobufjs": "7.2.3",
    "puppeteer": "21.5.2"
  }
}

**Expected:** [...]
const fs = require('fs');
[...]
function generateNoteId(length) {
  const characters = 'abcdefghijklmnopqrstuvwxyz0123456789';
  let result = '';
  for (let i = 0; i  {
  requestBody=req.body
  try{
    schema = fs.readFileSync('./settings.proto', 'utf-8');
    root = protobuf.parse(schema).root;
    Note = root.lookupType('Note');
    errMsg = Note.verify(requestBody);

    if (errMsg){
      return res.json({ Message: `Verification failed: ${errMsg}` });
    }
    buffer = Note.encode(Note.create(requestBody)).finish();
    decodedData = Note.decode(buffer).toJSON();

    const noteId = generateNoteId(16);
    fs.writeFileSync(`./notes/${noteId}.json`, JSON.stringify(decodedData)

### exploitation: Exploitation

Armed with the above information, we can put all the puzzles altogether! Here's the flow: 1. Inject our own Prototype Pollution payload into the message type Note via POST method route /customise 2. Pollute the payload's object attribute with the payload's object attribute's value via POST method route /create 3. Brute force the flag's note ID via GET method route /search/:noteId 4. View the flag's note via GET method route /view/:noteId Hmm... Which object's attribute should we pollute? To find

```bash
┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:27:39(HKT)]
└> sudo docker cp src/index.js ctf-required-notes:/app/index.js
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:13:54(HKT)]
└> sudo docker build -t required-notes src/.         
[...]
...
┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:20:39(HKT)]
└> sudo docker run --name ctf-required-notes -it --entrypoint='/bin/sh' --user 0 -p 3000:3000 required-notes:latest
/app # whoami; id
root
uid=0(root) gid=0(root) groups=0(root),1(bin),2(daemon),3(sys),4(adm),6(disk),10(wheel),11(floppy),20(dialout),26(tape),27(video)
...
[...]
const restrictToLocalhost = (req, res, next) => {
  const remoteAddress = req.connection.remoteAddress;

  console.log(req.connection);
  
  if (remoteAddress === '::1' || remoteAddress === '127.0.0.1' || remoteAddress === '::ffff:127.0.0.1') {
    next();
  } else {
    res.status(403).json({ Message: 'Access denied' });
  }
};
[...]
...
┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:27:41(HKT)]
└> curl http://localhost:3000/search
{"Message":"Access denied"}
...
{"data":[{"title":"option(foobar).constructor.prototype.foo = \"bar\";optional"},{"author":"optional"}]}
...
┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Ex

### exploitation: Exploitation (command 2)

Armed with the above information, we can put all the puzzles altogether! Here's the flow: 1. Inject our own Prototype Pollution payload into the message type Note via POST method route /customise 2. Pollute the payload's object attribute with the payload's object attribute's value via POST method route /create 3. Brute force the flag's note ID via GET method route /search/:noteId 4. View the flag's note via GET method route /view/:noteId Hmm... Which object's attribute should we pollute? To find

```bash
/app # nodejs index.js
Server running on port 3000
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:13:54(HKT)]
└> sudo docker build -t required-notes src/.         
[...]
...
┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:20:39(HKT)]
└> sudo docker run --name ctf-required-notes -it --entrypoint='/bin/sh' --user 0 -p 3000:3000 required-notes:latest
/app # whoami; id
root
uid=0(root) gid=0(root) groups=0(root),1(bin),2(daemon),3(sys),4(adm),6(disk),10(wheel),11(floppy),20(dialout),26(tape),27(video)
...
[...]
const restrictToLocalhost = (req, res, next) => {
  const remoteAddress = req.connection.remoteAddress;

  console.log(req.connection);
  
  if (remoteAddress === '::1' || remoteAddress === '127.0.0.1' || remoteAddress === '::ffff:127.0.0.1') {
    next();
  } else {
    res.status(403).json({ Message: 'Access denied' });
  }
};
[...]
...
┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:27:41(HKT)]
└> curl http://localhost:3000/search
{"Message":"Access denied"}
...
{"data":[{"title":"option(foobar).constructor.prototype.foo = \"bar\";optional"},{"author":"optional"}]}
...
┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Ex

### exploitation: Exploitation (command 3)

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

**Expected:** ┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:13:54(HKT)]
└> sudo docker build -t required-notes src/.         
[...]
...
┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:20:39(HKT)]
└> sudo docker run --name ctf-required-notes -it --entrypoint='/bin/sh' --user 0 -p 3000:3000 required-notes:latest
/app # whoami; id
root
uid=0(root) gid=0(root) groups=0(root),1(bin),2(daemon),3(sys),4(adm),6(disk),10(wheel),11(floppy),20(dialout),26(tape),27(video)
...
[...]
const restrictToLocalhost = (req, res, next) => {
  const remoteAddress = req.connection.remoteAddress;

  console.log(req.connection);
  
  if (remoteAddress === '::1' || remoteAddress === '127.0.0.1' || remoteAddress === '::ffff:127.0.0.1') {
    next();
  } else {
    res.status(403).json({ Message: 'Access denied' });
  }
};
[...]
...
┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Exploitation/required-notes)-[2024.02.26|13:27:41(HKT)]
└> curl http://localhost:3000/search
{"Message":"Access denied"}
...
{"data":[{"title":"option(foobar).constructor.prototype.foo = \"bar\";optional"},{"author":"optional"}]}
...
┌[siunam♥Mercury]-(~/ctf/bi0sCTF-2024/Web-Ex

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `bi0sCTF-2024/Web-Exploitation/required-notes/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/bi0sCTF-2024/Web-Exploitation/required-notes/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
